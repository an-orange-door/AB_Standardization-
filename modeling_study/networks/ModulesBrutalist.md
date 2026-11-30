# ModulesBrutalist 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modules/AB.ModulesBrutalist.1.0.hda`
- extracted: `C:/abtmp/mx/ModulesBrutalist_1.0/AB_8_8Sop_1ModulesBrutalist_8_81.0`
- operator: `AB::ModulesBrutalist::1.0` label "AB Modules Brutalist"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 252
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`knife` 50, `polyextrude::2.0` 32, `null` 20, `subnet` 19, `blast` 19, `xform` 19, `object_merge` 18, `edit` 13, `merge` 11, `reverse` 6, `normal` 6, `polybevel::2.0` 5, `polybridge` 5, `dissolve::2.0` 4, `polysplit::2.0` 4, `grid` 4, `copyxform` 2, `output` 2, `box` 1, `polypath` 1, `curve` 1, `groupcreate` 1, `mirror` 1, `polystitch` 1, `resample` 1, `refine` 1, `line` 1, `circle` 1, `AB::ExtendedSweep::2.0` 1, `switch` 1

## Nested HDA types used

- `AB::ExtendedSweep::2.0` ×1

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

#### `/BRUTALIST` — `subnet`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `BRUTALIST`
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
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.5 6.200000286102295 0 · `dir` = 1 0 0

#### `/GroundFloorModule/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 9.5 6.300000190734863 0 · `dir` = 1 0 0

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
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.5 6.200000286102295 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife14` — `knife`
- inputs: 0 ← `knife13`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 9.5 6.300000190734863 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife15` — `knife`
- inputs: 0 ← `knife14`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.5 7 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife16` — `knife`
- inputs: 0 ← `knife15`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.5 7 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife17` — `knife`
- inputs: 0 ← `knife16`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.299999952316284 7 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife18` — `knife`
- inputs: 0 ← `knife17`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.700000047683716 7 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife19` — `knife`
- inputs: 0 ← `knife18`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 7.300000190734863 7 0 · `dir` = 1 0 0

#### `/MidFloorModule/knife20` — `knife`
- inputs: 0 ← `knife19`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 7.700000286102295 7 0 · `dir` = 1 0 0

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
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.5 6.200000286102295 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife30` — `knife`
- inputs: 0 ← `knife24`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 9.5 6.300000190734863 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife25` — `knife`
- inputs: 0 ← `knife30`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5.5 7 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife31` — `knife`
- inputs: 0 ← `knife25`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.5 7 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife32` — `knife`
- inputs: 0 ← `knife31`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.299999952316284 7 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife26` — `knife`
- inputs: 0 ← `knife32`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.700000047683716 7 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife33` — `knife`
- inputs: 0 ← `knife26`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 7.300000190734863 7 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife27` — `knife`
- inputs: 0 ← `knife33`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 7.700000286102295 7 0 · `dir` = 1 0 0

#### `/TopFloorModule/knife34` — `knife`
- inputs: 0 ← `knife27`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -2 21 0 · `dir` = 0 1 0

#### `/TopFloorModule/knife28` — `knife`
- inputs: 0 ← `knife34`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -1 27 0 · `dir` = 0 1 0

#### `/TopFloorModule/reverse1` — `reverse` [display, render]
- inputs: 0 ← `knife28`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/BRUTALIST` (7 nodes, context Sop)


#### `/BRUTALIST/ground_floor` — `subnet`

#### `/BRUTALIST/mid_floors_tiles` — `subnet`

#### `/BRUTALIST/top_floors` — `subnet`

#### `/BRUTALIST/merge1` — `merge`
- inputs: 0 ← `mid_floors_tiles`; 1 ← `ground_floor`; 2 ← `top_floors`

#### `/BRUTALIST/OUT` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/BR_parts` — `subnet`

#### `/BRUTALIST/output0` — `output` [display, render]
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/BRUTALIST/ground_floor` (17 nodes, context Sop)


#### `/BRUTALIST/ground_floor/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../GroundFloorModuleOut

#### `/BRUTALIST/ground_floor/reverse3` — `reverse`
- inputs: 0 ← `object_merge3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/BRUTALIST/ground_floor/edit1` — `edit`
- inputs: 0 ← `reverse3`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "6-7 10 14 18 22" · `grouptype` = "points" · `t` = 0 1 0 · `s` = 1 1 1 · `p` = 5 4 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/ground_floor/subnet1` — `subnet`
- inputs: 0 ← `edit1`

#### `/BRUTALIST/ground_floor/transform1` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/ground_floor/edit3` — `edit`
- inputs: 0 ← `subnet1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "18-19 23 30-31 33 44-45 47 50-51" · `grouptype` = "points" · `t` = 0.5 0 0 · `s` = 1 1 1 · `p` = 4 5 -1.350000023841858 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/ground_floor/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "3-4 6-7 9-10 12-13" · `dist` = -3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/ground_floor/blast1` — `blast`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1024)]: `group` = 21-26 · `negate` = "off"

#### `/BRUTALIST/ground_floor/transform2` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 20 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/ground_floor/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2149)]: `group` = "0-1 3-4 6-7 9-10 12-13" · `dist` = ƒ`ch("../polyextrude1/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/ground_floor/blast2` — `blast`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1024)]: `group` = "15-16 22-28" · `negate` = "off"

#### `/BRUTALIST/ground_floor/transform3` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 30 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/ground_floor/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2149)]: `group` = "0-1 3-4 9-10 12-13" · `dist` = ƒ`ch("../polyextrude1/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/ground_floor/blast3` — `blast`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1024)]: `group` = "15-16 23-26" · `negate` = "off"

#### `/BRUTALIST/ground_floor/transform4` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 40 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/ground_floor/transform5` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 50 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/ground_floor/merge2` — `merge` [display, render]
- inputs: 0 ← `edit3`; 1 ← `blast1`; 2 ← `blast2`; 3 ← `blast3`; 4 ← `transform4`; 5 ← `transform5`

### Network `/BRUTALIST/ground_floor/subnet1` (10 nodes, context Sop)


#### `/BRUTALIST/ground_floor/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "3-4 9-10 12-13" · `dist` = -0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/ground_floor/subnet1/blast1` — `blast`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1024)]: `group` = 22-24 · `negate` = "off"

#### `/BRUTALIST/ground_floor/subnet1/edit2` — `edit`
- inputs: 0 ← `blast1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "9-11 13-14" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5 2.5 -0.5 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/ground_floor/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = "9-11 13-14" · `dist` = -1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/ground_floor/subnet1/blast2` — `blast`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1024)]: `group` = 29 · `negate` = "off"

#### `/BRUTALIST/ground_floor/subnet1/blast3` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = 29-30 · `negate` = "off"

#### `/BRUTALIST/ground_floor/subnet1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=259)]: `group` = 24 · `grouptype` = "points" · `offset` = 0.5 · `ptfilletshape` = "chamfer" · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/BRUTALIST/ground_floor/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = 16-17 · `dist` = -0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/ground_floor/subnet1/blast4` — `blast`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1024)]: `group` = 35 · `negate` = "off"

#### `/BRUTALIST/ground_floor/subnet1/polyextrude4` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=2149)]: `group` = 29 · `dist` = -1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/BRUTALIST/mid_floors_tiles` (2 nodes, context Sop)


#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES` — `subnet` [display, render]

#### `/BRUTALIST/mid_floors_tiles/brut_build_BASE` — `subnet`

### Network `/BRUTALIST/mid_floors_tiles/brut_build_TILES` (27 nodes, context Sop)


#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge_BASE_IN_2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../brut_build_BASE/BASE_IN

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/transform6` — `xform`
- inputs: 0 ← `object_merge_BASE_IN_2`
- parms [defaults: consensus(n=3618)]: `t` = 10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/dissolve4` — `dissolve::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=160)]: `group` = "p13-26-21-12 p14-23-27-15"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/edit7` — `edit`
- inputs: 0 ← `dissolve4`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1-2 7-9 11-13" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 15.25 14.75 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_MF_0`opdigits(".")

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_MF_0`opdigits(".")

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_MF_0`opdigits(".")

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_MF_0`opdigits(".")

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_MF_0`opdigits(".")

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_MF_0`opdigits(".")

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/merge2` — `merge` [display, render]
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`; 3 ← `object_merge4`; 4 ← `object_merge5`; 5 ← `object_merge6`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/BASE_OUT` — `null`
- inputs: 0 ← `edit7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1` — `subnet`
- inputs: 0 ← `BASE_OUT`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge_BASE_IN_1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../brut_build_BASE/BASE_IN

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2` — `subnet`
- inputs: 0 ← `object_merge_BASE_IN_1`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3` — `subnet`
- inputs: 0 ← `BASE_OUT`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/BR_MF_01` — `null`
- inputs: 0 ← `subnet2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/BR_MF_02` — `null`
- inputs: 0 ← `subnet3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet4` — `subnet`
- inputs: 0 ← `BASE_OUT`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/BR_MF_03` — `null`
- inputs: 0 ← `subnet4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/BR_MF_04` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet5` — `subnet`
- inputs: 0 ← `BASE_OUT`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/BR_MF_05` — `null`
- inputs: 0 ← `subnet5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6` — `subnet`
- inputs: 0 ← `BASE_OUT`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/BR_MF_06` — `null`
- inputs: 0 ← `subnet6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/copy1` — `copyxform`
- inputs: 0 ← `merge2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 8 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 10 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/null1` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1` (17 nodes, context Sop)


#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/transform8` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 20 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=2149)]: `group` = "4-5 7-8 13-14" · `dist` = 6 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "quadcut"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/knife1` — `knife`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 40.5 12 0 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 40.5 13 0 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 40.5 14 0 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 40.5 15 0 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 40.5 16 0 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 40.5 17 0 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 40.5 18 0 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 40.5 19 0 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=2149)]: `group` = "8-9 13 22-24 32-34 42-44" · `dist` = -0.4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = 43-54 · `dist` = -6 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "82 90-92 98-100 106-108 114-116" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.5 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = 40-42 · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.07 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/normal1` — `normal` [display, render]
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

### Network `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2` (38 nodes, context Sop)


#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = 18 · `dist` = -3 · `inset` = 0 · `divs` = 3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "28 32" · `dist` = -0.9282169342041016 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/edit2` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p12-21-26-13 p14-23-27-15" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 7.5 12 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=160)]: `group` = "p12-21-26-13 p14-23-27-15"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/edit4` — `edit`
- inputs: 0 ← `dissolve2`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/knife1` — `knife`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 15 15.5 -1.5 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 15 17.5 -1.5 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2149)]: `group` = "33-34 37-39 42" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/knife3` — `knife`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 15 16 -1.5 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 9.5 20.5 -1.5 · `dir` = 1 0 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 20.5 -1.5 · `dir` = 1 0 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 10.5 18 -1.5 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=744)]: `splitloc` = 73e1:0.731632 · `pathtype` = "quadcut"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/blast1` — `blast`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=1024)]: `group` = "41 72" · `negate` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "37 94" · `negate` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=2149)]: `group` = "39-40 45 51 56" · `dist` = -0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/edit1` — `edit`
- inputs: 0 ← `polyextrude6`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 106 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5 17.75 0.875 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/blast3` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = 106 · `negate` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p86-126-127-95 · `dstgroup` = "p101-56 p102-101 p94-102"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=2149)]: `group` = "37 42 51-52" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polybridge2` — `polybridge`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p52-113 p66-52" · `dstgroup` = p112-75-76

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 3.5157389640808105 2 · `t` = 7.757869482040405 17 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 6

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=2149)]: `group` = "36 39 90-93" · `dist` = -1.4457640647888184 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0.1 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.05 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/blast4` — `blast`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=1024)]: `group` = "4-6 9 32 40 45" · `negate` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/blast5` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = "0-27 34-35 38-39" · `negate` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "shortest"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=2149)]: `group` = "p11-8-41-9-6-35-7 p11-10" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.5 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/transform2` — `xform`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=3618)]: `t` = 0 -5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/merge3` — `merge`
- inputs: 0 ← `polyextrude11`; 1 ← `transform2`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/transform1` — `xform`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=3618)]: `t` = -5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/merge2` — `merge`
- inputs: 0 ← `polyextrude10`; 1 ← `transform1`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/transform3` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 -5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/merge4` — `merge`
- inputs: 0 ← `merge2`; 1 ← `transform3`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/reverse1` — `reverse`
- inputs: 0 ← `merge4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/merge1` — `merge`
- inputs: 0 ← `merge3`; 1 ← `reverse1`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/normal1` — `normal` [display, render]
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

### Network `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3` (15 nodes, context Sop)


#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1` — `subnet`
- inputs: 0 ← `(0)`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=2149)]: `group` = "p38-39 p78-38 p80-78 p91-80 p56-91" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = -0.5000019073486328 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/blast1` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = 47-48 · `negate` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = "p46-59-64 p116-115 p114-115 p114-113-112-111" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 1.0000001192092896 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polybridge1` — `polybridge`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p21-18 · `dstgroup` = p111-39

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=2149)]: `group` = "p22-32 p25-22 p35-25 p18-35" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 5 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "94e2 95e2 96e2 97e2 " · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 0.5 · `t` = 11 10.5 -0.25 · `divrate` = 4 4 4

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = 0.025 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/blast4` — `blast`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1024)]: `group` = "5 7 10-11 16-19 24" · `negate` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/edit2` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p7-10 p6-7 p15-6" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 11 10 -0.012500000186264515 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polybridge2` — `polybridge`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p7-10 p6-7 p15-6" · `dstgroup` = p11-18-19-14

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/copy1` — `copyxform`
- inputs: 0 ← `polybridge2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 9 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 1 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/merge1` — `merge`
- inputs: 0 ← `polyextrude6`; 1 ← `copy1`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/normal1` — `normal` [display, render]
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

### Network `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1` (19 nodes, context Sop)


#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = "1-2 7-9 11-13" · `dist` = -6 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/blast1` — `blast`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=1024)]: `group` = 17-19 · `negate` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 16 · `negate` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/knife1` — `knife`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 17.5 21 -3 · `dir` = 1 0 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 20.5 21 -1 · `dir` = 0 0 1

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 20.5 16.648746490478516 -1 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/blast3` — `blast`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1024)]: `group` = "22 37 40" · `negate` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=2149)]: `group` = "25 32" · `dist` = 1.0195350646972656 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = 41-42 · `dist` = 1.8054819107055664 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/edit1` — `edit`
- inputs: 0 ← `polyextrude2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "48-58 65-70" · `grouptype` = "points" · `t` = 0 -0.011865615844726563 0 · `s` = 1 0 1 · `p` = 15 16.661865234375 -3 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p40-4 p32-40" · `dstgroup` = "p39-21 p1-39"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/knife4` — `knife`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 10.5 13 0 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 10.5 15 0 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 10.5 15.5 0 · `dir` = 0 1 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=2149)]: `group` = "p16-58-95 p84-81 p95-84 p81-11-1" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.5000000000000007 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/blast5` — `blast`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1024)]: `group` = "21 31 42-43 50-51" · `negate` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=744)]: `splitloc` = 86e0:0.662765 · `pathtype` = "quadcut"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/edit3` — `edit`
- inputs: 0 ← `polysplit1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "15 38 60 62 72" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 20 13.324999809265137 -0.5000000596046448 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/blast6` — `blast` [display, render]
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=1024)]: `group` = "15 38 60 62 72" · `negate` = "off"

### Network `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet4` (2 nodes, context Sop)


#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet4/transform7` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet4/normal1` — `normal` [display, render]
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

### Network `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet5` (2 nodes, context Sop)


#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet5/transform9` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 30 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet5/normal1` — `normal` [display, render]
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

### Network `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6` (7 nodes, context Sop)


#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/transform10` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 40 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=2149)]: `group` = "8-9 13" · `dist` = 3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = 12-14 · `dist` = 0 · `inset` = 0.28 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = 20-22 · `dist` = -0.4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/transform2` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -10 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMAX` ƒ`$YMIN` 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/merge1` — `merge`
- inputs: 0 ← `polyextrude3`; 1 ← `transform2`

#### `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/normal1` — `normal` [display, render]
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

### Network `/BRUTALIST/mid_floors_tiles/brut_build_BASE` (4 nodes, context Sop)


#### `/BRUTALIST/mid_floors_tiles/brut_build_BASE/object_merge_mid_floor_in` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../../MID_FLOOR_OUT

#### `/BRUTALIST/mid_floors_tiles/brut_build_BASE/reverse2` — `reverse`
- inputs: 0 ← `object_merge_mid_floor_in`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/BRUTALIST/mid_floors_tiles/brut_build_BASE/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=160)]: `group` = "p12-22-31-13 p14-28-32-15"

#### `/BRUTALIST/mid_floors_tiles/brut_build_BASE/BASE_IN` — `null` [display, render]
- inputs: 0 ← `dissolve1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/BRUTALIST/top_floors` (27 nodes, context Sop)

- dots: __dot1 ← edit6 0 1; __dot2 ← edit1 0 1

#### `/BRUTALIST/top_floors/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../TOP_FLOOR_OUT

#### `/BRUTALIST/top_floors/reverse1` — `reverse`
- inputs: 0 ← `object_merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/BRUTALIST/top_floors/edit5` — `edit`
- inputs: 0 ← `reverse1`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p12-22-31-13 p14-28-32-15 p17-34-26-16 p18-29-35-19" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5 25 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/top_floors/dissolve3` — `dissolve::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=160)]: `group` = "p12-22-31-13 p14-28-32-15 p17-34-26-16 p18-29-35-19"

#### `/BRUTALIST/top_floors/edit6` — `edit`
- inputs: 0 ← `dissolve3`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 18-23 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5 27 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/top_floors/transform1` — `xform`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=3618)]: `t` = 10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/top_floors/edit1` — `edit`
- inputs: 0 ← `transform1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "8-9 16 23" · `grouptype` = "points" · `t` = -0.5 0 0 · `s` = 1 1 1 · `p` = 16 25 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/BRUTALIST/top_floors/transform2` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/top_floors/BR_TP_FL_01` — `null`
- inputs: 0 ← `(__dot1)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/top_floors/BR_TP_FL_02` — `null`
- inputs: 0 ← `(__dot2)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/top_floors/BR_TP_FL_03` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/top_floors/transform3` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 20 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/top_floors/BR_TP_FL_04` — `null`
- inputs: 0 ← `transform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/top_floors/transform4` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 30 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/top_floors/BR_TP_FL_05` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/top_floors/transform5` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 40 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTALIST/top_floors/BR_TP_FL_06` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BRUTALIST/top_floors/merge2` — `merge`
- inputs: 0 ← `BR_TP_FL_01`; 1 ← `BR_TP_FL_02`; 2 ← `BR_TP_FL_03`; 3 ← `BR_TP_FL_04`; 4 ← `BR_TP_FL_05`; 5 ← `BR_TP_FL_06`

#### `/BRUTALIST/top_floors/object_merge2` — `object_merge` [template]
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../mid_floors_tiles

#### `/BRUTALIST/top_floors/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_TP_FL_01

#### `/BRUTALIST/top_floors/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_TP_FL_02

#### `/BRUTALIST/top_floors/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_TP_FL_03

#### `/BRUTALIST/top_floors/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_TP_FL_04

#### `/BRUTALIST/top_floors/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_TP_FL_05

#### `/BRUTALIST/top_floors/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../BR_TP_FL_06

#### `/BRUTALIST/top_floors/merge1` — `merge`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge4`; 2 ← `object_merge5`; 3 ← `object_merge6`; 4 ← `object_merge7`; 5 ← `object_merge8`

#### `/BRUTALIST/top_floors/reverse2` — `reverse` [display, render]
- inputs: 0 ← `merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/BRUTALIST/BR_parts` (1 nodes, context Sop)


#### `/BRUTALIST/BR_parts/BR_walkway_001` — `subnet` [display, render]

### Network `/BRUTALIST/BR_parts/BR_walkway_001` (14 nodes, context Sop)


#### `/BRUTALIST/BR_parts/BR_walkway_001/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,0,0 -3,0,0 -3,0.5,0 -2.85,0.5,0 -2.85,1,0 -3,1,0 -3,1.5,0 -2.75,1.5,0 -2.75,0.5,0 0,0.5,0 " · `close` = "off"

#### `/BRUTALIST/BR_parts/BR_walkway_001/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=259)]: `group` = 1 · `grouptype` = "points" · `offset` = 0.2 · `filletshape` = "chamfer" · `divisions` = 12 · `allowvertexsplits` = "on"

#### `/BRUTALIST/BR_parts/BR_walkway_001/bev_pts` — `groupcreate`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "3-6 2 1" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/BRUTALIST/BR_parts/BR_walkway_001/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `bev_pts`
- parms [defaults: consensus(n=259)]: `group` = bev_pts · `grouptype` = 4 · `offset` = 0.015 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/BRUTALIST/BR_parts/BR_walkway_001/polystitch1` — `polystitch`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2)]: `stitch` = "" · `corners` = "" · `tol3d` = 0.002 · `consolidate` = "off" · `findcorner` = "off" · `angle` = 45

#### `/BRUTALIST/BR_parts/BR_walkway_001/mirror1` — `mirror`
- inputs: 0 ← `polystitch1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/BRUTALIST/BR_parts/BR_walkway_001/polypath1` — `polypath`
- inputs: 0 ← `mirror1`
- parms: `connectends` = "on" · `maxendptdist` = 0.066

#### `/BRUTALIST/BR_parts/BR_walkway_001/resample1` — `resample`
- inputs: 0 ← `polypath1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.01 · `dosegs` = "off" · `segs` = 10

#### `/BRUTALIST/BR_parts/BR_walkway_001/refine1` — `refine`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.0001 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/BRUTALIST/BR_parts/BR_walkway_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 10.7 · `order` = 4 · `divs` = 50 · `arc` = "openarc" · `angle` = 0 90

#### `/BRUTALIST/BR_parts/BR_walkway_001/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 100 · `points` = 2 · `order` = 4

#### `/BRUTALIST/BR_parts/BR_walkway_001/switch1` — `switch`
- inputs: 0 ← `circle1`; 1 ← `line1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/BRUTALIST/BR_parts/BR_walkway_001/extended_sweep2` — `AB::ExtendedSweep::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `refine1`; 1 ← `switch1`
- parms: `normalize` = "off"

#### `/BRUTALIST/BR_parts/BR_walkway_001/OUT` — `null` [display, render]
- inputs: 0 ← `extended_sweep2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
