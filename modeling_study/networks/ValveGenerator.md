# ValveGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Parts/AB.ValveGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/ValveGenerator_2.0/AB_8_8Sop_1ValveGenerator_8_82.0`
- operator: `AB::ValveGenerator::2.0` label "AB Valve Maker"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 40
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `ValveType` "Valve Type" ordinal · default `0` · menu: 0 `0` Wall Mounted

## Node type census

`polyextrude::2.0` 8, `xform` 4, `subnet` 3, `null` 3, `edit` 3, `knife` 2, `normal` 2, `output` 2, `tube` 1, `merge` 1, `boolean::2.0` 1, `blast` 1, `fuse` 1, `polybevel::2.0` 1, `divide` 1, `uvunwrap` 1, `uvlayout::3.0` 1, `attribdelete` 1, `object_merge` 1, `switch` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (5 nodes, context Sop)


#### `/CreateWallValves` — `subnet` [display, render]

#### `/WallValves` — `null`
- inputs: 0 ← `CreateWallValves`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WallValves

#### `/switch_ValveType` — `switch`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ValveType")`

#### `/output0` — `output`
- inputs: 0 ← `switch_ValveType`
- parms: `outputidx` = 0

### Network `/CreateWallValves` (2 nodes, context Sop)


#### `/CreateWallValves/WallValve_001` — `subnet`

#### `/CreateWallValves/WallValveOut_001` — `null` [display, render]
- inputs: 0 ← `WallValve_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateWallValves/WallValve_001` (8 nodes, context Sop)


#### `/CreateWallValves/WallValve_001/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 0.1 0.1 · `radscale` = 1 · `height` = 0.1 · `cols` = 24

#### `/CreateWallValves/WallValve_001/subnet1` — `subnet`
- inputs: 0 ← `tube1`

#### `/CreateWallValves/WallValve_001/normal1` — `normal`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateWallValves/WallValve_001/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/CreateWallValves/WallValve_001/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `packincavities` = "off" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `iterations` = 2 · `resolution` = "res3"

#### `/CreateWallValves/WallValve_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout2`
- parms: `dtldel` = "coverage numnonpacked xform"

#### `/CreateWallValves/WallValve_001/transform1` — `xform`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `addattrib` = "on"

#### `/CreateWallValves/WallValve_001/output1` — `output` [display, render]
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/CreateWallValves/WallValve_001/subnet1` (24 nodes, context Sop)


#### `/CreateWallValves/WallValve_001/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2149)]: `group` = 1 · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWallValves/WallValve_001/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.08205167204141617 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWallValves/WallValve_001/subnet1/transform1` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMIN` · `updatenmls` = "on"

#### `/CreateWallValves/WallValve_001/subnet1/null1` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWallValves/WallValve_001/subnet1/edit1` — `edit`
- inputs: 0 ← `null1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "prims" · `t` = 0 0 0.02500000037252903 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateWallValves/WallValve_001/subnet1/transform2` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 60 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 -0.15

#### `/CreateWallValves/WallValve_001/subnet1/transform3` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -60 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 -0.15

#### `/CreateWallValves/WallValve_001/subnet1/knife2` — `knife`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateWallValves/WallValve_001/subnet1/knife1` — `knife`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/CreateWallValves/WallValve_001/subnet1/merge1` — `merge`
- inputs: 0 ← `knife2`; 1 ← `edit1`; 2 ← `knife1`

#### `/CreateWallValves/WallValve_001/subnet1/boolean1` — `boolean::2.0`
- inputs: 0 ← `merge1`; 1 ← `merge1`
- parms [defaults: consensus(n=97)]: `booleanop` = "intersect" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateWallValves/WallValve_001/subnet1/blast1` — `blast`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=1024)]: `group` = "146-150 248-251" · `negate` = "off"

#### `/CreateWallValves/WallValve_001/subnet1/fuse1` — `fuse`
- inputs: 0 ← `blast1`

#### `/CreateWallValves/WallValve_001/subnet1/normal1` — `normal`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/CreateWallValves/WallValve_001/subnet1/edit2` — `edit`
- inputs: 0 ← `normal1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p192-191 p193-192 p194-193 p195-194 p196-195 p197-196 p198-197 p199-198 p200-199 p201-200 p202-201 p203-202 p204-203 p205-204 p206-205 p207-206 p208-207 p209-208 p210-209 p211-210 p212-211 p213-212 p190-213 p191-190" · `grouptype` = "edges" · `t` = 0 0 0.031043216586112976 · `s` = 1 1 1 · `p` = 0 0.10000000894069672 -0.25 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateWallValves/WallValve_001/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = "p192-191 p193-192 p194-193 p195-194 p196-195 p197-196 p198-197 p199-198 p200-199 p201-200 p202-201 p203-202 p204-203 p205-204 p206-205 p207-206 p208-207 p209-208 p210-209 p211-210 p212-211 p213-212 p190-213 p191-190" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.011980197314335033 0.016977687921818797 · `scale` = 1.1198019854124976 1.1198019854124976 1.1198019854124976 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWallValves/WallValve_001/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "243e2 244e2 245e2 246e2 247e2 248e2 249e2 250e2 251e2 252e2 253e2 254e2 255e2 256e2 257e2 258e2 259e2 260e2 261e2 262e2 263e2 264e2 265e2 266e2 " · `dist` = 0 · `inset` = 0 · `spinetype` = "curved" · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWallValves/WallValve_001/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "267e2 268e2 269e2 270e2 271e2 272e2 273e2 274e2 275e2 276e2 277e2 278e2 279e2 280e2 281e2 282e2 283e2 284e2 285e2 286e2 287e2 288e2 289e2 290e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWallValves/WallValve_001/subnet1/edit3` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = p338-339-340-341-342-343-344-345-346-347-348-349-350-351-352-353-354-355-356-357-334-335-336-337-338 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1.410421256489345 1.410421256489345 1.410421256489345 · `p` = 0 0.09999999403953552 -0.3278641700744629 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateWallValves/WallValve_001/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = p338-339-340-341-342-343-344-345-346-347-348-349-350-351-352-353-354-355-356-357-334-335-336-337-338 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 -0.02818167049971354 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWallValves/WallValve_001/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = "0 73 170" · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWallValves/WallValve_001/subnet1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = 336-338 · `dist` = -0.03812754154205322 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWallValves/WallValve_001/subnet1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=259)]: `group` = p290-291-292-293-294-295-296-297-298-299-300-301-302-303-304-305-306-307-308-309-286-287-288-289-290 · `grouptype` = "edges" · `offset` = 0.007 · `filletshape` = "chamfer" · `divisions` = 5 · `allowvertexsplits` = "on"

#### `/CreateWallValves/WallValve_001/subnet1/divide1` — `divide` [display, render]
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

## Code (wrangles, Python, multi-line strings) in full
