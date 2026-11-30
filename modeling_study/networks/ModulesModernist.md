# ModulesModernist 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modules/AB.ModulesModernist.1.0.hda`
- extracted: `C:/abtmp/mx/ModulesModernist_1.0/AB_8_8Sop_1ModulesModernist_8_81.0`
- operator: `AB::ModulesModernist::1.0` label "AB Modules Modernist"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 201
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`knife` 43, `polyextrude::2.0` 26, `blast` 20, `subnet` 16, `null` 11, `edit` 11, `object_merge` 10, `merge` 10, `groupcreate` 10, `delete` 7, `xform` 7, `grid` 4, `polybridge` 4, `reverse` 4, `mirror` 3, `fuse` 3, `output` 3, `dissolve::2.0` 2, `copyxform` 2, `circle` 1, `polysplit::2.0` 1, `curve` 1, `convert` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (8 nodes, context Sop)


#### `/GroundFloorModule` — `subnet`

#### `/GroundFloorModuleOut` — `null`
- inputs: 0 ← `GroundFloorModule`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MidFloorModule` — `subnet`

#### `/MID_FLOOR_OUT` — `null`
- inputs: 0 ← `MidFloorModule`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TopFloorModule` — `subnet`

#### `/TOP_FLOOR_OUT` — `null`
- inputs: 0 ← `TopFloorModule`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MODERNISM_01` — `subnet`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `MODERNISM_01`
- parms: `outputidx` = 0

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

### Network `/MODERNISM_01` (3 nodes, context Sop)


#### `/MODERNISM_01/10_METER_BASE` — `subnet`
- extra files (locked/stashed data?): 10_METER_BASE.data

#### `/MODERNISM_01/MO_BD_001` — `subnet` [display, render]

#### `/MODERNISM_01/MO_BD_001_OUT` — `null`
- inputs: 0 ← `MO_BD_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/MODERNISM_01/10_METER_BASE` (4 nodes, context Sop)


#### `/MODERNISM_01/10_METER_BASE/object_merge1` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../TOP_FLOOR_OUT

#### `/MODERNISM_01/10_METER_BASE/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../MID_FLOOR_OUT

#### `/MODERNISM_01/10_METER_BASE/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../GroundFloorModuleOut

#### `/MODERNISM_01/10_METER_BASE/merge1` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`

### Network `/MODERNISM_01/MO_BD_001` (26 nodes, context Sop)


#### `/MODERNISM_01/MO_BD_001/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../GroundFloorModuleOut

#### `/MODERNISM_01/MO_BD_001/edit1` — `edit`
- inputs: 0 ← `object_merge3`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 12-15 · `grouptype` = "points" · `t` = -0.099999427795410156 0 0 · `s` = 1 1 1 · `p` = 9.5 5 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/MODERNISM_01/MO_BD_001/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../MO_BD_002/MD_MID_OUT_01

#### `/MODERNISM_01/MO_BD_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "2 8 14" · `dist` = -0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "0-3 5-8 10-11" · `dist` = 1.3159245252609253 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/blast1` — `blast`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1024)]: `group` = "27-33 39-40" · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = "5 9 13 27-31" · `dist` = -0.29999971389770508 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/blast2` — `blast`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1024)]: `group` = "6-9 34-35 41-42" · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/blast3` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = 30-34 · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = "11 13 15 17 19" · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01` — `subnet`

#### `/MODERNISM_01/MO_BD_001/merge1` — `merge`

#### `/MODERNISM_01/MO_BD_001/MO_GF_01_OUT` — `null`
- inputs: 0 ← `MO_GF_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MODERNISM_01/MO_BD_001/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MO_GF_CORNER_01

#### `/MODERNISM_01/MO_BD_001/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MO_GF_01_OUT

#### `/MODERNISM_01/MO_BD_001/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../MO_GF_01_OUT1

#### `/MODERNISM_01/MO_BD_001/merge2` — `merge`
- inputs: 0 ← `object_merge5`; 1 ← `object_merge6`

#### `/MODERNISM_01/MO_BD_001/transform1` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/MODERNISM_01/MO_BD_001/merge3` — `merge` [template]
- inputs: 0 ← `merge2`; 1 ← `transform1`

#### `/MODERNISM_01/MO_BD_001/merge4` — `merge` [display, render, template]
- inputs: 0 ← `merge3`; 1 ← `object_merge4`

#### `/MODERNISM_01/MO_BD_001/OUT` — `null`
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create` — `subnet`

#### `/MODERNISM_01/MO_BD_001/MO_GF_CORNER_01` — `null`
- inputs: 0 ← `MO_GF_corner_create`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MODERNISM_01/MO_BD_001/subnet1` — `subnet`

#### `/MODERNISM_01/MO_BD_001/copy1` — `copyxform`
- inputs: 0 ← `subnet1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 20 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 4 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/MODERNISM_01/MO_BD_001/MO_GF_01_OUT1` — `null`
- inputs: 0 ← `copy1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/MODERNISM_01/MO_BD_001/MO_GF_01` (11 nodes, context Sop)


#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4` — `subnet`

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/blast5` — `blast`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=1024)]: `group` = "120 135-205" · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/blast7` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = "116 133" · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/main_supports` — `groupcreate`
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/blast8` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = "116 133" · `negate` = "on"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/window_wall` — `groupcreate`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/blast6` — `blast`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=1024)]: `group` = "120 135-205" · `negate` = "on"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/ceiling` — `groupcreate`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/reverse1` — `reverse`
- inputs: 0 ← `ceiling`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/merge1` — `merge`
- inputs: 0 ← `main_supports`; 1 ← `window_wall`; 2 ← `reverse1`

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/OUT` — `null` [display, render]
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4` (3 nodes, context Sop)


#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3` — `subnet`

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1` — `subnet`

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/merge1` — `merge` [display, render]
- inputs: 0 ← `subnet3`; 1 ← `subnet1`

### Network `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3` (5 nodes, context Sop)


#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2` — `subnet`

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=2149)]: `group` = "126 134" · `dist` = 7 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = p177-87 · `dist` = 7 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/edit2` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "116-124 130" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5.0000004768371582 10 -4.5314898490905762 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/blast5` — `blast` [display, render]
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = "116-124 130" · `negate` = "off"

### Network `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2` (14 nodes, context Sop)


#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1` — `subnet`

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/blast5` — `blast`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1024)]: `group` = "23-29 47-48" · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = 31-38 · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/edit2` — `edit`
- inputs: 0 ← `blast6`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "34-41 51-52 55" · `grouptype` = "points" · `t` = 0 0 0.60000002384185791 · `s` = 1 1 1 · `p` = 0.60000002384185791 4.999997615814209 -2 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/mirror2` — `mirror`
- inputs: 0 ← `edit2`
- parms: `group` = "" · `origin` = 0 0 -1.3999998569488525 · `dist` = 0 · `dir` = 0 0 1 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `mirror2`
- parms [defaults: consensus(n=2149)]: `group` = 49 · `dist` = 6.7000002861022949 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/blast7` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = 68-69 · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/fuse1` — `fuse`
- inputs: 0 ← `blast7`

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=160)]: `group` = p53-34-35-36-37-38-39-40-41-50

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/mirror1` — `mirror`
- inputs: 0 ← `dissolve1`
- parms: `group` = "" · `origin` = 5 0.10000000149011612 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=2149)]: `group` = p88-76-84-83-82-81-80-79-78-77-34 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 8.8000005483627319 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p88-87 · `dstgroup` = p177-178

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/fuse2` — `fuse`
- inputs: 0 ← `polybridge1`

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/polysplit3` — `polysplit::2.0` [display, render]
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=744)]: `splitloc` = 49e3:0.176144 · `pathtype` = "quadcut"

### Network `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1` (13 nodes, context Sop)


#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "yz" · `t` = 0 6 0.5 · `r` = 0 -0 0 · `scale` = 1 · `order` = 4 · `divs` = 60 · `arc` = "closed" · `angle` = 0 360

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.59224116802215576 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/group1` — `groupcreate`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1 2.0015349388122559 2.8652839660644531 · `t` = 0.30000001192092896 4.9483096599578857 0.43706357479095459 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/group2` — `groupcreate`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1 3.7147808074951172 1.322203516960144 · `t` = 0.30000001192092896 5.8049325942993164 1.2086037993431091 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/delete1` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = "group1 group2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = p15-31 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.0038794279098510742 3 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0-15 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.30000001192092896 8 2.9802322387695312e-08 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = "p23-22-21-20-19-18-17-16 p0-1-2-3-4-5-6-7" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -1.9374963228222448 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `polyextrude6`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "16e2 17e2 18e2 19e2 20e2 21e2 22e2 23e2 24e2 25e2 26e2 27e2 28e2 29e2 " · `grouptype` = "edges" · `t` = 0 0 -0.0625 · `s` = 1 1 1 · `p` = 0.30000001192092896 6.3345651626586914 -1.9375 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = "p30-29 p31-30 p29-28-27-26-25-24-23 p14-15 p13-14 p12-13 p11-12 p10-11 p9-10 p8-9 p7-8" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/edit4` — `edit`
- inputs: 0 ← `polyextrude7`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p50-23 p7-67" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.30000001192092896 8.3345651626586914 -0.24314481019973755 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = "p50-23 p7-67" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -1.7568551898002625 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/polyextrude9` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = p49-0-16-34 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -6.000004768371582 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1` (17 nodes, context Sop)


#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 8.8000000000000007 8.8000000000000007 · `t` = 5.0000004768371582 9 -5 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/knife1` — `knife`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.5 0 0 · `dir` = 1 0 0

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.4000000953674316 0 0 · `dir` = 1 0 0

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1.6000000238418579 0 -0.10000000149011612 · `dir` = 1 0 0

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 8.4000005722045898 0 0 · `dir` = 1 0 0

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 8.4000005722045898 0 -1 · `dir` = 0 0 1

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 8.4000005722045898 0 -7.8000001907348633 · `dir` = 0 0 1

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 6 0 -5 · `dir` = 0 0 1

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 6.2000002861022949 0 -4 · `dir` = 0 0 1

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polyextrude6` — `polyextrude::2.0` [template]
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=2149)]: `group` = "2-3 7-8 12-13 15-16 22-23" · `dist` = 0.22700023651123047 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = "16 18 21 24" · `dist` = 0.36738300323486328 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/edit3` — `edit`
- inputs: 0 ← `polyextrude7`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "22 34" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5.0000004768371582 9.1135005950927734 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/blast7` — `blast`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=1024)]: `group` = "22 34" · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p5-50 · `dstgroup` = p39-7

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=2149)]: `group` = p51-9 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -1 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = p11-38 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 1.0000009536743164 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polyextrude10` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = "p51-77 p50-51 p39-50 p38-39 p78-38" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.77299880981445312 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/MODERNISM_01/MO_BD_001/MO_GF_corner_create` (9 nodes, context Sop)


#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../MO_GF_01_OUT

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2` — `subnet`
- inputs: 0 ← `object_merge4`

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/delete1` — `delete`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=3347)]: `group` = ceiling · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/edit2` — `edit`
- inputs: 0 ← `delete1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "4 7 13 20 28 40 43-44 47 49 58 61-62 65 69 75 82" · `grouptype` = "points" · `t` = 0 0 0.57601308822631836 · `s` = 1 1 1 · `p` = -5.2968807220458984 9.5 -8.3999996185302734 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/delete2` — `delete`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=3347)]: `group` = ceiling · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/merge3` — `merge`
- inputs: 0 ← `delete2`; 1 ← `edit2`

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/OUT` — `null`
- inputs: 0 ← `merge3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/reverse1` — `reverse`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/output0` — `output` [display, render]
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2` (21 nodes, context Sop)


#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/transform1` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -10.00000000000002 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 10 0 -10

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 10 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 10 0 -10

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/delete1` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = window_wall · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/blast5` — `blast`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1024)]: `group` = "58-115 119-121 123 128-131" · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/blast6` — `blast`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1024)]: `group` = "58-115 119-121 123 128-131" · `negate` = "on"

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/transform3` — `xform`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -10 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/blast7` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = 66 · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/delete2` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = "ceiling window_wall" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/delete3` — `delete`
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=3347)]: `group` = ceiling · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/knife1` — `knife`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = -0.59376144409179688 0 0 · `dir` = 0.99999964237213135 0 0

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/transform4` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 10 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/blast10` — `blast`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=1024)]: `group` = "58-115 119-121 123 128-131" · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/blast8` — `blast`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1024)]: `group` = "6 9" · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=2149)]: `group` = "p11-1 p10-11 p25-24 p22-25 p19-22 p17-16 p81-17 p80-81" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.22684669494628906 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/blast9` — `blast`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=1024)]: `group` = "20 22" · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/ceiling` — `groupcreate`
- inputs: 0 ← `blast9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/merge2` — `merge` [display, render]
- inputs: 0 ← `blast10`; 1 ← `ceiling`; 2 ← `transform3`

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `blast9`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p88-87 · `dstgroup` = p90-89

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/polybridge2` — `polybridge`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p92-91 · `dstgroup` = p94-93

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/fuse1` — `fuse`
- inputs: 0 ← `polybridge2`

#### `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "p84-67 p85-84 p86-85 p87-86 p88-87" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.0031194686889648438 0.77311134338378906 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/MODERNISM_01/MO_BD_001/subnet1` (12 nodes, context Sop)


#### `/MODERNISM_01/MO_BD_001/subnet1/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../../MID_FLOOR_OUT

#### `/MODERNISM_01/MO_BD_001/subnet1/edit2` — `edit`
- inputs: 0 ← `object_merge2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p31-22 p13-31 p22-12 p15-32-28-14 p11-33-27-10 p9-39-25-8 p16-26-34-17 p18-29-35-19" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5 12 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window` — `subnet`

#### `/MODERNISM_01/MO_BD_001/subnet1/transform2` — `xform`
- inputs: 0 ← `create_window`
- parms [defaults: consensus(n=3618)]: `t` = 1.7000000476837158 12 -0.20000000298023224 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/MODERNISM_01/MO_BD_001/subnet1/copy1` — `copyxform`
- inputs: 0 ← `transform2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 2.2000000000000002 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/MODERNISM_01/MO_BD_001/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=160)]: `group` = "p31-22 p13-31 p22-12 p15-32-28-14 p11-33-27-10 p9-39-25-8 p16-26-34-17 p18-29-35-19"

#### `/MODERNISM_01/MO_BD_001/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=2149)]: `group` = 6 · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = 0-5 · `dist` = -0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/subnet1/blast5` — `blast`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=1024)]: `group` = "13 17-25" · `negate` = "off"

#### `/MODERNISM_01/MO_BD_001/subnet1/reverse1` — `reverse`
- inputs: 0 ← `blast5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/MODERNISM_01/MO_BD_001/subnet1/merge2` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `copy1`

#### `/MODERNISM_01/MO_BD_001/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/MODERNISM_01/MO_BD_001/subnet1/create_window` (20 nodes, context Sop)


#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/curve1` — `curve`
- extra files (locked/stashed data?): curve1.data
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0,-1.5,0 -0.3,-1.5,0 -0.6,-1.5,0 -0.9,-1.2,0 -0.9,-0.9,0 -0.9,0,0 -0.9,0.9,0 -0.9,1.2,0 -0.6,1.5,0 -0.3,1.5,0 0,1.5,0 0.3,1.5,0 0.6,1.5,0 0.849754,1.25025,0 0.9,0.600985,0 0.9,-0.149261,0 0.9,-0.9,0 0.9,-1.2,0 0.6,-1.5,0 0.3,-1.5,0 0.029388,-1.50735,0 " · `close` = "on"

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/edit3` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 14 · `grouptype` = "points" · `t` = 0 0.39901500940322876 0 · `s` = 1 1 1 · `p` = 0.89999997615814209 0.60098499059677124 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/convert1` — `convert`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 4 · `divv` = 1 · `orderu` = 4

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/group1` — `groupcreate`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 2.1000000238418579 1.6000000238418579 1 · `t` = -0.050000011920928955 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/group2` — `groupcreate`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.60000002384185791 3.6880602836608887 1 · `t` = 0 -0.079781770706176758 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/delete1` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = "group1 group2" · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.20000000000000001 · `inset` = 0.20000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.095000000000000001 · `divs` = 3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.124 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/group3` — `groupcreate`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `unshared` = "on"

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2149)]: `group` = group3 · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/group4` — `groupcreate`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `unshared` = "on"

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/transform4` — `xform`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3618)]: `group` = group4 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 0 · `scale` = 1

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/knife1` — `knife`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = -1 0 0 · `dir` = 1 0 0

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = -0.55000001192092896 1.6999999284744263 -0.16200000047683716 · `dir` = 6.1232342629258393e-17 1 -3.1666052109138651e-17

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 -1.7000000476837158 -0.16200000047683716 · `dir` = 6.1232342629258393e-17 1 -3.1666052109138651e-17

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/mirror1` — `mirror`
- inputs: 0 ← `knife4`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 0.001 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/edit4` — `edit`
- inputs: 0 ← `mirror1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "192-209 217 225" · `grouptype` = "points" · `t` = -0.10000002384185791 0 0 · `s` = 1 1 1 · `p` = 0.70000004768371582 12 2.683214664927938e-15 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/MODERNISM_01/MO_BD_001/subnet1/create_window/null1` — `null` [display, render]
- inputs: 0 ← `edit4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
