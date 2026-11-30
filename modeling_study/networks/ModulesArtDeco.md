# ModulesArtDeco 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modules/AB.ModulesArtDeco.2.0.hda`
- extracted: `C:/abtmp/mx/ModulesArtDeco_2.0/AB_8_8Sop_1MModulesArtDeco_8_82.0`
- operator: `AB::MModulesArtDeco::2.0` label "AB Modules Art Deco"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 488
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`null` 84, `delete` 81, `merge` 48, `xform` 48, `knife` 35, `polyextrude::2.0` 31, `subnet` 25, `object_merge` 20, `blast` 19, `copyxform` 15, `edit` 11, `mirror` 11, `grid` 7, `groupcreate` 7, `normal` 7, `output` 7, `reverse` 6, `polybridge` 5, `dissolve::2.0` 5, `file` 4, `curve` 2, `polysplit::2.0` 2, `groupdelete` 1, `bound` 1, `uvunwrap` 1, `revolve` 1, `convert` 1, `circle` 1, `switch` 1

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

#### `/ArtDeco` — `subnet` [display, render]

#### `/output0` — `output`
- inputs: 0 ← `ArtDeco`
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

### Network `/ArtDeco` (14 nodes, context Sop)


#### `/ArtDeco/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../AD_BD_001_OUT

#### `/ArtDeco/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../AD_BD_002_OUT

#### `/ArtDeco/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../AD_BD_003_OUT

#### `/ArtDeco/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../AD_BD_004_OUT

#### `/ArtDeco/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`; 3 ← `object_merge4`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/ArtDeco/ART_DECO_OUT` — `null` [display, render]
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001` — `subnet`

#### `/ArtDeco/AD_BD_001_OUT` — `null`
- inputs: 0 ← `AD_BD_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002` — `subnet`

#### `/ArtDeco/AD_BD_002_OUT` — `null`
- inputs: 0 ← `AD_BD_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003` — `subnet`

#### `/ArtDeco/AD_BD_003_OUT` — `null`
- inputs: 0 ← `AD_BD_003`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004` — `subnet`

#### `/ArtDeco/AD_BD_004_OUT` — `null`
- inputs: 0 ← `AD_BD_004`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDeco/AD_BD_001` (4 nodes, context Sop)


#### `/ArtDeco/AD_BD_001/base_construct` — `subnet` [display, render]

#### `/ArtDeco/AD_BD_001/BASE_OUT` — `null`
- inputs: 0 ← `base_construct`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/building_construct` — `subnet`

#### `/ArtDeco/AD_BD_001/BLD_BASE_OUT` — `null`
- inputs: 0 ← `building_construct`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDeco/AD_BD_001/base_construct` (77 nodes, context Sop)


#### `/ArtDeco/AD_BD_001/base_construct/subnet3` — `subnet`

#### `/ArtDeco/AD_BD_001/base_construct/delete4` — `delete`
- inputs: 0 ← `subnet3`
- parms [defaults: consensus(n=3347)]: `group` = pilasters_corner · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/delete1` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/delete2` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/delete3` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/subnet4` — `subnet`
- inputs: 0 ← `delete3`

#### `/ArtDeco/AD_BD_001/base_construct/delete13` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = pilasters · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/merge14` — `merge`
- inputs: 0 ← `subnet4`; 1 ← `delete13`

#### `/ArtDeco/AD_BD_001/base_construct/normal3` — `normal`
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/OUT_04` — `null`
- inputs: 0 ← `normal3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/curve1` — `curve`
- extra files (locked/stashed data?): curve1.data
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "7.25,0,0 7.25,0,0.2 7.3,0,0.2 7.3,0,0.3 7.35,0,0.3 7.35,0,0.4 7.4,0,0.4 7.4,0,0.5 7.45,0,0.5 7.45,0,0.525 7.475,0,0.55 7.525,0,0.55 7.55,0,0.525 7.55,0,0.5 7.6,0,0.5 7.6,0,0.4 7.65,0,0.4 7.65,0,0.3 7.7,0,0.3 7.7,0,0.2 7.75,0,0.2 7.75,0,0 7.25,0,0 " · `close` = "on"

#### `/ArtDeco/AD_BD_001/base_construct/transform5` — `xform`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.60000002384185791 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` 0 0

#### `/ArtDeco/AD_BD_001/base_construct/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -4 · `inset` = 0 · `divs` = 16 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/reverse1` — `reverse`
- inputs: 0 ← `polyextrude1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ArtDeco/AD_BD_001/base_construct/normal2` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_center` — `groupcreate`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDeco/AD_BD_001/base_construct/null1` — `null`
- inputs: 0 ← `mf_window_center`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/WINDOW_COLUM_OUT` — `null`
- inputs: 0 ← `null1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/transform12` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = -5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/base_construct/delete10` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = pilasters · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/transform4` — `xform`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/base_construct/merge3` — `merge`
- inputs: 0 ← `WINDOW_COLUM_OUT`; 1 ← `transform12`; 2 ← `transform4`

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create` — `subnet`

#### `/ArtDeco/AD_BD_001/base_construct/transform11` — `xform`
- inputs: 0 ← `mf_window_bay_create`
- parms [defaults: consensus(n=3618)]: `t` = -5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/base_construct/merge9` — `merge`
- inputs: 0 ← `merge3`; 1 ← `mf_window_bay_create`; 2 ← `transform11`

#### `/ArtDeco/AD_BD_001/base_construct/transform6` — `xform`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=3618)]: `t` = 0 6.5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/base_construct/OUT_05` — `null`
- inputs: 0 ← `transform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/blast1` — `blast`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1024)]: `group` = 0-25 · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/blast2` — `blast`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1024)]: `group` = 0-25 · `negate` = "on"

#### `/ArtDeco/AD_BD_001/base_construct/transform9` — `xform`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.25000001490116119 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 5.5 10.5 -0.20000000298023224

#### `/ArtDeco/AD_BD_001/base_construct/merge11` — `merge`
- inputs: 0 ← `blast1`; 1 ← `transform9`

#### `/ArtDeco/AD_BD_001/base_construct/delete12` — `delete`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=3347)]: `group` = tf_pilasters · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/subnet1` — `subnet`

#### `/ArtDeco/AD_BD_001/base_construct/merge12` — `merge`
- inputs: 0 ← `delete12`; 1 ← `subnet1`

#### `/ArtDeco/AD_BD_001/base_construct/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "7.25,20.25,-0.6 7.25,20.25,-0.4 7.3,20.25,-0.4 7.3,20.25,-0.3 7.35,20.25,-0.3 7.35,20.25,-0.2 7.4,20.25,-0.2 7.4,20.25,-0.1 7.45,20.25,-0.1 7.45,20.25,-0.075 7.475,20.25,-0.05 7.525,20.25,-0.05 7.55,20.25,-0.0750001 7.55,20.25,-0.1 7.6,20.25,-0.1 7.6,20.25,-0.2 7.65,20.25,-0.2 7.65,20.25,-0.3 7.7,20.25,-0.3 7.7,20.25,-0.4 7.75,20.25,-0.4 7.75,20.25,-0.6 " · `close` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/revolve1` — `revolve`
- inputs: 0 ← `curve2`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 7.7500014305114746 20.25 -0.60000002384185791 · `dir` = 1 0 0 · `polys` = "off" · `imperfect` = "off" · `type` = "openarc" · `angle` = 0 360 · `divs` = 50 · `order` = 4 · `cap` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/convert1` — `convert`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/ArtDeco/AD_BD_001/base_construct/knife2` — `knife`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 7.5000004768371582 20.25 -0.60000002384185791 · `dir` = 1.7673683904617838e-16 -1 6.1232342629258393e-17

#### `/ArtDeco/AD_BD_001/base_construct/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 7.5000004768371582 20.524456024169922 -0.60000002384185791 · `dir` = 5.5559167411455305e-17 6.1232342629258393e-17 1

#### `/ArtDeco/AD_BD_001/base_construct/reverse2` — `reverse`
- inputs: 0 ← `knife3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ArtDeco/AD_BD_001/base_construct/normal1` — `normal`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../WINDOW_COLUM_OUT

#### `/ArtDeco/AD_BD_001/base_construct/transform7` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 10.5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/base_construct/copy1` — `copyxform`
- inputs: 0 ← `transform7`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 4 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ArtDeco/AD_BD_001/base_construct/knife1` — `knife`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 6.75 20.25 -0.40000005066394806 · `dir` = 0 1 0

#### `/ArtDeco/AD_BD_001/base_construct/transform8` — `xform`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3618)]: `t` = 0 9.75 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 7.25 10.5 -0.60000002384185791

#### `/ArtDeco/AD_BD_001/base_construct/merge10` — `merge`
- inputs: 0 ← `normal1`; 1 ← `knife1`; 2 ← `transform8`

#### `/ArtDeco/AD_BD_001/base_construct/blast6` — `blast`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=1024)]: `group` = 1262-2066 · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/tf_window_center` — `groupcreate`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDeco/AD_BD_001/base_construct/transform10` — `xform`
- inputs: 0 ← `tf_window_center`
- parms [defaults: consensus(n=3618)]: `t` = -5 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/base_construct/merge4` — `merge`
- inputs: 0 ← `tf_window_center`; 1 ← `transform10`

#### `/ArtDeco/AD_BD_001/base_construct/merge13` — `merge`
- inputs: 0 ← `merge12`; 1 ← `merge4`

#### `/ArtDeco/AD_BD_001/base_construct/OUT_06` — `null`
- inputs: 0 ← `merge13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/merge6` — `merge`
- inputs: 0 ← `OUT_04`; 1 ← `OUT_05`; 2 ← `OUT_06`

#### `/ArtDeco/AD_BD_001/base_construct/delete5` — `delete`
- inputs: 0 ← `subnet3`
- parms [defaults: consensus(n=3347)]: `group` = pilasters_corner · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/delete8` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/OUT_01` — `null`
- inputs: 0 ← `delete6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/OUT_02` — `null`
- inputs: 0 ← `delete7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/OUT_03` — `null`
- inputs: 0 ← `delete8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/merge7` — `merge`
- inputs: 0 ← `OUT_01`; 1 ← `OUT_02`; 2 ← `OUT_03`

#### `/ArtDeco/AD_BD_001/base_construct/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../WALL_MOD_OUT1

#### `/ArtDeco/AD_BD_001/base_construct/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../WALL_MOD_OUT

#### `/ArtDeco/AD_BD_001/base_construct/merge8` — `merge`
- inputs: 0 ← `object_merge3`; 1 ← `object_merge4`

#### `/ArtDeco/AD_BD_001/base_construct/OUT` — `null`
- inputs: 0 ← `merge8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/WALL_MOD_OUT` — `null` [display, render]
- inputs: 0 ← `merge6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../WALL_MOD_OUT

#### `/ArtDeco/AD_BD_001/base_construct/delete9` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = pilasters · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/transform1` — `xform`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3618)]: `t` = -10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/base_construct/transform2` — `xform`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/base_construct/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = -10.5 0 -10.5 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/base_construct/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform3`

#### `/ArtDeco/AD_BD_001/base_construct/wall_module_corner` — `groupcreate`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDeco/AD_BD_001/base_construct/WALL_MOD_CORNER400` — `null`
- inputs: 0 ← `wall_module_corner`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/merge2` — `merge`
- inputs: 0 ← `WALL_MOD_CORNER400`; 1 ← `merge7`

#### `/ArtDeco/AD_BD_001/base_construct/WALL_MOD_OUT1` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDeco/AD_BD_001/base_construct/subnet3` (2 nodes, context Sop)


#### `/ArtDeco/AD_BD_001/base_construct/subnet3/file3` — `file`
- extra files (locked/stashed data?): file3.data
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc · `index` = ƒ`$FF-1`

#### `/ArtDeco/AD_BD_001/base_construct/subnet3/output0` — `output` [display, render]
- inputs: 0 ← `file3`
- parms: `outputidx` = 0

### Network `/ArtDeco/AD_BD_001/base_construct/subnet4` (17 nodes, context Sop)


#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2` — `subnet`
- inputs: 0 ← `(0)`

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/blast3` — `blast`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=1024)]: `group` = 219-220 · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = "181-183 193" · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/polybridge1` — `polybridge`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p263-272 · `dstgroup` = p290-278

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/polybridge2` — `polybridge`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p273-266 · `dstgroup` = p289-301

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=160)]: `group` = "p255-12 p298-286-217-2-1-0 p256-27 p297-285-218-26-25-24"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=160)]: `group` = "p205-2-1-0 p279-269-205 p11-247 p20-248 p22-23 p22-21-206-270-280"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/blast7` — `blast`
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=1024)]: `group` = "111 118 127" · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/blast8` — `blast`
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=1024)]: `group` = 123 · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/blast9` — `blast`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=1024)]: `group` = "10-23 109-112 123-124 130-132 142" · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/blast10` — `blast`
- inputs: 0 ← `blast9`
- parms [defaults: consensus(n=1024)]: `group` = 88-92 · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/dissolve3` — `dissolve::2.0`
- inputs: 0 ← `blast10`
- parms [defaults: consensus(n=160)]: `group` = "p202-7 p235-227-170-4-2-1"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/dissolve4` — `dissolve::2.0`
- inputs: 0 ← `dissolve3`
- parms [defaults: consensus(n=160)]: `group` = "p3-198 p225-218-164-2-1-0"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/dissolve5` — `dissolve::2.0`
- inputs: 0 ← `dissolve4`
- parms [defaults: consensus(n=160)]: `group` = "p151-1 p151-148-172-169-181-178-165-162-140-139-6 p14-15-16-17-18-19"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/blast11` — `blast`
- inputs: 0 ← `dissolve5`
- parms [defaults: consensus(n=1024)]: `group` = 116-120 · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/polybridge3` — `polybridge` [display, render]
- inputs: 0 ← `blast11`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p131-2-162 p189-183-137-1-0" · `dstgroup` = "p3-122 p163-3 p182-188 p136-182 p4-136 p5-4"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/output0` — `output`
- inputs: 0 ← `polybridge3`
- parms: `outputidx` = 0

### Network `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2` (15 nodes, context Sop)


#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/delete14` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = pilasters · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=2149)]: `group` = "0-1 7 9-20" · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=744)]: `splitloc` = 143e2:0.473099 · `pathtype` = "quadcut"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/edit1` — `edit`
- inputs: 0 ← `polysplit1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "39 115-116 118-119 122-123 140 142 144" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5.000002384185791 2.8749995231628418 0.025004543364048004 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "39 115-116 118-119 122-123 140 142 144" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.075000010430812836 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "157-158 162" · `dist` = 0.050000011920928955 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=744)]: `splitloc` = 139e2:0.444274 · `pathtype` = "quadcut"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/blast3` — `blast`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=1024)]: `group` = 180 · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = "12-16 176 178 181 183 185 187 189 191 193 195 197 199" · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=2149)]: `group` = "149-151 164" · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "180 182" · `dist` = 0.40000122785568237 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/edit2` — `edit`
- inputs: 0 ← `polyextrude6`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p212-213-214-215-216-217 p209-208-218-219-220-221" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5.000004768371582 5.75 -0.32499092817306519 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = "p212-213-214-215-216-217 p209-208-218-219-220-221" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.2499995231628418 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = "199e2 200e2 201e2 202e2 203e2 204e2 205e2 206e2 207e2 208e2 p264-265 p268-270" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.25 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/edit3` — `edit` [display, render]
- inputs: 0 ← `polyextrude8`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 278-279 · `grouptype` = "points" · `t` = 0 -0.049999237060546875 -1.385807991027832e-05 · `s` = 1 1 1 · `p` = 5.000004768371582 6.2499995231628418 0.32501387596130371 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create` (23 nodes, context Sop)


#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1` — `subnet`

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/edit2` — `edit`
- inputs: 0 ← `subnet1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "113-124 134 140 146 155 161" · `grouptype` = "points" · `t` = 0.025000000000000001 0 0 · `s` = 1 1 1 · `p` = 7.2250003814697266 0.64999997615814209 -0.51249998807907104 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/normal1` — `normal`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.875 1.9499999284744263 · `t` = 5.9375 2.2750000357627869 -0.5 · `r` = 0 0 0 · `rows` = 2 · `cols` = 3

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.050000000000000003 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = 0-1 · `dist` = 0.050000000000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = mf_win_glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1.75 0.75000011920928955 · `t` = 6.375 3.625 -0.45000001788139343 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/AD_PO_002_MR_OUT` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/reverse2` — `reverse`
- inputs: 0 ← `polyextrude3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/normal3` — `normal`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/mirror1` — `mirror`
- inputs: 0 ← `normal3`
- parms: `group` = "" · `origin` = 6.375 1.4250008583305771 -11 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `grid4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeBack · `dist` = 0 · `inset` = 0.050000000000000003 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.025000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/normal4` — `normal`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/merge4` — `merge`
- inputs: 0 ← `AD_PO_002_MR_OUT`; 1 ← `mirror1`; 2 ← `normal4`

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/copy1` — `copyxform`
- inputs: 0 ← `merge4`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 2.25 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/groupdelete1` — `groupdelete`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeBack extrudeFront"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/mf_window_bay` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../AD_PO_002_MR_OUT

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/bound1` — `bound`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/delete1` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/uvunwrap1` — `uvunwrap` [display, render]
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

### Network `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1` (34 nodes, context Sop)


#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1.75 1.4000000506639481 · `t` = 6.375 0.50000002235174179 -0.52500003576278687 · `r` = 0 0 0 · `rows` = 8 · `cols` = 4

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit2` — `edit`
- inputs: 0 ← `grid3`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 3-4 7-8 11-12 15-16 19-20 23-24 27-28 31" · `grouptype` = "points" · `t` = 0 0.21139287948608398 0 · `s` = 1 1 1 · `p` = 6.375 0.625 -0.52500003576278687 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/knife1` — `knife`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 6.375 1.2000000476837158 -0.52500003576278687 · `dir` = 0 1 0

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 6.375 0 -0.52500003576278687 · `dir` = 0 1 0

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit3` — `edit`
- inputs: 0 ← `knife2`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 2 6 10 14 18 26-27 30" · `grouptype` = "points" · `t` = 0.15603017807006836 0 0 · `s` = 1 1 1 · `p` = 5.5939698219299316 0.60000002384185791 -0.52500003576278687 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = 3 · `dist` = 0.048652410507202148 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/blast1` — `blast`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1024)]: `group` = 20 · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit4` — `edit`
- inputs: 0 ← `blast1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 2 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 6.375 0.099999994039535522 -0.52500003576278687 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = -0.022386133670806885 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/blast2` — `blast`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1024)]: `group` = 0-16 · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/blast4` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = "1-5 7-9" · `negate` = "on"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/transform6` — `xform`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 6.3499999046325684 0 -0.50261390209197998

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/blast5` — `blast`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=1024)]: `group` = 6 · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/copy1` — `copyxform`
- inputs: 0 ← `blast5`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 5 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0.20000000000000001 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=2149)]: `group` = p6-7 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.22714459151029587 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit5` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = p61-60-68-69-59 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 6.6750001907348633 1.105696439743042 -0.51380693912506104 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = p61-60-68-69-59 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.23473644256591797 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit6` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p58-61 p44-47 p30-33 p16-19 p2-5 p7-70" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 7 0.60000002384185791 -0.52500003576278687 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=2149)]: `group` = "p58-61 p44-47 p30-33 p16-19 p2-5 p7-70" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.025000035762786865 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = "40e2 41e2 42e2 43e2 44e2 45e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = -0.10000038146972656 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = "46e2 47e2 48e2 49e2 50e2 51e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.04999995231628418 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = "52e2 53e2 54e2 55e2 56e2 57e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.14999961853027344 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p75-74 · `dstgroup` = p77-61

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=2149)]: `group` = "p77-74-73 p89-77" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.051263362169265747 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = "65e2 66e2 67e2 p113-101" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.025000005960464478 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = "68e2 69e2 70e2 71e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.04999995231628418 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = "72e2 73e2 74e2 75e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.17499998211860657 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polybridge2` — `polybridge`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p11-1 · `dstgroup` = p70-88

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=2149)]: `group` = p10-11-88-100 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0.045851449609274064 0 0.0229254540227187 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = "81e2 82e2 83e2 p112-124" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.025000125169754028 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=2149)]: `group` = "84e2 85e2 86e2 87e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.049999988128729633 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/reverse1` — `reverse`
- inputs: 0 ← `polyextrude16`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/mirror1` — `mirror`
- inputs: 0 ← `reverse1`
- parms: `group` = "" · `origin` = 6.3499999046325684 -0.049999881535768509 -2.0000810623168945 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/transform7` — `xform` [display, render]
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.05000000074505806 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` 0 0

### Network `/ArtDeco/AD_BD_001/base_construct/subnet1` (17 nodes, context Sop)


#### `/ArtDeco/AD_BD_001/base_construct/subnet1/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.34999990463256836 1 · `t` = 5.0000002384185791 22 0 · `r` = 0 -0 0 · `rows` = 2 · `cols` = 7

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/edit1` — `edit`
- inputs: 0 ← `grid2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p8-1 p3-10 p5-12" · `grouptype` = "edges" · `t` = 0 0 0.05000000074505806 · `s` = 1 1 1 · `p` = 5 22 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `rad` = 1.2500057220458984 1.2500000409781933 · `t` = 4.7750000953674316 22.5 0 · `r` = 0 -0 0 · `scale` = 0.040000000000000001 · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/blast3` — `blast`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1024)]: `group` = 0-12 · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/transform13` — `xform`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=3618)]: `t` = -0.099999904632568359 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/merge13` — `merge`
- inputs: 0 ← `transform13`; 1 ← `blast3`

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/merge12` — `merge`
- inputs: 0 ← `edit1`; 1 ← `merge13`

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=2149)]: `group` = p28-15 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.10000000586125513 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "30e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -0.099999904632568359 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/blast4` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = 0-5 · `negate` = "off"

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/blast7` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = 0-5 · `negate` = "on"

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/mirror1` — `mirror`
- inputs: 0 ← `blast4`
- parms: `group` = "" · `origin` = 5 22.5 0.05000000074505806 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/reverse1` — `reverse`
- inputs: 0 ← `blast7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/merge14` — `merge`
- inputs: 0 ← `mirror1`; 1 ← `reverse1`

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/edit2` — `edit`
- inputs: 0 ← `merge14`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0-125 · `grouptype` = "points" · `t` = 0 0 -0.22499999962747097 · `s` = 1 1 1 · `p` = 5 22.049999237060547 -0.024999998509883881 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDeco/AD_BD_001/base_construct/subnet1/normal1` — `normal` [display, render]
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

### Network `/ArtDeco/AD_BD_001/building_construct` (35 nodes, context Sop)


#### `/ArtDeco/AD_BD_001/building_construct/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BASE_OUT

#### `/ArtDeco/AD_BD_001/building_construct/delete4` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/building_construct/delete1` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/building_construct/delete2` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/building_construct/delete3` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/building_construct/GF_OUT` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/building_construct/copy1` — `copyxform`
- inputs: 0 ← `delete2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 4 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ArtDeco/AD_BD_001/building_construct/MF_OUT` — `null`
- inputs: 0 ← `copy1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/building_construct/transform1` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/building_construct/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MF_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/building_construct/TF_OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/building_construct/merge1` — `merge`
- inputs: 0 ← `GF_OUT`; 1 ← `MF_OUT`; 2 ← `TF_OUT`

#### `/ArtDeco/AD_BD_001/building_construct/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BASE_OUT

#### `/ArtDeco/AD_BD_001/building_construct/delete5` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/building_construct/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/building_construct/GF_OUT__CORNER` — `null`
- inputs: 0 ← `delete6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/building_construct/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/building_construct/copy2` — `copyxform`
- inputs: 0 ← `delete7`
- comment: Referenced from copy1
- parms: `sourcegroup` = ƒ`chs("../copy1/sourcegroup")` · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../copy1/ncy")` · `pack` = ƒ`ch("../copy1/pack")` · `pivot` = ƒ`ch("../copy1/pivot")` · `viewportlod` = ƒ`ch("../copy1/viewportlod")` · `xOrd` = ƒ`ch("../copy1/xOrd")` · `rOrd` = ƒ`ch("../copy1/rOrd")` · `t` = ƒ`ch("../copy1/tx")` ƒ`ch("../copy1/ty")` ƒ`ch("../copy1/tz")` · `r` = ƒ`ch("../copy1/rx")` ƒ`ch("../copy1/ry")` ƒ`ch("../copy1/rz")` · `s` = ƒ`ch("../copy1/sx")` ƒ`ch("../copy1/sy")` ƒ`ch("../copy1/sz")` · `shear` = ƒ`ch("../copy1/shear1")` ƒ`ch("../copy1/shear2")` ƒ`ch("../copy1/shear3")` · `scale` = ƒ`ch("../copy1/scale")` · `p` = ƒ`ch("../copy1/px")` ƒ`ch("../copy1/py")` ƒ`ch("../copy1/pz")` · `pr` = ƒ`ch("../copy1/prx")` ƒ`ch("../copy1/pry")` ƒ`ch("../copy1/prz")` · `newgroups` = ƒ`ch("../copy1/newgroups")` · `newgroupprefix` = ƒ`chs("../copy1/newgroupprefix")` · `docopyattrib` = ƒ`ch("../copy1/docopyattrib")` · `copyattrib` = ƒ`chs("../copy1/copyattrib")`

#### `/ArtDeco/AD_BD_001/building_construct/MF_OUT_CORNER` — `null`
- inputs: 0 ← `copy2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/building_construct/delete8` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/building_construct/transform3` — `xform`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/building_construct/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MF_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_001/building_construct/TF_OUT__CORNER` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/building_construct/merge2` — `merge`
- inputs: 0 ← `GF_OUT__CORNER`; 1 ← `MF_OUT_CORNER`; 2 ← `TF_OUT__CORNER`

#### `/ArtDeco/AD_BD_001/building_construct/copy3` — `copyxform`
- inputs: 0 ← `merge1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 5 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 10 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ArtDeco/AD_BD_001/building_construct/merge3` — `merge`
- inputs: 0 ← `copy3`; 1 ← `merge2`

#### `/ArtDeco/AD_BD_001/building_construct/delete10` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/building_construct/mirror1` — `mirror`
- inputs: 0 ← `delete10`
- parms: `group` = "" · `origin` = 25 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDeco/AD_BD_001/building_construct/delete11` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_001/building_construct/merge4` — `merge`
- inputs: 0 ← `delete11`; 1 ← `mirror1`

#### `/ArtDeco/AD_BD_001/building_construct/transform5` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off" · `vlength` = "off"

#### `/ArtDeco/AD_BD_001/building_construct/mirror2` — `mirror`
- inputs: 0 ← `transform5`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 0 0 1 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDeco/AD_BD_001/building_construct/transform6` — `xform`
- inputs: 0 ← `mirror2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updateaffectednmls` = "off" · `vlength` = "off"

#### `/ArtDeco/AD_BD_001/building_construct/OUT` — `null`
- inputs: 0 ← `transform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_001/building_construct/output0` — `output` [display, render]
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/ArtDeco/AD_BD_002` (4 nodes, context Sop)


#### `/ArtDeco/AD_BD_002/base_construct` — `subnet`

#### `/ArtDeco/AD_BD_002/BASE_OUT` — `null`
- inputs: 0 ← `base_construct`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/building_construct` — `subnet` [display, render]

#### `/ArtDeco/AD_BD_002/BLD_BASE_OUT` — `null`
- inputs: 0 ← `building_construct`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDeco/AD_BD_002/base_construct` (29 nodes, context Sop)


#### `/ArtDeco/AD_BD_002/base_construct/subnet1` — `subnet` [display, render]

#### `/ArtDeco/AD_BD_002/base_construct/delete4` — `delete`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3347)]: `group` = pilasters_corner · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/base_construct/delete1` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/base_construct/delete2` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/base_construct/delete3` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/base_construct/OUT_04` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/base_construct/OUT_05` — `null`
- inputs: 0 ← `delete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/base_construct/OUT_06` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/base_construct/merge6` — `merge`
- inputs: 0 ← `OUT_04`; 1 ← `OUT_05`; 2 ← `OUT_06`

#### `/ArtDeco/AD_BD_002/base_construct/delete5` — `delete`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3347)]: `group` = pilasters_corner · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/base_construct/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/base_construct/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/base_construct/delete8` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/base_construct/OUT_01` — `null`
- inputs: 0 ← `delete6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/base_construct/OUT_02` — `null`
- inputs: 0 ← `delete7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/base_construct/OUT_03` — `null`
- inputs: 0 ← `delete8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/base_construct/merge7` — `merge`
- inputs: 0 ← `OUT_01`; 1 ← `OUT_02`; 2 ← `OUT_03`

#### `/ArtDeco/AD_BD_002/base_construct/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../WALL_MOD_OUT

#### `/ArtDeco/AD_BD_002/base_construct/delete9` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = pilasters · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/base_construct/transform1` — `xform`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3618)]: `t` = -10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_002/base_construct/transform2` — `xform`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_002/base_construct/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = -10.5 0 -10.5 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_002/base_construct/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform3`

#### `/ArtDeco/AD_BD_002/base_construct/wall_module_corner` — `groupcreate`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDeco/AD_BD_002/base_construct/WALL_MOD_CORNER` — `null`
- inputs: 0 ← `wall_module_corner`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/base_construct/merge2` — `merge`
- inputs: 0 ← `WALL_MOD_CORNER`; 1 ← `merge7`

#### `/ArtDeco/AD_BD_002/base_construct/WALL_MOD_OUT` — `null`
- inputs: 0 ← `merge6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/base_construct/merge8` — `merge`
- inputs: 0 ← `merge2`; 1 ← `WALL_MOD_OUT`

#### `/ArtDeco/AD_BD_002/base_construct/OUT` — `null`
- inputs: 0 ← `merge8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDeco/AD_BD_002/base_construct/subnet1` (2 nodes, context Sop)


#### `/ArtDeco/AD_BD_002/base_construct/subnet1/file3` — `file`
- extra files (locked/stashed data?): file3.data
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc · `index` = ƒ`$FF-1`

#### `/ArtDeco/AD_BD_002/base_construct/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `file3`
- parms: `outputidx` = 0

### Network `/ArtDeco/AD_BD_002/building_construct` (34 nodes, context Sop)


#### `/ArtDeco/AD_BD_002/building_construct/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BASE_OUT

#### `/ArtDeco/AD_BD_002/building_construct/delete4` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/building_construct/delete1` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/building_construct/delete2` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/building_construct/delete3` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/building_construct/GF_OUT` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/building_construct/copy1` — `copyxform`
- inputs: 0 ← `delete2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 4 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ArtDeco/AD_BD_002/building_construct/MF_OUT` — `null`
- inputs: 0 ← `copy1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/building_construct/transform1` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_002/building_construct/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MF_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_002/building_construct/TF_OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/building_construct/merge1` — `merge`
- inputs: 0 ← `GF_OUT`; 1 ← `MF_OUT`; 2 ← `TF_OUT`

#### `/ArtDeco/AD_BD_002/building_construct/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BASE_OUT

#### `/ArtDeco/AD_BD_002/building_construct/delete5` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/building_construct/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/building_construct/GF_OUT__CORNER` — `null`
- inputs: 0 ← `delete6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/building_construct/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/building_construct/copy2` — `copyxform`
- inputs: 0 ← `delete7`
- comment: Referenced from copy1
- parms: `sourcegroup` = ƒ`chs("../copy1/sourcegroup")` · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../copy1/ncy")` · `pack` = ƒ`ch("../copy1/pack")` · `pivot` = ƒ`ch("../copy1/pivot")` · `viewportlod` = ƒ`ch("../copy1/viewportlod")` · `xOrd` = ƒ`ch("../copy1/xOrd")` · `rOrd` = ƒ`ch("../copy1/rOrd")` · `t` = ƒ`ch("../copy1/tx")` ƒ`ch("../copy1/ty")` ƒ`ch("../copy1/tz")` · `r` = ƒ`ch("../copy1/rx")` ƒ`ch("../copy1/ry")` ƒ`ch("../copy1/rz")` · `s` = ƒ`ch("../copy1/sx")` ƒ`ch("../copy1/sy")` ƒ`ch("../copy1/sz")` · `shear` = ƒ`ch("../copy1/shear1")` ƒ`ch("../copy1/shear2")` ƒ`ch("../copy1/shear3")` · `scale` = ƒ`ch("../copy1/scale")` · `p` = ƒ`ch("../copy1/px")` ƒ`ch("../copy1/py")` ƒ`ch("../copy1/pz")` · `pr` = ƒ`ch("../copy1/prx")` ƒ`ch("../copy1/pry")` ƒ`ch("../copy1/prz")` · `newgroups` = ƒ`ch("../copy1/newgroups")` · `newgroupprefix` = ƒ`chs("../copy1/newgroupprefix")` · `docopyattrib` = ƒ`ch("../copy1/docopyattrib")` · `copyattrib` = ƒ`chs("../copy1/copyattrib")`

#### `/ArtDeco/AD_BD_002/building_construct/MF_OUT_CORNER` — `null`
- inputs: 0 ← `copy2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/building_construct/delete8` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/building_construct/transform3` — `xform`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_002/building_construct/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MF_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_002/building_construct/TF_OUT__CORNER` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_002/building_construct/merge2` — `merge`
- inputs: 0 ← `GF_OUT__CORNER`; 1 ← `MF_OUT_CORNER`; 2 ← `TF_OUT__CORNER`

#### `/ArtDeco/AD_BD_002/building_construct/copy3` — `copyxform`
- inputs: 0 ← `merge1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 5 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 10 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ArtDeco/AD_BD_002/building_construct/merge3` — `merge`
- inputs: 0 ← `copy3`; 1 ← `merge2`

#### `/ArtDeco/AD_BD_002/building_construct/delete10` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/building_construct/mirror1` — `mirror`
- inputs: 0 ← `delete10`
- parms: `group` = "" · `origin` = 25 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDeco/AD_BD_002/building_construct/delete11` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_002/building_construct/merge4` — `merge`
- inputs: 0 ← `delete11`; 1 ← `mirror1`

#### `/ArtDeco/AD_BD_002/building_construct/transform5` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off" · `vlength` = "off"

#### `/ArtDeco/AD_BD_002/building_construct/mirror2` — `mirror`
- inputs: 0 ← `transform5`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 0 0 1 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDeco/AD_BD_002/building_construct/transform6` — `xform`
- inputs: 0 ← `mirror2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updateaffectednmls` = "off" · `vlength` = "off"

#### `/ArtDeco/AD_BD_002/building_construct/OUT` — `null` [display, render]
- inputs: 0 ← `transform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDeco/AD_BD_003` (4 nodes, context Sop)


#### `/ArtDeco/AD_BD_003/base_construct` — `subnet`

#### `/ArtDeco/AD_BD_003/BASE_OUT` — `null`
- inputs: 0 ← `base_construct`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/building_construct` — `subnet` [display, render]

#### `/ArtDeco/AD_BD_003/BLD_BASE_OUT` — `null`
- inputs: 0 ← `building_construct`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDeco/AD_BD_003/base_construct` (29 nodes, context Sop)


#### `/ArtDeco/AD_BD_003/base_construct/subnet1` — `subnet` [display, render]

#### `/ArtDeco/AD_BD_003/base_construct/delete4` — `delete`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3347)]: `group` = pilasters_corner · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/base_construct/delete1` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/base_construct/delete2` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/base_construct/delete3` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/base_construct/OUT_04` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/base_construct/OUT_05` — `null`
- inputs: 0 ← `delete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/base_construct/OUT_06` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/base_construct/merge6` — `merge`
- inputs: 0 ← `OUT_04`; 1 ← `OUT_05`; 2 ← `OUT_06`

#### `/ArtDeco/AD_BD_003/base_construct/delete5` — `delete`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3347)]: `group` = pilasters_corner · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/base_construct/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/base_construct/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/base_construct/delete8` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/base_construct/OUT_01` — `null`
- inputs: 0 ← `delete6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/base_construct/OUT_02` — `null`
- inputs: 0 ← `delete7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/base_construct/OUT_03` — `null`
- inputs: 0 ← `delete8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/base_construct/merge7` — `merge`
- inputs: 0 ← `OUT_01`; 1 ← `OUT_02`; 2 ← `OUT_03`

#### `/ArtDeco/AD_BD_003/base_construct/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../WALL_MOD_OUT

#### `/ArtDeco/AD_BD_003/base_construct/delete9` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = pilasters · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/base_construct/transform1` — `xform`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3618)]: `t` = -10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_003/base_construct/transform2` — `xform`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_003/base_construct/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = -10.5 0 -10.5 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_003/base_construct/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform3`

#### `/ArtDeco/AD_BD_003/base_construct/wall_module_corner` — `groupcreate`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDeco/AD_BD_003/base_construct/WALL_MOD_CORNER` — `null`
- inputs: 0 ← `wall_module_corner`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/base_construct/merge2` — `merge`
- inputs: 0 ← `WALL_MOD_CORNER`; 1 ← `merge7`

#### `/ArtDeco/AD_BD_003/base_construct/WALL_MOD_OUT` — `null`
- inputs: 0 ← `merge6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/base_construct/merge8` — `merge`
- inputs: 0 ← `merge2`; 1 ← `WALL_MOD_OUT`

#### `/ArtDeco/AD_BD_003/base_construct/OUT` — `null`
- inputs: 0 ← `merge8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDeco/AD_BD_003/base_construct/subnet1` (2 nodes, context Sop)


#### `/ArtDeco/AD_BD_003/base_construct/subnet1/file3` — `file`
- extra files (locked/stashed data?): file3.data
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc · `index` = ƒ`$FF-1`

#### `/ArtDeco/AD_BD_003/base_construct/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `file3`
- parms: `outputidx` = 0

### Network `/ArtDeco/AD_BD_003/building_construct` (34 nodes, context Sop)


#### `/ArtDeco/AD_BD_003/building_construct/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BASE_OUT

#### `/ArtDeco/AD_BD_003/building_construct/delete4` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/building_construct/delete1` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/building_construct/delete2` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/building_construct/delete3` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/building_construct/GF_OUT` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/building_construct/copy1` — `copyxform`
- inputs: 0 ← `delete2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 4 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ArtDeco/AD_BD_003/building_construct/MF_OUT` — `null`
- inputs: 0 ← `copy1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/building_construct/transform1` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_003/building_construct/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MF_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_003/building_construct/TF_OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/building_construct/merge1` — `merge`
- inputs: 0 ← `GF_OUT`; 1 ← `MF_OUT`; 2 ← `TF_OUT`

#### `/ArtDeco/AD_BD_003/building_construct/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BASE_OUT

#### `/ArtDeco/AD_BD_003/building_construct/delete5` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/building_construct/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/building_construct/GF_OUT__CORNER` — `null`
- inputs: 0 ← `delete6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/building_construct/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/building_construct/copy2` — `copyxform`
- inputs: 0 ← `delete7`
- comment: Referenced from copy1
- parms: `sourcegroup` = ƒ`chs("../copy1/sourcegroup")` · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../copy1/ncy")` · `pack` = ƒ`ch("../copy1/pack")` · `pivot` = ƒ`ch("../copy1/pivot")` · `viewportlod` = ƒ`ch("../copy1/viewportlod")` · `xOrd` = ƒ`ch("../copy1/xOrd")` · `rOrd` = ƒ`ch("../copy1/rOrd")` · `t` = ƒ`ch("../copy1/tx")` ƒ`ch("../copy1/ty")` ƒ`ch("../copy1/tz")` · `r` = ƒ`ch("../copy1/rx")` ƒ`ch("../copy1/ry")` ƒ`ch("../copy1/rz")` · `s` = ƒ`ch("../copy1/sx")` ƒ`ch("../copy1/sy")` ƒ`ch("../copy1/sz")` · `shear` = ƒ`ch("../copy1/shear1")` ƒ`ch("../copy1/shear2")` ƒ`ch("../copy1/shear3")` · `scale` = ƒ`ch("../copy1/scale")` · `p` = ƒ`ch("../copy1/px")` ƒ`ch("../copy1/py")` ƒ`ch("../copy1/pz")` · `pr` = ƒ`ch("../copy1/prx")` ƒ`ch("../copy1/pry")` ƒ`ch("../copy1/prz")` · `newgroups` = ƒ`ch("../copy1/newgroups")` · `newgroupprefix` = ƒ`chs("../copy1/newgroupprefix")` · `docopyattrib` = ƒ`ch("../copy1/docopyattrib")` · `copyattrib` = ƒ`chs("../copy1/copyattrib")`

#### `/ArtDeco/AD_BD_003/building_construct/MF_OUT_CORNER` — `null`
- inputs: 0 ← `copy2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/building_construct/delete8` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/building_construct/transform3` — `xform`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_003/building_construct/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MF_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_003/building_construct/TF_OUT__CORNER` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_003/building_construct/merge2` — `merge`
- inputs: 0 ← `GF_OUT__CORNER`; 1 ← `MF_OUT_CORNER`; 2 ← `TF_OUT__CORNER`

#### `/ArtDeco/AD_BD_003/building_construct/copy3` — `copyxform`
- inputs: 0 ← `merge1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 5 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 10 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ArtDeco/AD_BD_003/building_construct/merge3` — `merge`
- inputs: 0 ← `copy3`; 1 ← `merge2`

#### `/ArtDeco/AD_BD_003/building_construct/delete10` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/building_construct/mirror1` — `mirror`
- inputs: 0 ← `delete10`
- parms: `group` = "" · `origin` = 25 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDeco/AD_BD_003/building_construct/delete11` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_003/building_construct/merge4` — `merge`
- inputs: 0 ← `delete11`; 1 ← `mirror1`

#### `/ArtDeco/AD_BD_003/building_construct/transform5` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off" · `vlength` = "off"

#### `/ArtDeco/AD_BD_003/building_construct/mirror2` — `mirror`
- inputs: 0 ← `transform5`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 0 0 1 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDeco/AD_BD_003/building_construct/transform6` — `xform`
- inputs: 0 ← `mirror2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updateaffectednmls` = "off" · `vlength` = "off"

#### `/ArtDeco/AD_BD_003/building_construct/OUT` — `null` [display, render]
- inputs: 0 ← `transform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDeco/AD_BD_004` (4 nodes, context Sop)


#### `/ArtDeco/AD_BD_004/base_construct` — `subnet`

#### `/ArtDeco/AD_BD_004/BASE_OUT` — `null`
- inputs: 0 ← `base_construct`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/building_construct` — `subnet` [display, render]

#### `/ArtDeco/AD_BD_004/BLD_BASE_OUT` — `null`
- inputs: 0 ← `building_construct`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDeco/AD_BD_004/base_construct` (29 nodes, context Sop)


#### `/ArtDeco/AD_BD_004/base_construct/subnet1` — `subnet`

#### `/ArtDeco/AD_BD_004/base_construct/delete4` — `delete`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3347)]: `group` = pilasters_corner · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/base_construct/delete1` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/base_construct/delete2` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/base_construct/delete3` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/base_construct/OUT_04` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/base_construct/OUT_05` — `null`
- inputs: 0 ← `delete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/base_construct/OUT_06` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/base_construct/merge6` — `merge`
- inputs: 0 ← `OUT_04`; 1 ← `OUT_05`; 2 ← `OUT_06`

#### `/ArtDeco/AD_BD_004/base_construct/delete5` — `delete`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3347)]: `group` = pilasters_corner · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/base_construct/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/base_construct/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/base_construct/delete8` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/base_construct/OUT_01` — `null`
- inputs: 0 ← `delete6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/base_construct/OUT_02` — `null`
- inputs: 0 ← `delete7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/base_construct/OUT_03` — `null`
- inputs: 0 ← `delete8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/base_construct/merge7` — `merge`
- inputs: 0 ← `OUT_01`; 1 ← `OUT_02`; 2 ← `OUT_03`

#### `/ArtDeco/AD_BD_004/base_construct/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../WALL_MOD_OUT

#### `/ArtDeco/AD_BD_004/base_construct/delete9` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = pilasters · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/base_construct/transform1` — `xform`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3618)]: `t` = -10 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_004/base_construct/transform2` — `xform`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_004/base_construct/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = -10.5 0 -10.5 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_004/base_construct/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform3`

#### `/ArtDeco/AD_BD_004/base_construct/wall_module_corner` — `groupcreate`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDeco/AD_BD_004/base_construct/WALL_MOD_CORNER` — `null`
- inputs: 0 ← `wall_module_corner`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/base_construct/merge2` — `merge`
- inputs: 0 ← `WALL_MOD_CORNER`; 1 ← `merge7`

#### `/ArtDeco/AD_BD_004/base_construct/WALL_MOD_OUT` — `null`
- inputs: 0 ← `merge6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/base_construct/merge8` — `merge`
- inputs: 0 ← `merge2`; 1 ← `WALL_MOD_OUT`

#### `/ArtDeco/AD_BD_004/base_construct/OUT` — `null` [display, render]
- inputs: 0 ← `merge8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDeco/AD_BD_004/base_construct/subnet1` (2 nodes, context Sop)


#### `/ArtDeco/AD_BD_004/base_construct/subnet1/file3` — `file`
- extra files (locked/stashed data?): file3.data
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc · `index` = ƒ`$FF-1`

#### `/ArtDeco/AD_BD_004/base_construct/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `file3`
- parms: `outputidx` = 0

### Network `/ArtDeco/AD_BD_004/building_construct` (34 nodes, context Sop)


#### `/ArtDeco/AD_BD_004/building_construct/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BASE_OUT

#### `/ArtDeco/AD_BD_004/building_construct/delete4` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/building_construct/delete1` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/building_construct/delete2` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/building_construct/delete3` — `delete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/building_construct/GF_OUT` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/building_construct/copy1` — `copyxform`
- inputs: 0 ← `delete2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 4 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ArtDeco/AD_BD_004/building_construct/MF_OUT` — `null`
- inputs: 0 ← `copy1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/building_construct/transform1` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_004/building_construct/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MF_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_004/building_construct/TF_OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/building_construct/merge1` — `merge`
- inputs: 0 ← `GF_OUT`; 1 ← `MF_OUT`; 2 ← `TF_OUT`

#### `/ArtDeco/AD_BD_004/building_construct/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../BASE_OUT

#### `/ArtDeco/AD_BD_004/building_construct/delete5` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/building_construct/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = gf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/building_construct/GF_OUT__CORNER` — `null`
- inputs: 0 ← `delete6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/building_construct/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = mf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/building_construct/copy2` — `copyxform`
- inputs: 0 ← `delete7`
- comment: Referenced from copy1
- parms: `sourcegroup` = ƒ`chs("../copy1/sourcegroup")` · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../copy1/ncy")` · `pack` = ƒ`ch("../copy1/pack")` · `pivot` = ƒ`ch("../copy1/pivot")` · `viewportlod` = ƒ`ch("../copy1/viewportlod")` · `xOrd` = ƒ`ch("../copy1/xOrd")` · `rOrd` = ƒ`ch("../copy1/rOrd")` · `t` = ƒ`ch("../copy1/tx")` ƒ`ch("../copy1/ty")` ƒ`ch("../copy1/tz")` · `r` = ƒ`ch("../copy1/rx")` ƒ`ch("../copy1/ry")` ƒ`ch("../copy1/rz")` · `s` = ƒ`ch("../copy1/sx")` ƒ`ch("../copy1/sy")` ƒ`ch("../copy1/sz")` · `shear` = ƒ`ch("../copy1/shear1")` ƒ`ch("../copy1/shear2")` ƒ`ch("../copy1/shear3")` · `scale` = ƒ`ch("../copy1/scale")` · `p` = ƒ`ch("../copy1/px")` ƒ`ch("../copy1/py")` ƒ`ch("../copy1/pz")` · `pr` = ƒ`ch("../copy1/prx")` ƒ`ch("../copy1/pry")` ƒ`ch("../copy1/prz")` · `newgroups` = ƒ`ch("../copy1/newgroups")` · `newgroupprefix` = ƒ`chs("../copy1/newgroupprefix")` · `docopyattrib` = ƒ`ch("../copy1/docopyattrib")` · `copyattrib` = ƒ`chs("../copy1/copyattrib")`

#### `/ArtDeco/AD_BD_004/building_construct/MF_OUT_CORNER` — `null`
- inputs: 0 ← `copy2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/building_construct/delete8` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = tf* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/building_construct/transform3` — `xform`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_004/building_construct/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MF_OUT", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDeco/AD_BD_004/building_construct/TF_OUT__CORNER` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDeco/AD_BD_004/building_construct/merge2` — `merge`
- inputs: 0 ← `GF_OUT__CORNER`; 1 ← `MF_OUT_CORNER`; 2 ← `TF_OUT__CORNER`

#### `/ArtDeco/AD_BD_004/building_construct/copy3` — `copyxform`
- inputs: 0 ← `merge1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 5 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 10 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ArtDeco/AD_BD_004/building_construct/merge3` — `merge`
- inputs: 0 ← `copy3`; 1 ← `merge2`

#### `/ArtDeco/AD_BD_004/building_construct/delete10` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/building_construct/mirror1` — `mirror`
- inputs: 0 ← `delete10`
- parms: `group` = "" · `origin` = 25 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDeco/AD_BD_004/building_construct/delete11` — `delete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3347)]: `group` = "wall_module_corner pilasters_corner" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDeco/AD_BD_004/building_construct/merge4` — `merge`
- inputs: 0 ← `delete11`; 1 ← `mirror1`

#### `/ArtDeco/AD_BD_004/building_construct/transform5` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off" · `vlength` = "off"

#### `/ArtDeco/AD_BD_004/building_construct/mirror2` — `mirror`
- inputs: 0 ← `transform5`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 0 0 1 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDeco/AD_BD_004/building_construct/transform6` — `xform`
- inputs: 0 ← `mirror2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updateaffectednmls` = "off" · `vlength` = "off"

#### `/ArtDeco/AD_BD_004/building_construct/OUT` — `null` [display, render]
- inputs: 0 ← `transform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
