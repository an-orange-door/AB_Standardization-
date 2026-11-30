# LargeWalls 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.LargeWalls.1.0.hda`
- extracted: `C:/abtmp/mx/LargeWalls_1.0/AB_8_8Sop_1LargeWalls_8_81.0`
- operator: `AB::LargeWalls::1.0` label "AB Walls Large"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 217
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`uvtransform::2.0` 25, `xform` 23, `blast` 14, `groupcreate` 13, `subnet` 12, `edit` 12, `output` 11, `uvunwrap` 11, `merge` 11, `null` 11, `knife` 7, `polybridge` 7, `uvlayout::3.0` 6, `polyextrude::2.0` 6, `delete` 6, `copyxform` 6, `polysplit::2.0` 5, `color` 4, `normal` 4, `fuse::2.0` 4, `groupdelete` 2, `reverse` 2, `switch` 2, `convert` 2, `box` 1, `attribdelete` 1, `tube` 1, `dissolve::2.0` 1, `resample` 1, `skin` 1, `grouprange` 1, `grid` 1, `polybevel::3.0` 1, `curve` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (8 nodes, context Sop)


#### `/CreateWallBase` — `subnet`

#### `/CreateUpperDetail` — `subnet`

#### `/merge9` — `merge`
- inputs: 0 ← `CreateWallBase`; 1 ← `CreateUpperDetail`

#### `/CreateCorbels` — `subnet`

#### `/merge10` — `merge`
- inputs: 0 ← `CreateCorbels`

#### `/merge11` — `merge`
- inputs: 0 ← `merge9`; 1 ← `merge10`

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=1061)]: `group1` = "group1 connseam1 seam*"

#### `/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/CreateWallBase` (56 nodes, context Sop)

- dots: __dot1 ← blast12 0 1

#### `/CreateWallBase/CreateWallBase` — `subnet`

#### `/CreateWallBase/transform26` — `xform`
- inputs: 0 ← `CreateWallBase`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWallBase/null2` — `null`
- inputs: 0 ← `transform26`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWallBase/delete3` — `delete`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3347)]: `group` = rampart_01_1001 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWallBase/uvtransform9` — `uvtransform::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1

#### `/CreateWallBase/uvtransform19` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform9`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 0.995 0.995 0.995 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateWallBase/null4` — `null`
- inputs: 0 ← `uvtransform19`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWallBase/delete4` — `delete`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3347)]: `group` = rampart_01_1002 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWallBase/uvtransform10` — `uvtransform::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1

#### `/CreateWallBase/uvtransform20` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform10`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("../uvtransform19/sx")` ƒ`ch("../uvtransform19/sy")` ƒ`ch("../uvtransform19/sz")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateWallBase/null5` — `null`
- inputs: 0 ← `uvtransform20`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWallBase/delete5` — `delete`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3347)]: `group` = rampart_01_1003 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWallBase/uvtransform11` — `uvtransform::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1

#### `/CreateWallBase/uvtransform21` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform11`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("../uvtransform19/sx")` ƒ`ch("../uvtransform19/sy")` ƒ`ch("../uvtransform19/sz")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateWallBase/null3` — `null`
- inputs: 0 ← `uvtransform21`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWallBase/delete6` — `delete`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3347)]: `group` = rampart_01_1004 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWallBase/uvtransform17` — `uvtransform::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=301)]: `t` = 3 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1

#### `/CreateWallBase/uvtransform22` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform17`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("../uvtransform19/sx")` ƒ`ch("../uvtransform19/sy")` ƒ`ch("../uvtransform19/sz")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateWallBase/null6` — `null`
- inputs: 0 ← `uvtransform22`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWallBase/merge6` — `merge`
- inputs: 0 ← `null4`; 1 ← `null5`; 2 ← `null3`; 3 ← `null6`

#### `/CreateWallBase/blast10` — `blast`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=1024)]: `group` = 14 · `negate` = "on"

#### `/CreateWallBase/blast12` — `blast`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=1024)]: `group` = 14 · `negate` = "off"

#### `/CreateWallBase/blast16` — `blast`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1024)]: `group` = 14-15 · `negate` = "on"

#### `/CreateWallBase/blast17` — `blast`
- inputs: 0 ← `blast12`
- parms [defaults: consensus(n=1024)]: `group` = 14-15 · `negate` = "off"

#### `/CreateWallBase/blast24` — `blast`
- inputs: 0 ← `blast17`
- parms [defaults: consensus(n=1024)]: `group` = 14-15 · `negate` = "on"

#### `/CreateWallBase/blast25` — `blast`
- inputs: 0 ← `blast17`
- parms [defaults: consensus(n=1024)]: `group` = 16 · `negate` = "on"

#### `/CreateWallBase/rampart_01_1005` — `groupcreate`
- inputs: 0 ← `blast10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWallBase/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `rampart_01_1005`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateWallBase/uvtransform23` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=301)]: `t` = 4 0 0 · `s` = ƒ`1/$SIZEX` 1 1

#### `/CreateWallBase/uvtransform26` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform23`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("../uvtransform19/sx")` ƒ`ch("../uvtransform19/sy")` ƒ`ch("../uvtransform19/sz")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateWallBase/null7` — `null`
- inputs: 0 ← `uvtransform26`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWallBase/rampart_01_1006` — `groupcreate`
- inputs: 0 ← `blast16`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWallBase/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `rampart_01_1006`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateWallBase/uvtransform27` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` 1

#### `/CreateWallBase/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvtransform27`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateWallBase/uvtransform28` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=301)]: `t` = 5 0 0 · `s` = ƒ`ch("../uvtransform19/sx")` ƒ`ch("../uvtransform19/sy")` ƒ`ch("../uvtransform19/sz")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateWallBase/null8` — `null`
- inputs: 0 ← `uvtransform28`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWallBase/rampart_01_1007` — `groupcreate`
- inputs: 0 ← `blast24`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWallBase/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `rampart_01_1007`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateWallBase/uvtransform29` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` 1

#### `/CreateWallBase/uvlayout6` — `uvlayout::3.0`
- inputs: 0 ← `uvtransform29`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateWallBase/uvtransform30` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout6`
- parms [defaults: consensus(n=301)]: `t` = 6 0 0 · `s` = ƒ`ch("../uvtransform19/sx")` ƒ`ch("../uvtransform19/sy")` ƒ`ch("../uvtransform19/sz")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateWallBase/null9` — `null`
- inputs: 0 ← `uvtransform30`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWallBase/rampart_01_1008` — `groupcreate`
- inputs: 0 ← `blast25`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWallBase/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `rampart_01_1008`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateWallBase/uvtransform31` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=301)]: `t` = 7 0 0 · `s` = ƒ`1/$SIZEX` 1 1

#### `/CreateWallBase/uvtransform32` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform31`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("../uvtransform19/sx")` ƒ`ch("../uvtransform19/sy")` ƒ`ch("../uvtransform19/sz")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateWallBase/null10` — `null`
- inputs: 0 ← `uvtransform32`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWallBase/merge15` — `merge`
- inputs: 0 ← `null7`; 1 ← `null8`; 2 ← `null9`; 3 ← `null10`

#### `/CreateWallBase/merge7` — `merge`
- inputs: 0 ← `merge6`; 1 ← `merge15`

#### `/CreateWallBase/normal5` — `normal`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/CreateWallBase/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal5`
- parms: `dtldel` = *

#### `/CreateWallBase/transform7` — `xform`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 60 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWallBase/uvtransform8` — `uvtransform::2.0`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/CreateWallBase/normal9` — `normal`
- inputs: 0 ← `uvtransform8`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateWallBase/output0` — `output` [display, render]
- inputs: 0 ← `normal9`
- parms: `outputidx` = 0

### Network `/CreateWallBase/CreateWallBase` (2 nodes, context Sop)


#### `/CreateWallBase/CreateWallBase/subnet1` — `subnet` [display, render]

#### `/CreateWallBase/CreateWallBase/output0` — `output`
- inputs: 0 ← `subnet1`
- parms: `outputidx` = 0

### Network `/CreateWallBase/CreateWallBase/subnet1` (5 nodes, context Sop)


#### `/CreateWallBase/CreateWallBase/subnet1/subnet4` — `subnet`

#### `/CreateWallBase/CreateWallBase/subnet1/edit12` — `edit`
- inputs: 0 ← `subnet4`
- extra files (locked/stashed data?): edit12.gdelta
- parms [defaults: consensus(n=786)]: `group` = "11-13 16 26-28 31" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 9 0 · `leadislandhint` = 31 · `distmetric` = "surface"

#### `/CreateWallBase/CreateWallBase/subnet1/polyextrude21` — `polyextrude::2.0`
- inputs: 0 ← `edit12`
- parms [defaults: consensus(n=2149)]: `group` = "p34-35 p19-30 p33-20 p4-15 p18-5 p0-1" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -10 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWallBase/CreateWallBase/subnet1/edit13` — `edit` [display, render]
- inputs: 0 ← `polyextrude21`
- extra files (locked/stashed data?): edit13.data, edit13.gdelta
- parms [defaults: consensus(n=786)]: `group` = "10-11 16" · `grouptype` = "points" · `t` = -0.076523780822753906 0 0 · `s` = 0 1 1 · `p` = 10.076523780822754 14.5 0 · `leadislandhint` = 16 · `distmetric` = "surface"

#### `/CreateWallBase/CreateWallBase/subnet1/output0` — `output`
- inputs: 0 ← `edit13`
- parms: `outputidx` = 0

### Network `/CreateWallBase/CreateWallBase/subnet1/subnet4` (35 nodes, context Sop)

- dots: __dot1 ← uvtransform7 0 1

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 4.4943346977233887 20.200000762939453 20 · `t` = 0.017252683639526367 10.100000381469727 20 · `divrate` = 4 4 4

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/blast17` — `blast`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=1024)]: `group` = "0 2-4" · `negate` = "off"

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/blast19` — `blast`
- inputs: 0 ← `blast17`
- parms [defaults: consensus(n=1024)]: `group` = 1 · `negate` = "off"

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `blast19`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout3`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `r` = 0 0 -90 · `s` = 1 1 1

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/color5` — `color`
- inputs: 0 ← `uvtransform2`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/groupdelete2` — `groupdelete`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/uvtransform7` — `uvtransform::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/rampart_01_1001` — `groupcreate`
- inputs: 0 ← `uvtransform7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform13` — `xform`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/knife6` — `knife`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 5 0 · `dir` = 0 1 0

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 6.4725526091517435e-23 10.100000381469727 -1.165991420748469e-06 · `dir` = -5.5511151231257827e-17 6.1232342629258393e-17 1

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 9 0 · `dir` = 0 1 0

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=744)]: `splitloc` = "2e3:0.696167 1e3:0.691996 5v3" · `pathtype` = "shortest"

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "3e3:0.015305 1e3:0.399104 0e3:0.419963" · `pathtype` = "shortest"

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/blast21` — `blast`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=1024)]: `group` = "3 5-6 8" · `negate` = "off"

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform17` — `xform`
- inputs: 0 ← `blast21`
- parms [defaults: consensus(n=3618)]: `t` = 2.1519780158996582 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/rampart_01_1002` — `groupcreate`
- inputs: 0 ← `transform17`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform20` — `xform`
- inputs: 0 ← `rampart_01_1001`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = -0 1 1 · `scale` = 1 · `p` = ƒ`$CEX` 0 0

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform21` — `xform`
- inputs: 0 ← `transform20`
- parms [defaults: consensus(n=3618)]: `t` = 2.2000000476837158 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit9` — `edit`
- inputs: 0 ← `transform21`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit13` — `edit`
- inputs: 0 ← `rampart_01_1002`
- extra files (locked/stashed data?): edit13.gdelta
- parms [defaults: consensus(n=786)]: `group` = 13-14 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 0 · `p` = 2.1519780158996582 2.5 4.0953340530395508 · `leadislandhint` = 14 · `distmetric` = "surface"

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/uvunwrap6` — `uvunwrap`
- inputs: 0 ← `edit13`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform18` — `xform`
- inputs: 0 ← `transform17`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -20 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit12` — `edit`
- inputs: 0 ← `transform18`
- extra files (locked/stashed data?): edit12.gdelta
- parms [defaults: consensus(n=786)]: `group` = 13-14 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.1519780158996582 2.5 -15.904665946960449 · `leadislandhint` = 14 · `distmetric` = "surface"

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `edit12`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/rampart_01_1003` — `groupcreate`
- inputs: 0 ← `uvunwrap5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform19` — `xform`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -60 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/rampart_01_1004` — `groupcreate`
- inputs: 0 ← `transform19`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/merge12` — `merge`
- inputs: 0 ← `edit9`; 1 ← `uvunwrap6`; 2 ← `rampart_01_1003`; 3 ← `rampart_01_1004`

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/edit14` — `edit`
- inputs: 0 ← `merge12`
- extra files (locked/stashed data?): edit14.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0-37 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 0 1 1 · `p` = 2.2081990242004395 10.100000381469727 -10 · `leadislandhint` = 37 · `distmetric` = "surface"

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform26` — `xform`
- inputs: 0 ← `edit14`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/transform27` — `xform`
- inputs: 0 ← `transform26`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWallBase/CreateWallBase/subnet1/subnet4/output0` — `output` [display, render]
- inputs: 0 ← `transform27`
- parms: `outputidx` = 0

### Network `/CreateUpperDetail` (12 nodes, context Sop)


#### `/CreateUpperDetail/CreateUpperDetail` — `subnet`

#### `/CreateUpperDetail/transform8` — `xform`
- inputs: 0 ← `CreateUpperDetail`
- parms [defaults: consensus(n=3618)]: `t` = 30 28.996791839599609 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$YMAX` 0

#### `/CreateUpperDetail/copy1` — `copyxform`
- inputs: 0 ← `transform8`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 20 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateUpperDetail/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CreateUpperDetail/switch2` — `switch`
- inputs: 0 ← `copy1`; 1 ← `uvlayout3`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateUpperDetail/uvtransform17` — `uvtransform::2.0`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=301)]: `t` = 6 0 0 · `s` = 1 1 1

#### `/CreateUpperDetail/uvtransform20` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform17`
- comment: Referenced from uvtransform12
- parms [defaults: consensus(n=301)]: `group` = ƒ`chs("../../../uvtransform12/group")` · `grouptype` = ƒ`ch("../../../uvtransform12/grouptype")` · `uvattrib` = ƒ`chs("../../../uvtransform12/uvattrib")` · `xOrd` = ƒ`ch("../../../uvtransform12/xOrd")` · `rOrd` = ƒ`ch("../../../uvtransform12/rOrd")` · `t` = ƒ`ch("../../../uvtransform12/tx")` ƒ`ch("../../../uvtransform12/ty")` ƒ`ch("../../../uvtransform12/tz")` · `r` = ƒ`ch("../../../uvtransform12/rx")` ƒ`ch("../../../uvtransform12/ry")` ƒ`ch("../../../uvtransform12/rz")` · `s` = ƒ`ch("../../../uvtransform12/sx")` ƒ`ch("../../../uvtransform12/sy")` ƒ`ch("../../../uvtransform12/sz")` · `shear` = ƒ`ch("../../../uvtransform12/shear1")` ƒ`ch("../../../uvtransform12/shear2")` ƒ`ch("../../../uvtransform12/shear3")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `rad` = ƒ`ch("../../../uvtransform12/rad")` · `type` = ƒ`ch("../../../uvtransform12/type")` · `tandeg` = ƒ`ch("../../../uvtransform12/begintandeg")` ƒ`ch("../../../uvtransform12/endtandeg")` · `kernel` = ƒ`chs("../../../uvtransform12/kernel")` · `metric` = ƒ`ch("../../../uvtransform12/metric")` · `global` = ƒ`ch("../../../uvtransform12/global")` · `uvglobal` = ƒ`ch("../../../uvtransform12/uvglobal")` · `visualizefalloff` = ƒ`ch("../../../uvtransform12/visualizefalloff")`

#### `/CreateUpperDetail/normal6` — `normal`
- inputs: 0 ← `uvtransform20`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateUpperDetail/DETAIL_UPPER_OUT` — `null`
- inputs: 0 ← `normal6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateUpperDetail/color6` — `color`
- inputs: 0 ← `DETAIL_UPPER_OUT`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateUpperDetail/tower_detail_1007` — `groupcreate`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateUpperDetail/output0` — `output` [display, render]
- inputs: 0 ← `tower_detail_1007`
- parms: `outputidx` = 0

### Network `/CreateUpperDetail/CreateUpperDetail` (8 nodes, context Sop)


#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2` — `subnet`

#### `/CreateUpperDetail/CreateUpperDetail/transform20` — `xform`
- inputs: 0 ← `CreateUpperDetails2`
- parms [defaults: consensus(n=3618)]: `t` = -10 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateUpperDetail/CreateUpperDetail/copy5` — `copyxform`
- inputs: 0 ← `transform20`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 9 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 2.5 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1` — `subnet`

#### `/CreateUpperDetail/CreateUpperDetail/knife1` — `knife`
- inputs: 0 ← `copy5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 10.000000953674316 -0.5 -1.3077789011934412e-16 · `dir` = 1 -6.1232342629258393e-17 -1.3077788350189922e-17

#### `/CreateUpperDetail/CreateUpperDetail/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = -10 0 -1.3077789011934412e-16 · `dir` = 1 -6.1232342629258393e-17 -1.3077788350189922e-17

#### `/CreateUpperDetail/CreateUpperDetail/merge8` — `merge`
- inputs: 0 ← `CreateUpperDetails1`; 1 ← `knife2`

#### `/CreateUpperDetail/CreateUpperDetail/output0` — `output` [display, render]
- inputs: 0 ← `merge8`
- parms: `outputidx` = 0

### Network `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2` (8 nodes, context Sop)


#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3` — `subnet`
- extra files (locked/stashed data?): subnet3.data

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/transform11` — `xform`
- inputs: 0 ← `subnet3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 2.5 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/edit6` — `edit`
- inputs: 0 ← `transform11`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = p23-30 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.625 19 30.25 · `leadislandhint` = p23-30 · `distmetric` = "surface"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/polybridge4` — `polybridge`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p23-30 · `dstgroup` = p31-16

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/transform1` — `xform`
- inputs: 0 ← `polybridge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMAX` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/output0` — `output` [display, render]
- inputs: 0 ← `uvunwrap1`
- parms: `outputidx` = 0

### Network `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3` (12 nodes, context Sop)


#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/blast13` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 40 · `negate` = "on"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/polyextrude21` — `polyextrude::2.0`
- inputs: 0 ← `blast13`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `divs` = 4 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polyextrude21`
- parms [defaults: consensus(n=744)]: `splitloc` = 3e2:0.856577 · `pathtype` = "quadcut"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/edit7` — `edit`
- inputs: 0 ← `polysplit5`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 20-29 · `grouptype` = "points" · `t` = -0.10657691955566406 0 0 · `s` = 1 1 1 · `p` = 3.1065769195556641 18.5 27.5 · `leadislandhint` = 29 · `distmetric` = "surface"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=744)]: `splitloc` = 10e0:0.664550 · `pathtype` = "quadcut"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/edit8` — `edit`
- inputs: 0 ← `polysplit6`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = 30-39 · `grouptype` = "points" · `t` = -0.0015873908996582031 0 0 · `s` = 1 1 1 · `p` = 2.5015873908996582 18.5 27.5 · `leadislandhint` = 39 · `distmetric` = "surface"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/blast14` — `blast`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=1024)]: `group` = 15-16 · `negate` = "off"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `blast14`
- parms [defaults: consensus(n=744)]: `splitloc` = 17e0:0.506461 · `pathtype` = "quadcut"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/blast15` — `blast`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=1024)]: `group` = "2 4 6 8-14 25 27-33 35 37" · `negate` = "off"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/edit9` — `edit`
- inputs: 0 ← `blast15`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = 30-31 · `grouptype` = "points" · `t` = -0.15323042869567871 0 0 · `s` = 1 1 1 · `p` = 2.7532305717468262 18.25 27.5 · `leadislandhint` = 31 · `distmetric` = "surface"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/blast16` — `blast`
- inputs: 0 ← `edit9`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "off"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails2/subnet3/polybridge4` — `polybridge` [display, render]
- inputs: 0 ← `blast16`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p12-11-29-28-27-20-19 · `dstgroup` = p13-10-24-25-26-17-18

### Network `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1` (13 nodes, context Sop)


#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01` — `subnet`

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/copy4` — `copyxform`
- inputs: 0 ← `mod_01`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 -5 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/transform1` — `xform`
- inputs: 0 ← `copy4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/polybridge2` — `polybridge`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p0-11 · `dstgroup` = p107-96

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/polybridge3` — `polybridge`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p64-75 · `dstgroup` = p166-155

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/polybridge4` — `polybridge`
- inputs: 0 ← `polybridge3`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p123-134 · `dstgroup` = p225-214

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybridge4`
- parms [defaults: consensus(n=2149)]: `group` = "p32-59 p239-182" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -1 · `pivot` = 0.125 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=160)]: `group` = "p57-56-55-54-58 p121-120-119-118-122 p180-179-178-177-181"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/output0` — `output` [display, render]
- inputs: 0 ← `uvunwrap1`
- parms: `outputidx` = 0

### Network `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01` (14 nodes, context Sop)


#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "x" · `cap` = "off" · `t` = 0 19 11.25 · `rad` = 1 1 · `radscale` = 1 · `height` = 1 · `cols` = 20

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/copy1` — `copyxform` [template]
- inputs: 0 ← `tube1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 2.5 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/blast10` — `blast`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=1024)]: `group` = "0-4 15-24 35-39" · `negate` = "off"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/polybridge2` — `polybridge`
- inputs: 0 ← `blast10`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p22-23-24-25 · `dstgroup` = "p9-10 p8-9 p7-8"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/polyextrude19` — `polyextrude::2.0`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=2149)]: `group` = "p31-32 p30-31 p29-30 p0-1-2-3" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.53130531311035156 · `scale` = 1 1 1.1000000000000001 · `pivot` = 0 0 -2.5814794952994857 · `prexform_translate` = 0 0 -0.049642140137526852 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/edit5` — `edit`
- inputs: 0 ← `polyextrude19`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 44-47 · `grouptype` = "points" · `t` = 0 0 0.33514881134033203 · `s` = 1 1 1 · `p` = 0.5 19.404508590698242 14.99652099609375 · `leadislandhint` = 47 · `distmetric` = "surface"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/fuse6` — `fuse::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/polyextrude20` — `polyextrude::2.0`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=2149)]: `group` = p48-3-4-5-6-7-25-26-27-28-29-47 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.698699951171875 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/edit6` — `edit`
- inputs: 0 ← `polyextrude20`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "29e2 30e2 31e2 32e2 33e2 34e2 35e2 36e2 37e2 38e2 39e2 " · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 0 1 · `p` = 0.5 20.603208541870117 12.539552688598633 · `leadislandhint` = "39e2 " · `distmetric` = "surface"

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/knife1` — `knife`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = -1.1386874344687393e-16 19.801605224609375 10 · `dir` = 4.4838109270657565e-17 6.1232342629258393e-17 1

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = -1.1386874344687393e-16 19.75 15 · `dir` = 4.4838109270657565e-17 6.1232342629258393e-17 1

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/transform10` — `xform`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=3618)]: `t` = 2.75 0 15 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 19 15

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/reverse1` — `reverse`
- inputs: 0 ← `transform10`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateUpperDetail/CreateUpperDetail/CreateUpperDetails1/mod_01/polybridge3` — `polybridge` [display, render]
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p22-33 · `dstgroup` = p21-10

### Network `/CreateCorbels` (41 nodes, context Sop)

- dots: __dot1 ← delete4 0 1

#### `/CreateCorbels/CurveLocked` — `subnet`

#### `/CreateCorbels/resample1` — `resample`
- inputs: 0 ← `CurveLocked`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 21

#### `/CreateCorbels/convert1` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateCorbels/null1` — `null`
- inputs: 0 ← `convert1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCorbels/transform22` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCorbels/transform23` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.39999997615814209 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCorbels/transform24` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.40000000000000002 0.39999997615814209 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCorbels/transform25` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.39999961853027344 -1 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCorbels/transform26` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.39999961853027344 -1 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCorbels/merge12` — `merge`
- inputs: 0 ← `transform22`; 1 ← `transform23`; 2 ← `transform24`; 3 ← `transform25`; 4 ← `transform26`

#### `/CreateCorbels/skin1` — `skin`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateCorbels/convert2` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateCorbels/TopDelete1` — `groupcreate`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateCorbels/delete3` — `delete`
- inputs: 0 ← `TopDelete1`
- parms [defaults: consensus(n=3347)]: `group` = TopDelete1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCorbels/grouprange3` — `grouprange`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2 · `selectoffset1` = 1

#### `/CreateCorbels/polyextrude19` — `polyextrude::2.0`
- inputs: 0 ← `grouprange3`
- parms [defaults: consensus(n=2149)]: `group` = group1 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 -1 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateCorbels/merge13` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `polyextrude19`

#### `/CreateCorbels/fuse6` — `fuse::2.0`
- inputs: 0 ← `merge13`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateCorbels/group1` — `groupcreate`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateCorbels/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=385)]: `group` = group1 · `grouptype` = 4 · `offset` = 0.050000000000000003 · `filletshape` = "round" · `divisions` = 1

#### `/CreateCorbels/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateCorbels/copy6` — `copyxform`
- inputs: 0 ← `uvunwrap2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 20 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateCorbels/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 20 4.4500000000000002 · `t` = 30.008957862854004 30.200000762939453 -2.1862797737121582 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreateCorbels/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateCorbels/copy7` — `copyxform`
- inputs: 0 ← `uvunwrap1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 20 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/CreateCorbels/uvlayout6` — `uvlayout::3.0`
- inputs: 0 ← `copy6`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateCorbels/switch1` — `switch`
- inputs: 0 ← `copy6`; 1 ← `uvlayout6`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateCorbels/reverse2` — `reverse`
- inputs: 0 ← `switch1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateCorbels/color3` — `color`
- inputs: 0 ← `reverse2`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCorbels/uvtransform10` — `uvtransform::2.0`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=301)]: `t` = 9 0 0 · `s` = 1 1 1

#### `/CreateCorbels/uvlayout7` — `uvlayout::3.0`
- inputs: 0 ← `copy7`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateCorbels/uvtransform11` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout7`
- parms [defaults: consensus(n=301)]: `t` = 8 1 0 · `s` = 1 1 1

#### `/CreateCorbels/uvtransform24` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform10`
- comment: Referenced from uvtransform12
- parms [defaults: consensus(n=301)]: `group` = ƒ`chs("../../../uvtransform12/group")` · `grouptype` = ƒ`ch("../../../uvtransform12/grouptype")` · `uvattrib` = ƒ`chs("../../../uvtransform12/uvattrib")` · `xOrd` = ƒ`ch("../../../uvtransform12/xOrd")` · `rOrd` = ƒ`ch("../../../uvtransform12/rOrd")` · `t` = ƒ`ch("../../../uvtransform12/tx")` ƒ`ch("../../../uvtransform12/ty")` ƒ`ch("../../../uvtransform12/tz")` · `r` = ƒ`ch("../../../uvtransform12/rx")` ƒ`ch("../../../uvtransform12/ry")` ƒ`ch("../../../uvtransform12/rz")` · `s` = ƒ`ch("../../../uvtransform12/sx")` ƒ`ch("../../../uvtransform12/sy")` ƒ`ch("../../../uvtransform12/sz")` · `shear` = ƒ`ch("../../../uvtransform12/shear1")` ƒ`ch("../../../uvtransform12/shear2")` ƒ`ch("../../../uvtransform12/shear3")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `rad` = ƒ`ch("../../../uvtransform12/rad")` · `type` = ƒ`ch("../../../uvtransform12/type")` · `tandeg` = ƒ`ch("../../../uvtransform12/begintandeg")` ƒ`ch("../../../uvtransform12/endtandeg")` · `kernel` = ƒ`chs("../../../uvtransform12/kernel")` · `metric` = ƒ`ch("../../../uvtransform12/metric")` · `global` = ƒ`ch("../../../uvtransform12/global")` · `uvglobal` = ƒ`ch("../../../uvtransform12/uvglobal")` · `visualizefalloff` = ƒ`ch("../../../uvtransform12/visualizefalloff")`

#### `/CreateCorbels/tower_detail_1010` — `groupcreate`
- inputs: 0 ← `uvtransform24`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCorbels/color4` — `color`
- inputs: 0 ← `uvtransform11`
- parms: `class` = 3 · `color` = 0.5 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCorbels/tower_detail_1011` — `groupcreate`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCorbels/uvtransform23` — `uvtransform::2.0`
- inputs: 0 ← `tower_detail_1011`
- comment: Referenced from uvtransform12
- parms [defaults: consensus(n=301)]: `group` = ƒ`chs("../../../uvtransform12/group")` · `grouptype` = ƒ`ch("../../../uvtransform12/grouptype")` · `uvattrib` = ƒ`chs("../../../uvtransform12/uvattrib")` · `xOrd` = ƒ`ch("../../../uvtransform12/xOrd")` · `rOrd` = ƒ`ch("../../../uvtransform12/rOrd")` · `t` = ƒ`ch("../../../uvtransform12/tx")` ƒ`ch("../../../uvtransform12/ty")` ƒ`ch("../../../uvtransform12/tz")` · `r` = ƒ`ch("../../../uvtransform12/rx")` ƒ`ch("../../../uvtransform12/ry")` ƒ`ch("../../../uvtransform12/rz")` · `s` = ƒ`ch("../../../uvtransform12/sx")` ƒ`ch("../../../uvtransform12/sy")` ƒ`ch("../../../uvtransform12/sz")` · `shear` = ƒ`ch("../../../uvtransform12/shear1")` ƒ`ch("../../../uvtransform12/shear2")` ƒ`ch("../../../uvtransform12/shear3")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `rad` = ƒ`ch("../../../uvtransform12/rad")` · `type` = ƒ`ch("../../../uvtransform12/type")` · `tandeg` = ƒ`ch("../../../uvtransform12/begintandeg")` ƒ`ch("../../../uvtransform12/endtandeg")` · `kernel` = ƒ`chs("../../../uvtransform12/kernel")` · `metric` = ƒ`ch("../../../uvtransform12/metric")` · `global` = ƒ`ch("../../../uvtransform12/global")` · `uvglobal` = ƒ`ch("../../../uvtransform12/uvglobal")` · `visualizefalloff` = ƒ`ch("../../../uvtransform12/visualizefalloff")`

#### `/CreateCorbels/merge14` — `merge`
- inputs: 0 ← `tower_detail_1010`; 1 ← `uvtransform23`

#### `/CreateCorbels/normal8` — `normal` [display, render]
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateCorbels/delete4` — `delete`
- inputs: 0 ← `TopDelete1`
- parms [defaults: consensus(n=3347)]: `group` = TopDelete1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateCorbels/output0` — `output`
- inputs: 0 ← `normal8`
- parms: `outputidx` = 0

### Network `/CreateCorbels/CurveLocked` (2 nodes, context Sop)


#### `/CreateCorbels/CurveLocked/curve3` — `curve`
- extra files (locked/stashed data?): curve3.data
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "20,30.6,1 40,30.6,1 " · `close` = "off"

#### `/CreateCorbels/CurveLocked/output0` — `output` [display, render]
- inputs: 0 ← `curve3`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
