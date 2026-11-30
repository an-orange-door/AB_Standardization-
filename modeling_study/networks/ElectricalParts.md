# ElectricalParts 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Parts/AB.ElectricalParts.2.0.hda`
- extracted: `C:/abtmp/mx/ElectricalParts_2.0/AB_8_8Sop_1ElectricalParts_8_82.0`
- operator: `AB::ElectricalParts::2.0` label "Electrical Parts"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 571
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `PartType` "Part Type" ordinal · default `0` · menu: 0 `0` Bracket, 1 `1` Connectors, 2 `2` Lights, 3 `3` Transformers
- `BracketType` "Bracket Type" integer · default `0` · range `0! 1!` · hidewhen `{ PartType != 0 }`
- `ConnectorType2` "Connector Type" integer · default `0` · range `0! 7!` · hidewhen `{ PartType != 1 }`

## Node type census

`polyextrude::2.0` 71, `xform` 55, `groupcreate` 41, `polybevel::2.0` 39, `merge` 36, `fuse` 29, `delete` 24, `subnet` 22, `null` 21, `blast` 19, `edit` 18, `groupdelete` 15, `normal` 14, `uvunwrap` 12, `divide` 12, `tube` 12, `output` 10, `switch` 10, `box` 8, `curve` 8, `boolean::2.0` 7, `convert` 6, `reverse` 6, `dissolve::2.0` 6, `polyfill` 6, `polysplit::2.0` 6, `resample` 5, `knife` 5, `color` 3, `polybridge` 3, `copyxform` 3, `grouprange` 3, `object_merge` 3, `uvlayout::3.0` 3, `attribwrangle` 3, `refine` 3, `circle` 2, `revolve` 2, `uvflatten::3.0` 2, `sphere` 2, `mirror` 2, `attribdelete` 2, `polywire` 2, `attribcreate::2.0` 1, `sweep` 1, `skin` 1, `texture` 1, `ends` 1, `fuse::2.0` 1, `name` 1, `primitive` 1, `join` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (7 nodes, context Sop)


#### `/ut_pole_strap_001` — `subnet` [template]

#### `/Brackets` — `subnet`

#### `/Connectors` — `subnet`

#### `/Lights` — `subnet`

#### `/Transformers` — `subnet`

#### `/switch1` — `switch`
- inputs: 0 ← `Brackets`; 1 ← `Connectors`; 2 ← `Lights`; 3 ← `Transformers`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../PartType")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/ut_pole_strap_001` (19 nodes, context Sop)


#### `/ut_pole_strap_001/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.040000000000000001 ƒ`ch("../../../../strap_lngth")` 0.0050000000000000001 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/ut_pole_strap_001/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=259)]: `group` = "p2-1 p3-0" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 5 · `allowvertexsplits` = "on"

#### `/ut_pole_strap_001/bev_edge` — `groupcreate`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/ut_pole_strap_001/fuse1` — `fuse`
- inputs: 0 ← `bev_edge`

#### `/ut_pole_strap_001/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = bev_edge · `grouptype` = 4 · `offset` = 0.001 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/ut_pole_strap_001/transform2` — `xform`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX+ch("../box1/sizex")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ut_pole_strap_001/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.014999999999999999 · `height` = 0.01 · `cols` = 12

#### `/ut_pole_strap_001/transform1` — `xform`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$ZMAX(ch("../box1/sizez")*.5)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMIN` · `updatenmls` = "on"

#### `/ut_pole_strap_001/transform4` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ut_pole_strap_001/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../../../../strap_lngth")+(ch("../box1/sizex")*2)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ut_pole_strap_001/delete1` — `delete`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ut_pole_strap_001/group1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/ut_pole_strap_001/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=259)]: `group` = group1 · `grouptype` = 4 · `offset` = 0.0070000000000000001 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/ut_pole_strap_001/merge1` — `merge`
- inputs: 0 ← `transform2`; 1 ← `polybevel3`

#### `/ut_pole_strap_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/ut_pole_strap_001/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/ut_pole_strap_001/OUT` — `null` [display, render]
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ut_pole_strap_001/divide1` — `divide`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/ut_pole_strap_001/transform3` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../box1/sizez")` 0 0 · `r` = ƒ`ch("../box1/sizex")` 0 0 · `s` = 1 1 1 · `scale` = 0.21299999999999999

### Network `/Brackets` (4 nodes, context Sop)


#### `/Brackets/Bracket_001` — `subnet`

#### `/Brackets/Bracket_002` — `subnet`

#### `/Brackets/switch1` — `switch`
- inputs: 0 ← `Bracket_001`; 1 ← `Bracket_002`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../BracketType")`

#### `/Brackets/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Brackets/Bracket_001` (21 nodes, context Sop)


#### `/Brackets/Bracket_001/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.14999999999999999 0.29999999999999999 0.050000000000000003 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/Brackets/Bracket_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = 0 · `inset` = 0.032000000000000001 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.065072637051343918 0 · `scale` = 1 0.29999999999999999 1 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Brackets/Bracket_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.41099999999999998 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/Brackets/Bracket_001/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = "extrudeFrontSeam extrudeBackSeam" · `grouptype` = 4 · `offset` = 0.0050000000000000001 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "off"

#### `/Brackets/Bracket_001/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0.070589512586593628 0.375 · `r` = 0 -180 0 · `rad` = 1 1 · `radscale` = 0.02 · `height` = 0.043999999999999997 · `cols` = 12

#### `/Brackets/Bracket_001/edit1` — `edit`
- inputs: 0 ← `tube1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Brackets/Bracket_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "0 1" · `dist` = 0 · `inset` = -0.0050000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Brackets/Bracket_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.017000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Brackets/Bracket_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.0050000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Brackets/Bracket_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.029999999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/Brackets/Bracket_001/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.0089999999999999993 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/Brackets/Bracket_001/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.050376782193779945 0.012036882340908051 0.25 · `t` = -0.00018839258700609207 0.083975788205862045 0.375 · `divrate` = 4 4 4

#### `/Brackets/Bracket_001/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/Brackets/Bracket_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Brackets/Bracket_001/merge1` — `merge`
- inputs: 0 ← `polybevel2`; 1 ← `polybevel3`; 2 ← `groupdelete1`

#### `/Brackets/Bracket_001/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/Brackets/Bracket_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/Brackets/Bracket_001/transform1` — `xform`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Brackets/Bracket_001/bracket_001_metalp` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Brackets/Bracket_001/OUT` — `null`
- inputs: 0 ← `bracket_001_metalp`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Brackets/Bracket_001/output0` — `output` [display, render]
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

### Network `/Brackets/Bracket_002` (45 nodes, context Sop)


#### `/Brackets/Bracket_002/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.038678482174873352 0.99906444549560547 0.076804216951131821 · `t` = 0.23066075146198273 9.299532413482666 0.0005114581435918808 · `divrate` = 4 4 4

#### `/Brackets/Bracket_002/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.45000003278255463 0.13554286956787109 0.10000000149011612 · `t` = 0.42500001937150955 9.625 0 · `divrate` = 4 4 4

#### `/Brackets/Bracket_002/edit1` — `edit`
- inputs: 0 ← `box2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 5 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.40000000596046448 9.7552719116210938 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Brackets/Bracket_002/blast1` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = 5 · `negate` = "on"

#### `/Brackets/Bracket_002/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Brackets/Bracket_002/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.14999999999999999 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Brackets/Bracket_002/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=744)]: `splitloc` = 5e0:0.902115 · `pathtype` = "quadcut"

#### `/Brackets/Bracket_002/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 8e2:0.111391 · `pathtype` = "quadcut"

#### `/Brackets/Bracket_002/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 13e1:0.733423 · `pathtype` = "quadcut"

#### `/Brackets/Bracket_002/knife1` — `knife`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.25 9.680272102355957 0 · `dir` = 1 -6.1232342629258393e-17 0

#### `/Brackets/Bracket_002/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = "11 20" · `dist` = -0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Brackets/Bracket_002/box3` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.14999993145465851 0.10000038146972656 0.05000000074505806 · `t` = 0.67500001192092896 9.7499995231628418 0 · `divrate` = 4 4 4

#### `/Brackets/Bracket_002/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `box3`
- parms [defaults: consensus(n=744)]: `splitloc` = 5e0:0.165419 · `pathtype` = "quadcut"

#### `/Brackets/Bracket_002/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = 9e0:0.826328 · `pathtype` = "quadcut"

#### `/Brackets/Bracket_002/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = 12e1:0.046062 · `pathtype` = "quadcut"

#### `/Brackets/Bracket_002/blast2` — `blast`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=1024)]: `group` = "2 13 21" · `negate` = "off"

#### `/Brackets/Bracket_002/polybridge1` — `polybridge`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p8-16-23-12 · `dstgroup` = "p19-9 p20-19 p13-20"

#### `/Brackets/Bracket_002/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=259)]: `group` = "p3-7 p4-0" · `grouptype` = "edges" · `offset` = 0.0040000000000000001 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "off"

#### `/Brackets/Bracket_002/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=259)]: `group` = "p6-22-26-34-7-35-27-15-11-28-36-4-37-29-17-5-8-16-23-12-6 p2-21-25-33-3-32-24-14-10-31-39-0-38-30-18-1-9-19-20-13-2 p6-2 p13-12 p8-9 p1-5" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "off"

#### `/Brackets/Bracket_002/fuse3` — `fuse`
- inputs: 0 ← `polybevel4`

#### `/Brackets/Bracket_002/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0.69999998807907104 9.75 0 · `rad` = 1 1 · `radscale` = 0.027 · `height` = 1 · `cols` = 20

#### `/Brackets/Bracket_002/boolean1` — `boolean::2.0`
- inputs: 0 ← `fuse3`; 1 ← `tube2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "off" · `useaaseamedges` = "on" · `usebbseamedges` = "on" · `useabseamedges` = "on"

#### `/Brackets/Bracket_002/fuse4` — `fuse`
- inputs: 0 ← `boolean1`

#### `/Brackets/Bracket_002/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=259)]: `group` = abseams · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Brackets/Bracket_002/divide1` — `divide`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Brackets/Bracket_002/switch_HR` — `switch`
- inputs: 0 ← `polybridge1`; 1 ← `divide1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Brackets/Bracket_002/null1` — `null`
- inputs: 0 ← `switch_HR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Brackets/Bracket_002/blast3` — `blast`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=1024)]: `group` = "3 12 20" · `negate` = "off"

#### `/Brackets/Bracket_002/polybridge2` — `polybridge`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p16-8 p23-16 p12-23" · `dstgroup` = p9-19-20-13

#### `/Brackets/Bracket_002/reverse1` — `reverse`
- inputs: 0 ← `polyextrude3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Brackets/Bracket_002/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=259)]: `group` = "p2-9 p1-8" · `grouptype` = "edges" · `offset` = 0.0040000000000000001 · `filletshape` = "round" · `divisions` = 5 · `allowvertexsplits` = "off"

#### `/Brackets/Bracket_002/fuse1` — `fuse`
- inputs: 0 ← `polybevel1`

#### `/Brackets/Bracket_002/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = "p32-14-21-20-0-1-25-24-12-29 p28-33-47-45-44-46-32 p29-39-37-36-38-28 p2-15-5-4-13-3-2 p16-30-41-40-42-43-31-34-49-48-50-51-35-18-22-23-10-8-26-27-24 p26-25 p21-22 p23-20 p17-6-7-19-15 p5-0 p10-11-9-17" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Brackets/Bracket_002/fuse2` — `fuse`
- inputs: 0 ← `polybevel2`

#### `/Brackets/Bracket_002/switch1` — `switch`
- inputs: 0 ← `reverse1`; 1 ← `fuse2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Brackets/Bracket_002/merge3` — `merge`
- inputs: 0 ← `null1`; 1 ← `polybridge2`; 2 ← `switch1`

#### `/Brackets/Bracket_002/mirror1` — `mirror`
- inputs: 0 ← `merge3`
- parms: `group` = "" · `origin` = 0 9.3499999999999996 0 · `dist` = 0 · `dir` = 0 1 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Brackets/Bracket_002/normal1` — `normal`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/Brackets/Bracket_002/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = -0.016090776771306992 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Brackets/Bracket_002/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/Brackets/Bracket_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Brackets/Bracket_002/util_pole_bracket` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Brackets/Bracket_002/transform3` — `xform`
- inputs: 0 ← `util_pole_bracket`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Brackets/Bracket_002/transform2` — `xform` [display, render]
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/Brackets/Bracket_002/OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Connectors` (8 nodes, context Sop)


#### `/Connectors/Connector_002` — `subnet`

#### `/Connectors/Connector_003` — `subnet`

#### `/Connectors/Connector_001` — `subnet`

#### `/Connectors/Connector_004` — `subnet`

#### `/Connectors/Connector_005` — `subnet`

#### `/Connectors/Connector_006` — `subnet`

#### `/Connectors/switch1` — `switch`
- inputs: 0 ← `Connector_001`; 1 ← `Connector_002`; 2 ← `Connector_003`; 3 ← `Connector_004`; 4 ← `Connector_005`; 5 ← `Connector_006`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../ConnectorType2")`

#### `/Connectors/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Connectors/Connector_002` (32 nodes, context Sop)


#### `/Connectors/Connector_002/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "off" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.050000000000000003 · `height` = 0.02 · `rows` = 3 · `cols` = 22

#### `/Connectors/Connector_002/group3` — `groupcreate`
- inputs: 0 ← `tube2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1 0.022104173898696899 1 · `t` = 0 0.015318945050239563 0 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_002/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2149)]: `group` = group3 · `dist` = 0.020482331514358521 · `inset` = 0.0030000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_002/transform7` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `group` = extrudeFront · `t` = 0 -0.0073744319379329681 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_002/BASE_1_OUT` — `null`
- inputs: 0 ← `transform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Connectors/Connector_002/copy1` — `copyxform`
- inputs: 0 ← `BASE_1_OUT`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 6 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../BASE_1_OUT", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Connectors/Connector_002/top_ext_edges` — `groupcreate`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.14959932863712311 0.026783391833305359 1 · `t` = 0 0.12084654346108437 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_002/bot_ext_edges` — `groupcreate`
- inputs: 0 ← `top_ext_edges`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.14959932863712311 0.029905157163739204 1 · `t` = 0 -0.023439117707312107 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_002/polyfill1` — `polyfill`
- inputs: 0 ← `bot_ext_edges`
- parms [defaults: consensus(n=158)]: `group` = top_ext_edges · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on" · `patchgroup` = top

#### `/Connectors/Connector_002/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2149)]: `group` = top · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_002/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_002/polyfill2` — `polyfill`
- inputs: 0 ← `bot_ext_edges`
- parms [defaults: consensus(n=158)]: `group` = bot_ext_edges · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on" · `patchgroup` = bot

#### `/Connectors/Connector_002/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=2149)]: `group` = bot · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_002/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0.0070000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_002/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0 · `inset` = 0.027 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_002/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_002/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0 · `inset` = 0.0060000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_002/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_002/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0 · `inset` = 0.0030000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_002/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = bottom · `dist` = 0.017000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = bottom · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_002/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = top · `dist` = 0 · `inset` = -0.0060000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_002/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = top · `dist` = 0.065402872860431671 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/Connectors/Connector_002/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_002/merge4` — `merge`
- inputs: 0 ← `polyextrude11`; 1 ← `polybevel2`

#### `/Connectors/Connector_002/divide1` — `divide`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Connectors/Connector_002/transform1` — `xform`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Connectors/Connector_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Connectors/Connector_002/util_pole_electrical_001` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_002/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `util_pole_electrical_001`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/Connectors/Connector_002/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/Connectors/Connector_002/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/Connectors/Connector_002/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Connectors/Connector_003` (69 nodes, context Sop)


#### `/Connectors/Connector_003/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 1.6102373600006104 0 · `r` = 0 0 0 · `scale` = 0.040000000000000001 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/Connectors/Connector_003/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/transform9` — `xform`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_003/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = -0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0.050000000000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0.01 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0.29999999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = "extrudeBack extrudeFront" · `dist` = -0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/delete3` — `delete`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeBack extrudeFront" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Connectors/Connector_003/primitive1` — `primitive`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=73)]: `s` = 0 0 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/Connectors/Connector_003/fuse1` — `fuse`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/Connectors/Connector_003/wire_pts` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_003/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `wire_pts`
- parms: `group` = 0 · `snippet` = "@N ={0,0,1};" · `bindings` = 0 · `groupbindings` = 0

#### `/Connectors/Connector_003/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribwrangle1`
- parms: `group` = 1 · `snippet` = "@N ={0,0,-1};" · `bindings` = 0 · `groupbindings` = 0

#### `/Connectors/Connector_003/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 1 1 1 · `scale` = 0.26000000000000001 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/Connectors/Connector_003/sphere2` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 1 1 1 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/Connectors/Connector_003/group1` — `groupcreate`
- inputs: 0 ← `sphere2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 3.8471813201904297 1.3969413638114929 2.9949129819869995 · `t` = 0.00072920322418212891 -0.74085298180580139 0.009676516056060791 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_003/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Connectors/Connector_003/group2` — `groupcreate`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 3.8471813201904297 1.3969413638114929 2.9949129819869995 · `t` = 0.00072920322418212891 -0.74085298180580139 0.009676516056060791 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_003/delete2` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Connectors/Connector_003/transform2` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.94228857755661011 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.40000000000000002

#### `/Connectors/Connector_003/transform3` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.77500003576278687 0 · `r` = 0 0 0 · `s` = 1 0.63545760596936007 1 · `scale` = 1

#### `/Connectors/Connector_003/polyfill1` — `polyfill`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/Connectors/Connector_003/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2149)]: `group` = patch · `dist` = 0 · `inset` = 0.040000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = patch · `dist` = 0.086999999999999994 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/transform4` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 6.2000000000000002 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_003/transform5` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 ƒ`-ch("../transform4/rz")9` · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_003/merge2` — `merge`
- inputs: 0 ← `transform4`; 1 ← `transform5`

#### `/Connectors/Connector_003/wire_conn_metal_cap` — `groupcreate`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_003/wire_conn_rubber` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_003/merge1` — `merge`
- inputs: 0 ← `wire_conn_metal_cap`; 1 ← `wire_conn_rubber`

#### `/Connectors/Connector_003/transform11` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.82999999999999996 1 · `scale` = 1

#### `/Connectors/Connector_003/null2` — `null`
- inputs: 0 ← `transform11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Connectors/Connector_003/transform6` — `xform`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.621

#### `/Connectors/Connector_003/transform7` — `xform`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.089999999999999997 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.29999999999999999

#### `/Connectors/Connector_003/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/polyfill2` — `polyfill`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/Connectors/Connector_003/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=2149)]: `group` = patch · `dist` = 0 · `inset` = 0.14999999999999999 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = patch · `dist` = 0.48499995470046997 · `inset` = -0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/Connectors/Connector_003/reverse1` — `reverse`
- inputs: 0 ← `polyextrude3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Connectors/Connector_003/reverse2` — `reverse`
- inputs: 0 ← `polyextrude4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Connectors/Connector_003/delete4` — `delete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Connectors/Connector_003/group3` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.41439110040664673 0.3460039496421814 1 · `t` = -0.013716191053390503 0.3269980251789093 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_003/delete7` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Connectors/Connector_003/merge3` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `reverse2`; 2 ← `delete7`

#### `/Connectors/Connector_003/wire_conn_porclain` — `groupcreate`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_003/delete6` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Connectors/Connector_003/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.36028188467025757 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_003/delete5` — `delete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Connectors/Connector_003/merge7` — `merge`
- inputs: 0 ← `polyextrude14`; 1 ← `delete5`

#### `/Connectors/Connector_003/wire_conn_metal_post` — `groupcreate`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_003/merge6` — `merge`
- inputs: 0 ← `wire_conn_porclain`; 1 ← `wire_conn_metal_post`

#### `/Connectors/Connector_003/merge4` — `merge`
- inputs: 0 ← `merge1`; 1 ← `merge6`

#### `/Connectors/Connector_003/transform8` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_003/pt_0` — `groupcreate`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_003/pt_1` — `groupcreate`
- inputs: 0 ← `pt_0`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 1 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_003/wire_conn_main_wire` — `groupcreate`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_003/merge8` — `merge`
- inputs: 0 ← `pt_1`; 1 ← `wire_conn_main_wire`

#### `/Connectors/Connector_003/merge5` — `merge`
- inputs: 0 ← `merge8`; 1 ← `transform8`

#### `/Connectors/Connector_003/transform10` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_003/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeBack extrudeFront extrudeSide patch"

#### `/Connectors/Connector_003/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/Connectors/Connector_003/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/Connectors/Connector_003/transform12` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 -90 · `s` = 1 1 1 · `scale` = 0.10000000000000001

#### `/Connectors/Connector_003/transform1` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 ƒ`$ZMIN`

#### `/Connectors/Connector_003/output0` — `output` [display, render]
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

#### `/Connectors/Connector_003/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Connectors/Connector_001` (31 nodes, context Sop)

- dots: __dot1 ← polybevel3 0 1

#### `/Connectors/Connector_001/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "off" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.050000000000000003 · `height` = 0.02 · `rows` = 3 · `cols` = 22

#### `/Connectors/Connector_001/group3` — `groupcreate`
- inputs: 0 ← `tube2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1 0.022104173898696899 1 · `t` = 0 0.015318945050239563 0 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2149)]: `group` = group3 · `dist` = 0.020482331514358521 · `inset` = 0.0030000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_001/transform7` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `group` = extrudeFront · `t` = 0 -0.0073744319379329681 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_001/BASE_1_OUT` — `null`
- inputs: 0 ← `transform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Connectors/Connector_001/copy1` — `copyxform`
- inputs: 0 ← `BASE_1_OUT`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 6 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`bbox("../BASE_1_OUT", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Connectors/Connector_001/top_ext_edges` — `groupcreate`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.14959932863712311 0.026783391833305359 1 · `t` = 0 0.12084654346108437 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_001/bot_ext_edges` — `groupcreate`
- inputs: 0 ← `top_ext_edges`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.14959932863712311 0.029905157163739204 1 · `t` = 0 -0.023439117707312107 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_001/polyfill1` — `polyfill`
- inputs: 0 ← `bot_ext_edges`
- parms [defaults: consensus(n=158)]: `group` = top_ext_edges · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on" · `patchgroup` = top

#### `/Connectors/Connector_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2149)]: `group` = top · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_001/polyfill2` — `polyfill`
- inputs: 0 ← `bot_ext_edges`
- parms [defaults: consensus(n=158)]: `group` = bot_ext_edges · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on" · `patchgroup` = bot

#### `/Connectors/Connector_001/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = top · `dist` = 0 · `inset` = -0.025999999999999999 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_001/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = top · `dist` = 0.065402872860431671 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/Connectors/Connector_001/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_001/merge4` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `polybevel2`

#### `/Connectors/Connector_001/transform2` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_001/mirror1` — `mirror`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 0 1 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Connectors/Connector_001/fuse1` — `fuse`
- inputs: 0 ← `mirror1`

#### `/Connectors/Connector_001/group1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1 0.014467198401689529 1 · `t` = 0 0.001214468851685524 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_001/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=160)]: `group` = group1

#### `/Connectors/Connector_001/divide1` — `divide`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Connectors/Connector_001/transform1` — `xform`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Connectors/Connector_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Connectors/Connector_001/util_pole_elec_002_porclain` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `util_pole_elec_002_porclain`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/Connectors/Connector_001/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/Connectors/Connector_001/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=2149)]: `group` = bot · `dist` = 0 · `inset` = -0.016 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_001/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = bot · `dist` = 0.065402872860431671 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "on" · `frontgrp` = top · `outputback` = "off" · `outputsidegrp` = "on" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/Connectors/Connector_001/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=259)]: `group` = extrudeBackSeam · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_001/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/Connectors/Connector_004` (39 nodes, context Sop)


#### `/Connectors/Connector_004/curve4` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "3,0,0 3,0.3,0 3,0.6,0 3.2,0.9,0 3.4,1.1,0 3.7,1.2,0 3.9,1.2,0 4,1.2,0 4,1.1,0 4,1.1,0 4,1.1,0 " · `close` = "off"

#### `/Connectors/Connector_004/resample2` — `resample`
- inputs: 0 ← `curve4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 100

#### `/Connectors/Connector_004/refine2` — `refine`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.001 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/Connectors/Connector_004/curve5` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "4,1.1,0 4,0.9,0 4,0.7,0 4,0.5,0 4,0.3,0 4,0.1,0 4,0,0 " · `close` = "off" · `order` = 2

#### `/Connectors/Connector_004/convert2` — `convert`
- inputs: 0 ← `curve5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Connectors/Connector_004/resample4` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 8

#### `/Connectors/Connector_004/merge6` — `merge`
- inputs: 0 ← `refine2`; 1 ← `resample4`

#### `/Connectors/Connector_004/convert3` — `convert`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/Connectors/Connector_004/join1` — `join`
- inputs: 0 ← `convert3`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Connectors/Connector_004/revolve1` — `revolve`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 0 0 0 · `dir` = 1 0 0 · `polys` = "on" · `imperfect` = "on" · `type` = "closed" · `angle` = 0 360 · `divs` = 10 · `order` = 4 · `cap` = "off"

#### `/Connectors/Connector_004/convert1` — `convert`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/Connectors/Connector_004/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2149)]: `group` = "660-689 720-749 780-809" · `dist` = 0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputbackseamgrp` = "on"

#### `/Connectors/Connector_004/fuse8` — `fuse`
- inputs: 0 ← `polyextrude9`

#### `/Connectors/Connector_004/polybevel12` — `polybevel::2.0`
- inputs: 0 ← `fuse8`
- parms [defaults: consensus(n=259)]: `group` = extrudeBackSeam · `grouptype` = 4 · `offset` = 0.029999999999999999 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_004/blast1` — `blast`
- inputs: 0 ← `polybevel12`
- parms [defaults: consensus(n=1024)]: `group` = 0-29 · `negate` = "off"

#### `/Connectors/Connector_004/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 600-629 · `negate` = "off"

#### `/Connectors/Connector_004/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=2149)]: `group` = p829-828-827-826-825-824-823-822-821-820-819-818-817-816-815-814-813-812-811-810-839-838-837-836-835-834-833-832-831-830-829 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_004/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = p17-18-19-20-21-22-23-24-25-26-27-28-29-0-1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_004/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=160)]: `group` = p607-608-609-610-611-612-613-614-615-616-617-618-619-620-621-622-623-624-625-626-627-628-629-600-601-602-603-604-605-606-607

#### `/Connectors/Connector_004/reverse1` — `reverse`
- inputs: 0 ← `dissolve1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Connectors/Connector_004/group1` — `groupcreate`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p571-570-599-598-597-596-595-594-593-592-591-590-589-588-587-586-585-584-583-582-581-580-579-578-577-576-575-574-573-572-571 p421-420-449-448-447-446-445-444-443-442-441-440-439-438-437-436-435-434-433-432-431-430-429-428-427-426-425-424-423-422-421 p1383-27-57-87-117-147-177-207-237-267-297-327-357-387-417-447-477-507-537-567-597-1024-627-1017-864-865-1084-657-1077-1144-687-1137-924-925-1204-717-1197-1264-747-1257-984-985-1324-777-1317-807-1377 p28-29-0-1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-24-25-26-27-28 p1398-12-42-72-102-132-162-192-222-252-282-312-342-372-402-432-462-492-522-552-582-1039-612-1002-834-835-1099-642-1062-1159-672-1122-894-895-1219-702-1182-1279-732-1242-954-955-1339-762-1302-792-1362 p1047-1046-1045-1044-1043-1042-1041-1040-1039-1038-1037-1036-1035-1034-1033-1032-1031-1030-1029-1028-1027-1026-1025-1024-1023-1022-1021-1020-1049-1048-1047 p818-820-822-824-826-828-830-832-834-836-838-840-842-844-846-848-850-852-854-856-858-860-862-864-866-868-810-811-814-816-818 p878-880-882-884-886-888-890-892-894-896-898-900-902-904-906-908-910-912-914-916-918-920-922-924-926-928-870-871-874-876-878 p821-819-817-815-812-813-869-867-865-863-861-859-857-855-853-851-849-847-845-843-841-839-837-835-833-831-829-827-825-823-821 p881-879-877-875-872-873-929-927-925-923-921-919-917-915-913-911-909-907-905-903-901-899-897-895-893-891-889-887-885-883-881 p940-942-944-946-948-950-952-954-956-958-960-962-964-966-968-970-972-974-976-978-980-982-984-986-988-930-931-934-936-938-940 p967-965-963-961-959-957-955-953-951-949-947-945-943-941-939-937-935-932-933-989-987-985-983-981-979-977-975-973-971-969-967 p1308-1307-1306-1305-1304-1303-1302-1301-1300-1299-1298-1297-1296-1295-1294-1293-1292-1291-1290-1319-1318-1317-1316-1315-1314-1313-1312-1311-1310-1309-1308 p798-797-796-795-794-793-792-791-790-789-788-787-786-785-784-783-782-781-780-809-808-807-806-805-804-803-802-801-800-799-798" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_004/transform13` — `xform`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3618)]: `t` = -0.27651667594909668 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Connectors/Connector_004/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = group1 · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/Connectors/Connector_004/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/Connectors/Connector_004/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/Connectors/Connector_004/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = group1

#### `/Connectors/Connector_004/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`

#### `/Connectors/Connector_004/attribdelete2` — `attribdelete`
- inputs: 0 ← `attribdelete1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/Connectors/Connector_004/porclain_ins` — `groupcreate`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_004/transform1` — `xform`
- inputs: 0 ← `porclain_ins`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_004/blast3` — `blast`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1024)]: `group` = "1292-1296 1307-1311" · `negate` = "on"

#### `/Connectors/Connector_004/transform2` — `xform`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Connectors/Connector_004/fuse1` — `fuse`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=215)]: `deldegen` = "off"

#### `/Connectors/Connector_004/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {1,0,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/Connectors/Connector_004/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Connectors/Connector_004/wire_pt` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_004/merge1` — `merge` [display, render]
- inputs: 0 ← `transform1`; 1 ← `wire_pt`

#### `/Connectors/Connector_004/OUT` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Connectors/Connector_004/WIRE_PT_OUT` — `null`
- inputs: 0 ← `wire_pt`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Connectors/Connector_005` (41 nodes, context Sop)


#### `/Connectors/Connector_005/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.035200000000000002 · `height` = 0.092999999999999999 · `cols` = 16

#### `/Connectors/Connector_005/delete1` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Connectors/Connector_005/grouprange1` — `grouprange`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = 2 · `selecttotal1` = 4

#### `/Connectors/Connector_005/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=2149)]: `group` = group1 · `dist` = 0.01 · `inset` = 0.01 · `divs` = 4 · `spinetype` = "curved" · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1.05 1 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `backmagnitude` = 1.1000000000000001 · `frontstiffness` = 0.2135

#### `/Connectors/Connector_005/delete2` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Connectors/Connector_005/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.0060000000000000001 · `inset` = 0.0089999999999999993 · `divs` = 5 · `spinetype` = "curved" · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `frontmagnitude` = 0.0001 · `backmagnitude` = 0.0001

#### `/Connectors/Connector_005/divide1` — `divide`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Connectors/Connector_005/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.0030000000000000001 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_005/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.0030000000000000001 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "off"

#### `/Connectors/Connector_005/merge1` — `merge`
- inputs: 0 ← `polybevel2`; 1 ← `polybevel1`

#### `/Connectors/Connector_005/fuse1` — `fuse`
- inputs: 0 ← `merge1`

#### `/Connectors/Connector_005/transform1` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 1.0172706538146484e-05 -67.420000000000002 -1.033108929699345e-05 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_005/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 -0.02500000037252903 0 · `rad` = 1 1 · `radscale` = 0.0068999999999999999 · `height` = 0.19400000000000001 · `cols` = 24

#### `/Connectors/Connector_005/boolean1` — `boolean::2.0`
- inputs: 0 ← `transform1`; 1 ← `tube2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "on" · `useabseamedges` = "on"

#### `/Connectors/Connector_005/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=259)]: `group` = "aseams abseams" · `grouptype` = 4 · `offset` = 0.0040000000000000001 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_005/fuse2` — `fuse`
- inputs: 0 ← `polybevel3`

#### `/Connectors/Connector_005/divide2` — `divide`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Connectors/Connector_005/normal1` — `normal`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "off"

#### `/Connectors/Connector_005/null1` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Connectors/Connector_005/subnet1` — `subnet`
- inputs: 0 ← `tube2`

#### `/Connectors/Connector_005/boolean2` — `boolean::2.0`
- inputs: 0 ← `transform1`; 1 ← `subnet1`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "on" · `useabseamedges` = "on"

#### `/Connectors/Connector_005/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=259)]: `group` = "aseams abseams" · `grouptype` = 4 · `offset` = 0.0040000000000000001 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_005/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0,-0.4,0 0,-0.3,0 0,-0.2,0 0,-0.123632,0.0239173 0,-0.0731138,0.0434279 0,-0.027065,0.0444452 0,-0.0265343,0.0271101 0,-0.025473,-0.0252491 0,-0.0258268,-0.0424073 0,-0.0525371,-0.0443531 0,-0.0746482,-0.0383389 0,-0.159555,-0.00932906 0,-0.20024,-0.00985973 0,-0.300182,-0.0108753 " · `close` = "off"

#### `/Connectors/Connector_005/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "5 8" · `grouptype` = "points" · `t` = 0 -0.0012047309428453445 0 · `s` = 1 1 1.05486860476753 · `p` = 0 -0.026445899158716202 0.0010189507156610489 · `leadislandhint` = "" · `distmetric` = "surface" · `rad` = 0.10000000000000001

#### `/Connectors/Connector_005/resample1` — `resample`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 100

#### `/Connectors/Connector_005/refine1` — `refine`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.00020000000000000001 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/Connectors/Connector_005/transform3` — `xform`
- inputs: 0 ← `refine1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.002 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_005/transform2` — `xform`
- inputs: 0 ← `refine1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.41938010603189468 0 · `r` = 0 90 180 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Connectors/Connector_005/merge2` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform2`

#### `/Connectors/Connector_005/polywire1` — `polywire`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=68)]: `radius` = 0.0060000000000000001 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 6 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Connectors/Connector_005/metal_wire` — `groupcreate`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_005/fuse3` — `fuse`
- inputs: 0 ← `polybevel4`

#### `/Connectors/Connector_005/groupdelete1` — `groupdelete`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Connectors/Connector_005/porclain` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_005/merge3` — `merge`
- inputs: 0 ← `metal_wire`; 1 ← `porclain`

#### `/Connectors/Connector_005/divide3` — `divide`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Connectors/Connector_005/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `divide3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/Connectors/Connector_005/normal2` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "off"

#### `/Connectors/Connector_005/transform4` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_005/transform5` — `xform` [render]
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_005/OUT` — `null` [display]
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Connectors/Connector_005/subnet1` (2 nodes, context Sop)


#### `/Connectors/Connector_005/subnet1/transform2` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.044783599674701691 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_005/subnet1/merge2` — `merge` [display, render]
- inputs: 0 ← `transform2`; 1 ← `(0)`

### Network `/Connectors/Connector_006` (98 nodes, context Sop)


#### `/Connectors/Connector_006/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.035200000000000002 · `height` = 0.092999999999999999 · `cols` = 16

#### `/Connectors/Connector_006/delete1` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Connectors/Connector_006/grouprange1` — `grouprange`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = 2 · `selecttotal1` = 4

#### `/Connectors/Connector_006/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=2149)]: `group` = group1 · `dist` = 0.01 · `inset` = 0.01 · `divs` = 4 · `spinetype` = "curved" · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1.05 1 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `backmagnitude` = 1.1000000000000001 · `frontstiffness` = 0.2135

#### `/Connectors/Connector_006/delete2` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Connectors/Connector_006/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.0060000000000000001 · `inset` = 0.0089999999999999993 · `divs` = 5 · `spinetype` = "curved" · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `frontmagnitude` = 0.0001 · `backmagnitude` = 0.0001

#### `/Connectors/Connector_006/divide1` — `divide`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Connectors/Connector_006/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.0030000000000000001 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_006/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.0030000000000000001 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "off"

#### `/Connectors/Connector_006/merge1` — `merge`
- inputs: 0 ← `polybevel2`; 1 ← `polybevel1`

#### `/Connectors/Connector_006/fuse1` — `fuse`
- inputs: 0 ← `merge1`

#### `/Connectors/Connector_006/transform1` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 1.0172706538146484e-05 -67.420000000000002 -1.033108929699345e-05 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_006/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 -0.02500000037252903 0 · `rad` = 1 1 · `radscale` = 0.0068999999999999999 · `height` = 0.19400000000000001 · `cols` = 24

#### `/Connectors/Connector_006/boolean1` — `boolean::2.0`
- inputs: 0 ← `transform1`; 1 ← `tube2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "on" · `useabseamedges` = "on"

#### `/Connectors/Connector_006/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=259)]: `group` = "aseams abseams" · `grouptype` = 4 · `offset` = 0.0040000000000000001 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_006/fuse2` — `fuse`
- inputs: 0 ← `polybevel3`

#### `/Connectors/Connector_006/divide2` — `divide`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Connectors/Connector_006/normal1` — `normal`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "off"

#### `/Connectors/Connector_006/null1` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Connectors/Connector_006/subnet1` — `subnet`
- inputs: 0 ← `tube2`

#### `/Connectors/Connector_006/boolean2` — `boolean::2.0`
- inputs: 0 ← `transform1`; 1 ← `subnet1`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "on" · `useabseamedges` = "on"

#### `/Connectors/Connector_006/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=259)]: `group` = "aseams abseams" · `grouptype` = 4 · `offset` = 0.0040000000000000001 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_006/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0,-0.4,0 0,-0.3,0 0,-0.2,0 0,-0.123632,0.0239173 0,-0.0731138,0.0434279 0,-0.027065,0.0444452 0,-0.0265343,0.0271101 0,-0.025473,-0.0252491 0,-0.0258268,-0.0424073 0,-0.0525371,-0.0443531 0,-0.0746482,-0.0383389 0,-0.159555,-0.00932906 0,-0.20024,-0.00985973 0,-0.300182,-0.0108753 " · `close` = "off"

#### `/Connectors/Connector_006/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "5 8" · `grouptype` = "points" · `t` = 0 -0.0012047309428453445 0 · `s` = 1 1 1.05486860476753 · `p` = 0 -0.026445899158716202 0.0010189507156610489 · `leadislandhint` = "" · `distmetric` = "surface" · `rad` = 0.10000000000000001

#### `/Connectors/Connector_006/resample1` — `resample`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 100

#### `/Connectors/Connector_006/refine1` — `refine`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.00020000000000000001 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/Connectors/Connector_006/transform3` — `xform`
- inputs: 0 ← `refine1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.002 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_006/transform2` — `xform`
- inputs: 0 ← `refine1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.41938010603189468 0 · `r` = 0 90 180 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Connectors/Connector_006/merge2` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform2`

#### `/Connectors/Connector_006/polywire1` — `polywire`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=68)]: `radius` = 0.0060000000000000001 · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 6 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/Connectors/Connector_006/fuse3` — `fuse`
- inputs: 0 ← `polybevel4`

#### `/Connectors/Connector_006/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/Connectors/Connector_006/merge3` — `merge`
- inputs: 0 ← `polywire1`; 1 ← `uvunwrap1`

#### `/Connectors/Connector_006/divide3` — `divide`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Connectors/Connector_006/normal2` — `normal`
- inputs: 0 ← `divide3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "off"

#### `/Connectors/Connector_006/null2` — `null`
- inputs: 0 ← `normal2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Connectors/Connector_006/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "1,0,0 1.7,0,0 2.1,0.3,0 3,0.3,0 " · `close` = "off"

#### `/Connectors/Connector_006/pt_bev` — `groupcreate`
- inputs: 0 ← `curve2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 1-2 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_006/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `pt_bev`
- parms [defaults: consensus(n=259)]: `group` = pt_bev · `grouptype` = "points" · `offset` = 0.13 · `filletshape` = "chamfer" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_006/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.5 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_006/polybevel6` — `polybevel::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=259)]: `group` = "0 23" · `grouptype` = "points" · `offset` = 0.158 · `filletshape` = "chamfer" · `divisions` = 8 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_006/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polybevel6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.059999999999999998 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Connectors/Connector_006/transform4` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.01 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_006/tube3` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.1336 · `height` = 1 · `cols` = 12

#### `/Connectors/Connector_006/transform5` — `xform`
- inputs: 0 ← `tube3`
- parms [defaults: consensus(n=3618)]: `t` = 1.3000000715255737 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_006/fuse4` — `fuse`
- inputs: 0 ← `transform4`

#### `/Connectors/Connector_006/fuse5` — `fuse`
- inputs: 0 ← `transform5`

#### `/Connectors/Connector_006/boolean3` — `boolean::2.0`
- inputs: 0 ← `fuse4`; 1 ← `fuse5`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "on"

#### `/Connectors/Connector_006/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 1 · `t` = 1.1000000238418579 0 0 · `divrate` = 4 4 4

#### `/Connectors/Connector_006/edit2` — `edit`
- inputs: 0 ← `box1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1-2 5-6" · `grouptype` = "points" · `t` = 0.10000002384185791 0 0 · `s` = 1 1 0.80105826403457181 · `p` = 1.6000000238418579 0.15000000596046448 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Connectors/Connector_006/polybevel7` — `polybevel::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=259)]: `group` = "p0-4 p7-3" · `grouptype` = "edges" · `offset` = 0.19800000000000001 · `filletshape` = "round" · `divisions` = 6 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_006/transform7` — `xform`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=3618)]: `t` = -0.59786826372146606 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Connectors/Connector_006/boolean4` — `boolean::2.0`
- inputs: 0 ← `polybevel7`; 1 ← `transform7`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "on"

#### `/Connectors/Connector_006/fuse7` — `fuse`
- inputs: 0 ← `boolean4`

#### `/Connectors/Connector_006/polybevel10` — `polybevel::2.0`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=259)]: `group` = abseams · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_006/group3` — `groupcreate`
- inputs: 0 ← `polybevel10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Connectors/Connector_006/polybevel11` — `polybevel::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=259)]: `group` = group3 · `grouptype` = 4 · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_006/null3` — `null`
- inputs: 0 ← `polybevel11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Connectors/Connector_006/transform10` — `xform`
- inputs: 0 ← `null3`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.30000001192092896 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_006/merge5` — `merge`
- inputs: 0 ← `null3`; 1 ← `transform10`

#### `/Connectors/Connector_006/knife2` — `knife`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 1.6263000000000001 -1.3636602957944888e-08 0.0030467023607343435 · `dir` = 1 0 0

#### `/Connectors/Connector_006/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.41499999999999998 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Connectors/Connector_006/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=2149)]: `group` = "0 1" · `dist` = 0 · `inset` = -0.028000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_006/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.029999999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_006/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.043999999999999997 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_006/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.067000000000000004 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/Connectors/Connector_006/polybevel8` — `polybevel::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.031 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_006/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Connectors/Connector_006/transform6` — `xform`
- inputs: 0 ← `boolean3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Connectors/Connector_006/knife3` — `knife`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -0.94799999999999995 0.17999990284442902 -1.2844875174351095e-14 · `dir` = 1 1.1920928955078125e-07 1.4272088421024912e-14

#### `/Connectors/Connector_006/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2149)]: `group` = 11 · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Connectors/Connector_006/groupdelete3` — `groupdelete`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Connectors/Connector_006/polybevel12` — `polybevel::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=259)]: `group` = "p111-110 p108-109" · `grouptype` = "edges" · `offset` = 0.10000000000000001 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_006/polybevel13` — `polybevel::2.0`
- inputs: 0 ← `polybevel12`
- parms [defaults: consensus(n=259)]: `group` = p1-0 · `grouptype` = "edges" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_006/fuse8` — `fuse`
- inputs: 0 ← `polybevel13`

#### `/Connectors/Connector_006/tube4` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "x" · `cap` = "on" · `t` = 2.1239125728607178 0 0.00087289331713691354 · `rad` = 1 1 · `radscale` = 0.59999999999999998 · `height` = 1 · `cols` = 24

#### `/Connectors/Connector_006/group1` — `groupcreate`
- inputs: 0 ← `tube4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.89521336555480957 2.8999048471450806 2.0507005453109741 · `t` = 3.0409661531448364 -0.056492507457733154 0.067443192005157471 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_006/transform11` — `xform`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3618)]: `group` = group1 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Connectors/Connector_006/knife1` — `knife`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 2.2000000476837158 1 0 · `dir` = 1 0 0

#### `/Connectors/Connector_006/group2` — `groupcreate`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.56997895240783691 2.8999048471450806 2.0507005453109741 · `t` = 2.215010404586792 0 0.067443192005157471 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_006/transform12` — `xform`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3618)]: `group` = group2 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.88 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Connectors/Connector_006/polybevel9` — `polybevel::2.0`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=259)]: `group` = "p41-40-39-38-37-36-35-34-33-32-31-30-29-28-27-26-25-24-47-46-45-44-43-42-41 p64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-71-70-69-68-67-66-65-64 p14-15-16-17-18-19-20-21-22-23-0-1-2-3-4-5-6-7-8-9-10-11-12-13-14" · `grouptype` = "edges" · `offset` = 0.12 · `filletshape` = "round" · `divisions` = 6 · `allowvertexsplits` = "on"

#### `/Connectors/Connector_006/merge4` — `merge`
- inputs: 0 ← `knife2`; 1 ← `groupdelete1`; 2 ← `fuse8`; 3 ← `polybevel9`

#### `/Connectors/Connector_006/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Connectors/Connector_006/metal` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Connectors/Connector_006/fuse6` — `fuse`
- inputs: 0 ← `metal`

#### `/Connectors/Connector_006/divide4` — `divide`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Connectors/Connector_006/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `divide4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/Connectors/Connector_006/normal3` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/Connectors/Connector_006/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../Connectors/Connector_004/OUT

#### `/Connectors/Connector_006/transform13` — `xform` [display, render]
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 2.7227387428283691 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_006/merge6` — `merge`
- inputs: 0 ← `normal3`; 1 ← `transform13`

#### `/Connectors/Connector_006/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/Connectors/Connector_006/switch1` — `switch`
- inputs: 0 ← `merge6`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../uv_layout_on")`

#### `/Connectors/Connector_006/transform14` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updateaffectednmls` = "off"

#### `/Connectors/Connector_006/transform15` — `xform`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`1/max(max(bbox(opinputpath(".",0), D_XSIZE), bbox(opinputpath(".",0), D_YSIZE) ), bbox(opinputpath(".",0), D_ZSIZE))` · `updateaffectednmls` = "off"

#### `/Connectors/Connector_006/transform16` — `xform`
- inputs: 0 ← `transform15`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.03521378431469202 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 0.29999999999999999 · `updateaffectednmls` = "off"

#### `/Connectors/Connector_006/OUT` — `null`
- inputs: 0 ← `transform16`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Connectors/Connector_006/subnet1` (2 nodes, context Sop)


#### `/Connectors/Connector_006/subnet1/transform2` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.044783599674701691 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Connectors/Connector_006/subnet1/merge2` — `merge` [display, render]
- inputs: 0 ← `transform2`; 1 ← `(0)`

### Network `/Lights` (3 nodes, context Sop)


#### `/Lights/Streetlight_001` — `subnet`

#### `/Lights/switch1` — `switch`
- inputs: 0 ← `Streetlight_001`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Lights/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Lights/Streetlight_001` (57 nodes, context Sop)

- dots: __dot1 ← (__dot2) 0 1; __dot2 ← subnet1 0 1
- network boxes: `__netbox1`, `__netbox2`

#### `/Lights/Streetlight_001/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0.218055,7.60286,0 0.214235,7.90588,0 0.212962,8.09494,0 0.214872,8.16879,0 0.349828,8.21971,0 1.6,8.8,0 2.5,8.8,0 2.8,8.8,0 " · `close` = "off"

#### `/Lights/Streetlight_001/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 5-7 · `grouptype` = "points" · `t` = 0 -0.012359261512756348 0 · `s` = 1 1 1 · `p` = 1.7999999523162842 1.4000000953674316 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Lights/Streetlight_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.040000000000000001 · `order` = 2 · `divs` = 14 · `arc` = "closed" · `angle` = 0 360

#### `/Lights/Streetlight_001/resample1` — `resample`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 46

#### `/Lights/Streetlight_001/sweep1` — `sweep`
- inputs: 0 ← `circle1`; 1 ← `resample1`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "on" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "* ^P" · `skin` = "off" · `fast` = "off" · `polyout` = "on"

#### `/Lights/Streetlight_001/skin1` — `skin`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Lights/Streetlight_001/uvtexture1` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/Lights/Streetlight_001/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/Lights/Streetlight_001/reverse1` — `reverse`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Lights/Streetlight_001/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../OUT1

#### `/Lights/Streetlight_001/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../OUT2

#### `/Lights/Streetlight_001/merge8` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/Lights/Streetlight_001/normal1` — `normal`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/Lights/Streetlight_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/Lights/Streetlight_001/switch1` — `switch`
- inputs: 0 ← `normal1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Lights/Streetlight_001/name1` — `name`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = StreetLightArm · `name1` = StreetLightArm

#### `/Lights/Streetlight_001/groupdelete3` — `groupdelete`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Lights/Streetlight_001/color1` — `color`
- inputs: 0 ← `groupdelete3`
- parms: `group` = "@name=StreetLightArm @name=StreetLightCase" · `class` = 3 · `color` = 0.33300000429153442 0.33300000429153442 0.33300000429153442 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Lights/Streetlight_001/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = @name=StreetLightEmit · `class` = 3 · `color` = 1 0.90729331970214844 0.18199998140335083 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Lights/Streetlight_001/transform2` — `xform` [display, render]
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/Lights/Streetlight_001/OUT` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Lights/Streetlight_001/subnet1` — `subnet`

#### `/Lights/Streetlight_001/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=259)]: `group` = "p307-255-2-15-16-17-11-14-13 p2-246-1-18-36-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245-53-35-2 p255-280-253-254-257-259-260-261-262-263-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278-279-258-256-255 p9-10-4-7-6-5-1-253-281 p307-306-305-304-303-302-301-300-299-298-297-296-295 p307-308-281 p293-292-291-290-289-288-287-286-285-284-283-282-281 p8-9 p13-12-3-54-0-8 p293-294-295" · `grouptype` = "edges" · `offset` = 0.0030000000000000001 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "off"

#### `/Lights/Streetlight_001/subnet2` — `subnet`
- inputs: 0 ← `polybevel4`

#### `/Lights/Streetlight_001/blast1` — `blast`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=1024)]: `group` = "788-809 838-839" · `negate` = "off"

#### `/Lights/Streetlight_001/merge5` — `merge`
- inputs: 0 ← `subnet2`; 1 ← `blast1`

#### `/Lights/Streetlight_001/switch_res` — `switch`
- inputs: 0 ← `merge5`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Lights/Streetlight_001/fuse2` — `fuse::2.0`
- inputs: 0 ← `switch_res`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Lights/Streetlight_001/extrude1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.53046488761901855 0.13094604015350342 1 · `t` = 3.2275732755661011 1.2017168402671814 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Lights/Streetlight_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `extrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrude1 · `dist` = 0.025000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/Lights/Streetlight_001/delete4` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Lights/Streetlight_001/transform1` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `group` = extrude1 · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.92200000000000004 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Lights/Streetlight_001/StreetLightEmit` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Lights/Streetlight_001/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `StreetLightEmit`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/Lights/Streetlight_001/delete3` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Lights/Streetlight_001/subnet3` — `subnet`

#### `/Lights/Streetlight_001/merge1` — `merge`
- inputs: 0 ← `delete3`; 1 ← `subnet3`

#### `/Lights/Streetlight_001/StreetLightCase` — `groupcreate`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Lights/Streetlight_001/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `StreetLightCase`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Lights/Streetlight_001/merge4` — `merge`
- inputs: 0 ← `uvflatten1`; 1 ← `uvunwrap3`

#### `/Lights/Streetlight_001/grouprange1` — `grouprange`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/Lights/Streetlight_001/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Lights/Streetlight_001/ends1` — `ends`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/Lights/Streetlight_001/convert2` — `convert`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Lights/Streetlight_001/reverse2` — `reverse`
- inputs: 0 ← `convert2`
- parms: `group` = 1 · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Lights/Streetlight_001/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/Lights/Streetlight_001/merge6` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `uvunwrap2`

#### `/Lights/Streetlight_001/group1` — `groupcreate`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.49584527313709259 0.37418854236602783 1 · `t` = 0.2520773634314537 0.20507246255874634 0 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Lights/Streetlight_001/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Lights/Streetlight_001/fuse1` — `fuse`
- inputs: 0 ← `delete2`

#### `/Lights/Streetlight_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.0078426739200949669 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Lights/Streetlight_001/merge7` — `merge`
- inputs: 0 ← `merge6`; 1 ← `polyextrude1`

#### `/Lights/Streetlight_001/StreetLightArm` — `groupcreate`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Lights/Streetlight_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `StreetLightArm`
- parms [defaults: consensus(n=1061)]: `group1` = group1

#### `/Lights/Streetlight_001/OUT1` — `null`
- inputs: 0 ← `groupdelete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Lights/Streetlight_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=1061)]: `group1` = "extrude1 extrudeFront extrudeSide"

#### `/Lights/Streetlight_001/OUT2` — `null`
- inputs: 0 ← `groupdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Lights/Streetlight_001/subnet1` (6 nodes, context Sop)


#### `/Lights/Streetlight_001/subnet1/subnet2` — `subnet`

#### `/Lights/Streetlight_001/subnet1/edit4` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 321 · `grouptype` = "points" · `t` = -0.0035552978515625 0 0 · `s` = 1 1 1 · `p` = 3.48447585105896 1.2404173612594604 2.652362525168428e-07 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Lights/Streetlight_001/subnet1/fuse1` — `fuse`
- inputs: 0 ← `edit4`

#### `/Lights/Streetlight_001/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=160)]: `group` = "p253-12 p253-8"

#### `/Lights/Streetlight_001/subnet1/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=160)]: `group` = p293-320

#### `/Lights/Streetlight_001/subnet1/dissolve3` — `dissolve::2.0` [display, render]
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=160)]: `group` = p320-295

### Network `/Lights/Streetlight_001/subnet1/subnet2` (4 nodes, context Sop)


#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1` — `subnet`

#### `/Lights/Streetlight_001/subnet1/subnet2/fuse1` — `fuse`
- inputs: 0 ← `subnet1`

#### `/Lights/Streetlight_001/subnet1/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=160)]: `group` = "p257-258-262-305-303-301-299-297-295-293-291-289-287-285-283-281-279-277-275-273-271-269-267-265-261-256 p254-256"

#### `/Lights/Streetlight_001/subnet1/subnet2/edit2` — `edit` [display, render]
- inputs: 0 ← `dissolve1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 278-331 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.0500001907348633 1.276320219039917 0 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/Lights/Streetlight_001/subnet1/subnet2/subnet1` (29 nodes, context Sop)


#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,1.4,-0.2 0,1.4,0.2 0,1.6,0.2 0,1.6,-0.2 " · `close` = "on"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `curve2`
- parms [defaults: consensus(n=259)]: `group` = "2 3" · `grouptype` = "points" · `offset` = 0.14999999999999999 · `filletshape` = "chamfer" · `divisions` = 8 · `allowvertexsplits` = "on"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/transform3` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = 2.6000001430511475 -0.10000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.40000000000000002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.9015254974365234 1.3783931732177734 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = 1 · `dist` = 0.29999999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/knife1` — `knife`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/curve3` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "3.1483,1.5,0 3.1483,1.5,0.05 3.1483,1.49766,0.0851562 3.1483,1.49063,0.115625 3.1483,1.47891,0.141406 3.1483,1.4625,0.1625 3.1483,1.44141,0.178906 3.1483,1.41562,0.190625 3.1483,1.38516,0.197656 3.1483,1.35,0.2 3.1483,1.25679,0.2 3.1483,1.25679,0 " · `close` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `curve3`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/revolve1` — `revolve`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 3.3000001907348633 1.5000001192092896 0 · `dir` = 0 1 0 · `polys` = "off" · `imperfect` = "off" · `type` = "openarc" · `angle` = 0 180 · `divs` = 22 · `order` = 4 · `cap` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/convert2` — `convert`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/merge1` — `merge`
- inputs: 0 ← `knife1`; 1 ← `convert2`

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit4` — `edit`
- inputs: 0 ← `merge1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "20 41 44 47 268-289" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.0500001907348633 1.278393030166626 7.4505805969238281e-09 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = "20 41 44 47 268-289" · `negate` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "0 40" · `negate` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/fuse1` — `fuse`
- inputs: 0 ← `blast2`

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/blast3` — `blast`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1024)]: `group` = "19 40" · `negate` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/fuse2` — `fuse`
- inputs: 0 ← `blast3`

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = p1-3-7-8-9-6-12-11-10-2-60-5-14-15-16-13-19-18-17-4-0-39-59-272-271-270-269-268-267-266-265-264-263-262-261-260-259-258-257-256-255-254-253-252-40-20-1 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/fuse3` — `fuse`
- inputs: 0 ← `polyextrude3`

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit5` — `edit`
- inputs: 0 ← `fuse3`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 18-19 37 238-260 277-303" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.0500001907348633 1.2845165729522705 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = "0 18-19 37 238-260 277-303" · `dist` = -0.013627156615257263 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1024)]: `group` = 289-292 · `negate` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit6` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 288-289 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.4794063568115234 1.2667580842971802 1.4901161193847656e-08 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1024)]: `group` = 288-289 · `negate` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = 278-297 · `negate` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=2149)]: `group` = p257-254-309-259-260-264-307-305-303-301-299-297-295-293-291-289-287-285-283-281-279-277-275-273-271-269-267-263-257 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.029999999999999999 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "306e2 307e2 308e2 309e2 310e2 311e2 312e2 313e2 314e2 315e2 316e2 317e2 318e2 319e2 320e2 321e2 322e2 323e2 324e2 325e2 326e2 327e2 328e2 329e2 330e2 331e2 332e2 333e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Lights/Streetlight_001/subnet1/subnet2/subnet1/fuse4` — `fuse` [display, render]
- inputs: 0 ← `polyextrude6`

### Network `/Lights/Streetlight_001/subnet2` (16 nodes, context Sop)


#### `/Lights/Streetlight_001/subnet2/blast2` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = "788-809 838-839" · `negate` = "on"

#### `/Lights/Streetlight_001/subnet2/fuse1` — `fuse`
- inputs: 0 ← `blast2`

#### `/Lights/Streetlight_001/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Lights/Streetlight_001/subnet2/delete1` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Lights/Streetlight_001/subnet2/delete2` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Lights/Streetlight_001/subnet2/edit4` — `edit`
- inputs: 0 ← `delete2`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 23 · `grouptype` = "points" · `t` = -0.0054857730865478516 0 0 · `s` = 1 1 1 · `p` = 3.4788236618041992 1.2404173612594604 5.2507306236293516e-07 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Lights/Streetlight_001/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=157)]: `divisions` = 2 · `srcgroup` = p42-41-55 · `dstgroup` = "p40-39 p53-40"

#### `/Lights/Streetlight_001/subnet2/blast3` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = 36 · `grouptype` = "points" · `negate` = "off"

#### `/Lights/Streetlight_001/subnet2/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = 37 · `grouptype` = "points" · `negate` = "off"

#### `/Lights/Streetlight_001/subnet2/edit5` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 23 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 3.4698271751403809 1.2404173612594604 -0.024417154490947723 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Lights/Streetlight_001/subnet2/blast5` — `blast`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=1024)]: `group` = 23 · `negate` = "off"

#### `/Lights/Streetlight_001/subnet2/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = "10 22" · `negate` = "off"

#### `/Lights/Streetlight_001/subnet2/blast7` — `blast`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=1024)]: `group` = 10 · `negate` = "off"

#### `/Lights/Streetlight_001/subnet2/edit6` — `edit`
- inputs: 0 ← `blast7`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 21 · `grouptype` = "points" · `t` = -0.0013289451599121094 0 0 · `s` = 1 1 1 · `p` = 3.4590024948120117 1.2404173612594604 7.7486038208007812e-07 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Lights/Streetlight_001/subnet2/merge5` — `merge`
- inputs: 0 ← `polybridge1`; 1 ← `edit6`

#### `/Lights/Streetlight_001/subnet2/edit7` — `edit` [display, render]
- inputs: 0 ← `merge5`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 56 · `grouptype` = "points" · `t` = 0.0017645359039306641 0 0 · `s` = 1 1 1 · `p` = 3.4715733528137207 1.2404173612594604 1.4901161193847656e-08 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/Lights/Streetlight_001/subnet3` (8 nodes, context Sop)


#### `/Lights/Streetlight_001/subnet3/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.48510593838161892 0.74519676632351461 0.35167622235086332 · `t` = 2.5917630195617676 1.3219203948974609 0.1028950922191143 · `scale` = 0.089999999999999997 · `divrate` = 4 4 4

#### `/Lights/Streetlight_001/subnet3/edit3` — `edit`
- inputs: 0 ← `box1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = p7-4 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 2.5521788597106934 1.3410675525665283 0.1028950959444046 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Lights/Streetlight_001/subnet3/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=259)]: `group` = p7-4 · `grouptype` = "edges" · `offset` = 0.037999999999999999 · `filletshape` = "round" · `divisions` = 12 · `allowvertexsplits` = "on"

#### `/Lights/Streetlight_001/subnet3/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=259)]: `group` = p7-4 · `grouptype` = "edges" · `offset` = 0.040000000000000001 · `filletshape` = "round" · `divisions` = 8 · `allowvertexsplits` = "on"

#### `/Lights/Streetlight_001/subnet3/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=259)]: `group` = "p6-9-17-18-19-20-21-7-16-15-14-13-12-8-3-2-6 p10-5-1-0-11-27-28-29-30-31-4-26-25-24-23-22-10" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Lights/Streetlight_001/subnet3/switch_hr_lr_1` — `switch`
- inputs: 0 ← `polybevel3`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Lights/Streetlight_001/subnet3/copy1` — `copyxform`
- inputs: 0 ← `switch_hr_lr_1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 -0.10000000000000001 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Lights/Streetlight_001/subnet3/output0` — `output` [display, render]
- inputs: 0 ← `copy1`
- parms: `outputidx` = 0

### Network `/Transformers` (2 nodes, context Sop)


#### `/Transformers/Transformer_001` — `subnet`

#### `/Transformers/output0` — `output` [display, render]
- inputs: 0 ← `Transformer_001`
- parms: `outputidx` = 0

### Network `/Transformers/Transformer_001` (27 nodes, context Sop)

- dots: __dot1 ← polyextrude10 0 1; __dot2 ← polyextrude6 0 1

#### `/Transformers/Transformer_001/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.27400000000000002 · `height` = 1.5 · `cols` = 40

#### `/Transformers/Transformer_001/delete2` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Transformers/Transformer_001/delete7` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Transformers/Transformer_001/delete3` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Transformers/Transformer_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.029999999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/Transformers/Transformer_001/delete5` — `delete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Transformers/Transformer_001/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeSide · `dist` = 0.050000000000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on"

#### `/Transformers/Transformer_001/fuse5` — `fuse`
- inputs: 0 ← `polyextrude8`

#### `/Transformers/Transformer_001/polybevel7` — `polybevel::2.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.0050000000000000001 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/Transformers/Transformer_001/delete4` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Transformers/Transformer_001/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.050000000000000003 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `outputfrontseamgrp` = "on"

#### `/Transformers/Transformer_001/merge1` — `merge`
- inputs: 0 ← `delete7`; 1 ← `polybevel7`; 2 ← `polyextrude7`

#### `/Transformers/Transformer_001/polybevel6` — `polybevel::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=259)]: `group` = extrudeFrontSeam · `grouptype` = 4 · `offset` = 0.029999999999999999 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/Transformers/Transformer_001/merge5` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `polybevel6`

#### `/Transformers/Transformer_001/transform2` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = -0.022203445434570312 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Transformers/Transformer_001/divide2` — `divide`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Transformers/Transformer_001/seams1` — `groupcreate`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Transformers/Transformer_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `seams1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/Transformers/Transformer_001/normal3` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/Transformers/Transformer_001/delete6` — `delete`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Transformers/Transformer_001/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Transformers/Transformer_001/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.029999999999999999 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Transformers/Transformer_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Transformers/Transformer_001/color1` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `class` = 3 · `color` = 0.33300000429153442 0.33300000429153442 0.33300000429153442 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Transformers/Transformer_001/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Transformer_001

#### `/Transformers/Transformer_001/Transformer_001` — `groupcreate`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Transformers/Transformer_001/OUT` — `null` [display, render]
- inputs: 0 ← `Transformer_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
