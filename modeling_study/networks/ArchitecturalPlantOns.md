# ArchitecturalPlantOns 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/PlantOns/AB.ArchitecturalPlantOns.2.0.hda`
- extracted: `C:/abtmp/mx/ArchitecturalPlantOns_2.0/AB_8_8Sop_1ArchitecturalPlantOns_8_82.0`
- operator: `AB::ArchitecturalPlantOns::2.0` label "AB Architectural"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 748
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `PlantOnStyle` "Plant On Style" ordinal · default `0` · menu: 0 `0` Classic, 1 `1` Rosettes, 2 `2` Art Deco, 3 `3` Fireplaces
- `ClassicalStyleSwitch` "Classical Style" integer · default `0` · range `0! 10`
- `DecoStyleSwitch` "Art Deco Style" integer · default `0` · range `0! 10`

## Node type census

`polyextrude::2.0` 101, `blast` 91, `edit` 77, `polysplit::2.0` 47, `xform` 42, `subnet` 33, `knife` 32, `groupcreate` 30, `merge` 26, `output` 19, `null` 18, `fuse` 18, `uvlayout::3.0` 15, `uvunwrap` 13, `normal` 13, `polybridge` 13, `attribdelete` 12, `uvflatten::3.0` 12, `reverse` 11, `color` 10, `curve` 8, `convert` 7, `mirror` 6, `polybevel::2.0` 6, `groupdelete` 6, `delete` 6, `copyxform` 6, `dissolve::2.0` 5, `grid` 5, `circle` 5, `polybevel::3.0` 5, `fuse::2.0` 5, `switch` 4, `revolve::2.0` 4, `uvtransform::2.0` 4, `uvlayout::2.0` 4, `polydoctor` 3, `file` 3, `object_merge` 3, `tube` 3, `resample` 3, `rop_geometry` 2, `sweep::2.0` 2, `refine` 2, `box` 2, `rop_alembic` 1, `attribwrangle` 1, `ray` 1, `texture` 1, `grouprange` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (11 nodes, context Sop)


#### `/ArtDecoPlantOns` — `subnet`

#### `/ClassicalPlantOns` — `subnet` [display, render]

#### `/Rosettes` — `subnet`

#### `/Fireplaces` — `subnet`

#### `/switch1` — `switch`
- inputs: 0 ← `ClassicalPlantOns`; 1 ← `Rosettes`; 2 ← `ArtDecoPlantOns`; 3 ← `Fireplaces`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../PlantOnStyle")`

#### `/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/GT_plant_on_001` — `subnet`

#### `/GT_PO_001` — `null`
- inputs: 0 ← `GT_plant_on_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/subnet1` — `subnet`
- extra files (locked/stashed data?): subnet1.data

#### `/WoodPaneling_001` — `subnet`

#### `/WoodPanelingOut_001` — `null`
- inputs: 0 ← `WoodPaneling_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDecoPlantOns` (8 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_001` — `subnet`

#### `/ArtDecoPlantOns/AD_PO_001` — `null`
- inputs: 0 ← `ad_plant_on_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002` — `subnet` [display, render]

#### `/ArtDecoPlantOns/AD_PO_002` — `null`
- inputs: 0 ← `ad_plant_on_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDecoPlantOns/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../AD_PO_001

#### `/ArtDecoPlantOns/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../AD_PO_002

#### `/ArtDecoPlantOns/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../DecoStyleSwitch")`

#### `/ArtDecoPlantOns/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/ArtDecoPlantOns/ad_plant_on_001` (16 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4` — `subnet`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet2` — `subnet`
- inputs: 0 ← `subnet4`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3` — `subnet`
- inputs: 0 ← `subnet2`

#### `/ArtDecoPlantOns/ad_plant_on_001/HR_OUT` — `null`
- inputs: 0 ← `subnet3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet5` — `subnet`
- inputs: 0 ← `subnet2`

#### `/ArtDecoPlantOns/ad_plant_on_001/MR_OUT` — `null`
- inputs: 0 ← `subnet5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1` — `subnet`
- inputs: 0 ← `subnet4`

#### `/ArtDecoPlantOns/ad_plant_on_001/LR_OUT` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/switch_Resolutions` — `switch`
- inputs: 0 ← `HR_OUT`; 1 ← `MR_OUT`; 2 ← `LR_OUT`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ArtDecoPlantOns/ad_plant_on_001/reverse1` — `reverse`
- inputs: 0 ← `switch_Resolutions`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ArtDecoPlantOns/ad_plant_on_001/transform1` — `xform`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `addattrib` = "on"

#### `/ArtDecoPlantOns/ad_plant_on_001/normal1` — `normal`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/ArtDecoPlantOns/ad_plant_on_001/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/ArtDecoPlantOns/ad_plant_on_001/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `packincavities` = "off" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `iterations` = 2 · `resolution` = "res3"

#### `/ArtDecoPlantOns/ad_plant_on_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout2`
- parms: `dtldel` = "coverage numnonpacked xform"

#### `/ArtDecoPlantOns/ad_plant_on_001/output1` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 1

### Network `/ArtDecoPlantOns/ad_plant_on_001/subnet4` (20 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "5,6,0 4.6,6,0 4.6,5.3,0 5,5.1,0 5.4,5.4,0 5.4,6,0 4.6,6,0 " · `close` = "on"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = p2-3-4 · `dist` = 0 · `inset` = 0 · `divs` = 4 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.49755191802978516 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/knife1` — `knife`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.700000286102295 5.3012237548828125 0 · `dir` = 1 -6.123234262925839e-17 0

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.800000190734863 5.300000190734863 0 · `dir` = 1 -6.123234262925839e-17 0

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 4.900000095367432 5.300000190734863 0 · `dir` = 1 -6.123234262925839e-17 0

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 5 5.300000190734863 0 · `dir` = 1 -6.123234262925839e-17 0

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/group6` — `groupcreate`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1.0629615783691406 1.6768155097961426 3.700000047683716 · `t` = 5.607527732849121 5.259455919265747 -1.350000023841858 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/delete2` — `delete`
- inputs: 0 ← `group6`
- parms [defaults: consensus(n=3347)]: `group` = group6 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/blast5` — `blast`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1024)]: `group` = "8-10 15-16 22" · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=2149)]: `group` = "0-5 7-8 10-12 14-16" · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "3-6 8-16" · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = "25-27 29-36" · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = "46-47 49-52 54-55" · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/group7` — `groupcreate`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1.1678729057312012 1.6768155097961426 3.700000047683716 · `t` = 5.555072069168091 5.259455919265747 -1.350000023841858 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/delete3` — `delete`
- inputs: 0 ← `group7`
- parms [defaults: consensus(n=3347)]: `group` = group7 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/fuse1` — `fuse`
- inputs: 0 ← `delete3`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/mirror1` — `mirror`
- inputs: 0 ← `fuse1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 5 6 0.07999999821186066 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/fuse2` — `fuse`
- inputs: 0 ← `mirror1`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet4/transform1` — `xform` [display, render]
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMIN` · `updatenmls` = "on"

### Network `/ArtDecoPlantOns/ad_plant_on_001/subnet2` (6 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_001/subnet2/knife5` — `knife`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0.6000000238418579 0 · `dir` = 0 1 0

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=2149)]: `group` = "54 139 141 147 149-150" · `dist` = 0.04 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet2/blast1` — `blast`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1024)]: `group` = "48 66 115 121 124 134 163-165" · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet2/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "1 14-15 18 30-31 35 46-47 54 64 66-67 79-80 83-84 95-96 100-101 111-112 119 128" · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=157)]: `divisions` = 3 · `srcgroup` = "p13-10 p27-13 p41-27 p55-41 p128-55 p139-128" · `dstgroup` = p75-87-98-109-121-138-149

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet2/fuse3` — `fuse` [display, render]
- inputs: 0 ← `polybridge1`

### Network `/ArtDecoPlantOns/ad_plant_on_001/subnet3` (31 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/bev` — `groupcreate`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `domaxedgeangle` = "on" · `maxedgeangle` = 90

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/polydoctor1` — `polydoctor`
- inputs: 0 ← `bev`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "off" · `deletesmallmanifolds` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polydoctor1`
- parms [defaults: consensus(n=259)]: `group` = bev · `grouptype` = "edges" · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 6 · `allowvertexsplits` = "on"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/transform1` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = -1.4890717267990112 0.75 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -1.4997286796569824 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/ad_po_HR_001_01` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/ad_po_HR_001_02` — `groupcreate`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/merge1` — `merge`
- inputs: 0 ← `ad_po_HR_001_01`; 1 ← `ad_po_HR_001_02`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/transform3` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = -0.5 0.75 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 -1.4997286796569824 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/ad_po_HR_001_03` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/ad_po_HR_001_04` — `groupcreate`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/merge2` — `merge`
- inputs: 0 ← `ad_po_HR_001_03`; 1 ← `ad_po_HR_001_04`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/transform5` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = 0.5 0.75 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/transform6` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 -1.4997286796569824 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/ad_po_HR_001_05` — `groupcreate`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/ad_po_HR_001_06` — `groupcreate`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/merge3` — `merge`
- inputs: 0 ← `ad_po_HR_001_05`; 1 ← `ad_po_HR_001_06`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/merge4` — `merge`
- inputs: 0 ← `merge1`; 1 ← `merge2`; 2 ← `merge3`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/reverse1` — `reverse`
- inputs: 0 ← `merge4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `ptdel` = "modified_pt valid_pt" · `primdel` = "repaired_poly valid_poly" · `dtldel` = "coverage numnonpacked"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/groupdelete1` — `groupdelete` [template]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = bev

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/AD_PO_001_HR` — `rop_geometry`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=13)]: `execute` = 0 · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `soppath` = ../groupdelete1 · `sopoutput` = $JOB/bgeo/arch/plant_ons/ad/ad_po_001/$OS.bgeo.sc · `xformtype` = "none" · `mkpath` = "on" · `initsim` = "off" · `alfprogress` = "off" · `reportnetwork` = "off" · `saveretry` = 0 · `savebackground` = "on" · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostwrite` = "on" · `postwrite` = "" · `lpostwrite` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/file1` — `file`
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/arch/plant_ons/ad/ad_po_001/AD_PO_001_HR.bgeo.sc · `index` = ƒ`$FF-1`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/AD_PO_001_HR_KNALD` — `rop_geometry`
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=13)]: `execute` = 0 · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `soppath` = ../file1 · `sopoutput` = $JOB/bgeo/arch/plant_ons/ad/ad_po_001/$OS.obj · `xformtype` = "none" · `mkpath` = "on" · `initsim` = "off" · `alfprogress` = "off" · `reportnetwork` = "off" · `saveretry` = 0 · `savebackground` = "on" · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostwrite` = "on" · `postwrite` = "" · `lpostwrite` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/AD_PO_001_HR_MARI` — `rop_alembic`
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=7)]: `execute` = 0 · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `filename` = $JOB/bgeo/arch/plant_ons/ad/ad_po_001/$OS.abc · `format` = "default" · `mkpath` = "on" · `render_full_range` = "on" · `initsim` = "off" · `use_sop_path` = "off" · `sop_path` = "" · `subdgroup` = "" · `build_from_path` = "off" · `path_attrib` = path · `root` = /obj · `objects` = * · `collapse` = "off" · `save_hidden` = "on" · `displaysop` = "off" · `partition_mode` = "no" · `partition_attribute` = "" · `camera_suffix` = Camera · `full_bounds` = "off" · `packed_transform` = "deform" · `use_instancing` = "on" · `shape_nodes` = "on" · `save_attributes` = "on" · `outputindexedarrays` = "on" · `pointAttributes` = * · `vertexAttributes` = * · `primitiveAttributes` = * · `detailAttributes` = * · `prim_to_detail_pattern` = "" · `force_prim_to_detail` = "off" · `arrayAttributes` = "" · `uvAttributes` = "" · `facesets` = "nonempty" · `uselayering` = "off" · `fullancestor` = "on" · `numnodes` = 0 · `numvizs` = 0 · `numattrs` = 0 · `numfacesets` = 0 · `numuserprops` = 0 · `motionBlur` = "off" · `samples` = 2 · `shutter` = 0 1 · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript
- spare parms: `execute`, `renderdialog`, `trange`, `f`, `take`, `filename`, `format`, `mkpath`, `render_full_range`, `initsim`, `use_sop_path`, `sop_path`, `subdgroup`, `build_from_path`, `path_attrib`, `root`, `objects`, `collapse`, `save_hidden`, `displaysop`, `partition_mode`, `partition_attribute`, `full_bounds`, `packed_transform`, `use_instancing`, `shape_nodes`, `save_attributes`, `pointAttributes`, `vertexAttributes`, `primitiveAttributes`, `detailAttributes`, `prim_to_detail_pattern`, `force_prim_to_detail`, `uvAttributes`, `facesets`, `motionBlur`, `samples`, `shutter`, `tprerender`, `prerender`, `lprerender`, `tpreframe`, `preframe`, `lpreframe`, `tpostframe`, `postframe`, `lpostframe`, `tpostrender`, `postrender`, `lpostrender`, `arrayAttributes`, `uselayering`, `fullancestor`, `numnodes`, `nodepath#`, `picknodepath#`, `noderule#`, `numvizs`, `vizpath#`, `pickvizpath#`, `vizrule#`, `numattrs`, `attrpath#`, `pickattrpath#`, `attrpattern#`, `attrrule#`, `numfacesets`, `facesetpath#`, `pickfacesetpath#`, `facesetpattern#`, `facesetrule#`, `numuserprops`, `userproppath#`, `pickuserproppath#`, `userproppattern#`, `userproprule#`, `executebackground`, `camera_suffix`, `outputindexedarrays`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/delete1` — `delete` [display, render]
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=3347)]: `group` = ad_po_HR_001_0`opdigits(".")` · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet3/transform7` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

### Network `/ArtDecoPlantOns/ad_plant_on_001/subnet5` (6 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_001/subnet5/null1` — `null` [display, render]
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet5/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet5/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet5/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet5/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `ptdel` = "modified_pt valid_pt" · `primdel` = "repaired_poly valid_poly" · `dtldel` = "coverage numnonpacked"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet5/OUT` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/ArtDecoPlantOns/ad_plant_on_001/subnet1` (8 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/MR_OUT2` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1` — `subnet`
- inputs: 0 ← `MR_OUT2`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/reverse1` — `reverse`
- inputs: 0 ← `subnet1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `ptdel` = "modified_pt valid_pt" · `primdel` = "repaired_poly valid_poly" · `dtldel` = "coverage numnonpacked"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1` (14 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/fuse4` — `fuse`
- inputs: 0 ← `(0)`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=160)]: `group` = p2-22-37-52-67-68-72-61-62-123-132-128-127-115-103-91-75

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/edit2` — `edit`
- inputs: 0 ← `dissolve1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "2-4 12-13 17-19 27 32-34 41 43-45 50-51 53-56 64-65 68-71 78-79 84-86 93 95-97 103-106 111-114 119" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0.28658246994018555 0.03999999910593033 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/blast3` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = "2-4 12-13 17-19 27 32-34 41 43-45 50-51 53-56 64-65 68-71 78-79 84-86 93 95-97 103-106 111-114 119" · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/edit3` — `edit`
- inputs: 0 ← `blast3`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1 11 18 22 28-29" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -0.04999995231628418 0.6987762451171875 0.03999999910593033 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/blast4` — `blast`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=1024)]: `group` = "1 11 18 22 28-29" · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/blast6` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = "47 53-54 59" · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/edit4` — `edit`
- inputs: 0 ← `blast6`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "28-55 60-63" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0.20000004768371582 2.384185791015625e-7 0.03999999910593033 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/blast7` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = "28-55 60-63" · `negate` = "on"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/fuse5` — `fuse`
- inputs: 0 ← `blast7`

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/polydoctor2` — `polydoctor`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `nonmanifoldpt` = "repair" · `fixwindings` = "on" · `deletesmallmanifolds` = "on"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polydoctor2`
- parms [defaults: consensus(n=2149)]: `group` = "p27-7 p29-27-18" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.07999999821186066 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/mirror2` — `mirror`
- inputs: 0 ← `polyextrude9`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDecoPlantOns/ad_plant_on_001/subnet1/subnet1/fuse6` — `fuse` [display, render]
- inputs: 0 ← `mirror2`

### Network `/ArtDecoPlantOns/ad_plant_on_002` (5 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2` — `subnet`

#### `/ArtDecoPlantOns/ad_plant_on_002/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/ArtDecoPlantOns/ad_plant_on_002/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/ArtDecoPlantOns/ad_plant_on_002/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `ptdel` = "modified_pt valid_pt" · `primdel` = "repaired_poly valid_poly" · `dtldel` = "coverage numnonpacked"

#### `/ArtDecoPlantOns/ad_plant_on_002/transform1` — `xform` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

### Network `/ArtDecoPlantOns/ad_plant_on_002/subnet2` (1 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1` — `subnet` [display, render]

### Network `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1` (12 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2` — `subnet`

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/mirror1` — `mirror`
- inputs: 0 ← `subnet2`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 6.375000476837158 0 -0.4250435531139374 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/fuse1` — `fuse`
- inputs: 0 ← `mirror1`

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1024)]: `group` = "788 1818" · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/fuse2` — `fuse`
- inputs: 0 ← `blast1`

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=160)]: `group` = p6-237-261-5-262-238-4-38-39-40-41-42-0-232-256-1-249-225-224-248-2-241-217-3

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=744)]: `splitloc` = 2025e2:0.944366 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 2025e2:0.073348 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=1024)]: `group` = 2034 · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/blast3` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `grouptype` = "points" · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p67-45-1059-1081 · `dstgroup` = "p2029-877 p2040-2029 p1891-2040"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/fuse3` — `fuse` [display, render]
- inputs: 0 ← `polybridge1`

### Network `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2` (97 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1` — `subnet`

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit2` — `edit`
- inputs: 0 ← `subnet1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "113-124 134 140 146 155 161" · `grouptype` = "points" · `t` = 0.025 0 0 · `s` = 1 1 1 · `p` = 7.225000381469727 0.6499999761581421 -0.512499988079071 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/normal1` — `normal`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/blast1` — `blast`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1024)]: `group` = "65 83 157 175" · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = "6 13 20 27 34 36 96 103 110 117 124 126" · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/fuse1` — `fuse`
- inputs: 0 ← `blast2`

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polydoctor1` — `polydoctor`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `glosmalledge` = "repair" · `locsmalledge` = "repair" · `locedgethres` = 0.001 · `disconnectpt` = "repair" · `fixwindings` = "on" · `deletesmallmanifolds` = "on"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polydoctor1`
- parms [defaults: consensus(n=2149)]: `group` = "4 10 16 22 28 31 88 94 100 106 112 115" · `dist` = 0.026 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit1` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 156-167 · `grouptype` = "prims" · `t` = 0 0 0.02478751540184021 · `s` = 1 1 1 · `p` = 6.375 0.6499999761581421 -0.47478753328323364 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=259)]: `group` = "p203-204-205-206-207-208-209 p192-191-194-196-198-200-202" · `grouptype` = "edges" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 6 · `allowvertexsplits` = "on"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit3` — `edit`
- inputs: 0 ← `polybevel1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 168 · `grouptype` = "points" · `t` = 0 0 -0.0012634098529815674 · `s` = 1 1 1 · `p` = 5.624999523162842 1.2999999523162842 -0.4237366318702698 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/fuse3` — `fuse`
- inputs: 0 ← `edit3`

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/blast3` — `blast`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1024)]: `group` = 106-129 · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/blast4` — `blast`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1024)]: `group` = 106-129 · `negate` = "on"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=259)]: `group` = "p21-22-23-24-25-26-27 p14-15-16-17-18-19-20 p7-8-9-10-11-12-13" · `grouptype` = "edges" · `offset` = 0.007 · `filletshape` = "round" · `divisions` = 5 · `allowvertexsplits` = "on"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/merge1` — `merge`
- inputs: 0 ← `blast3`; 1 ← `polybevel2`

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit4` — `edit`
- inputs: 0 ← `merge1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "61 163-265" · `grouptype` = "points" · `t` = 0 0 0.0015884339809417725 · `s` = 1 1 1 · `p` = 6.375 0.6500000357627869 -0.4515884518623352 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/fuse2` — `fuse`
- inputs: 0 ← `edit4`

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit5` — `edit`
- inputs: 0 ← `fuse2`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "74-79 142-146" · `grouptype` = "points" · `t` = 0 0 4.357099533081055e-5 · `s` = 1 1 0 · `p` = 6.375092506408691 1.2999999523162842 -0.6000435948371887 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=259)]: `group` = "p73-72-71-70-69-138-139-140 p68-67-66-65-64-134-135-136-137 p152-149-150-151-86-85-84-83-87 p140-141" · `grouptype` = "edges" · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 6 · `allowvertexsplits` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/fuse4` — `fuse`
- inputs: 0 ← `polybevel3`

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit6` — `edit`
- inputs: 0 ← `fuse4`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p115-116 p122-116 p115-122 p118-117 p118-110 p115-118 p113-105 p112-113 p110-113 p111-110 p111-117 p116-117 p106-112 p111-112 p107-108 p106-105 p108-100 p105-108 p101-107 p106-107 p95-102-103 p101-102 p101-100 p97-92 p96-97 p94-97 p95-94 p103-94 p100-103 p93-96 p95-96 p92-93" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 6.024940013885498 0.650153636932373 -0.5492587089538574 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/blast5` — `blast`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1024)]: `group` = "58-86 89 282-287" · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/blast6` — `blast`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1024)]: `group` = "58-86 89 282-287" · `negate` = "on"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit7` — `edit`
- inputs: 0 ← `blast6`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "6-7 12 17 22 27 29 31-39" · `grouptype` = "points" · `t` = 0 0 0.0034999847412109375 · `s` = 1 1 0 · `p` = 6.024999618530273 0.6499999761581421 -0.5034999847412109 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/fuse5` — `fuse`
- inputs: 0 ← `edit7`

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/group1` — `groupcreate`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 10.8 · `domaxedgeangle` = "on" · `maxedgeangle` = 120

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=259)]: `group` = group1 · `grouptype` = "edges" · `offset` = 0.006 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit8` — `edit`
- inputs: 0 ← `polybevel5`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p54-27 p7-77 p12-7 p17-12 p22-17 p27-22" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 6.324999809265137 0.6499999761581421 -0.5069785118103027 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=2149)]: `group` = "p54-27 p7-77 p12-7 p17-12 p22-17 p27-22" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.004364609718322754 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/merge2` — `merge`
- inputs: 0 ← `blast5`; 1 ← `polyextrude2`

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/fuse6` — `fuse`
- inputs: 0 ← `merge2`

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=744)]: `splitloc` = 358e0:0.401599 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 896e2:0.760035 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 902e2:0.668505 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 908e2:0.528691 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = 61e1:0.710511 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = 923e0:0.331837 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit9` — `edit`
- inputs: 0 ← `polysplit6`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = 961 · `grouptype` = "points" · `t` = -0.0003094673156738281 0 0.009531110525131226 · `s` = 1 1 1 · `p` = 5.624999523162842 0.05000000074505806 -0.46447446942329407 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `edit9`
- parms [defaults: consensus(n=744)]: `splitloc` = 923e2:0.843599 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit10` — `edit`
- inputs: 0 ← `polysplit7`
- extra files (locked/stashed data?): edit10.gdelta
- parms [defaults: consensus(n=786)]: `group` = 104 · `grouptype` = "points" · `t` = -0.0014443397521972656 -0.0014757998287677765 -4.7713518142700195e-5 · `s` = 1 1 1 · `p` = 5.624999523162842 0.05000000074505806 -0.4500000476837158 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `edit10`
- parms [defaults: consensus(n=744)]: `splitloc` = 394e3:0.951946 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = 925e0:0.342807 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit11` — `edit`
- inputs: 0 ← `polysplit9`
- extra files (locked/stashed data?): edit11.gdelta
- parms [defaults: consensus(n=786)]: `group` = "274-275 351-354" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5.721499919891357 0.04999999701976776 -0.5034999847412109 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `edit11`
- parms [defaults: consensus(n=744)]: `splitloc` = 922e1:0.950409 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = 932e2:0.978578 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = 932e0:0.423641 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit12` — `edit`
- inputs: 0 ← `polysplit12`
- extra files (locked/stashed data?): edit12.gdelta
- parms [defaults: consensus(n=786)]: `group` = 100 · `grouptype` = "points" · `t` = -0.0011582374572753906 0 -0.0031006932258605957 · `s` = 1 1 1 · `p` = 5.724999904632568 0.05000000074505806 -0.5 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `edit12`
- parms [defaults: consensus(n=744)]: `splitloc` = 934e2:0.074271 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit13` — `edit`
- inputs: 0 ← `polysplit13`
- extra files (locked/stashed data?): edit13.gdelta
- parms [defaults: consensus(n=786)]: `group` = "123 127 403 418 457 472 968 970-975 977-981" · `grouptype` = "points" · `t` = -0.001476287841796875 0 0 · `s` = 1 1 1 · `p` = 5.621235370635986 0.024999994784593582 -0.4270435571670532 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `edit13`
- parms [defaults: consensus(n=744)]: `splitloc` = 964e2:0.685970 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=744)]: `splitloc` = 974e2:0.608693 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit14` — `edit`
- inputs: 0 ← `polysplit15`
- extra files (locked/stashed data?): edit14.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p416-122 p129-405-459-125-470-416" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 6.32792854309082 0.024999991059303284 -0.440569669008255 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `edit14`
- parms [defaults: consensus(n=160)]: `group` = "p416-122 p129-405-459-125-470-416"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/blast7` — `blast`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=1024)]: `group` = "0-57 96-137 144-145 154-159 268-275 292-307 324-367" · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit15` — `edit`
- inputs: 0 ← `blast7`
- extra files (locked/stashed data?): edit15.gdelta
- parms [defaults: consensus(n=786)]: `group` = p294-10-58-72-73-52-79-78-61-46 · `grouptype` = "edges" · `t` = 0 -0.006462693214416504 0 · `s` = 1 1 1 · `p` = 6.349999904632568 0.2499999701976776 -0.4784892797470093 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit16` — `polysplit::2.0`
- inputs: 0 ← `edit15`
- parms [defaults: consensus(n=744)]: `splitloc` = 692e3:0.546029 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit16` — `edit`
- inputs: 0 ← `polysplit16`
- extra files (locked/stashed data?): edit16.gdelta
- parms [defaults: consensus(n=786)]: `group` = 19 · `grouptype` = "points" · `t` = 0 0 0.006999999284744263 · `s` = 1 1 1 · `p` = 5.624999523162842 0.05000000074505806 -0.5 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit17` — `polysplit::2.0`
- inputs: 0 ← `edit16`
- parms [defaults: consensus(n=744)]: `splitloc` = 778e1:0.102064 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit18` — `polysplit::2.0`
- inputs: 0 ← `polysplit17`
- parms [defaults: consensus(n=744)]: `splitloc` = 828e2:0.543682 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/blast8` — `blast`
- inputs: 0 ← `polysplit18`
- parms [defaults: consensus(n=1024)]: `group` = 840-841 · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit17` — `edit`
- inputs: 0 ← `blast8`
- extra files (locked/stashed data?): edit17.gdelta
- parms [defaults: consensus(n=786)]: `group` = p875-884-851 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5.627938747406006 0.05000000074505806 -0.49657273292541504 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `edit17`
- parms [defaults: consensus(n=2149)]: `group` = p875-884-851 · `dist` = 0.0010485707316547632 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit18` — `edit`
- inputs: 0 ← `polyextrude3`
- extra files (locked/stashed data?): edit18.gdelta
- parms [defaults: consensus(n=786)]: `group` = 885 · `grouptype` = "points" · `t` = -0.0005822181701660156 0 0.001111537218093872 · `s` = 1 1 1 · `p` = 5.626884937286377 0.05000000074505806 -0.49817925691604614 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit19` — `polysplit::2.0`
- inputs: 0 ← `edit18`
- parms [defaults: consensus(n=744)]: `splitloc` = 46e2:0.933754 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit20` — `polysplit::2.0`
- inputs: 0 ← `polysplit19`
- parms [defaults: consensus(n=744)]: `splitloc` = 837e2:0.958340 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit19` — `edit`
- inputs: 0 ← `polysplit20`
- extra files (locked/stashed data?): edit19.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p219-218 p140-219" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5.724348068237305 0.04999999701976776 -0.504966139793396 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `edit19`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p219-218 p140-219" · `dstgroup` = p9-862-292

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit20` — `edit`
- inputs: 0 ← `polybridge1`
- extra files (locked/stashed data?): edit20.gdelta
- parms [defaults: consensus(n=786)]: `group` = p145-229-228-206-207-134-131-201-200-178-179-120-117-173-172-150-151-106-99 · `grouptype` = "edges" · `t` = 0 -0.005955338478088379 0 · `s` = 1 1 1 · `p` = 5.612592697143555 1.0613927841186523 -0.47850003838539124 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit21` — `polysplit::2.0`
- inputs: 0 ← `edit20`
- parms [defaults: consensus(n=744)]: `splitloc` = 176e0:0.055969 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit22` — `polysplit::2.0`
- inputs: 0 ← `polysplit21`
- parms [defaults: consensus(n=744)]: `splitloc` = 847e2:0.712792 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit23` — `polysplit::2.0`
- inputs: 0 ← `polysplit22`
- parms [defaults: consensus(n=744)]: `splitloc` = 858e2:0.588721 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit24` — `polysplit::2.0`
- inputs: 0 ← `polysplit23`
- parms [defaults: consensus(n=744)]: `splitloc` = 869e2:0.437747 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit21` — `edit`
- inputs: 0 ← `polysplit24`
- extra files (locked/stashed data?): edit21.gdelta
- parms [defaults: consensus(n=786)]: `group` = 19 · `grouptype` = "points" · `t` = -0.000308990478515625 0 -0.0049433112144470215 · `s` = 1 1 1 · `p` = 5.624999523162842 1.25 -0.4500000476837158 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit25` — `polysplit::2.0`
- inputs: 0 ← `edit21`
- parms [defaults: consensus(n=744)]: `splitloc` = 0e1:0.939131 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit26` — `polysplit::2.0`
- inputs: 0 ← `polysplit25`
- parms [defaults: consensus(n=744)]: `splitloc` = 172e0:0.698463 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit27` — `polysplit::2.0`
- inputs: 0 ← `polysplit26`
- parms [defaults: consensus(n=744)]: `splitloc` = 894e0:0.320426 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit28` — `polysplit::2.0`
- inputs: 0 ← `polysplit27`
- parms [defaults: consensus(n=744)]: `splitloc` = 905e0:0.526018 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit22` — `edit`
- inputs: 0 ← `polysplit28`
- extra files (locked/stashed data?): edit22.gdelta
- parms [defaults: consensus(n=786)]: `group` = p16-950-24-247-275-26-270-242-237-265-30-260-232-34 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5.725008010864258 1.274999976158142 -0.5118683576583862 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `edit22`
- parms [defaults: consensus(n=160)]: `group` = p16-950-24-247-275-26-270-242-237-265-30-260-232-34

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit29` — `polysplit::2.0`
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=744)]: `splitloc` = 921e1:0.133186 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit30` — `polysplit::2.0`
- inputs: 0 ← `polysplit29`
- parms [defaults: consensus(n=744)]: `splitloc` = 934e0:0.003206 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit31` — `polysplit::2.0`
- inputs: 0 ← `polysplit30`
- parms [defaults: consensus(n=744)]: `splitloc` = 947e0:0.003125 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit32` — `polysplit::2.0`
- inputs: 0 ← `polysplit31`
- parms [defaults: consensus(n=744)]: `splitloc` = 960e0:0.002800 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit23` — `edit`
- inputs: 0 ← `polysplit32`
- extra files (locked/stashed data?): edit23.gdelta
- parms [defaults: consensus(n=786)]: `group` = 937 · `grouptype` = "points" · `t` = 0.0002903938293457031 0 0.0006858706474304199 · `s` = 1 1 1 · `p` = 5.624709129333496 1.25 -0.4576859176158905 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polybridge2` — `polybridge`
- inputs: 0 ← `edit23`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p302-854-15 · `dstgroup` = "p199-127 p197-199"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/blast9` — `blast`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=1024)]: `group` = 805 · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit33` — `polysplit::2.0`
- inputs: 0 ← `blast9`
- parms [defaults: consensus(n=744)]: `splitloc` = 972e3:0.922740 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit24` — `edit`
- inputs: 0 ← `polysplit33`
- extra files (locked/stashed data?): edit24.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1035 · `grouptype` = "points" · `t` = -0.0005574226379394531 0 -0.00011792778968811035 · `s` = 1 1 1 · `p` = 6.325557231903076 1.25 -0.47012004256248474 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit34` — `polysplit::2.0`
- inputs: 0 ← `edit24`
- parms [defaults: consensus(n=744)]: `splitloc` = 139e2:0.136195 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit25` — `edit`
- inputs: 0 ← `polysplit34`
- extra files (locked/stashed data?): edit25.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1042 · `grouptype` = "points" · `t` = 0 0 0.004903018474578857 · `s` = 1 1 1 · `p` = 5.624999523162842 0.05000000074505806 -0.46190306544303894 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit35` — `polysplit::2.0`
- inputs: 0 ← `edit25`
- parms [defaults: consensus(n=744)]: `splitloc` = 971e3:0.923167 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit36` — `polysplit::2.0`
- inputs: 0 ← `polysplit35`
- parms [defaults: consensus(n=744)]: `splitloc` = 975e0:0.262548 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit37` — `polysplit::2.0`
- inputs: 0 ← `polysplit36`
- parms [defaults: consensus(n=744)]: `splitloc` = 989e0:0.462792 · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polysplit38` — `polysplit::2.0`
- inputs: 0 ← `polysplit37`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "quadcut"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/edit26` — `edit`
- inputs: 0 ← `polysplit38`
- extra files (locked/stashed data?): edit26.gdelta
- parms [defaults: consensus(n=786)]: `group` = p16-1034 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5.6256513595581055 1.25 -0.4794853925704956 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/polybridge3` — `polybridge` [display, render]
- inputs: 0 ← `edit26`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p16-1034 · `dstgroup` = p113-171

### Network `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1` (34 nodes, context Sop)


#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1.75 1.400000050663948 · `t` = 6.375 0.5000000223517418 -0.5250000357627869 · `r` = 0 0 0 · `rows` = 8 · `cols` = 4

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `grid3`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 3-4 7-8 11-12 15-16 19-20 23-24 27-28 31" · `grouptype` = "points" · `t` = 0 0.21139287948608398 0 · `s` = 1 1 1 · `p` = 6.375 0.625 -0.5250000357627869 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/knife1` — `knife`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 6.375 1.2000000476837158 -0.5250000357627869 · `dir` = 0 1 0

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 6.375 0 -0.5250000357627869 · `dir` = 0 1 0

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `knife2`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 2 6 10 14 18 26-27 30" · `grouptype` = "points" · `t` = 0.15603017807006836 0 0 · `s` = 1 1 1 · `p` = 5.593969821929932 0.6000000238418579 -0.5250000357627869 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = 3 · `dist` = 0.04865241050720215 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1024)]: `group` = 20 · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/edit4` — `edit`
- inputs: 0 ← `blast1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 2 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 6.375 0.09999999403953552 -0.5250000357627869 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = -0.022386133670806885 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1024)]: `group` = 0-16 · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = "1-5 7-9" · `negate` = "on"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/transform6` — `xform`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 6.349999904632568 0 -0.50261390209198

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=1024)]: `group` = 6 · `negate` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/copy1` — `copyxform`
- inputs: 0 ← `blast5`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 5 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0.2 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=2149)]: `group` = p6-7 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.22714459151029587 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/edit5` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = p61-60-68-69-59 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 6.675000190734863 1.105696439743042 -0.513806939125061 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = p61-60-68-69-59 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.23473644256591797 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/edit6` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p58-61 p44-47 p30-33 p16-19 p2-5 p7-70" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 7 0.6000000238418579 -0.5250000357627869 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=2149)]: `group` = "p58-61 p44-47 p30-33 p16-19 p2-5 p7-70" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.025000035762786865 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = "40e2 41e2 42e2 43e2 44e2 45e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = -0.10000038146972656 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = "46e2 47e2 48e2 49e2 50e2 51e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.04999995231628418 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = "52e2 53e2 54e2 55e2 56e2 57e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.14999961853027344 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p75-74 · `dstgroup` = p77-61

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=2149)]: `group` = "p77-74-73 p89-77" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.05126336216926575 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = "65e2 66e2 67e2 p113-101" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.025000005960464478 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = "68e2 69e2 70e2 71e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.04999995231628418 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = "72e2 73e2 74e2 75e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.17499998211860657 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polybridge2` — `polybridge`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p11-1 · `dstgroup` = p70-88

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=2149)]: `group` = p10-11-88-100 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0.045851449609274064 0 0.0229254540227187 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = "81e2 82e2 83e2 p112-124" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.02500012516975403 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=2149)]: `group` = "84e2 85e2 86e2 87e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.04999998812872963 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/reverse1` — `reverse`
- inputs: 0 ← `polyextrude16`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/mirror1` — `mirror`
- inputs: 0 ← `reverse1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 6.349999904632568 -0.04999988153576851 -2.0000810623168945 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ArtDecoPlantOns/ad_plant_on_002/subnet2/subnet1/subnet2/subnet1/transform7` — `xform` [display, render]
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.05000000074505806 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` 0 0

### Network `/ClassicalPlantOns` (8 nodes, context Sop)


#### `/ClassicalPlantOns/CL_PlantOn_001` — `subnet` [display, render]

#### `/ClassicalPlantOns/CL_PlantOn_002` — `subnet`

#### `/ClassicalPlantOns/subnet1` — `subnet`

#### `/ClassicalPlantOns/PO_ROUND_OUT_01` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ClassicalPlantOns/subnet4` — `subnet`

#### `/ClassicalPlantOns/PO_ROUND_OUT_02` — `null`
- inputs: 0 ← `subnet4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ClassicalPlantOns/switch1` — `switch`
- inputs: 0 ← `CL_PlantOn_001`; 1 ← `CL_PlantOn_002`; 2 ← `PO_ROUND_OUT_01`; 3 ← `PO_ROUND_OUT_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../ClassicalStyleSwitch")`

#### `/ClassicalPlantOns/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/ClassicalPlantOns/CL_PlantOn_001` (6 nodes, context Sop)


#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3` — `subnet`

#### `/ClassicalPlantOns/CL_PlantOn_001/transform1` — `xform`
- inputs: 0 ← `subnet3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ClassicalPlantOns/CL_PlantOn_001/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/ClassicalPlantOns/CL_PlantOn_001/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `packincavities` = "off" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `iterations` = 2 · `resolution` = "res3"

#### `/ClassicalPlantOns/CL_PlantOn_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout2`
- parms: `dtldel` = "coverage numnonpacked xform"

#### `/ClassicalPlantOns/CL_PlantOn_001/output1` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 1

### Network `/ClassicalPlantOns/CL_PlantOn_001/subnet3` (26 nodes, context Sop)


#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `rad` = 0.48 0.48 · `t` = 5 10.600000381469727 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 10 · `arc` = "closed" · `angle` = 0 360

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.04 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.03 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.03 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.04 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.07614852488040924 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.04 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = -0.019 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.08 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.04 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.04 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.3 · `inset` = 0.1 · `divs` = 10 · `spinetype` = "curved" · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `backmagnitude` = 0.0001 · `thicknessramp2value` = 0.7407407164573669

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.02102256774902344 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.04 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude18` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude17`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.0623366928100586 · `inset` = 0.03 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude19` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude18`
- parms [defaults: consensus(n=2149)]: `group` = extrudeSide · `splittype` = "elements" · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/polyextrude20` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude19`
- parms [defaults: consensus(n=2149)]: `group` = extrudeSide · `splittype` = "elements" · `dist` = -0.022 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/normal1` — `normal`
- inputs: 0 ← `polyextrude20`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/transform1` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/knife2` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 5 10 0 · `dir` = 0 0 1

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/transform2` — `xform`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `addattrib` = "on"

#### `/ClassicalPlantOns/CL_PlantOn_001/subnet3/output0` — `output` [display, render]
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

### Network `/ClassicalPlantOns/CL_PlantOn_002` (17 nodes, context Sop)


#### `/ClassicalPlantOns/CL_PlantOn_002/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.5 ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/ClassicalPlantOns/CL_PlantOn_002/transform5` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 45 · `s` = 1 1 1 · `scale` = 1

#### `/ClassicalPlantOns/CL_PlantOn_002/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_002/transform11` — `xform`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.02269551157951355 0 · `r` = 0 0 0 · `s` = 1.25 1 1 · `scale` = 0.908 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/ClassicalPlantOns/CL_PlantOn_002/reverse2` — `reverse`
- inputs: 0 ← `transform11`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ClassicalPlantOns/CL_PlantOn_002/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = 0 · `dist` = 0 · `inset` = 0.037 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_002/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = 4 · `dist` = 0.06127364933490753 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_002/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = 8 · `dist` = 0 · `inset` = 0.041 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_002/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=2149)]: `group` = 12 · `dist` = 0.06345973908901215 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_002/transform2` — `xform`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/ClassicalPlantOns/CL_PlantOn_002/transform1` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/ClassicalPlantOns/CL_PlantOn_002/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/ClassicalPlantOns/CL_PlantOn_002/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `packincavities` = "off" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `iterations` = 2 · `resolution` = "res3"

#### `/ClassicalPlantOns/CL_PlantOn_002/normal1` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/ClassicalPlantOns/CL_PlantOn_002/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `dtldel` = "coverage numnonpacked xform"

#### `/ClassicalPlantOns/CL_PlantOn_002/DETAIL_01` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ClassicalPlantOns/CL_PlantOn_002/output1` — `output` [display, render]
- inputs: 0 ← `DETAIL_01`
- parms: `outputidx` = 1

### Network `/ClassicalPlantOns/subnet1` (12 nodes, context Sop)


#### `/ClassicalPlantOns/subnet1/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0.995900958776474 -0.11083333939313889 · `r` = 0 0 0 · `scale` = 0.46 · `order` = 4 · `divs` = 40 · `arc` = "closed" · `angle` = 0 360

#### `/ClassicalPlantOns/subnet1/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.1 · `divs` = 5 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/subnet1/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = 40-159 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.02 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/subnet1/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = 120-159 · `dist` = 0.014190226793289185 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/subnet1/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2149)]: `group` = "p40-79-78-77-76-75-74-73-72-71-70-69-68-67-66-65-64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-47-46-45-44-43-42-41-40 p39-0-1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-24-25-26-27-28-29-30-31-32-33-34-35-36-37-38-39" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.03799534142017365 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/subnet1/polybevel8` — `polybevel::3.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=385)]: `group` = "p37-38-39-0-1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-24-25-26-27-28-29-30-31-32-33-34-35-36-37 p238-236-234-232-230-228-226-224-222-220-218-216-214-212-210-208-206-204-202-200-198-196-194-192-190-188-186-184-182-180-178-176-174-172-170-168-166-164-161-160-238 p398-396-394-392-390-388-386-384-382-380-378-376-374-372-370-368-366-364-362-360-358-356-354-352-350-348-346-344-342-340-338-336-334-332-330-328-326-324-321-320-398 p397-399-323-322-325-327-329-331-333-335-337-339-341-343-345-347-349-351-353-355-357-359-361-363-365-367-369-371-373-375-377-379-381-383-385-387-389-391-393-395-397 p281-280-282-283-284-285-286-287-288-289-290-291-292-293-294-295-296-297-298-299-300-301-302-303-304-305-306-307-308-309-310-311-312-313-314-315-316-317-318-319-281 p40-41-42-43-44-45-46-47-48-49-50-51-52-53-54-55-56-57-58-59-60-61-62-63-64-65-66-67-68-69-70-71-72-73-74-75-76-77-78-79-40" · `grouptype` = "edges" · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 3

#### `/ClassicalPlantOns/subnet1/seam8` — `groupcreate`
- inputs: 0 ← `polybevel8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = p190-390-869-810-331-70-550-1029-970-491-150-710-1189-1130-651-590-1069-1090-611-110-430-909-930-451-30-270-749-770-291-210 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ClassicalPlantOns/subnet1/uvflatten9` — `uvflatten::3.0`
- inputs: 0 ← `seam8`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = seam8 · `alignments` = 24 · `layoutseamgroup` = seam8 · `lalignments` = 4 · `align_group0` = "80v2-3 81v2-3 82v2-3 83v2-3 84v2-3 85v2-3 86v2-3 87v2-3 88v2-3 89v2-3 90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v2-3 96v2-3 97v2-3 98v2-3 99v2-3 100v2-3 101v2-3 102v2-3 103v2-3 104v2-3 105v2-3 106v2-3 107v2-3 108v2-3 109v2-3 110v2-3 111v2-3 112v2-3 113v2-3 114v2-3 115v2-3 116v2-3 117v2-3 118v2-3 119v2-3 280v0-1 281v0-1 282v0-1 283v0-1 284v0-1 285v0-1 286v0-1 287v0-1 288v0-1 289v0-1 290v0-1 291v0-1 292v0-1 293v0-1 294v0-1 295v0-1 296v0-1 297v0-1 298v0-1 299v0-1 300v0-1 301v0-1 302v0-1 303v0-1 304v0-1 305v0-1 306v0-1 307v0-1 308v0-1 309v0-1 310v0-1 311v0-1 312v0-1 313v0-1 314v0-1 315v0-1 316v0-1 317v0-1 318v0-1 319v0-1 " · `align_axis0` = "vaxis" · `align_group1` = "360v0-1 361v0-1 362v0-1 363v0-1 364v0-1 365v0-1 366v0-1 367v0-1 368v0-1 369v0-1 370v0-1 371v0-1 372v0-1 373v0-1 374v0-1 375v0-1 376v0-1 377v0-1 378v0-1 379v0-1 380v0-1 381v0-1 382v0-1 383v0-1 384v0-1 385v0-1 386v0-1 387v0-1 388v0-1 389v0-1 390v0-1 391v0-1 392v0-1 393v0-1 394v0-1 395v0-1 396v0-1 397v0-1 398v0-1 399v0-1 560v0-1 561v0-1 562v0-1 563v0-1 564v0-1 565v0-1 566v0-1 567v0-1 568v0-1 569v0-1 570v0-1 571v0-1 572v0-1 573v0-1 574v0-1 575v0-1 576v0-1 577v0-1 578v0-1 579v0-1 580v0-1 581v0-1 582v0-1 583v0-1 584v0-1 585v0-1 586v0-1 587v0-1 588v0-1 589v0-1 590v0-1 591v0-1 592v0-1 593v0-1 594v0-1 595v0-1 596v0-1 597v0-1 598v0-1 599v0-1 " · `align_axis1` = "vaxis" · `align_group2` = "400v0-1 401v0-1 402v0-1 403v0-1 404v0-1 405v0-1 406v0-1 407v0-1 408v0-1 409v0 410v0-1 411v0-1 412v0-1 413v0-1 414v0-1 415v0-1 416v0-1 417v0-1 418v0-1 419v0-1 420v0-1 421v0-1 422v0-1 423v0-1 424v0-1 425v0-1 426v0-1 427v0-1 428v0-1 429v0-1 430v0-1 431v0-1 432v0-1 433v0-1 434v0-1 435v0-1 436v0-1 437v0-1 438v0-1 439v0-1 480v0-1 481v0-1 482v0-1 483v0-1 484v0-1 485v0-1 486v0-1 487v0-1 488v0-1 489v1 490v0-1 491v0-1 492v0-1 493v0-1 494v0-1 495v0-1 496v0-1 497v0-1 498v0-1 499v0-1 500v0-1 501v0-1 502v0-1 503v0-1 504v0-1 505v0-1 506v0-1 507v0-1 508v0-1 509v0-1 510v0-1 511v0-1 512v0-1 513v0-1 514v0-1 515v0-1 516v0-1 517v0-1 518v0-1 519v0-1 " · `align_axis2` = "vaxis" · `align_group3` = "408v1 409v0-1 488v0 489v0-1 " · `align_axis3` = "vaxis" · `align_group4` = "27v1-2 28v0 28v3 67v1-2 68v0 68v3 107v1-2 108v0 108v3 147v1-2 148v0 148v3 187v1-2 188v0 188v3 212v1-2 213v0 213v3 267v1-2 268v0 268v3 307v1-2 308v0 308v3 332v1-2 333v0 333v3 387v1-2 388v0 388v3 411v1-2 412v0 412v3 466v0 466v3 467v1-2 491v0 491v3 492v1-2 531v0 531v3 532v1-2 586v0 586v3 587v1-2 626v0 626v3 627v1-2 651v0 651v3 652v1-2 691v0 691v3 692v1-2 746v0 746v3 747v1-2 786v0 786v3 787v1-2 811v0 811v3 812v1-2 851v0 851v3 852v1-2 906v0 906v3 907v1-2 946v0 946v3 947v1-2 971v0 971v3 972v1-2 1026v0 1026v3 1027v1-2 1051v0 1051v3 1052v1-2 1106v0 1106v3 1107v1-2 1131v0 1131v3 1132v1-2 " · `align_axis4` = "uaxis" · `align_group5` = "28v1-2 29v0 29v3 68v1-2 69v0 69v3 108v1-2 109v0 109v3 148v1-2 149v0 149v3 188v1-2 189v0 189v3 211v1-2 212v0 212v3 268v1-2 269v0 269v3 308v1-2 309v0 309v3 331v1-2 332v0 332v3 388v1-2 389v0 389v3 410v1-2 411v0 411v3 467v0 467v3 468v1-2 490v0 490v3 491v1-2 530v0 530v3 531v1-2 587v0 587v3 588v1-2 627v0 627v3 628v1-2 650v0 650v3 651v1-2 690v0 690v3 691v1-2 747v0 747v3 748v1-2 787v0 787v3 788v1-2 810v0 810v3 811v1-2 850v0 850v3 851v1-2 907v0 907v3 908v1-2 947v0 947v3 948v1-2 970v0 970v3 971v1-2 1027v0 1027v3 1028v1-2 1050v0 1050v3 1051v1-2 1107v0 1107v3 1108v1-2 1130v0 1130v3 1131v1-2 " · `align_axis5` = "uaxis" · `align_group6` = "120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 142v0-1 143v0-1 144v0-1 145v0-1 146v0-1 147v0-1 148v0-1 149v0 150v0-1 151v0-1 152v0-1 153v0-1 154v0-1 155v0-1 156v0-1 157v0-1 158v0-1 159v0-1 320v0-1 321v0-1 322v0-1 323v0-1 324v0-1 325v0-1 326v0-1 327v0-1 328v0-1 329v0-1 330v0-1 331v1 332v0-1 333v0-1 334v0-1 335v0-1 336v0-1 337v0-1 338v0-1 339v0-1 340v0-1 341v0-1 342v0-1 343v0-1 344v0-1 345v0-1 346v0-1 347v0-1 348v0-1 349v0-1 350v0-1 351v0-1 352v0-1 353v0-1 354v0-1 355v0-1 356v0-1 357v0-1 358v0-1 359v0-1 " · `align_axis6` = "vaxis" · `align_group7` = "149v1 331v0 " · `align_axis7` = "uaxis" · `align_group8` = "149v1 331v0 " · `align_axis8` = "uaxis" · `align_group9` = "120v2-3 121v2-3 122v2-3 123v2-3 124v2-3 125v2-3 126v2-3 127v2-3 128v2-3 129v2-3 130v2-3 131v2-3 132v2-3 133v2-3 134v2-3 135v2-3 136v2-3 137v2-3 138v2-3 139v2-3 140v2-3 141v2-3 142v2-3 143v2-3 144v2-3 145v2-3 146v2-3 147v2-3 148v2-3 149v2-3 150v2-3 151v2-3 152v2-3 153v2-3 154v2-3 155v2-3 156v2-3 157v2-3 158v2-3 159v2-3 680v0-1 681v0-1 682v0-1 683v0-1 684v0-1 685v0-1 686v0-1 687v0-1 688v0-1 689v0-1 690v0-1 691v0-1 692v0-1 693v0-1 694v0-1 695v0-1 696v0-1 697v0-1 698v0-1 699v0-1 700v0-1 701v0-1 702v0-1 703v0-1 704v0-1 705v0-1 706v0-1 707v0-1 708v0-1 709v0-1 710v0-1 711v0-1 712v0-1 713v0-1 714v0-1 715v0-1 716v0-1 717v0-1 718v0-1 719v0-1 " · `align_axis9` = "vaxis" · `align_group10` = "120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 142v0-1 143v0-1 144v0-1 145v0-1 146v0-1 147v0-1 148v0-1 149v0-1 150v0-1 151v0-1 152v0-1 153v0-1 154v0-1 155v0-1 156v0-1 157v0-1 158v0-1 159v0-1 320v0-1 321v0-1 322v0-1 323v0-1 324v0-1 325v0-1 326v0-1 327v0-1 328v0-1 329v0-1 330v0-1 331v0-1 332v0-1 333v0-1 334v0-1 335v0-1 336v0-1 337v0-1 338v0-1 339v0-1 340v0-1 341v0-1 342v0-1 343v0-1 344v0-1 345v0-1 346v0-1 347v0-1 348v0-1 349v0-1 350v0-1 351v0-1 352v0-1 353v0-1 354v0-1 355v0-1 356v0-1 357v0-1 358v0-1 359v0-1 " · `align_axis10` = "vaxis" · `align_group11` = "240v0-1 241v0-1 242v0-1 243v0-1 244v0-1 245v0-1 246v0-1 247v0-1 248v0-1 249v0-1 250v0-1 251v0-1 252v0-1 253v0-1 254v0-1 255v0-1 256v0-1 257v0-1 258v0-1 259v0-1 260v0-1 261v0-1 262v0-1 263v0-1 264v0-1 265v0-1 266v0-1 267v0-1 268v0-1 269v0-1 270v0-1 271v0-1 272v0-1 273v0-1 274v0-1 275v0-1 276v0-1 277v0-1 278v0-1 279v0-1 760v0-1 761v0-1 762v0-1 763v0-1 764v0-1 765v0-1 766v0-1 767v0-1 768v0-1 769v0-1 770v0-1 771v0-1 772v0-1 773v0-1 774v0-1 775v0-1 776v0-1 777v0-1 778v0-1 779v0-1 780v0-1 781v0-1 782v0-1 783v0-1 784v0-1 785v0-1 786v0-1 787v0-1 788v0-1 789v0-1 790v0-1 791v0-1 792v0-1 793v0-1 794v0-1 795v0-1 796v0-1 797v0-1 798v0-1 799v0-1 " · `align_axis11` = "vaxis" · `align_group12` = "30v1-2 31v0 31v3 70v1-2 71v0 71v3 110v1-2 111v0 111v3 150v1-2 151v0 151v3 190v1-2 191v0 191v3 209v1-2 210v0 210v3 270v1-2 271v0 271v3 310v1-2 311v0 311v3 329v1-2 330v0 330v3 390v1-2 391v0 391v3 408v1-2 409v0 409v3 469v0 469v3 470v1-2 488v0 488v3 489v1-2 528v0 528v3 529v1-2 589v0 589v3 590v1-2 629v0 629v3 630v1-2 648v0 648v3 649v1-2 688v0 688v3 689v1-2 749v0 749v3 750v1-2 789v0 789v3 790v1-2 808v0 808v3 809v1-2 848v0 848v3 849v1-2 909v0 909v3 910v1-2 949v0 949v3 950v1-2 968v0 968v3 969v1-2 1029v0 1029v3 1030v1-2 1048v0 1048v3 1049v1-2 1109v0 1109v3 1110v1-2 1128v0 1128v3 1129v1-2 " · `align_axis12` = "uaxis" · `align_group13` = "31v1-2 32v0 32v3 71v1-2 72v0 72v3 111v1-2 112v0 112v3 151v1-2 152v0 152v3 191v1-2 192v0 192v3 208v1-2 209v0 209v3 271v1-2 272v0 272v3 311v1-2 312v0 312v3 328v1-2 329v0 329v3 391v1-2 392v0 392v3 407v1-2 408v0 408v3 470v0 470v3 471v1-2 487v0 487v3 488v1-2 527v0 527v3 528v1-2 590v0 590v3 591v1-2 630v0 630v3 631v1-2 647v0 647v3 648v1-2 687v0 687v3 688v1-2 750v0 750v3 751v1-2 790v0 790v3 791v1-2 807v0 807v3 808v1-2 847v0 847v3 848v1-2 910v0 910v3 911v1-2 950v0 950v3 951v1-2 967v0 967v3 968v1-2 1030v0 1030v3 1031v1-2 1047v0 1047v3 1048v1-2 1110v0 1110v3 1111v1-2 1127v0 1127v3 1128v1-2 " · `align_axis13` = "uaxis" · `align_group14` = "30v0 30v3 70v0 70v3 110v0 110v3 150v0 150v3 190v0 190v3 210v1-2 270v0 270v3 310v0 310v3 330v1-2 390v0 390v3 409v1-2 469v1-2 489v0 489v3 529v0 529v3 589v1-2 629v1-2 649v0 649v3 689v0 689v3 749v1-2 789v1-2 809v0 809v3 849v0 849v3 909v1-2 949v1-2 969v0 969v3 1029v1-2 1049v0 1049v3 1109v1-2 1129v0 1129v3 " · `align_axis14` = "uaxis" · `lalign_group0` = "80v2-3 81v2-3 82v2-3 83v2-3 84v2-3 85v2-3 86v2-3 87v2-3 88v2-3 89v2-3 90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v2-3 96v2-3 97v2-3 98v2-3 99v2-3 100v2-3 101v2-3 102v2-3 103v2-3 104v2-3 105v2-3 106v2-3 107v2-3 108v2-3 109v2-3 110v2-3 111v2-3 112v2-3 113v2-3 114v2-3 115v2-3 116v2-3 117v2-3 118v2-3 119v2-3 280v0-1 281v0-1 282v0-1 283v0-1 284v0-1 285v0-1 286v0-1 287v0-1 288v0-1 289v0-1 290v0-1 291v0-1 292v0-1 293v0-1 294v0-1 295v0-1 296v0-1 297v0-1 298v0-1 299v0-1 300v0-1 301v0-1 302v0-1 303v0-1 304v0-1 305v0-1 306v0-1 307v0-1 308v0-1 309v0-1 310v0-1 311v0-1 312v0-1 313v0-1 314v0-1 315v0-1 316v0-1 317v0-1 318v0-1 319v0-1 " · `lalign_axis0` = "vaxis" · `lalign_group1` = "360v0-1 361v0-1 362v0-1 363v0-1 364v0-1 365v0-1 366v0-1 367v0-1 368v0-1 369v0-1 370v0-1 371v0-1 372v0-1 373v0-1 374v0-1 375v0-1 376v0-1 377v0-1 378v0-1 379v0-1 380v0-1 381v0-1 382v0-1 383v0-1 384v0-1 385v0-1 386v0-1 387v0-1 388v0-1 389v0-1 390v0-1 391v0-1 392v0-1 393v0-1 394v0-1 395v0-1 396v0-1 397v0-1 398v0-1 399v0-1 560v0-1 561v0-1 562v0-1 563v0-1 564v0-1 565v0-1 566v0-1 567v0-1 568v0-1 569v0-1 570v0-1 571v0-1 572v0-1 573v0-1 574v0-1 575v0-1 576v0-1 577v0-1 578v0-1 579v0-1 580v0-1 581v0-1 582v0-1 583v0-1 584v0-1 585v0-1 586v0-1 587v0-1 588v0-1 589v0-1 590v0-1 591v0-1 592v0-1 593v0-1 594v0-1 595v0-1 596v0-1 597v0-1 598v0-1 599v0-1 " · `lalign_axis1` = "vaxis" · `lalign_group2` = "400v0-1 401v0-1 402v0-1 403v0-1 404v0-1 405v0-1 406v0-1 407v0-1 408v0-1 409v0 410v0-1 411v0-1 412v0-1 413v0-1 414v0-1 415v0-1 416v0-1 417v0-1 418v0-1 419v0-1 420v0-1 421v0-1 422v0-1 423v0-1 424v0-1 425v0-1 426v0-1 427v0-1 428v0-1 429v0-1 430v0-1 431v0-1 432v0-1 433v0-1 434v0-1 435v0-1 436v0-1 437v0-1 438v0-1 439v0-1 480v0-1 481v0-1 482v0-1 483v0-1 484v0-1 485v0-1 486v0-1 487v0-1 488v0-1 489v1 490v0-1 491v0-1 492v0-1 493v0-1 494v0-1 495v0-1 496v0-1 497v0-1 498v0-1 499v0-1 500v0-1 501v0-1 502v0-1 503v0-1 504v0-1 505v0-1 506v0-1 507v0-1 508v0-1 509v0-1 510v0-1 511v0-1 512v0-1 513v0-1 514v0-1 515v0-1 516v0-1 517v0-1 518v0-1 519v0-1 " · `lalign_axis2` = "vaxis" · `lalign_group3` = "408v1 409v0-1 488v0 489v0-1 " · `lalign_axis3` = "vaxis" · `align_group15` = "26v1-2 27v0 27v3 66v1-2 67v0 67v3 106v1-2 107v0 107v3 146v1-2 147v0 147v3 186v1-2 187v0 187v3 213v1-2 214v0 214v3 266v1-2 267v0 267v3 306v1-2 307v0 307v3 333v1-2 334v0 334v3 386v1-2 387v0 387v3 412v1-2 413v0 413v3 465v0 465v3 466v1-2 492v0 492v3 493v1-2 532v0 532v3 533v1-2 585v0 585v3 586v1-2 625v0 625v3 626v1-2 652v0 652v3 653v1-2 692v0 692v3 693v1-2 745v0 745v3 746v1-2 785v0 785v3 786v1-2 812v0 812v3 813v1-2 852v0 852v3 853v1-2 905v0 905v3 906v1-2 945v0 945v3 946v1-2 972v0 972v3 973v1-2 1025v0 1025v3 1026v1-2 1052v0 1052v3 1053v1-2 1105v0 1105v3 1106v1-2 1132v0 1132v3 1133v1-2 " · `align_axis15` = "uaxis" · `align_group16` = "23v1-2 24v0 24v3 63v1-2 64v0 64v3 103v1-2 104v0 104v3 143v1-2 144v0 144v3 183v1-2 184v0 184v3 216v1-2 217v0 217v3 263v1-2 264v0 264v3 303v1-2 304v0 304v3 336v1-2 337v0 337v3 383v1-2 384v0 384v3 415v1-2 416v0 416v3 462v0 462v3 463v1-2 495v0 495v3 496v1-2 535v0 535v3 536v1-2 582v0 582v3 583v1-2 622v0 622v3 623v1-2 655v0 655v3 656v1-2 695v0 695v3 696v1-2 742v0 742v3 743v1-2 782v0 782v3 783v1-2 815v0 815v3 816v1-2 855v0 855v3 856v1-2 902v0 902v3 903v1-2 942v0 942v3 943v1-2 975v0 975v3 976v1-2 1022v0 1022v3 1023v1-2 1055v0 1055v3 1056v1-2 1102v0 1102v3 1103v1-2 1135v0 1135v3 1136v1-2 " · `align_axis16` = "uaxis" · `align_group17` = "360v2-3 361v2-3 362v2-3 363v2-3 364v2-3 365v2-3 366v2-3 367v2-3 368v2-3 369v2-3 370v2-3 371v2-3 372v2-3 373v2-3 374v2-3 375v2-3 376v2-3 377v2-3 378v2-3 379v2-3 380v2-3 381v2-3 382v2-3 383v2-3 384v2-3 385v2-3 386v2-3 387v2-3 388v2-3 389v2-3 390v2-3 391v2-3 392v2-3 393v2-3 394v2-3 395v2-3 396v2-3 397v2-3 398v2-3 399v2-3 " · `align_axis17` = "vaxis" · `align_group18` = "30v0 30v3 70v0 70v3 110v0 110v3 150v0 150v3 190v0 190v3 210v1-2 270v0 270v3 310v0 310v3 330v1-2 390v0 390v3 409v1-2 469v1-2 489v0 489v3 529v0 529v3 589v1-2 629v1-2 649v0 649v3 689v0 689v3 749v1-2 789v1-2 809v0 809v3 849v0 849v3 909v1-2 949v1-2 969v0 969v3 1029v1-2 1049v0 1049v3 1109v1-2 1129v0 1129v3 " · `align_axis18` = "uaxis" · `align_group19` = "33v1-2 34v0 34v3 73v1-2 74v0 74v3 113v1-2 114v0 114v3 153v1-2 154v0 154v3 193v1-2 194v0 194v3 206v1-2 207v0 207v3 273v1-2 274v0 274v3 313v1-2 314v0 314v3 326v1-2 327v0 327v3 393v1-2 394v0 394v3 405v1-2 406v0 406v3 472v0 472v3 473v1-2 485v0 485v3 486v1-2 525v0 525v3 526v1-2 592v0 592v3 593v1-2 632v0 632v3 633v1-2 645v0 645v3 646v1-2 685v0 685v3 686v1-2 752v0 752v3 753v1-2 792v0 792v3 793v1-2 805v0 805v3 806v1-2 845v0 845v3 846v1-2 912v0 912v3 913v1-2 952v0 952v3 953v1-2 965v0 965v3 966v1-2 1032v0 1032v3 1033v1-2 1045v0 1045v3 1046v1-2 1112v0 1112v3 1113v1-2 1125v0 1125v3 1126v1-2 " · `align_axis19` = "uaxis" · `align_group20` = "34v1-2 35v0 35v3 74v1-2 75v0 75v3 114v1-2 115v0 115v3 154v1-2 155v0 155v3 194v1-2 195v0 195v3 205v1-2 206v0 206v3 274v1-2 275v0 275v3 314v1-2 315v0 315v3 325v1-2 326v0 326v3 394v1-2 395v0 395v3 404v1-2 405v0 405v3 473v0 473v3 474v1-2 484v0 484v3 485v1-2 524v0 524v3 525v1-2 593v0 593v3 594v1-2 633v0 633v3 634v1-2 644v0 644v3 645v1-2 684v0 684v3 685v1-2 753v0 753v3 754v1-2 793v0 793v3 794v1-2 804v0 804v3 805v1-2 844v0 844v3 845v1-2 913v0 913v3 914v1-2 953v0 953v3 954v1-2 964v0 964v3 965v1-2 1033v0 1033v3 1034v1-2 1044v0 1044v3 1045v1-2 1113v0 1113v3 1114v1-2 1124v0 1124v3 1125v1-2 " · `align_axis20` = "uaxis" · `align_group21` = "35v1-2 36v0 36v3 75v1-2 76v0 76v3 115v1-2 116v0 116v3 155v1-2 156v0 156v3 195v1-2 196v0 196v3 204v1-2 205v0 205v3 275v1-2 276v0 276v3 315v1-2 316v0 316v3 324v1-2 325v0 325v3 395v1-2 396v0 396v3 403v1-2 404v0 404v3 474v0 474v3 475v1-2 483v0 483v3 484v1-2 523v0 523v3 524v1-2 594v0 594v3 595v1-2 634v0 634v3 635v1-2 643v0 643v3 644v1-2 683v0 683v3 684v1-2 754v0 754v3 755v1-2 794v0 794v3 795v1-2 803v0 803v3 804v1-2 843v0 843v3 844v1-2 914v0 914v3 915v1-2 954v0 954v3 955v1-2 963v0 963v3 964v1-2 1034v0 1034v3 1035v1-2 1043v0 1043v3 1044v1-2 1114v0 1114v3 1115v1-2 1123v0 1123v3 1124v1-2 " · `align_axis21` = "uaxis" · `align_group22` = "36v1-2 37v0 37v3 76v1-2 77v0 77v3 116v1-2 117v0 117v3 156v1-2 157v0 157v3 196v1-2 197v0 197v3 203v1-2 204v0 204v3 276v1-2 277v0 277v3 316v1-2 317v0 317v3 323v1-2 324v0 324v3 396v1-2 397v0 397v3 402v1-2 403v0 403v3 475v0 475v3 476v1-2 482v0 482v3 483v1-2 522v0 522v3 523v1-2 595v0 595v3 596v1-2 635v0 635v3 636v1-2 642v0 642v3 643v1-2 682v0 682v3 683v1-2 755v0 755v3 756v1-2 795v0 795v3 796v1-2 802v0 802v3 803v1-2 842v0 842v3 843v1-2 915v0 915v3 916v1-2 955v0 955v3 956v1-2 962v0 962v3 963v1-2 1035v0 1035v3 1036v1-2 1042v0 1042v3 1043v1-2 1115v0 1115v3 1116v1-2 1122v0 1122v3 1123v1-2 " · `align_axis22` = "uaxis" · `align_group23` = "29v1-2 69v1-2 109v1-2 149v1-2 189v1-2 211v0 211v3 269v1-2 309v1-2 331v0 331v3 389v1-2 410v0 410v3 468v0 468v3 490v1-2 530v1-2 588v0 588v3 628v0 628v3 650v1-2 690v1-2 748v0 748v3 788v0 788v3 810v1-2 850v1-2 908v0 908v3 948v0 948v3 970v1-2 1028v0 1028v3 1050v1-2 1108v0 1108v3 1130v1-2 " · `align_axis23` = "uaxis"

#### `/ClassicalPlantOns/subnet1/fuse8` — `fuse::2.0`
- inputs: 0 ← `uvflatten9`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ClassicalPlantOns/subnet1/transform1` — `xform`
- inputs: 0 ← `fuse8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/ClassicalPlantOns/subnet1/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/ClassicalPlantOns/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

### Network `/ClassicalPlantOns/subnet4` (33 nodes, context Sop)

- dots: __dot1 ← edit1 0 1

#### `/ClassicalPlantOns/subnet4/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.5 · `order` = 4 · `divs` = 32 · `arc` = "closed" · `angle` = 0 360

#### `/ClassicalPlantOns/subnet4/subnet1` — `subnet`
- extra files (locked/stashed data?): subnet1.data

#### `/ClassicalPlantOns/subnet4/edit2` — `edit`
- inputs: 0 ← `subnet1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 380-479 · `grouptype` = "points" · `t` = 0 0 0 · `r` = 0 0 180 · `s` = -1 -1 0 · `p` = 0 0 0 · `leadislandhint` = 479 · `distmetric` = "surface"

#### `/ClassicalPlantOns/subnet4/group1` — `groupcreate`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = "12-19 32-39 0-11 40-51 59 52-58 72-79 20-31 60-71" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ClassicalPlantOns/subnet4/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `group1`
- parms: `group` = group1 · `snippet` = "v@N = @P;" · `bindings` = 0 · `groupbindings` = 0

#### `/ClassicalPlantOns/subnet4/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "off" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.7253 · `height` = 1 · `cols` = 60

#### `/ClassicalPlantOns/subnet4/ray1` — `ray`
- inputs: 0 ← `attribwrangle1`; 1 ← `tube1`
- parms [defaults: consensus(n=28)]: `group` = group1 · `entity` = "point" · `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/ClassicalPlantOns/subnet4/edit1` — `edit`
- inputs: 0 ← `ray1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 280-379 · `grouptype` = "points" · `t` = 0 0 0.013000000268220901 · `s` = 1 1 1 · `p` = 0 0 0.012000000104308128 · `leadislandhint` = 379 · `distmetric` = "surface"

#### `/ClassicalPlantOns/subnet4/blast1` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = "24-44 69-89 114-134 159-179 182-183 185 187 237-240" · `negate` = "off"

#### `/ClassicalPlantOns/subnet4/blast3` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 100-148 · `negate` = "off"

#### `/ClassicalPlantOns/subnet4/fuse1` — `fuse::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ClassicalPlantOns/subnet4/seam1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p134-64-229-356 p111-89-204-381 p157-39-254 p331-254 p14-180 p279-14 p279-306" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ClassicalPlantOns/subnet4/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `seam1`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = seam1 · `alignments` = 8 · `layoutseamgroup` = seam1 · `lalignments` = 4 · `align_group0` = "12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 36v0 36v3 37v0 37v3 38v0 38v3 39v0 39v3 40v0 40v3 41v0 41v3 42v0 42v3 43v0 43v3 44v0 44v3 45v0 45v3 46v0 46v3 47v0 47v3 96v0-1 211v0-1 212v0-1 213v0-1 214v0-1 215v0-1 216v0-1 217v0-1 218v0-1 219v0-1 220v0-1 221v0-1 222v0-1 223v0-1 224v0-1 225v0-1 226v0-1 227v0-1 228v0-1 229v0-1 230v0-1 231v0-1 232v0-1 233v0-1 234v0-1 235v0-1 " · `align_axis0` = "uaxis" · `align_group1` = "60v2 61v1-2 62v1-2 63v1-2 64v1-2 65v1-2 66v1-2 67v1-2 68v1-2 69v1-2 70v1-2 71v1-2 84v2 85v2-3 86v2-3 87v2-3 88v2-3 89v2-3 90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v2-3 99v1-2 113v0 114v0-1 115v0-1 116v0-1 117v0-1 118v0-1 119v0-1 120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v1 " · `align_axis1` = "uaxis" · `align_group2` = "0v2-3 1v2-3 2v2-3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v3 48v1-2 49v1-2 50v1-2 51v1-2 52v1-2 53v1-2 54v1-2 55v1-2 56v1-2 57v1-2 58v1-2 59v1 97v1-2 100v0-1 101v0-1 102v0-1 103v0-1 104v0-1 105v0-1 106v0-1 107v0-1 108v0-1 109v0-1 110v0-1 111v0-1 112v1 188v0 189v0-1 190v0-1 191v0-1 192v0-1 193v0-1 194v0-1 195v0-1 196v0-1 197v0-1 198v0-1 199v0-1 " · `align_axis2` = "uaxis" · `align_group3` = "24v0 24v3 25v0 25v3 26v0 26v3 27v0 27v3 28v0 28v3 29v0 29v3 30v0 30v3 31v0 31v3 32v0 32v3 33v0 33v3 34v0 34v3 35v0 35v3 72v0-1 73v0-1 74v0-1 75v0-1 76v0-1 77v0-1 78v0-1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 98v0 98v3 236v0-1 237v0-1 238v0-1 239v0-1 240v0-1 241v0-1 242v0-1 243v0-1 244v0-1 245v0-1 246v0-1 247v0-1 248v0-1 249v0-1 250v0-1 251v0-1 252v0-1 253v0-1 254v0-1 255v0-1 256v0-1 257v0-1 258v0-1 259v0-1 260v0-1 " · `align_axis3` = "uaxis" · `lalign_group0` = "12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 36v0 36v3 37v0 37v3 38v0 38v3 39v0 39v3 40v0 40v3 41v0 41v3 42v0 42v3 43v0 43v3 44v0 44v3 45v0 45v3 46v0 46v3 47v0 47v3 96v0-1 211v0-1 212v0-1 213v0-1 214v0-1 215v0-1 216v0-1 217v0-1 218v0-1 219v0-1 220v0-1 221v0-1 222v0-1 223v0-1 224v0-1 225v0-1 226v0-1 227v0-1 228v0-1 229v0-1 230v0-1 231v0-1 232v0-1 233v0-1 234v0-1 235v0-1 " · `lalign_axis0` = "uaxis" · `lalign_group1` = "60v2 61v1-2 62v1-2 63v1-2 64v1-2 65v1-2 66v1-2 67v1-2 68v1-2 69v1-2 70v1-2 71v1-2 84v2 85v2-3 86v2-3 87v2-3 88v2-3 89v2-3 90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v2-3 99v1-2 113v0 114v0-1 115v0-1 116v0-1 117v0-1 118v0-1 119v0-1 120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v1 " · `lalign_axis1` = "uaxis" · `lalign_group2` = "0v2-3 1v2-3 2v2-3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v3 48v1-2 49v1-2 50v1-2 51v1-2 52v1-2 53v1-2 54v1-2 55v1-2 56v1-2 57v1-2 58v1-2 59v1 97v1-2 100v0-1 101v0-1 102v0-1 103v0-1 104v0-1 105v0-1 106v0-1 107v0-1 108v0-1 109v0-1 110v0-1 111v0-1 112v1 188v0 189v0-1 190v0-1 191v0-1 192v0-1 193v0-1 194v0-1 195v0-1 196v0-1 197v0-1 198v0-1 199v0-1 " · `lalign_axis2` = "uaxis" · `lalign_group3` = "24v0 24v3 25v0 25v3 26v0 26v3 27v0 27v3 28v0 28v3 29v0 29v3 30v0 30v3 31v0 31v3 32v0 32v3 33v0 33v3 34v0 34v3 35v0 35v3 72v0-1 73v0-1 74v0-1 75v0-1 76v0-1 77v0-1 78v0-1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 98v0 98v3 236v0-1 237v0-1 238v0-1 239v0-1 240v0-1 241v0-1 242v0-1 243v0-1 244v0-1 245v0-1 246v0-1 247v0-1 248v0-1 249v0-1 250v0-1 251v0-1 252v0-1 253v0-1 254v0-1 255v0-1 256v0-1 257v0-1 258v0-1 259v0-1 260v0-1 " · `lalign_axis3` = "uaxis" · `align_group4` = "138v2 139v2-3 140v2-3 141v2-3 142v2-3 143v2-3 144v2-3 145v2-3 146v2-3 147v2-3 148v2-3 149v2-3 150v2-3 151v2-3 152v2-3 153v2-3 154v2-3 155v2-3 156v2-3 157v2-3 158v2-3 159v2-3 160v2-3 161v2-3 162v2 " · `align_axis4` = "uaxis" · `align_group5` = "163v2 164v2-3 165v2-3 166v2-3 167v2-3 168v2-3 169v2-3 170v2-3 171v2-3 172v2-3 173v2-3 174v2-3 175v2-3 176v2-3 177v2-3 178v2-3 179v2-3 180v2-3 181v2-3 182v2-3 183v2-3 184v2-3 185v2-3 186v2-3 187v2 " · `align_axis5` = "uaxis" · `align_group6` = "113v2 114v2-3 115v2-3 116v2-3 117v2-3 118v2-3 119v2-3 120v2-3 121v2-3 122v2-3 123v2-3 124v2-3 125v2-3 126v2-3 127v2-3 128v2-3 129v2-3 130v2-3 131v2-3 132v2-3 133v2-3 134v2-3 135v2-3 136v2-3 137v2 " · `align_axis6` = "uaxis" · `align_group7` = "100v2-3 101v2-3 102v2-3 103v2-3 104v2-3 105v2-3 106v2-3 107v2-3 108v2-3 109v2-3 110v2-3 111v2-3 112v2 188v2 189v2-3 190v2-3 191v2-3 192v2-3 193v2-3 194v2-3 195v2-3 196v2-3 197v2-3 198v2-3 199v2-3 " · `align_axis7` = "uaxis"

#### `/ClassicalPlantOns/subnet4/blast4` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 100-148 · `negate` = "on"

#### `/ClassicalPlantOns/subnet4/blast2` — `blast`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1024)]: `group` = "24-44 69-89 114-134 159-179 182-183 185 187 237-240" · `negate` = "on"

#### `/ClassicalPlantOns/subnet4/merge1` — `merge`
- inputs: 0 ← `uvflatten1`; 1 ← `blast4`; 2 ← `blast2`

#### `/ClassicalPlantOns/subnet4/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = -0.1 · `divs` = 3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/subnet4/transform1` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.125 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ClassicalPlantOns/subnet4/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.1410020887851715 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/subnet4/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = 32-63 · `dist` = -0.021 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/ClassicalPlantOns/subnet4/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/ClassicalPlantOns/subnet4/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=385)]: `group` = "p0-1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-24-25-26-27-28-29-30-31-0 p192-195-197-199-201-203-205-207-209-211-213-215-217-219-221-223-225-227-229-231-233-235-237-239-241-243-245-247-249-251-253-255-192 p194-193-254-252-250-248-246-244-242-240-238-236-234-232-230-228-226-224-222-220-218-216-214-212-210-208-206-204-202-200-198-196-194 p33-32-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-47-46-45-44-43-42-41-40-39-38-37-36-35-34-33" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/ClassicalPlantOns/subnet4/seam2` — `groupcreate`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p104-249-200-40-313-264-345-360-8-153-168-72 p120-233-216-56-297-280-329-376-24-137-184-88" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ClassicalPlantOns/subnet4/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `seam2`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = seam2 · `alignments` = 16 · `layoutseamgroup` = seam2 · `lalignments` = 0 · `align_group0` = "73v0-1 74v0-1 75v0-1 76v0-1 77v0-1 78v0-1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 263v2-3 264v2-3 265v2-3 266v2-3 267v2-3 268v2-3 269v2-3 270v2-3 271v2-3 272v2-3 273v2-3 274v2-3 275v2-3 276v2-3 277v2-3 278v2-3 " · `align_axis0` = "uaxis" · `align_group1` = "104v0-1 105v0-1 106v0-1 107v0-1 108v0-1 109v0-1 110v0-1 111v0-1 112v0-1 113v0-1 114v0-1 115v0-1 116v0-1 117v0-1 118v0-1 119v0-1 232v2-3 233v2-3 234v2-3 235v2-3 236v2-3 237v2-3 238v2-3 239v2-3 240v2-3 241v2-3 242v2-3 243v2-3 244v2-3 245v2-3 246v2-3 247v2-3 " · `align_axis1` = "uaxis" · `align_group2` = "8v0-1 40v0-1 88v1-2 104v0 104v3 136v0-1 168v0 168v3 216v1-2 247v0 247v3 263v1-2 295v1-2 343v0 343v3 " · `align_axis2` = "vaxis" · `align_group3` = "22v2-3 23v0-1 54v2-3 55v0-1 73v1-2 74v0 74v3 118v1-2 119v0 119v3 150v2-3 151v0-1 182v1-2 183v0 183v3 201v1-2 202v0 202v3 232v0 232v3 233v1-2 277v0 277v3 278v1-2 309v0 309v3 310v1-2 328v0 328v3 329v1-2 " · `align_axis3` = "vaxis" · `align_group4` = "64v0-1 65v0-1 66v0-1 67v0-1 68v0-1 69v0-1 70v0-1 71v0-1 72v0-1 89v0-1 90v0-1 91v0-1 92v0-1 93v0-1 94v0-1 95v0-1 256v2-3 257v2-3 258v2-3 259v2-3 260v2-3 261v2-3 262v2-3 279v2-3 280v2-3 281v2-3 282v2-3 283v2-3 284v2-3 285v2-3 286v2-3 287v2-3 " · `align_axis4` = "uaxis" · `align_group5` = "96v0-1 97v0-1 98v0-1 99v0-1 100v0-1 101v0-1 102v0-1 103v0-1 120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 224v2-3 225v2-3 226v2-3 227v2-3 228v2-3 229v2-3 230v2-3 231v2-3 248v2-3 249v2-3 250v2-3 251v2-3 252v2-3 253v2-3 254v2-3 255v2-3 " · `align_axis5` = "uaxis" · `align_group6` = "24v2-3 25v0-1 56v2-3 57v0-1 71v1-2 72v0 72v3 120v1-2 121v0 121v3 152v2-3 153v0-1 184v1-2 185v0 185v3 199v1-2 200v0 200v3 230v0 230v3 231v1-2 279v0 279v3 280v1-2 311v0 311v3 312v1-2 326v0 326v3 327v1-2 " · `align_axis6` = "vaxis" · `align_group7` = "6v2-3 7v0-1 38v2-3 39v0-1 89v1-2 90v0 90v3 102v1-2 103v0 103v3 134v2-3 135v0-1 166v1-2 167v0 167v3 217v1-2 218v0 218v3 248v0 248v3 249v1-2 261v0 261v3 262v1-2 293v0 293v3 294v1-2 344v0 344v3 345v1-2 " · `align_axis7` = "vaxis" · `align_group8` = "7v2-3 39v2-3 89v0 89v3 103v1-2 135v2-3 167v1-2 217v0 217v3 248v1-2 262v0 262v3 294v0 294v3 344v1-2 " · `align_axis8` = "vaxis" · `align_group9` = "24v0-1 56v0-1 72v1 120v0 120v3 152v0-1 184v0 184v3 200v1-2 231v0 231v3 279v1-2 311v1-2 327v0 327v3 " · `align_axis9` = "vaxis" · `align_group10` = "64v2-3 65v2-3 66v2-3 67v2-3 68v2-3 69v2-3 70v2-3 71v2-3 72v2-3 89v2-3 90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v2-3 " · `align_axis10` = "uaxis" · `align_group11` = "96v2-3 97v2-3 98v2-3 99v2-3 100v2-3 101v2-3 102v2-3 103v2-3 120v2-3 121v2-3 122v2-3 123v2-3 124v2-3 125v2-3 126v2-3 127v2-3 " · `align_axis11` = "uaxis" · `align_group12` = "73v2-3 74v2-3 75v2-3 76v2-3 77v2-3 78v2-3 79v2-3 80v2-3 81v2-3 82v2-3 83v2-3 84v2-3 85v2-3 86v2-3 87v2-3 88v2-3 " · `align_axis12` = "uaxis" · `align_group13` = "104v2-3 105v2-3 106v2-3 107v2-3 108v2-3 109v2-3 110v2-3 111v2-3 112v2-3 113v2-3 114v2-3 115v2-3 116v2-3 117v2-3 118v2-3 119v2-3 " · `align_axis13` = "uaxis" · `align_group14` = "23v2-3 55v2-3 73v0 73v3 119v1-2 151v2-3 183v1-2 201v0 201v3 232v1-2 278v0 278v3 310v0 310v3 328v1-2 " · `align_axis14` = "vaxis" · `align_group15` = "24v0-1 56v0-1 72v1-2 120v0 120v3 152v0-1 184v0 184v3 200v1-2 231v0 231v3 279v1-2 311v1-2 327v0 327v3 " · `align_axis15` = "vaxis"

#### `/ClassicalPlantOns/subnet4/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvflatten2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `rect_center0` = 0.4985240697860718 0.9386242032051086 · `rect_size0` = 0.9970481395721436 0.12275159358978271

#### `/ClassicalPlantOns/subnet4/reverse1` — `reverse`
- inputs: 0 ← `uvlayout2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ClassicalPlantOns/subnet4/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/ClassicalPlantOns/subnet4/merge2` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `uvlayout1`

#### `/ClassicalPlantOns/subnet4/normal1` — `normal`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ClassicalPlantOns/subnet4/transform3` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `addattrib` = "on"

#### `/ClassicalPlantOns/subnet4/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ClassicalPlantOns/subnet4/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = *

#### `/ClassicalPlantOns/subnet4/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/ClassicalPlantOns/subnet4/subnet1` (2 nodes, context Sop)


#### `/ClassicalPlantOns/subnet4/subnet1/file3` — `file`
- extra files (locked/stashed data?): file3.data
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/arch/gothic/details/GT_square_tile_01_LR.bgeo.sc · `index` = ƒ`$FF-ch("f1")`

#### `/ClassicalPlantOns/subnet4/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `file3`
- parms: `outputidx` = 0

### Network `/Rosettes` (3 nodes, context Sop)


#### `/Rosettes/rosette_001_HRE` — `subnet`

#### `/Rosettes/GT_RS_001` — `null`
- inputs: 0 ← `rosette_001_HRE`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Rosettes/output0` — `output` [display, render]
- inputs: 0 ← `GT_RS_001`
- parms: `outputidx` = 0

### Network `/Rosettes/rosette_001_HRE` (48 nodes, context Sop)


#### `/Rosettes/rosette_001_HRE/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "-2,13,0 -1.4,12.8,0 -0.3,12,0 -0.3,11.3,0 -0.3,11.3,0 -0.3,11.3,0 -0.3,11.3,0 -0.4,11.3,0 -0.4,11.2,0 -0.3,11.2,0 -0.3,11.2,0 -0.3,11.2,0 -0.3,11.2,0 -0.3,11.1,0 -0.18951,10.9979,0 -0.1,11,0 " · `close` = "off"

#### `/Rosettes/rosette_001_HRE/resample2` — `resample`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 100

#### `/Rosettes/rosette_001_HRE/convert2` — `convert`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Rosettes/rosette_001_HRE/refine1` — `refine`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.002 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/Rosettes/rosette_001_HRE/revolve1` — `revolve::2.0`
- inputs: 0 ← `refine1`
- parms: `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `uv_folder` = 1

#### `/Rosettes/rosette_001_HRE/resample1` — `resample`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 100

#### `/Rosettes/rosette_001_HRE/convert3` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/Rosettes/rosette_001_HRE/refine2` — `refine`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.002 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/Rosettes/rosette_001_HRE/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.05 · `order` = 4 · `divs` = 12 · `arc` = "openarc" · `angle` = 0 180

#### `/Rosettes/rosette_001_HRE/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 90 · `s` = 1 1 1 · `scale` = 1

#### `/Rosettes/rosette_001_HRE/sweep1` — `sweep::2.0`
- inputs: 0 ← `refine2`; 1 ← `transform1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Rosettes/rosette_001_HRE/edit1` — `edit`
- inputs: 0 ← `sweep1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 225 · `grouptype` = "points" · `t` = -0.009258478879928589 0.0016527175903320313 -5.069561302661896e-5 · `s` = 1 1 1 · `p` = -0.3328642249107361 11.15675163269043 0.025287333875894547 · `leadislandhint` = 225 · `distmetric` = "surface"

#### `/Rosettes/rosette_001_HRE/convert4` — `convert`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Rosettes/rosette_001_HRE/edit3` — `edit`
- inputs: 0 ← `convert4`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 121 · `grouptype` = "points" · `t` = 0.03129878640174866 0.00031375885009765625 0 · `s` = 1 1 1 · `p` = -0.33286052942276 11.299686431884766 0.05000000074505806 · `leadislandhint` = 121 · `distmetric` = "surface"

#### `/Rosettes/rosette_001_HRE/fuse1` — `fuse::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Rosettes/rosette_001_HRE/knife1` — `knife`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = -0.8196513652801514 11.975028991699219 -0.41549262404441833 · `dir` = 0.5000002384185791 1.6284292314594495e-7 -0.8660252690315247

#### `/Rosettes/rosette_001_HRE/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = -0.8196515440940857 11.975028991699219 0.4154926836490631 · `dir` = -0.5 4.363363004245002e-8 -0.866025447845459

#### `/Rosettes/rosette_001_HRE/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/Rosettes/rosette_001_HRE/reverse1` — `reverse`
- inputs: 0 ← `uvflatten1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Rosettes/rosette_001_HRE/copy1` — `copyxform`
- inputs: 0 ← `reverse1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../revolve1/divs")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 30 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Rosettes/rosette_001_HRE/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/Rosettes/rosette_001_HRE/convert1` — `convert`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Rosettes/rosette_001_HRE/seam1` — `groupcreate`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p339-327-315-303-291-279-267-255-243-231-219-207-195-183-171-159-147-135-123-111-99-87-75-63-51-39-27-15-3 p206-207-208-209-210-211-212-213-214-215-204-205-206 p122-123-124-125-126-127-128-129-130-131-120-121-122" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Rosettes/rosette_001_HRE/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `seam1`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = seam1 · `alignments` = 61 · `layoutseamgroup` = seam1 · `lalignments` = 61 · `bboxcenter` = 0.49770408868789673 0.5 · `bboxsize` = 0.9954081773757935 1 · `align_group0` = "240v2-3 241v2-3 242v2-3 243v2-3 244v2-3 245v2-3 246v2-3 247v2-3 248v2-3 249v2-3 250v2-3 251v2-3 252v0-1 253v0-1 254v0-1 255v0-1 256v0-1 257v0-1 258v0-1 259v0-1 260v0-1 261v0-1 262v0-1 263v0-1 " · `align_axis0` = "uaxis" · `align_group1` = "312v2-3 313v2-3 314v2-3 315v2-3 316v2-3 317v2-3 318v2-3 319v2-3 320v2-3 321v2-3 322v2-3 323v2-3 324v0-1 325v0-1 326v0-1 327v0-1 328v0-1 329v0-1 330v0-1 331v0-1 332v0-1 333v0-1 334v0-1 335v0-1 " · `align_axis1` = "uaxis" · `align_group2` = "216v2-3 217v2-3 218v2-3 219v2-3 220v2-3 221v2-3 222v2-3 223v2-3 224v2-3 225v2-3 226v2-3 227v2-3 228v0-1 229v0-1 230v0-1 231v0-1 232v0-1 233v0-1 234v0-1 235v0-1 236v0-1 237v0-1 238v0-1 239v0-1 " · `align_axis2` = "uaxis" · `align_group3` = "205v1-2 206v0 206v3 217v1-2 218v0 218v3 229v1-2 230v0 230v3 241v1-2 242v0 242v3 253v1-2 254v0 254v3 265v1-2 266v0 266v3 277v1-2 278v0 278v3 289v1-2 290v0 290v3 301v1-2 302v0 302v3 313v1-2 314v0 314v3 325v1-2 326v0 326v3 " · `align_axis3` = "vaxis" · `align_group4` = "204v0 204v3 215v1-2 216v0 216v3 227v1-2 228v0 228v3 239v1-2 240v0 240v3 251v1-2 252v0 252v3 263v1-2 264v0 264v3 275v1-2 276v0 276v3 287v1-2 288v0 288v3 299v1-2 300v0 300v3 311v1-2 312v0 312v3 323v1-2 324v0 324v3 335v1-2 " · `align_axis4` = "vaxis" · `align_group5` = "207v1-2 208v0 208v3 219v1-2 220v0 220v3 231v1-2 232v0 232v3 243v1-2 244v0 244v3 255v1-2 256v0 256v3 267v1-2 268v0 268v3 279v1-2 280v0 280v3 291v1-2 292v0 292v3 303v1-2 304v0 304v3 315v1-2 316v0 316v3 327v1-2 328v0 328v3 " · `align_axis5` = "vaxis" · `align_group6` = "204v2-3 205v2-3 206v2-3 207v2-3 208v2-3 209v2-3 210v2-3 211v2-3 212v2-3 213v2-3 214v2-3 215v2-3 216v0-1 217v0-1 218v0-1 219v0-1 220v0-1 221v0-1 222v0-1 223v0-1 224v0-1 225v0-1 226v0-1 227v0-1 " · `align_axis6` = "uaxis" · `align_group7` = "204v1-2 205v0 205v3 216v1-2 217v0 217v3 228v1-2 229v0 229v3 240v1-2 241v0 241v3 252v1-2 253v0 253v3 264v1-2 265v0 265v3 276v1-2 277v0 277v3 288v1-2 289v0 289v3 300v1-2 301v0 301v3 312v1-2 313v0 313v3 324v1-2 325v0 325v3 " · `align_axis7` = "vaxis" · `align_group8` = "300v2-3 301v2-3 302v2-3 303v2-3 304v2-3 305v2-3 306v2-3 307v2-3 308v2-3 309v2-3 310v2-3 311v2-3 312v0-1 313v0-1 314v0-1 315v0-1 316v0-1 317v0-1 318v0-1 319v0-1 320v0-1 321v0-1 322v0-1 323v0-1 " · `align_axis8` = "uaxis" · `align_group9` = "288v2-3 289v2-3 290v3 291v2-3 292v2-3 293v2-3 294v2-3 295v2-3 296v2-3 297v2-3 298v2-3 299v2-3 300v0-1 301v0-1 302v0 303v0-1 304v0-1 305v0-1 306v0-1 307v0-1 308v0-1 309v0-1 310v0-1 311v0-1 " · `align_axis9` = "uaxis" · `align_group10` = "288v2-3 289v2-3 290v2-3 291v2-3 292v2-3 293v2-3 294v2-3 295v2-3 296v2-3 297v2-3 298v2-3 299v2-3 300v0-1 301v0-1 302v0-1 303v0-1 304v0-1 305v0-1 306v0-1 307v0-1 308v0-1 309v0-1 310v0-1 311v0-1 " · `align_axis10` = "uaxis" · `align_group11` = "276v2-3 277v2-3 278v2-3 279v2-3 280v2-3 281v2-3 282v2-3 283v2-3 284v2-3 285v2-3 286v2-3 287v2-3 288v0-1 289v0-1 290v0-1 291v0-1 292v0-1 293v0-1 294v0-1 295v0-1 296v0-1 297v0-1 298v0-1 299v0-1 " · `align_axis11` = "uaxis" · `align_group12` = "264v2-3 265v2-3 266v2-3 267v2-3 268v2-3 269v2-3 270v2-3 271v2-3 272v2-3 273v2-3 274v2-3 275v2-3 276v0-1 277v0-1 278v0-1 279v0-1 280v0-1 281v0-1 282v0-1 283v0-1 284v0-1 285v0-1 286v0-1 287v0-1 " · `align_axis12` = "uaxis" · `align_group13` = "252v2-3 253v2-3 254v3 255v2-3 256v2-3 257v2-3 258v2-3 259v2-3 260v2-3 261v2-3 262v2-3 263v2-3 264v0-1 265v0-1 266v0 267v0-1 268v0-1 269v0-1 270v0-1 271v0-1 272v0-1 273v0-1 274v0-1 275v0-1 " · `align_axis13` = "uaxis" · `align_group14` = "206v1-2 218v1-2 230v1-2 242v1-2 254v1-2 266v1-2 278v1-2 290v1-2 302v1-2 314v1-2 326v1-2 " · `align_axis14` = "vaxis" · `align_group15` = "207v0 207v3 219v0 219v3 231v0 231v3 243v0 243v3 255v0 255v3 267v0 267v3 279v0 279v3 291v0 291v3 303v0 303v3 315v0 315v3 327v0 327v3 " · `align_axis15` = "vaxis" · `align_group16` = "324v2-3 325v2-3 326v2-3 327v2-3 328v2-3 329v2-3 330v2-3 331v2-3 332v2-3 333v2-3 334v2-3 335v2-3 " · `align_axis16` = "uaxis" · `align_group17` = "212v2 213v3 224v1-2 225v0 225v3 236v1-2 237v0 237v3 248v1-2 249v0 249v3 260v1-2 261v0 261v3 272v1-2 273v0 273v3 284v1-2 285v0 285v3 296v1-2 297v0 297v3 308v1-2 309v0 309v3 320v1-2 321v0 321v3 332v1-2 333v0 333v3 " · `align_axis17` = "vaxis" · `align_group18` = "210v1-2 211v0 211v3 222v1-2 223v0 223v3 234v1-2 235v0 235v3 246v1-2 247v0 247v3 258v1-2 259v0 259v3 270v1-2 271v0 271v3 282v1-2 283v0 283v3 294v1-2 295v0 295v3 306v1-2 307v0 307v3 318v1-2 319v0 319v3 330v1-2 331v0 331v3 " · `align_axis18` = "vaxis" · `align_group19` = "208v1-2 209v0 209v3 220v1-2 221v0 221v3 232v1-2 233v0 233v3 244v1-2 245v0 245v3 256v1-2 257v0 257v3 268v1-2 269v0 269v3 280v1-2 281v0 281v3 292v1-2 293v0 293v3 304v1-2 305v0 305v3 316v1-2 317v0 317v3 328v1-2 329v0 329v3 " · `align_axis19` = "vaxis" · `align_group20` = "209v1-2 210v0 210v3 221v1-2 222v0 222v3 233v1-2 234v0 234v3 245v1-2 246v0 246v3 257v1-2 258v0 258v3 269v1-2 270v0 270v3 281v1-2 282v0 282v3 293v1-2 294v0 294v3 305v1-2 306v0 306v3 317v1-2 318v0 318v3 329v1-2 330v0 330v3 " · `align_axis20` = "vaxis" · `align_group21` = "211v1-2 212v0 212v3 223v1-2 224v0 224v3 235v1-2 236v0 236v3 247v1-2 248v0 248v3 259v1-2 260v0 260v3 271v1-2 272v0 272v3 283v1-2 284v0 284v3 295v1-2 296v0 296v3 307v1-2 308v0 308v3 319v1-2 320v0 320v3 331v1-2 332v0 332v3 " · `align_axis21` = "vaxis" · `align_group22` = "214v1-2 215v0 215v3 226v1-2 227v0 227v3 238v1-2 239v0 239v3 250v1-2 251v0 251v3 262v1-2 263v0 263v3 274v1-2 275v0 275v3 286v1-2 287v0 287v3 298v1-2 299v0 299v3 310v1-2 311v0 311v3 322v1-2 323v0 323v3 334v1-2 335v0 335v3 " · `align_axis22` = "vaxis" · `align_group23` = "204v0-1 205v0-1 206v0-1 207v0-1 208v0-1 209v0-1 210v0-1 211v0-1 212v0-1 213v0-1 214v0-1 215v0-1 " · `align_axis23` = "uaxis" · `align_group24` = "144v2-3 145v2-3 146v2-3 147v2-3 148v2-3 149v2-3 150v2-3 151v2-3 152v2-3 153v2-3 154v2-3 155v2-3 156v0-1 157v0-1 158v0-1 159v0-1 160v0-1 161v0-1 162v0-1 163v0-1 164v0-1 165v0-1 166v0-1 167v0-1 " · `align_axis24` = "uaxis" · `align_group25` = "121v1-2 122v0 122v3 133v1-2 134v0 134v3 145v1-2 146v0 146v3 157v1-2 158v0 158v3 169v1-2 170v0 170v3 181v1-2 182v0 182v3 193v1-2 194v0 194v3 " · `align_axis25` = "vaxis" · `align_group26` = "120v2-3 121v2-3 122v2-3 123v2-3 124v2-3 125v2-3 126v2-3 127v2-3 128v2-3 129v2-3 130v2-3 131v2-3 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 142v0-1 143v0-1 " · `align_axis26` = "uaxis" · `align_group27` = "180v2-3 181v2-3 182v2-3 183v2-3 184v2-3 185v2-3 186v2-3 187v2-3 188v2-3 189v2-3 190v2-3 191v2-3 192v0-1 193v0-1 194v0-1 195v0-1 196v0-1 197v0-1 198v0-1 199v0-1 200v0-1 201v0-1 202v0-1 203v0-1 " · `align_axis27` = "uaxis" · `align_group28` = "122v1-2 134v1-2 146v1-2 158v1-2 170v1-2 182v1-2 194v1-2 " · `align_axis28` = "vaxis" · `align_group29` = "123v0 123v3 135v0 135v3 147v0 147v3 159v0 159v3 171v0 171v3 183v0 183v3 195v0 195v3 " · `align_axis29` = "vaxis" · `align_group30` = "192v2-3 193v2-3 194v2-3 195v2-3 196v2-3 197v2-3 198v2-3 199v2-3 200v2-3 201v2-3 202v2-3 203v2-3 " · `align_axis30` = "uaxis" · `align_group31` = "168v2-3 169v2-3 170v2-3 171v2-3 172v2-3 173v2-3 174v2-3 175v2-3 176v2-3 177v2-3 178v2-3 179v2-3 180v0-1 181v0-1 182v0-1 183v0-1 184v0-1 185v0-1 186v0-1 187v0-1 188v0-1 189v0-1 190v0-1 191v0-1 " · `align_group32` = "10v1-2 11v0 11v3 22v1-2 23v0 23v3 34v1-2 35v0 35v3 46v1-2 47v0 47v3 58v1-2 59v0 59v3 70v1-2 71v0 71v3 82v1-2 83v0 83v3 94v1-2 95v0 95v3 106v1-2 107v0 107v3 118v1-2 119v0 119v3 " · `align_axis32` = "vaxis" · `align_group33` = "9v1-2 10v0 10v3 21v1-2 22v0 22v3 33v1-2 34v0 34v3 45v1-2 46v0 46v3 57v1-2 58v0 58v3 69v1-2 70v0 70v3 81v1-2 82v0 82v3 93v1-2 94v0 94v3 105v1-2 106v0 106v3 117v1-2 118v0 118v3 " · `align_axis33` = "vaxis" · `align_group34` = "7v1-2 8v0 8v3 19v1-2 20v0 20v3 31v1-2 32v0 32v3 43v1-2 44v0 44v3 55v1-2 56v0 56v3 67v1-2 68v0 68v3 79v1-2 80v0 80v3 91v1-2 92v0 92v3 103v1-2 104v0 104v3 115v1-2 116v0 116v3 " · `align_group35` = "1v1-2 2v0 2v3 13v1-2 14v0 14v3 25v1-2 26v0 26v3 37v1-2 38v0 38v3 49v1-2 50v0 50v3 61v1-2 62v0 62v3 73v1-2 74v0 74v3 85v1-2 86v0 86v3 97v1-2 98v0 98v3 109v1-2 110v0 110v3 " · `align_axis35` = "vaxis" · `align_group36` = "36v2-3 37v2-3 38v2-3 39v2-3 40v2-3 41v2-3 42v2-3 43v2-3 44v2-3 45v2-3 46v2-3 47v2-3 48v0-1 49v0-1 50v0-1 51v0-1 52v0-1 53v0-1 54v0-1 55v0-1 56v0-1 57v0-1 58v0-1 59v0-1 " · `align_axis36` = "uaxis" · `align_group37` = "0v2-3 1v2-3 2v3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v2-3 12v0-1 13v0-1 14v0 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 " · `align_axis37` = "uaxis" · `align_group38` = "3v1-2 4v0 4v3 15v1-2 16v0 16v3 27v1-2 28v0 28v3 39v1-2 40v0 40v3 51v1-2 52v0 52v3 63v1-2 64v0 64v3 75v1-2 76v0 76v3 87v1-2 88v0 88v3 99v1-2 100v0 100v3 111v1-2 112v0 112v3 " · `align_group39` = "84v2-3 85v2-3 86v3 87v2-3 88v2-3 89v2-3 90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v2-3 96v0-1 97v0-1 98v0 99v0-1 100v0-1 101v0-1 102v0-1 103v0-1 104v0-1 105v0-1 106v0-1 107v0-1 " · `align_axis39` = "uaxis" · `align_group40` = "0v2-3 1v2-3 2v2-3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v2-3 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 " · `align_group41` = "2v1-2 14v1-2 26v1-2 38v1-2 50v1-2 62v1-2 74v1-2 86v1-2 98v1-2 110v1-2 " · `align_axis41` = "vaxis" · `align_group42` = "0v0-1 1v0-1 2v0 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 " · `align_group43` = "4v1-2 5v0 5v3 16v1-2 17v0 17v3 28v1-2 29v0 29v3 40v1-2 41v0 41v3 52v1-2 53v0 53v3 64v1-2 65v0 65v3 76v1-2 77v0 77v3 88v1-2 89v0 89v3 100v1-2 101v0 101v3 112v1-2 113v0 113v3 " · `align_axis43` = "vaxis" · `align_group44` = "96v2-3 97v2-3 98v2-3 99v2-3 100v2-3 101v2-3 102v2-3 103v2-3 104v2-3 105v2-3 106v2-3 107v2-3 108v0-1 109v0-1 110v0-1 111v0-1 112v0-1 113v0-1 114v0-1 115v0-1 116v0-1 117v0-1 118v0-1 119v0-1 " · `align_group45` = "3v0 3v3 15v0 15v3 27v0 27v3 39v0 39v3 51v0 51v3 63v0 63v3 75v0 75v3 87v0 87v3 99v0 99v3 111v0 111v3 " · `align_axis45` = "vaxis" · `align_group46` = "5v1-2 6v0 6v3 17v1-2 18v0 18v3 29v1-2 30v0 30v3 41v1-2 42v0 42v3 53v1-2 54v0 54v3 65v1-2 66v0 66v3 77v1-2 78v0 78v3 89v1-2 90v0 90v3 101v1-2 102v0 102v3 113v1-2 114v0 114v3 " · `align_group47` = "6v1-2 7v0 7v3 18v1-2 19v0 19v3 30v1-2 31v0 31v3 42v1-2 43v0 43v3 54v1-2 55v0 55v3 66v1-2 67v0 67v3 78v1-2 79v0 79v3 90v1-2 91v0 91v3 102v1-2 103v0 103v3 114v1-2 115v0 115v3 " · `align_axis47` = "vaxis" · `align_group48` = "8v1-2 9v0 9v3 20v1-2 21v0 21v3 32v1-2 33v0 33v3 44v1-2 45v0 45v3 56v1-2 57v0 57v3 68v1-2 69v0 69v3 80v1-2 81v0 81v3 92v1-2 93v0 93v3 104v1-2 105v0 105v3 116v1-2 117v0 117v3 " · `align_axis48` = "vaxis" · `align_group49` = "0v1-2 1v0 1v3 12v1-2 13v0 13v3 24v1-2 25v0 25v3 36v1-2 37v0 37v3 48v1-2 49v0 49v3 60v1-2 61v0 61v3 72v1-2 73v0 73v3 84v1-2 85v0 85v3 96v1-2 97v0 97v3 108v1-2 109v0 109v3 " · `align_axis49` = "vaxis" · `align_group50` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 " · `align_group51` = "72v2-3 73v2-3 74v2-3 75v2-3 76v2-3 77v2-3 78v2-3 79v2-3 80v2-3 81v2-3 82v2-3 83v2-3 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0-1 92v0-1 93v0-1 94v0-1 95v0-1 " · `align_axis51` = "uaxis" · `align_group52` = "60v2-3 61v2-3 62v2-3 63v2-3 64v2-3 65v2-3 66v2-3 67v2-3 68v2-3 69v2-3 70v2-3 71v2-3 72v0-1 73v0-1 74v0-1 75v0-1 76v0-1 77v0-1 78v0-1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 " · `align_axis52` = "uaxis" · `align_group53` = "48v2-3 49v2-3 50v2-3 51v2-3 52v2-3 53v2-3 54v2-3 55v2-3 56v2-3 57v2-3 58v2-3 59v2-3 60v0-1 61v0-1 62v0-1 63v0-1 64v0-1 65v0-1 66v0-1 67v0-1 68v0-1 69v0-1 70v0-1 71v0-1 " · `align_axis53` = "uaxis" · `align_group54` = "24v2-3 25v2-3 26v2-3 27v2-3 28v2-3 29v2-3 30v2-3 31v2-3 32v2-3 33v2-3 34v2-3 35v2-3 36v0-1 37v0-1 38v0-1 39v0-1 40v0-1 41v0-1 42v0-1 43v0-1 44v0-1 45v0-1 46v0-1 47v0-1 " · `align_axis54` = "uaxis" · `lalign_group0` = "240v2-3 241v2-3 242v2-3 243v2-3 244v2-3 245v2-3 246v2-3 247v2-3 248v2-3 249v2-3 250v2-3 251v2-3 252v0-1 253v0-1 254v0-1 255v0-1 256v0-1 257v0-1 258v0-1 259v0-1 260v0-1 261v0-1 262v0-1 263v0-1 " · `lalign_axis0` = "uaxis" · `lalign_group1` = "312v2-3 313v2-3 314v2-3 315v2-3 316v2-3 317v2-3 318v2-3 319v2-3 320v2-3 321v2-3 322v2-3 323v2-3 324v0-1 325v0-1 326v0-1 327v0-1 328v0-1 329v0-1 330v0-1 331v0-1 332v0-1 333v0-1 334v0-1 335v0-1 " · `lalign_axis1` = "uaxis" · `lalign_group2` = "216v2-3 217v2-3 218v2-3 219v2-3 220v2-3 221v2-3 222v2-3 223v2-3 224v2-3 225v2-3 226v2-3 227v2-3 228v0-1 229v0-1 230v0-1 231v0-1 232v0-1 233v0-1 234v0-1 235v0-1 236v0-1 237v0-1 238v0-1 239v0-1 " · `lalign_axis2` = "uaxis" · `lalign_group3` = "205v1-2 206v0 206v3 217v1-2 218v0 218v3 229v1-2 230v0 230v3 241v1-2 242v0 242v3 253v1-2 254v0 254v3 265v1-2 266v0 266v3 277v1-2 278v0 278v3 289v1-2 290v0 290v3 301v1-2 302v0 302v3 313v1-2 314v0 314v3 325v1-2 326v0 326v3 " · `lalign_axis3` = "vaxis" · `lalign_group4` = "204v0 204v3 215v1-2 216v0 216v3 227v1-2 228v0 228v3 239v1-2 240v0 240v3 251v1-2 252v0 252v3 263v1-2 264v0 264v3 275v1-2 276v0 276v3 287v1-2 288v0 288v3 299v1-2 300v0 300v3 311v1-2 312v0 312v3 323v1-2 324v0 324v3 335v1-2 " · `lalign_axis4` = "vaxis" · `lalign_group5` = "207v1-2 208v0 208v3 219v1-2 220v0 220v3 231v1-2 232v0 232v3 243v1-2 244v0 244v3 255v1-2 256v0 256v3 267v1-2 268v0 268v3 279v1-2 280v0 280v3 291v1-2 292v0 292v3 303v1-2 304v0 304v3 315v1-2 316v0 316v3 327v1-2 328v0 328v3 " · `lalign_axis5` = "vaxis" · `lalign_group6` = "204v2-3 205v2-3 206v2-3 207v2-3 208v2-3 209v2-3 210v2-3 211v2-3 212v2-3 213v2-3 214v2-3 215v2-3 216v0-1 217v0-1 218v0-1 219v0-1 220v0-1 221v0-1 222v0-1 223v0-1 224v0-1 225v0-1 226v0-1 227v0-1 " · `lalign_axis6` = "uaxis" · `lalign_group7` = "204v1-2 205v0 205v3 216v1-2 217v0 217v3 228v1-2 229v0 229v3 240v1-2 241v0 241v3 252v1-2 253v0 253v3 264v1-2 265v0 265v3 276v1-2 277v0 277v3 288v1-2 289v0 289v3 300v1-2 301v0 301v3 312v1-2 313v0 313v3 324v1-2 325v0 325v3 " · `lalign_axis7` = "vaxis" · `lalign_group8` = "300v2-3 301v2-3 302v2-3 303v2-3 304v2-3 305v2-3 306v2-3 307v2-3 308v2-3 309v2-3 310v2-3 311v2-3 312v0-1 313v0-1 314v0-1 315v0-1 316v0-1 317v0-1 318v0-1 319v0-1 320v0-1 321v0-1 322v0-1 323v0-1 " · `lalign_axis8` = "uaxis" · `lalign_group9` = "288v2-3 289v2-3 290v3 291v2-3 292v2-3 293v2-3 294v2-3 295v2-3 296v2-3 297v2-3 298v2-3 299v2-3 300v0-1 301v0-1 302v0 303v0-1 304v0-1 305v0-1 306v0-1 307v0-1 308v0-1 309v0-1 310v0-1 311v0-1 " · `lalign_axis9` = "uaxis" · `lalign_group10` = "288v2-3 289v2-3 290v2-3 291v2-3 292v2-3 293v2-3 294v2-3 295v2-3 296v2-3 297v2-3 298v2-3 299v2-3 300v0-1 301v0-1 302v0-1 303v0-1 304v0-1 305v0-1 306v0-1 307v0-1 308v0-1 309v0-1 310v0-1 311v0-1 " · `lalign_axis10` = "uaxis" · `lalign_group11` = "276v2-3 277v2-3 278v2-3 279v2-3 280v2-3 281v2-3 282v2-3 283v2-3 284v2-3 285v2-3 286v2-3 287v2-3 288v0-1 289v0-1 290v0-1 291v0-1 292v0-1 293v0-1 294v0-1 295v0-1 296v0-1 297v0-1 298v0-1 299v0-1 " · `lalign_axis11` = "uaxis" · `lalign_group12` = "264v2-3 265v2-3 266v2-3 267v2-3 268v2-3 269v2-3 270v2-3 271v2-3 272v2-3 273v2-3 274v2-3 275v2-3 276v0-1 277v0-1 278v0-1 279v0-1 280v0-1 281v0-1 282v0-1 283v0-1 284v0-1 285v0-1 286v0-1 287v0-1 " · `lalign_axis12` = "uaxis" · `lalign_group13` = "252v2-3 253v2-3 254v3 255v2-3 256v2-3 257v2-3 258v2-3 259v2-3 260v2-3 261v2-3 262v2-3 263v2-3 264v0-1 265v0-1 266v0 267v0-1 268v0-1 269v0-1 270v0-1 271v0-1 272v0-1 273v0-1 274v0-1 275v0-1 " · `lalign_axis13` = "uaxis" · `lalign_group14` = "206v1-2 218v1-2 230v1-2 242v1-2 254v1-2 266v1-2 278v1-2 290v1-2 302v1-2 314v1-2 326v1-2 " · `lalign_axis14` = "vaxis" · `lalign_group15` = "207v0 207v3 219v0 219v3 231v0 231v3 243v0 243v3 255v0 255v3 267v0 267v3 279v0 279v3 291v0 291v3 303v0 303v3 315v0 315v3 327v0 327v3 " · `lalign_axis15` = "vaxis" · `lalign_group16` = "324v2-3 325v2-3 326v2-3 327v2-3 328v2-3 329v2-3 330v2-3 331v2-3 332v2-3 333v2-3 334v2-3 335v2-3 " · `lalign_axis16` = "uaxis" · `lalign_group17` = "212v2 213v3 224v1-2 225v0 225v3 236v1-2 237v0 237v3 248v1-2 249v0 249v3 260v1-2 261v0 261v3 272v1-2 273v0 273v3 284v1-2 285v0 285v3 296v1-2 297v0 297v3 308v1-2 309v0 309v3 320v1-2 321v0 321v3 332v1-2 333v0 333v3 " · `lalign_axis17` = "vaxis" · `lalign_group18` = "210v1-2 211v0 211v3 222v1-2 223v0 223v3 234v1-2 235v0 235v3 246v1-2 247v0 247v3 258v1-2 259v0 259v3 270v1-2 271v0 271v3 282v1-2 283v0 283v3 294v1-2 295v0 295v3 306v1-2 307v0 307v3 318v1-2 319v0 319v3 330v1-2 331v0 331v3 " · `lalign_axis18` = "vaxis" · `lalign_group19` = "208v1-2 209v0 209v3 220v1-2 221v0 221v3 232v1-2 233v0 233v3 244v1-2 245v0 245v3 256v1-2 257v0 257v3 268v1-2 269v0 269v3 280v1-2 281v0 281v3 292v1-2 293v0 293v3 304v1-2 305v0 305v3 316v1-2 317v0 317v3 328v1-2 329v0 329v3 " · `lalign_axis19` = "vaxis" · `lalign_group20` = "209v1-2 210v0 210v3 221v1-2 222v0 222v3 233v1-2 234v0 234v3 245v1-2 246v0 246v3 257v1-2 258v0 258v3 269v1-2 270v0 270v3 281v1-2 282v0 282v3 293v1-2 294v0 294v3 305v1-2 306v0 306v3 317v1-2 318v0 318v3 329v1-2 330v0 330v3 " · `lalign_axis20` = "vaxis" · `lalign_group21` = "211v1-2 212v0 212v3 223v1-2 224v0 224v3 235v1-2 236v0 236v3 247v1-2 248v0 248v3 259v1-2 260v0 260v3 271v1-2 272v0 272v3 283v1-2 284v0 284v3 295v1-2 296v0 296v3 307v1-2 308v0 308v3 319v1-2 320v0 320v3 331v1-2 332v0 332v3 " · `lalign_axis21` = "vaxis" · `lalign_group22` = "214v1-2 215v0 215v3 226v1-2 227v0 227v3 238v1-2 239v0 239v3 250v1-2 251v0 251v3 262v1-2 263v0 263v3 274v1-2 275v0 275v3 286v1-2 287v0 287v3 298v1-2 299v0 299v3 310v1-2 311v0 311v3 322v1-2 323v0 323v3 334v1-2 335v0 335v3 " · `lalign_axis22` = "vaxis" · `lalign_group23` = "204v0-1 205v0-1 206v0-1 207v0-1 208v0-1 209v0-1 210v0-1 211v0-1 212v0-1 213v0-1 214v0-1 215v0-1 " · `lalign_axis23` = "uaxis" · `lalign_group24` = "144v2-3 145v2-3 146v2-3 147v2-3 148v2-3 149v2-3 150v2-3 151v2-3 152v2-3 153v2-3 154v2-3 155v2-3 156v0-1 157v0-1 158v0-1 159v0-1 160v0-1 161v0-1 162v0-1 163v0-1 164v0-1 165v0-1 166v0-1 167v0-1 " · `lalign_axis24` = "uaxis" · `lalign_group25` = "121v1-2 122v0 122v3 133v1-2 134v0 134v3 145v1-2 146v0 146v3 157v1-2 158v0 158v3 169v1-2 170v0 170v3 181v1-2 182v0 182v3 193v1-2 194v0 194v3 " · `lalign_axis25` = "vaxis" · `lalign_group26` = "120v2-3 121v2-3 122v2-3 123v2-3 124v2-3 125v2-3 126v2-3 127v2-3 128v2-3 129v2-3 130v2-3 131v2-3 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 142v0-1 143v0-1 " · `lalign_axis26` = "uaxis" · `lalign_group27` = "180v2-3 181v2-3 182v2-3 183v2-3 184v2-3 185v2-3 186v2-3 187v2-3 188v2-3 189v2-3 190v2-3 191v2-3 192v0-1 193v0-1 194v0-1 195v0-1 196v0-1 197v0-1 198v0-1 199v0-1 200v0-1 201v0-1 202v0-1 203v0-1 " · `lalign_axis27` = "uaxis" · `lalign_group28` = "122v1-2 134v1-2 146v1-2 158v1-2 170v1-2 182v1-2 194v1-2 " · `lalign_axis28` = "vaxis" · `lalign_group29` = "123v0 123v3 135v0 135v3 147v0 147v3 159v0 159v3 171v0 171v3 183v0 183v3 195v0 195v3 " · `lalign_axis29` = "vaxis" · `lalign_group30` = "192v2-3 193v2-3 194v2-3 195v2-3 196v2-3 197v2-3 198v2-3 199v2-3 200v2-3 201v2-3 202v2-3 203v2-3 " · `lalign_axis30` = "uaxis" · `lalign_group31` = "168v2-3 169v2-3 170v2-3 171v2-3 172v2-3 173v2-3 174v2-3 175v2-3 176v2-3 177v2-3 178v2-3 179v2-3 180v0-1 181v0-1 182v0-1 183v0-1 184v0-1 185v0-1 186v0-1 187v0-1 188v0-1 189v0-1 190v0-1 191v0-1 " · `lalign_group32` = "10v1-2 11v0 11v3 22v1-2 23v0 23v3 34v1-2 35v0 35v3 46v1-2 47v0 47v3 58v1-2 59v0 59v3 70v1-2 71v0 71v3 82v1-2 83v0 83v3 94v1-2 95v0 95v3 106v1-2 107v0 107v3 118v1-2 119v0 119v3 " · `lalign_axis32` = "vaxis" · `lalign_group33` = "9v1-2 10v0 10v3 21v1-2 22v0 22v3 33v1-2 34v0 34v3 45v1-2 46v0 46v3 57v1-2 58v0 58v3 69v1-2 70v0 70v3 81v1-2 82v0 82v3 93v1-2 94v0 94v3 105v1-2 106v0 106v3 117v1-2 118v0 118v3 " · `lalign_axis33` = "vaxis" · `lalign_group34` = "7v1-2 8v0 8v3 19v1-2 20v0 20v3 31v1-2 32v0 32v3 43v1-2 44v0 44v3 55v1-2 56v0 56v3 67v1-2 68v0 68v3 79v1-2 80v0 80v3 91v1-2 92v0 92v3 103v1-2 104v0 104v3 115v1-2 116v0 116v3 " · `lalign_group35` = "1v1-2 2v0 2v3 13v1-2 14v0 14v3 25v1-2 26v0 26v3 37v1-2 38v0 38v3 49v1-2 50v0 50v3 61v1-2 62v0 62v3 73v1-2 74v0 74v3 85v1-2 86v0 86v3 97v1-2 98v0 98v3 109v1-2 110v0 110v3 " · `lalign_axis35` = "vaxis" · `lalign_group36` = "36v2-3 37v2-3 38v2-3 39v2-3 40v2-3 41v2-3 42v2-3 43v2-3 44v2-3 45v2-3 46v2-3 47v2-3 48v0-1 49v0-1 50v0-1 51v0-1 52v0-1 53v0-1 54v0-1 55v0-1 56v0-1 57v0-1 58v0-1 59v0-1 " · `lalign_axis36` = "uaxis" · `lalign_group37` = "0v2-3 1v2-3 2v3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v2-3 12v0-1 13v0-1 14v0 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 " · `lalign_axis37` = "uaxis" · `lalign_group38` = "3v1-2 4v0 4v3 15v1-2 16v0 16v3 27v1-2 28v0 28v3 39v1-2 40v0 40v3 51v1-2 52v0 52v3 63v1-2 64v0 64v3 75v1-2 76v0 76v3 87v1-2 88v0 88v3 99v1-2 100v0 100v3 111v1-2 112v0 112v3 " · `lalign_group39` = "84v2-3 85v2-3 86v3 87v2-3 88v2-3 89v2-3 90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v2-3 96v0-1 97v0-1 98v0 99v0-1 100v0-1 101v0-1 102v0-1 103v0-1 104v0-1 105v0-1 106v0-1 107v0-1 " · `lalign_axis39` = "uaxis" · `lalign_group40` = "0v2-3 1v2-3 2v2-3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v2-3 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 " · `lalign_group41` = "2v1-2 14v1-2 26v1-2 38v1-2 50v1-2 62v1-2 74v1-2 86v1-2 98v1-2 110v1-2 " · `lalign_axis41` = "vaxis" · `lalign_group42` = "0v0-1 1v0-1 2v0 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 " · `lalign_group43` = "4v1-2 5v0 5v3 16v1-2 17v0 17v3 28v1-2 29v0 29v3 40v1-2 41v0 41v3 52v1-2 53v0 53v3 64v1-2 65v0 65v3 76v1-2 77v0 77v3 88v1-2 89v0 89v3 100v1-2 101v0 101v3 112v1-2 113v0 113v3 " · `lalign_axis43` = "vaxis" · `lalign_group44` = "96v2-3 97v2-3 98v2-3 99v2-3 100v2-3 101v2-3 102v2-3 103v2-3 104v2-3 105v2-3 106v2-3 107v2-3 108v0-1 109v0-1 110v0-1 111v0-1 112v0-1 113v0-1 114v0-1 115v0-1 116v0-1 117v0-1 118v0-1 119v0-1 " · `lalign_group45` = "3v0 3v3 15v0 15v3 27v0 27v3 39v0 39v3 51v0 51v3 63v0 63v3 75v0 75v3 87v0 87v3 99v0 99v3 111v0 111v3 " · `lalign_axis45` = "vaxis" · `lalign_group46` = "5v1-2 6v0 6v3 17v1-2 18v0 18v3 29v1-2 30v0 30v3 41v1-2 42v0 42v3 53v1-2 54v0 54v3 65v1-2 66v0 66v3 77v1-2 78v0 78v3 89v1-2 90v0 90v3 101v1-2 102v0 102v3 113v1-2 114v0 114v3 " · `lalign_group47` = "6v1-2 7v0 7v3 18v1-2 19v0 19v3 30v1-2 31v0 31v3 42v1-2 43v0 43v3 54v1-2 55v0 55v3 66v1-2 67v0 67v3 78v1-2 79v0 79v3 90v1-2 91v0 91v3 102v1-2 103v0 103v3 114v1-2 115v0 115v3 " · `lalign_axis47` = "vaxis" · `lalign_group48` = "8v1-2 9v0 9v3 20v1-2 21v0 21v3 32v1-2 33v0 33v3 44v1-2 45v0 45v3 56v1-2 57v0 57v3 68v1-2 69v0 69v3 80v1-2 81v0 81v3 92v1-2 93v0 93v3 104v1-2 105v0 105v3 116v1-2 117v0 117v3 " · `lalign_axis48` = "vaxis" · `lalign_group49` = "0v1-2 1v0 1v3 12v1-2 13v0 13v3 24v1-2 25v0 25v3 36v1-2 37v0 37v3 48v1-2 49v0 49v3 60v1-2 61v0 61v3 72v1-2 73v0 73v3 84v1-2 85v0 85v3 96v1-2 97v0 97v3 108v1-2 109v0 109v3 " · `lalign_axis49` = "vaxis" · `lalign_group50` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 " · `lalign_group51` = "72v2-3 73v2-3 74v2-3 75v2-3 76v2-3 77v2-3 78v2-3 79v2-3 80v2-3 81v2-3 82v2-3 83v2-3 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0-1 92v0-1 93v0-1 94v0-1 95v0-1 " · `lalign_axis51` = "uaxis" · `lalign_group52` = "60v2-3 61v2-3 62v2-3 63v2-3 64v2-3 65v2-3 66v2-3 67v2-3 68v2-3 69v2-3 70v2-3 71v2-3 72v0-1 73v0-1 74v0-1 75v0-1 76v0-1 77v0-1 78v0-1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 " · `lalign_axis52` = "uaxis" · `lalign_group53` = "48v2-3 49v2-3 50v2-3 51v2-3 52v2-3 53v2-3 54v2-3 55v2-3 56v2-3 57v2-3 58v2-3 59v2-3 60v0-1 61v0-1 62v0-1 63v0-1 64v0-1 65v0-1 66v0-1 67v0-1 68v0-1 69v0-1 70v0-1 71v0-1 " · `lalign_axis53` = "uaxis" · `lalign_group54` = "24v2-3 25v2-3 26v2-3 27v2-3 28v2-3 29v2-3 30v2-3 31v2-3 32v2-3 33v2-3 34v2-3 35v2-3 36v0-1 37v0-1 38v0-1 39v0-1 40v0-1 41v0-1 42v0-1 43v0-1 44v0-1 45v0-1 46v0-1 47v0-1 " · `lalign_axis54` = "uaxis"

#### `/Rosettes/rosette_001_HRE/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `uvflatten3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/Rosettes/rosette_001_HRE/merge1` — `merge`
- inputs: 0 ← `uvlayout1`; 1 ← `uvlayout3`

#### `/Rosettes/rosette_001_HRE/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `uvlayout3`
- parms [defaults: consensus(n=2149)]: `group` = p337-336-347-346-345-344-343-342-341-340-339-338-337 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.07499885559081959 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Rosettes/rosette_001_HRE/blast1` — `blast`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1024)]: `group` = 336-347 · `negate` = "on"

#### `/Rosettes/rosette_001_HRE/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.07218049466609955 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Rosettes/rosette_001_HRE/blast2` — `blast`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1024)]: `group` = 12-23 · `negate` = "off"

#### `/Rosettes/rosette_001_HRE/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=2149)]: `group` = p10-9-8-7-6-5-4-3-2-1-0-11-10 · `dist` = 0 · `inset` = 0 · `divs` = 8 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.2 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `thicknessramp` = 4 · `thicknessramp2pos` = 0.3680555522441864 · `thicknessramp2value` = 0.6224489808082581 · `thicknessramp3pos` = 0.8020833134651184 · `thicknessramp3value` = 0.8571428656578064 · `thicknessramp4pos` = 1 · `thicknessramp4value` = 0

#### `/Rosettes/rosette_001_HRE/seam2` — `groupcreate`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p30-31-9-57-69-81-93-105-117-129-45 p18-19-3-51-63-75-87-99-111-123-39 p5-6-7-8-9-10-11-0-1-2-3-4-5" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Rosettes/rosette_001_HRE/uvflatten4` — `uvflatten::3.0`
- inputs: 0 ← `seam2`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = seam2 · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/Rosettes/rosette_001_HRE/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "-1.9,13,0 -1.9,12.875,0 -1.925,12.875,0 -1.925,12.85,0 -2,12.85,0 -2,12.825,0 -2.05,12.825,0 -2.1,12.875,0 -2.1,13,0 " · `close` = "off"

#### `/Rosettes/rosette_001_HRE/edit4` — `edit`
- inputs: 0 ← `curve2`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 8 · `grouptype` = "points" · `t` = 0 0.5 0 · `s` = 1 1 1 · `p` = -2.0999999046325684 13 0 · `leadislandhint` = 8 · `distmetric` = "surface"

#### `/Rosettes/rosette_001_HRE/revolve2` — `revolve::2.0`
- inputs: 0 ← `edit4`
- parms: `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `uv_folder` = 1

#### `/Rosettes/rosette_001_HRE/seam3` — `groupcreate`
- inputs: 0 ← `revolve2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = p9-21-33-45-57-69-81-93-105 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Rosettes/rosette_001_HRE/uvflatten5` — `uvflatten::3.0`
- inputs: 0 ← `seam3`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = seam3 · `alignments` = 9 · `layoutseamgroup` = "" · `lalignments` = 0 · `align_group0` = "72v2-3 73v2-3 74v2-3 75v2-3 76v2-3 77v2-3 78v2-3 79v2-3 80v2-3 81v2-3 82v2-3 83v2-3 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0-1 92v0-1 93v0-1 94v0-1 95v0-1 " · `align_axis0` = "vaxis" · `align_group1` = "0v2-3 1v2-3 2v2-3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v2-3 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 " · `align_axis1` = "vaxis" · `align_group2` = "0v0 0v3 11v1-2 12v0 12v3 23v1-2 24v0 24v3 35v1-2 36v0 36v3 47v1-2 48v0 48v3 59v1-2 60v0 60v3 71v1-2 72v0 72v3 83v1-2 84v0 84v3 95v1-2 " · `align_axis2` = "uaxis" · `align_group3` = "6v1-2 7v0 7v3 18v1-2 19v0 19v3 30v1-2 31v0 31v3 42v1-2 43v0 43v3 54v1-2 55v0 55v3 66v1-2 67v0 67v3 78v1-2 79v0 79v3 90v1-2 91v0 91v3 " · `align_axis3` = "uaxis" · `align_group4` = "7v1-2 8v0 8v3 19v1-2 20v0 20v3 31v1-2 32v0 32v3 43v1-2 44v0 44v3 55v1-2 56v0 56v3 67v1-2 68v0 68v3 79v1-2 80v0 80v3 91v1-2 92v0 92v3 " · `align_axis4` = "uaxis" · `align_group5` = "8v1-2 20v1-2 32v1-2 44v1-2 56v1-2 68v1-2 80v1-2 92v1-2 " · `align_axis5` = "uaxis" · `align_group6` = "84v2-3 85v2-3 86v2-3 87v2-3 88v2-3 89v2-3 90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v2-3 " · `align_axis6` = "vaxis" · `align_group7` = "9v1-2 10v0 10v3 21v1-2 22v0 22v3 33v1-2 34v0 34v3 45v1-2 46v0 46v3 57v1-2 58v0 58v3 69v1-2 70v0 70v3 81v1-2 82v0 82v3 93v1-2 94v0 94v3 " · `align_axis7` = "uaxis" · `align_group8` = "9v0 9v3 21v0 21v3 33v0 33v3 45v0 45v3 57v0 57v3 69v0 69v3 81v0 81v3 93v0 93v3 " · `align_axis8` = "uaxis"

#### `/Rosettes/rosette_001_HRE/connSeam1` — `groupcreate`
- inputs: 0 ← `uvflatten5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p96-84-72-60-48-36-24-12-0 p6-18-30-42-54-66-78-90-102 p3-15-27-39-51-63-75-87-99 p9-21-33-45-57-69-81-93-105" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Rosettes/rosette_001_HRE/reverse2` — `reverse`
- inputs: 0 ← `connSeam1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Rosettes/rosette_001_HRE/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `uvflatten4`; 2 ← `reverse2`

#### `/Rosettes/rosette_001_HRE/transform3` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.7859878540039063 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Rosettes/rosette_001_HRE/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `connectivityoverrides` = 1 · `separatoredges` = connSeam1 · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 3 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/Rosettes/rosette_001_HRE/normal1` — `normal`
- inputs: 0 ← `uvlayout4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Rosettes/rosette_001_HRE/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Rosettes/rosette_001_HRE/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = *

#### `/Rosettes/rosette_001_HRE/transform4` — `xform`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMAX` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMAX` ƒ`$CEZ`

#### `/Rosettes/rosette_001_HRE/output0` — `output` [display, render]
- inputs: 0 ← `transform4`
- parms: `outputidx` = 0

### Network `/Fireplaces` (3 nodes, context Sop)


#### `/Fireplaces/fireplace` — `subnet`

#### `/Fireplaces/GT_FP_001` — `null` [display, render]
- inputs: 0 ← `fireplace`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Fireplaces/output0` — `output`
- inputs: 0 ← `GT_FP_001`
- parms: `outputidx` = 0

### Network `/Fireplaces/fireplace` (24 nodes, context Sop)


#### `/Fireplaces/fireplace/subnet2` — `subnet`

#### `/Fireplaces/fireplace/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=259)]: `group` = "p222-216-219 p225-219 p225-222 p218-224-223 p217-218 p223-217 p16-22 p17-16 p23-17 p22-23 p15-18-24-21-15" · `grouptype` = "edges" · `offset` = 2 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/Fireplaces/fireplace/blast3` — `blast`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1024)]: `group` = "0-7 171-176 340-395" · `negate` = "off"

#### `/Fireplaces/fireplace/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = "114-157 276-319" · `negate` = "off"

#### `/Fireplaces/fireplace/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/Fireplaces/fireplace/uvlayout1` — `uvlayout::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=16)]: `uvattr` = uv · `groupparams` = 0 · `group` = "" · `packbetween` = "off" · `additionalseams` = "" · `packingstyle` = 0 · `packing` = "oneframe" · `scale` = 1 · `padding` = 1 · `paddingboundary` = "off" · `packincavities` = "on" · `bboxcenter` = 0.5 0.5 · `bboxsize` = 1 1 · `transformations` = 0 · `correctareas` = "off" · `axisalignislands` = "on" · `optimizations` = 0 · `rotations` = 4 · `iterations` = 1 · `randseed` = 5489 · `advanced` = 0 · `resolution` = "res3" · `uvtolerance` = 1e-5 · `scaletolerance` = 0.005

#### `/Fireplaces/fireplace/blast5` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = "114-157 276-319" · `negate` = "on"

#### `/Fireplaces/fireplace/blast6` — `blast`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1024)]: `group` = "0-7 171-176 340-395" · `negate` = "on"

#### `/Fireplaces/fireplace/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/Fireplaces/fireplace/uvlayout2` — `uvlayout::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=16)]: `uvattr` = uv · `groupparams` = 0 · `group` = "" · `packbetween` = "off" · `additionalseams` = "" · `packingstyle` = 0 · `packing` = "oneframe" · `scale` = 1 · `padding` = 1 · `paddingboundary` = "off" · `packincavities` = "on" · `bboxcenter` = 0.5 0.5 · `bboxsize` = 1 1 · `transformations` = 0 · `correctareas` = "off" · `axisalignislands` = "on" · `optimizations` = 0 · `rotations` = 4 · `iterations` = 1 · `randseed` = 5489 · `advanced` = 0 · `resolution` = "res3" · `uvtolerance` = 1e-5 · `scaletolerance` = 0.005

#### `/Fireplaces/fireplace/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/Fireplaces/fireplace/uvlayout3` — `uvlayout::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=16)]: `uvattr` = uv · `groupparams` = 0 · `group` = "" · `packbetween` = "off" · `additionalseams` = "" · `packingstyle` = 0 · `packing` = "oneframe" · `scale` = 1 · `padding` = 1 · `paddingboundary` = "off" · `packincavities` = "on" · `bboxcenter` = 0.5 0.5 · `bboxsize` = 1 1 · `transformations` = 0 · `correctareas` = "off" · `axisalignislands` = "on" · `optimizations` = 0 · `rotations` = 4 · `iterations` = 1 · `randseed` = 5489 · `advanced` = 0 · `resolution` = "res3" · `uvtolerance` = 1e-5 · `scaletolerance` = 0.005

#### `/Fireplaces/fireplace/base` — `groupcreate`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Fireplaces/fireplace/peds` — `groupcreate`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Fireplaces/fireplace/top` — `groupcreate`
- inputs: 0 ← `uvlayout3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Fireplaces/fireplace/merge2` — `merge`
- inputs: 0 ← `base`; 1 ← `peds`; 2 ← `top`

#### `/Fireplaces/fireplace/edit2` — `edit`
- inputs: 0 ← `merge2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "100 114 215 259-268 277 314-323 332" · `grouptype` = "points" · `t` = 0 -16.812850952148438 0 · `s` = 1 1 1 · `p` = 1762.481689453125 -131.67361450195313 -605.56689453125 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/normal1` — `normal`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 55 · `origifzero` = "off"

#### `/Fireplaces/fireplace/transform2` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -67.85708618164063 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.81 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Fireplaces/fireplace/uvlayout4` — `uvlayout::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=16)]: `uvattr` = uv · `groupparams` = 0 · `group` = "" · `packbetween` = "off" · `additionalseams` = "" · `packingstyle` = 0 · `packing` = "oneframe" · `scale` = 1 · `padding` = 1 · `paddingboundary` = "off" · `packincavities` = "on" · `bboxcenter` = 0.5 0.5 · `bboxsize` = 1 1 · `transformations` = 0 · `correctareas` = "off" · `axisalignislands` = "on" · `optimizations` = 0 · `rotations` = 4 · `iterations` = 1 · `randseed` = 5489 · `advanced` = 0 · `resolution` = "res3" · `uvtolerance` = 1e-5 · `scaletolerance` = 0.005

#### `/Fireplaces/fireplace/fireplace` — `groupcreate`
- inputs: 0 ← `uvlayout4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Fireplaces/fireplace/transform3` — `xform`
- inputs: 0 ← `fireplace`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.01

#### `/Fireplaces/fireplace/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Fireplaces/fireplace/OUT` — `null` [display, render]
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Fireplaces/fireplace/subnet2` (8 nodes, context Sop)


#### `/Fireplaces/fireplace/subnet2/subnet1` — `subnet`

#### `/Fireplaces/fireplace/subnet2/transform1` — `xform`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3618)]: `t` = 32.63623046875 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Fireplaces/fireplace/subnet2/blast1` — `blast`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1024)]: `group` = 308 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/blast2` — `blast`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1024)]: `group` = 308 · `negate` = "on"

#### `/Fireplaces/fireplace/subnet2/edit1` — `edit`
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 3 · `grouptype` = "points" · `t` = 22.7733154296875 0 0 · `s` = 1 1 1 · `p` = 1605.0323486328125 73.1520004272461 -635.4645385742188 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/merge1` — `merge`
- inputs: 0 ← `blast1`; 1 ← `edit1`

#### `/Fireplaces/fireplace/subnet2/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Fireplaces/fireplace/subnet2/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/Fireplaces/fireplace/subnet2/subnet1` (74 nodes, context Sop)


#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2` — `subnet`

#### `/Fireplaces/fireplace/subnet2/subnet1/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "off" · `t` = 1892.07568359375 -177.864990234375 -612.38525390625 · `rad` = 25 25 · `radscale` = 1 · `height` = 91 · `cols` = 12

#### `/Fireplaces/fireplace/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `tube1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0-5 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 1885.7044677734375 65.66629028320313 -602.3590087890625 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "21-22 52-53 56-57 79-80 110-111 114-116 123-124 131-132 139-140 145" · `grouptype` = "points" · `t` = 0 0 17.7672119140625 · `s` = 1 1 1 · `p` = 1729.406005859375 127.67950439453125 -614.1783447265625 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "x" · `cap` = "on" · `t` = 1885.64794921875 101.52809143066406 -568.9917602539063 · `rad` = 28 28 · `radscale` = 1 · `height` = 25.113550496889516 · `cols` = 24

#### `/Fireplaces/fireplace/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=2149)]: `group` = "p149-146-80 p22-149" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -249.7698516845703 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = p22-153 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 42.8953857421875 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=744)]: `splitloc` = 192e3:0.686734 · `pathtype` = "quadcut"

#### `/Fireplaces/fireplace/subnet2/subnet1/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 192e2:0.492964 · `pathtype` = "quadcut"

#### `/Fireplaces/fireplace/subnet2/subnet1/edit5` — `edit`
- inputs: 0 ← `polysplit2`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 194 · `grouptype` = "prims" · `t` = 2.3941650390625 0 15.020263671875 · `s` = 1 1 1 · `p` = 1885.415771484375 -51.73292922973633 -596.5400390625 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = 0-5 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = "p0-7 p8-1" · `dist` = 0.013414740770035072 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -6.63043212890625 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/polybridge1` — `polybridge`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = "p0-15 p6-0 p5-6" · `dstgroup` = p16-1-2-3

#### `/Fireplaces/fireplace/subnet2/subnet1/polybridge2` — `polybridge`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p14-7-13-12 · `dstgroup` = "p8-17 p9-8 p10-9"

#### `/Fireplaces/fireplace/subnet2/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=2149)]: `group` = "p5-3 p10-12" · `dist` = 7.11834716796875 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/edit7` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/group1` — `groupcreate`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Fireplaces/fireplace/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `tube2`
- parms [defaults: consensus(n=1024)]: `group` = "0-1 10-17" · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast3` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = 0-7 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = 0-1 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p1-2 p9-8 p2-3 p10-9 p3-4 p11-10 p4-5 p12-11 p5-6 p13-12 p6-0 p7-13" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 1885.64794921875 87.74961853027344 -554.4507446289063 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = "p1-2 p9-8 p2-3 p10-9 p3-4 p11-10 p4-5 p12-11 p5-6 p13-12 p6-0 p7-13" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -31.54718017578125 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/edit4` — `edit`
- inputs: 0 ← `polyextrude3`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/group2` — `groupcreate`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Fireplaces/fireplace/subnet2/subnet1/merge3` — `merge`
- inputs: 0 ← `edit5`; 1 ← `group1`; 2 ← `group2`

#### `/Fireplaces/fireplace/subnet2/subnet1/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 272.5558090209961 62.99334716796875 · `t` = 1728.6980590820313 223.66743087768555 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 8

#### `/Fireplaces/fireplace/subnet2/subnet1/edit8` — `edit`
- inputs: 0 ← `grid1`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = 5 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 0.9 1 1 · `p` = 1806.571044921875 223.6674346923828 0 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1024)]: `group` = 180-182 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast6` — `blast`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1024)]: `group` = 180-182 · `negate` = "on"

#### `/Fireplaces/fireplace/subnet2/subnet1/knife1` — `knife`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1592.83642578125 384.8572692871094 -558.9984130859375 · `dir` = 1 0 0

#### `/Fireplaces/fireplace/subnet2/subnet1/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1633.144775390625 384.8572692871094 -558.9984130859375 · `dir` = 1 0 0

#### `/Fireplaces/fireplace/subnet2/subnet1/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1667.251708984375 384.8572692871094 -558.9984130859375 · `dir` = 1 0 0

#### `/Fireplaces/fireplace/subnet2/subnet1/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1711.0482177734375 384.8572692871094 -558.9984130859375 · `dir` = 1 0 0

#### `/Fireplaces/fireplace/subnet2/subnet1/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1746.31787109375 384.8572692871094 -558.9984130859375 · `dir` = 1 0 0

#### `/Fireplaces/fireplace/subnet2/subnet1/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1788.56640625 384.8572692871094 -558.9984130859375 · `dir` = 1 0 0

#### `/Fireplaces/fireplace/subnet2/subnet1/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1825.142333984375 384.8572692871094 -558.9984130859375 · `dir` = 1 0 0

#### `/Fireplaces/fireplace/subnet2/subnet1/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1865.3759765625 384.8572692871094 -558.9984130859375 · `dir` = 1 0 0

#### `/Fireplaces/fireplace/subnet2/subnet1/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1931.2127685546875 256.031982421875 -558.9984130859375 · `dir` = 0 1 0

#### `/Fireplaces/fireplace/subnet2/subnet1/knife10` — `knife`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 1931.2127685546875 190.1951904296875 -558.9984130859375 · `dir` = 0 1 0

#### `/Fireplaces/fireplace/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=2149)]: `group` = "23 28 30 32" · `dist` = -12.134225845336914 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/merge4` — `merge`
- inputs: 0 ← `polyextrude6`; 1 ← `blast5`

#### `/Fireplaces/fireplace/subnet2/subnet1/delete1` — `delete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3347)]: `group` = "group1 group2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Fireplaces/fireplace/subnet2/subnet1/delete2` — `delete`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3347)]: `group` = "group1 group2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Fireplaces/fireplace/subnet2/subnet1/blast7` — `blast`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1024)]: `group` = 231 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=2149)]: `group` = p98-226-228-225 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 8.66961669921875 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/edit9` — `edit`
- inputs: 0 ← `polyextrude7`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = 226-229 · `grouptype` = "points" · `t` = -0.8350830078125 0 0 · `s` = 1 1 1 · `p` = 1887.809814453125 -51.73292922973633 -581.519775390625 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/merge1` — `merge`
- inputs: 0 ← `edit9`; 1 ← `delete2`

#### `/Fireplaces/fireplace/subnet2/subnet1/edit10` — `edit`
- inputs: 0 ← `merge1`
- extra files (locked/stashed data?): edit10.gdelta
- parms [defaults: consensus(n=786)]: `group` = "241-248 251 254-255" · `grouptype` = "points" · `t` = 0 -14.326667785644531 0 · `s` = 1 1 1 · `p` = 1885.7044677734375 58.217864990234375 -580.6806640625 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `edit10`
- parms [defaults: consensus(n=744)]: `splitloc` = 247e1:0.183779 · `pathtype` = "quadcut"

#### `/Fireplaces/fireplace/subnet2/subnet1/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 280e0:0.299009 · `pathtype` = "quadcut"

#### `/Fireplaces/fireplace/subnet2/subnet1/edit11` — `edit`
- inputs: 0 ← `polysplit4`
- extra files (locked/stashed data?): edit11.gdelta
- parms [defaults: consensus(n=786)]: `group` = 239-241 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 1885.957763671875 -51.73292922973633 -585.3788452148438 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast8` — `blast`
- inputs: 0 ← `edit11`
- parms [defaults: consensus(n=1024)]: `group` = 239-241 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast11` — `blast`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=1024)]: `group` = 236-238 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/edit12` — `edit`
- inputs: 0 ← `blast11`
- extra files (locked/stashed data?): edit12.gdelta
- parms [defaults: consensus(n=786)]: `group` = "234-241 244 247-248" · `grouptype` = "points" · `t` = 0 0 -4.88623046875 · `s` = 1 1 0.6719892508719653 · `p` = 1885.704345703125 43.891197204589844 -580.6806640625 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `edit12`
- parms [defaults: consensus(n=2149)]: `group` = "242-244 246" · `dist` = 175.56480407714844 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast12` — `blast`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=1024)]: `group` = 288 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast13` — `blast`
- inputs: 0 ← `blast12`
- parms [defaults: consensus(n=1024)]: `group` = "239-241 261-293" · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast15` — `blast`
- inputs: 0 ← `blast13`
- parms [defaults: consensus(n=1024)]: `group` = 239 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast18` — `blast`
- inputs: 0 ← `blast15`
- parms [defaults: consensus(n=1024)]: `group` = 51-256 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast17` — `blast`
- inputs: 0 ← `blast15`
- parms [defaults: consensus(n=1024)]: `group` = 51-256 · `negate` = "on"

#### `/Fireplaces/fireplace/subnet2/subnet1/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `blast17`
- parms [defaults: consensus(n=2149)]: `group` = p143-140 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -137 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/edit14` — `edit`
- inputs: 0 ← `polyextrude10`
- extra files (locked/stashed data?): edit14.gdelta
- parms [defaults: consensus(n=786)]: `group` = 179-180 · `grouptype` = "points" · `t` = 0 -67.82559967041016 0 · `s` = 1 1 1 · `p` = 1728.531982421875 -63.847999572753906 -635.4645385742188 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `edit14`
- parms [defaults: consensus(n=2149)]: `group` = "p143-180 p179-140" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/edit15` — `edit`
- inputs: 0 ← `polyextrude11`
- extra files (locked/stashed data?): edit15.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p143-180 p179-140" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1.16756190730848 1 1 · `p` = 1728.531982421875 -29.260799407958984 -635.4645385742188 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast16` — `blast`
- inputs: 0 ← `blast13`
- parms [defaults: consensus(n=1024)]: `group` = 239 · `negate` = "on"

#### `/Fireplaces/fireplace/subnet2/subnet1/blast14` — `blast`
- inputs: 0 ← `blast12`
- parms [defaults: consensus(n=1024)]: `group` = "239-241 261-293" · `negate` = "on"

#### `/Fireplaces/fireplace/subnet2/subnet1/merge5` — `merge`
- inputs: 0 ← `blast16`; 1 ← `blast14`

#### `/Fireplaces/fireplace/subnet2/subnet1/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=2149)]: `group` = "p32-20 p41-32 p21-41 p49-21 p19-28-37-18-48 p20-19" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -40 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/merge6` — `merge` [template]
- inputs: 0 ← `blast18`; 1 ← `edit15`; 2 ← `polyextrude9`

#### `/Fireplaces/fireplace/subnet2/subnet1/knife11` — `knife`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 1729.845458984375 253.77467346191406 -532.9173583984375 · `dir` = 1 0 0

#### `/Fireplaces/fireplace/subnet2/subnet1/mirror1` — `mirror`
- inputs: 0 ← `knife11`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 1729.845458984375 593.8939208984375 -586.279296875 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Fireplaces/fireplace/subnet2/subnet1/blast9` — `blast`
- inputs: 0 ← `edit11`
- parms [defaults: consensus(n=1024)]: `group` = 239-241 · `negate` = "on"

#### `/Fireplaces/fireplace/subnet2/subnet1/transform1` — `xform`
- inputs: 0 ← `blast9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.6254158533018676 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on"

#### `/Fireplaces/fireplace/subnet2/subnet1/fuse1` — `fuse` [display, render]
- inputs: 0 ← `mirror1`

### Network `/Fireplaces/fireplace/subnet2/subnet1/subnet2` (31 nodes, context Sop)


#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1` — `subnet`

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/edit1` — `edit`
- inputs: 0 ← `subnet1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 153-164 · `grouptype` = "points" · `t` = -66.5616455078125 0 0 · `s` = 1 1 1 · `p` = 1795.996337890625 144.47518920898438 -478.3541259765625 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/mirror1` — `mirror`
- inputs: 0 ← `edit1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 1729.406005859375 175.66529846191406 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/edit2` — `edit`
- inputs: 0 ← `mirror1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0-329 · `grouptype` = "points" · `t` = 0 0 -79.00732421875 · `s` = 1 1 1 · `p` = 1729.406005859375 124.3583984375 -478.3541259765625 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/fuse1` — `fuse`
- inputs: 0 ← `edit2`

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/blast1` — `blast`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1024)]: `group` = "25 30 75-76 82-83 87-88 121 166-167 173-174 178-179" · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 108 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/edit3` — `edit`
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "58-62 121-125" · `grouptype` = "points" · `t` = -4.186767578125 0 0 · `s` = 0 1 1 · `p` = 1729.406005859375 144.47518920898438 -557.3614501953125 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/fuse2` — `fuse`
- inputs: 0 ← `edit3`

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/edit4` — `edit`
- inputs: 0 ← `fuse2`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p59-60-61 p58-59 p61-62" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 1725.21923828125 144.47518920898438 -557.3614501953125 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=160)]: `group` = "p59-60-61 p58-59 p61-62"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/polybridge1` — `polybridge`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p50-51 · `dstgroup` = p109-108

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/blast3` — `blast`
- inputs: 0 ← `polybridge1`
- parms [defaults: consensus(n=1024)]: `group` = 66 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/polybridge2` — `polybridge`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p79-80 · `dstgroup` = p22-21

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polybridge2`
- parms [defaults: consensus(n=2149)]: `group` = p114-112-82-109-51-24-54-56 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -57.51849794613804 4.01043701171875 77.2223043870697 · `scale` = 1.033259106162035 1 1.1385497765588366 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "160e2 161e2 162e2 163e2 164e2 165e2 166e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 3.8936614990234375 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "167e2 168e2 169e2 170e2 171e2 172e2 173e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 89.75081968792688 0 -111.72924976684538 · `scale` = 0.9481030947135355 1 0.799538971115256 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "174e2 175e2 176e2 177e2 178e2 179e2 180e2 " · `dist` = 1.8807373046875 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 705.4291442888284 410.42506408691406 -349.5037809633166 · `scale` = 0.5920974239188058 1 0.4524336654602276 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/edit5` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/blast4` — `blast`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=1024)]: `group` = 182 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/edit6` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 141 · `grouptype` = "points" · `t` = 0 0 6.71746826171875 · `s` = 1 1 1 · `p` = 1831.244873046875 593.8939208984375 -592.9967651367188 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/blast5` — `blast`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1024)]: `group` = 182 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/edit7` — `edit`
- inputs: 0 ← `blast5`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 145 · `grouptype` = "points" · `t` = 0 0 6.71746826171875 · `s` = 1 1 1 · `p` = 1627.5670166015625 593.8939208984375 -592.9967651367188 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/blast6` — `blast`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=1024)]: `group` = 184 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/edit8` — `edit`
- inputs: 0 ← `blast6`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = 138 · `grouptype` = "points" · `t` = 0 0 16.72821044921875 · `s` = 1 1 1 · `p` = 1555.5283203125 183.46888732910156 -538.1849365234375 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/blast7` — `blast`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=1024)]: `group` = 183 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/edit9` — `edit`
- inputs: 0 ← `blast7`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = 143 · `grouptype` = "points" · `t` = -16.9288330078125 0 0 · `s` = 1 1 1 · `p` = 1644.495849609375 593.8939208984375 -586.279296875 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/polybridge3` — `polybridge`
- inputs: 0 ← `edit9`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p20-22 · `dstgroup` = p53-48

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/polybridge4` — `polybridge`
- inputs: 0 ← `polybridge3`
- parms [defaults: consensus(n=157)]: `divisions` = 1 · `srcgroup` = p106-111 · `dstgroup` = p80-78

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polybridge4`
- parms [defaults: consensus(n=2149)]: `group` = 159 · `dist` = -21.15728759765625 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/blast8` — `blast` [display, render]
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=1024)]: `group` = 189 · `negate` = "off"

### Network `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1` (31 nodes, context Sop)


#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,175.565,-526.694 0,175.565,-438.912 0,113.386,-438.912 0,113.386,-453.542 0,102.413,-453.542 0,102.413,-453.542 " · `close` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/curve2` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0,102.413,-453.542 0,102.413,-471.83 0,91.44,-490.118 0,74.5577,-490.273 " · `close` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/curve3` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,73.152,-490.118 0,73.152,-515.722 0,175.565,-515.722 " · `close` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/merge3` — `merge`
- inputs: 0 ← `curve1`; 1 ← `curve2`; 2 ← `curve3`

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/merge4` — `merge`
- inputs: 0 ← `curve1`; 1 ← `merge3`

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `merge4`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/resample1` — `resample`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 20

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=1024)]: `group` = "18 39" · `grouptype` = "points" · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `blast1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "10-13 30-33" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 155.6312255859375 -438.9119873046875 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = "10-13 30-33" · `grouptype` = "points" · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/blast3` — `blast`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=1024)]: `group` = "10-11 26-27" · `grouptype` = "points" · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = 50-52 · `grouptype` = "points" · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = 51-65 · `grouptype` = "points" · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = "1-8 15-22" · `grouptype` = "points" · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -29.438705444335938 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/blast7` — `blast`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1024)]: `group` = 30 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/blast8` — `blast`
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=1024)]: `group` = 30 · `negate` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=2149)]: `group` = p32-31-30-29-28-27-26-25-24 · `dist` = 3.3332748413085938 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -26.73876953125 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = p19-18-17-16-15-14-13-12 · `dist` = -0.06700897216796875 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 18.823829650878906 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `polyextrude3`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = "p3-2 p9-8 p2-1 p8-7" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -36.599700927734375 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/edit4` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p19-82 p85-84 p88-87 p84-83 p87-86 p0-38 p6-44" · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -13.88603401184082 137.564453125 -465.91357421875 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = "p19-82 p85-84 p88-87 p84-83 p87-86 p0-38 p6-44" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -51.882659912109375 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/edit5` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = p24-23-22-21-20-19 · `dist` = 0.06312179565429688 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -25.16925048828125 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/edit6` — `edit`
- inputs: 0 ← `polyextrude6`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "edges"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/blast9` — `blast`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1024)]: `group` = "30-44 49 56-60" · `negate` = "on"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/transform1` — `xform`
- inputs: 0 ← `blast9`
- parms [defaults: consensus(n=3618)]: `t` = -31.105342864990234 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 1.6666374206542969 102.41279602050781 -457.1999816894531 · `updatenmls` = "on"

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/reverse1` — `reverse`
- inputs: 0 ← `edit6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/merge5` — `merge`
- inputs: 0 ← `transform1`; 1 ← `reverse1`

#### `/Fireplaces/fireplace/subnet2/subnet1/subnet2/subnet1/polyextrude7` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=2149)]: `group` = "p86-87-88 p82-83 p88-89 p83-84 p89-90 p84-143 p90-145 p37-38" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -79.79654693603516 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

### Network `/GT_plant_on_001` (62 nodes, context Sop)


#### `/GT_plant_on_001/LockedCurve1` — `subnet`

#### `/GT_plant_on_001/edit5` — `edit`
- inputs: 0 ← `LockedCurve1`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 8 · `grouptype` = "points" · `t` = 0 0 0.11010313034057617 · `s` = 1 1 1 · `p` = 0 3 1.8898968696594238 · `leadislandhint` = 8 · `distmetric` = "surface"

#### `/GT_plant_on_001/transform2` — `xform`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 1

#### `/GT_plant_on_001/edit7` — `edit`
- inputs: 0 ← `transform2`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 8 · `grouptype` = "points" · `t` = 0.02340114116668701 0 0 · `s` = 1 1 1 · `p` = -1 3 1 · `leadislandhint` = 8 · `distmetric` = "surface"

#### `/GT_plant_on_001/revolve1` — `revolve::2.0`
- inputs: 0 ← `edit7`
- parms: `sepparm3` =  · `origin` = 0 0 1 · `divs` = 24 · `sepparm` =  · `type` = "openarc" · `angle` = 0 180 · `sepparm2` =  · `uv_folder` = 1

#### `/GT_plant_on_001/revolve2` — `revolve::2.0`
- inputs: 0 ← `edit7`
- parms: `sepparm3` =  · `origin` = 0 0 1 · `sepparm` =  · `type` = "openarc" · `angle` = 0 180 · `sepparm2` =  · `uv_folder` = 1

#### `/GT_plant_on_001/convert1` — `convert`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 1 · `divv` = 4 · `orderu` = 4

#### `/GT_plant_on_001/knife4` — `knife`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = -0.0016588568687438965 1.8528556823730469 1.113761305809021 · `dir` = 0 1 0

#### `/GT_plant_on_001/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = "" · `alignments` = 15 · `layoutseamgroup` = "" · `lalignments` = 15 · `align_group0` = "575v2-3 576v2-3 577v2-3 578v2-3 579v2-3 580v2-3 581v2-3 582v2-3 583v2-3 584v2-3 585v2-3 586v2-3 587v2-3 588v2-3 589v2-3 590v2-3 591v2-3 592v2-3 593v2-3 594v2-3 595v2-3 596v2-3 597v2-3 598v2-3 599v2-3 600v2-3 601v2-3 602v2-3 603v2-3 604v2-3 605v2-3 606v2-3 607v2-3 608v2-3 609v2-3 610v2-3 611v2-3 612v2-3 613v2-3 614v2-3 615v2-3 616v2-3 617v2-3 618v2-3 619v2-3 620v2-3 621v2-3 622v2-3 623v0-1 624v0-1 625v0-1 626v0-1 627v0-1 628v0-1 629v0-1 630v0-1 631v0-1 632v0-1 633v0-1 634v0-1 635v0-1 636v0-1 637v0-1 638v0-1 639v0-1 640v0-1 641v0-1 642v0-1 643v0-1 644v0-1 645v0-1 646v0-1 647v0-1 648v0-1 649v0-1 650v0-1 651v0-1 652v0-1 653v0-1 654v0-1 655v0-1 656v0-1 657v0-1 658v0-1 659v0-1 660v0-1 661v0-1 662v0-1 663v0-1 664v0-1 665v0-1 666v0-1 667v0-1 668v0-1 669v0-1 670v0-1 " · `align_axis0` = "uaxis" · `align_group1` = "527v2-3 528v2-3 529v2-3 530v2-3 531v2-3 532v2-3 533v2-3 534v2-3 535v2-3 536v2-3 537v2-3 538v2-3 539v2-3 540v2-3 541v2-3 542v2-3 543v2-3 544v2-3 545v2-3 546v2-3 547v2-3 548v2-3 549v2-3 550v2-3 551v2-3 552v2-3 553v2-3 554v2-3 555v2-3 556v2-3 557v2-3 558v2-3 559v2-3 560v2-3 561v2-3 562v2-3 563v2-3 564v2-3 565v2-3 566v2-3 567v2-3 568v2-3 569v2-3 570v2-3 571v2-3 572v2-3 573v2-3 574v2-3 575v0-1 576v0-1 577v0-1 578v0-1 579v0-1 580v0-1 581v0-1 582v0-1 583v0-1 584v0-1 585v0-1 586v0-1 587v0-1 588v0-1 589v0-1 590v0-1 591v0-1 592v0-1 593v0-1 594v0-1 595v0-1 596v0-1 597v0-1 598v0-1 599v0-1 600v0-1 601v0-1 602v0-1 603v0-1 604v0-1 605v0-1 606v0-1 607v0-1 608v0-1 609v0-1 610v0-1 611v0-1 612v0-1 613v0-1 614v0-1 615v0-1 616v0-1 617v0-1 618v0-1 619v0-1 620v0-1 621v0-1 622v0-1 " · `align_axis1` = "uaxis" · `align_group2` = "479v2-3 480v2-3 481v2-3 482v2-3 483v2-3 484v2-3 485v2-3 486v2-3 487v2-3 488v2-3 489v2-3 490v2-3 491v2-3 492v2-3 493v2-3 494v2-3 495v2-3 496v2-3 497v2-3 498v2-3 499v2-3 500v2-3 501v2-3 502v2-3 503v2-3 504v2-3 505v2-3 506v2-3 507v2-3 508v2-3 509v2-3 510v2-3 511v2-3 512v2-3 513v2-3 514v2-3 515v2-3 516v2-3 517v2-3 518v2-3 519v2-3 520v2-3 521v2-3 522v2-3 523v2-3 524v2-3 525v2-3 526v2-3 527v0-1 528v0-1 529v0-1 530v0-1 531v0-1 532v0-1 533v0-1 534v0-1 535v0-1 536v0-1 537v0-1 538v0-1 539v0-1 540v0-1 541v0-1 542v0-1 543v0-1 544v0-1 545v0-1 546v0-1 547v0-1 548v0-1 549v0-1 550v0-1 551v0-1 552v0-1 553v0-1 554v0-1 555v0-1 556v0-1 557v0-1 558v0-1 559v0-1 560v0-1 561v0-1 562v0-1 563v0-1 564v0-1 565v0-1 566v0-1 567v0-1 568v0-1 569v0-1 570v0-1 571v0-1 572v0-1 573v0-1 574v0-1 " · `align_axis2` = "uaxis" · `align_group3` = "431v2-3 432v2-3 433v2-3 434v2-3 435v2-3 436v2-3 437v2-3 438v2-3 439v2-3 440v2-3 441v2-3 442v2-3 443v2-3 444v2-3 445v2-3 446v2-3 447v2-3 448v2-3 449v2-3 450v2-3 451v2-3 452v2-3 453v2-3 454v2-3 455v2-3 456v2-3 457v2-3 458v2-3 459v2-3 460v2-3 461v2-3 462v2-3 463v2-3 464v2-3 465v2-3 466v2-3 467v2-3 468v2-3 469v2-3 470v2-3 471v2-3 472v2-3 473v2-3 474v2-3 475v2-3 476v2-3 477v2-3 478v2-3 479v0-1 480v0-1 481v0-1 482v0-1 483v0-1 484v0-1 485v0-1 486v0-1 487v0-1 488v0-1 489v0-1 490v0-1 491v0-1 492v0-1 493v0-1 494v0-1 495v0-1 496v0-1 497v0-1 498v0-1 499v0-1 500v0-1 501v0-1 502v0-1 503v0-1 504v0-1 505v0-1 506v0-1 507v0-1 508v0-1 509v0-1 510v0-1 511v0-1 512v0-1 513v0-1 514v0-1 515v0-1 516v0-1 517v0-1 518v0-1 519v0-1 520v0-1 521v0-1 522v0-1 523v0-1 524v0-1 525v0-1 526v0-1 " · `align_axis3` = "uaxis" · `align_group4` = "383v2-3 384v2-3 385v2-3 386v2-3 387v2-3 388v2-3 389v2-3 390v2-3 391v2-3 392v2-3 393v2-3 394v2-3 395v2-3 396v2-3 397v2-3 398v2-3 399v2-3 400v2-3 401v2-3 402v2-3 403v2-3 404v2-3 405v2-3 406v2-3 407v2-3 408v2-3 409v2-3 410v2-3 411v2-3 412v2-3 413v2-3 414v2-3 415v2-3 416v2-3 417v2-3 418v2-3 419v2-3 420v2-3 421v2-3 422v2-3 423v2-3 424v2-3 425v2-3 426v2-3 427v2-3 428v2-3 429v2-3 430v2-3 431v0-1 432v0-1 433v0-1 434v0-1 435v0-1 436v0-1 437v0-1 438v0-1 439v0-1 440v0-1 441v0-1 442v0-1 443v0-1 444v0-1 445v0-1 446v0-1 447v0-1 448v0-1 449v0-1 450v0-1 451v0-1 452v0-1 453v0-1 454v0-1 455v0-1 456v0-1 457v0-1 458v0-1 459v0-1 460v0-1 461v0-1 462v0-1 463v0-1 464v0-1 465v0-1 466v0-1 467v0-1 468v0-1 469v0-1 470v0-1 471v0-1 472v0-1 473v0-1 474v0-1 475v0-1 476v0-1 477v0-1 478v0-1 " · `align_axis4` = "uaxis" · `align_group5` = "335v2-3 336v2-3 337v2-3 338v2-3 339v2-3 340v2-3 341v2-3 342v2-3 343v2-3 344v2-3 345v2-3 346v2-3 347v2-3 348v2-3 349v2-3 350v2-3 351v2-3 352v2-3 353v2-3 354v2-3 355v2-3 356v2-3 357v2-3 358v2-3 359v2-3 360v2-3 361v2-3 362v2-3 363v2-3 364v2-3 365v2-3 366v2-3 367v2-3 368v2-3 369v2-3 370v2-3 371v2-3 372v2-3 373v2-3 374v2-3 375v2-3 376v2-3 377v2-3 378v2-3 379v2-3 380v2-3 381v2-3 382v2-3 383v0-1 384v0-1 385v0-1 386v0-1 387v0-1 388v0-1 389v0-1 390v0-1 391v0-1 392v0-1 393v0-1 394v0-1 395v0-1 396v0-1 397v0-1 398v0-1 399v0-1 400v0-1 401v0-1 402v0-1 403v0-1 404v0-1 405v0-1 406v0-1 407v0-1 408v0-1 409v0-1 410v0-1 411v0-1 412v0-1 413v0-1 414v0-1 415v0-1 416v0-1 417v0-1 418v0-1 419v0-1 420v0-1 421v0-1 422v0-1 423v0-1 424v0-1 425v0-1 426v0-1 427v0-1 428v0-1 429v0-1 430v0-1 " · `align_axis5` = "uaxis" · `align_group6` = "287v2-3 288v2-3 289v2-3 290v2-3 291v2-3 292v2-3 293v2-3 294v2-3 295v2-3 296v2-3 297v2-3 298v2-3 299v2-3 300v2-3 301v2-3 302v2-3 303v2-3 304v2-3 305v2-3 306v2-3 307v2-3 308v2-3 309v2-3 310v2-3 311v2-3 312v2-3 313v2-3 314v2-3 315v2-3 316v2-3 317v2-3 318v2-3 319v2-3 320v2-3 321v2-3 322v2-3 323v2-3 324v2-3 325v2-3 326v2-3 327v2-3 328v2-3 329v2-3 330v2-3 331v2-3 332v2-3 333v2-3 334v2-3 335v0-1 336v0-1 337v0-1 338v0-1 339v0-1 340v0-1 341v0-1 342v0-1 343v0-1 344v0-1 345v0-1 346v0-1 347v0-1 348v0-1 349v0-1 350v0-1 351v0-1 352v0-1 353v0-1 354v0-1 355v0-1 356v0-1 357v0-1 358v0-1 359v0-1 360v0-1 361v0-1 362v0-1 363v0-1 364v0-1 365v0-1 366v0-1 367v0-1 368v0-1 369v0-1 370v0-1 371v0-1 372v0-1 373v0-1 374v0-1 375v0-1 376v0-1 377v0-1 378v0-1 379v0-1 380v0-1 381v0-1 382v0-1 " · `align_axis6` = "uaxis" · `align_group7` = "239v2-3 240v2-3 241v2-3 242v2-3 243v2-3 244v2-3 245v2-3 246v2-3 247v2-3 248v2-3 249v2-3 250v2-3 251v2-3 252v2-3 253v2-3 254v2-3 255v2-3 256v2-3 257v2-3 258v2-3 259v2-3 260v2-3 261v2-3 262v2-3 263v2-3 264v2-3 265v2-3 266v2-3 267v2-3 268v2-3 269v2-3 270v2-3 271v2-3 272v2-3 273v2-3 274v2-3 275v2-3 276v2-3 277v2-3 278v2-3 279v2-3 280v2-3 281v2-3 282v2-3 283v2-3 284v2-3 285v2-3 286v2-3 287v0-1 288v0-1 289v0-1 290v0-1 291v0-1 292v0-1 293v0-1 294v0-1 295v0-1 296v0-1 297v0-1 298v0-1 299v0-1 300v0-1 301v0-1 302v0-1 303v0-1 304v0-1 305v0-1 306v0-1 307v0-1 308v0-1 309v0-1 310v0-1 311v0-1 312v0-1 313v0-1 314v0-1 315v0-1 316v0-1 317v0-1 318v0-1 319v0-1 320v0-1 321v0-1 322v0-1 323v0-1 324v0-1 325v0-1 326v0-1 327v0-1 328v0-1 329v0-1 330v0-1 331v0-1 332v0-1 333v0-1 334v0-1 " · `align_axis7` = "uaxis" · `align_group8` = "191v2-3 192v2-3 193v2-3 194v2-3 195v2-3 196v2-3 197v2-3 198v2-3 199v2-3 200v2-3 201v2-3 202v2-3 203v2-3 204v2-3 205v2-3 206v2-3 207v2-3 208v2-3 209v2-3 210v2-3 211v2-3 212v2-3 213v2-3 214v2-3 215v2-3 216v2-3 217v2-3 218v2-3 219v2-3 220v2-3 221v2-3 222v2-3 223v2-3 224v2-3 225v2-3 226v2-3 227v2-3 228v2-3 229v2-3 230v2-3 231v2-3 232v2-3 233v2-3 234v2-3 235v2-3 236v2-3 237v2-3 238v2-3 239v0-1 240v0-1 241v0-1 242v0-1 243v0-1 244v0-1 245v0-1 246v0-1 247v0-1 248v0-1 249v0-1 250v0-1 251v0-1 252v0-1 253v0-1 254v0-1 255v0-1 256v0-1 257v0-1 258v0-1 259v0-1 260v0-1 261v0-1 262v0-1 263v0-1 264v0-1 265v0-1 266v0-1 267v0-1 268v0-1 269v0-1 270v0-1 271v0-1 272v0-1 273v0-1 274v0-1 275v0-1 276v0-1 277v0-1 278v0-1 279v0-1 280v0-1 281v0-1 282v0-1 283v0-1 284v0-1 285v0-1 286v0-1 " · `align_axis8` = "uaxis" · `align_group9` = "143v2-3 144v2-3 145v2-3 146v2-3 147v2-3 148v2-3 149v2-3 150v2-3 151v2-3 152v2-3 153v2-3 154v2-3 155v2-3 156v2-3 157v2-3 158v2-3 159v2-3 160v2-3 161v2-3 162v2-3 163v2-3 164v2-3 165v2-3 166v2-3 167v2-3 168v2-3 169v2-3 170v2-3 171v2-3 172v2-3 173v2-3 174v2-3 175v2-3 176v2-3 177v2-3 178v2-3 179v2-3 180v2-3 181v2-3 182v2-3 183v2-3 184v2-3 185v2-3 186v2-3 187v2-3 188v2-3 189v2-3 190v2-3 191v0-1 192v0-1 193v0-1 194v0-1 195v0-1 196v0-1 197v0-1 198v0-1 199v0-1 200v0-1 201v0-1 202v0-1 203v0-1 204v0-1 205v0-1 206v0-1 207v0-1 208v0-1 209v0-1 210v0-1 211v0-1 212v0-1 213v0-1 214v0-1 215v0-1 216v0-1 217v0-1 218v0-1 219v0-1 220v0-1 221v0-1 222v0-1 223v0-1 224v0-1 225v0-1 226v0-1 227v0-1 228v0-1 229v0-1 230v0-1 231v0-1 232v0-1 233v0-1 234v0-1 235v0-1 236v0-1 237v0-1 238v0-1 " · `align_axis9` = "uaxis" · `align_group10` = "95v2-3 96v2-3 97v2-3 98v2-3 99v2-3 100v2-3 101v2-3 102v2-3 103v2-3 104v2-3 105v2-3 106v2-3 107v2-3 108v2-3 109v2-3 110v2-3 111v2-3 112v2-3 113v2-3 114v2-3 115v2-3 116v2-3 117v2-3 118v2-3 119v2-3 120v2-3 121v2-3 122v2-3 123v2-3 124v2-3 125v2-3 126v2-3 127v2-3 128v2-3 129v2-3 130v2-3 131v2-3 132v2-3 133v2-3 134v2-3 135v2-3 136v2-3 137v2-3 138v2-3 139v2-3 140v2-3 141v2-3 142v2-3 143v0-1 144v0-1 145v0-1 146v0-1 147v0-1 148v0-1 149v0-1 150v0-1 151v0-1 152v0-1 153v0-1 154v0-1 155v0-1 156v0-1 157v0-1 158v0-1 159v0-1 160v0-1 161v0-1 162v0-1 163v0-1 164v0-1 165v0-1 166v0-1 167v0-1 168v0-1 169v0-1 170v0-1 171v0-1 172v0-1 173v0-1 174v0-1 175v0-1 176v0-1 177v0-1 178v0-1 179v0-1 180v0-1 181v0-1 182v0-1 183v0-1 184v0-1 185v0-1 186v0-1 187v0-1 188v0-1 189v0-1 190v0-1 " · `align_axis10` = "uaxis" · `align_group11` = "623v2-3 624v2-3 625v2-3 626v2-3 627v2-3 628v2-3 629v2-3 630v2-3 631v2-3 632v2-3 633v2-3 634v2-3 635v2-3 636v2-3 637v2-3 638v2-3 639v2-3 640v2-3 641v2-3 642v2-3 643v2-3 644v2-3 645v2-3 646v2-3 647v2-3 648v2-3 649v2-3 650v2-3 651v2-3 652v2-3 653v2-3 654v2-3 655v2-3 656v2-3 657v2-3 658v2-3 659v2-3 660v2-3 661v2-3 662v2-3 663v2-3 664v2-3 665v2-3 666v2-3 667v2-3 668v2-3 669v2-3 670v2-3 " · `align_axis11` = "uaxis" · `align_group12` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 24v0-1 25v0-1 26v0-1 27v0-1 28v0-1 29v0-1 30v0-1 31v0-1 32v0-1 33v0-1 34v0-1 35v0-1 36v0-1 37v0-1 38v0-1 39v0-1 40v0-1 41v0-1 42v0-1 43v0-1 44v0-1 45v0-1 46v0-1 671v0-1 " · `align_axis12` = "uaxis" · `align_group13` = "0v2-3 1v2-3 2v2-3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v2-3 12v2-3 13v2-3 14v2-3 15v2-3 16v2-3 17v2-3 18v2-3 19v2-3 20v2-3 21v2-3 22v2-3 23v2-3 24v2-3 25v2-3 26v2-3 27v2-3 28v2-3 29v2-3 30v2-3 31v2-3 32v2-3 33v2-3 34v2-3 35v2-3 36v2-3 37v2-3 38v2-3 39v2-3 40v2-3 41v2-3 42v2-3 43v2-3 44v2-3 45v2-3 46v2-3 47v0-1 48v0-1 49v0-1 50v0-1 51v0-1 52v0-1 53v0-1 54v0-1 55v0-1 56v0-1 57v0-1 58v0-1 59v0-1 60v0-1 61v0-1 62v0-1 63v0-1 64v0-1 65v0-1 66v0-1 67v0-1 68v0-1 69v0-1 70v0-1 71v0-1 72v0-1 73v0-1 74v0-1 75v0-1 76v0-1 77v0-1 78v0-1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0-1 92v0-1 93v0-1 94v0-1 671v2-3 " · `align_axis13` = "uaxis" · `align_group14` = "47v2-3 48v2-3 49v2-3 50v2-3 51v2-3 52v2-3 53v2-3 54v2-3 55v2-3 56v2-3 57v2-3 58v2-3 59v2-3 60v2-3 61v2-3 62v2-3 63v2-3 64v2-3 65v2-3 66v2-3 67v2-3 68v2-3 69v2-3 70v2-3 71v2-3 72v2-3 73v2-3 74v2-3 75v2-3 76v2-3 77v2-3 78v2-3 79v2-3 80v2-3 81v2-3 82v2-3 83v2-3 84v2-3 85v2-3 86v2-3 87v2-3 88v2-3 89v2-3 90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v0-1 96v0-1 97v0-1 98v0-1 99v0-1 100v0-1 101v0-1 102v0-1 103v0-1 104v0-1 105v0-1 106v0-1 107v0-1 108v0-1 109v0-1 110v0-1 111v0-1 112v0-1 113v0-1 114v0-1 115v0-1 116v0-1 117v0-1 118v0-1 119v0-1 120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 142v0-1 " · `align_axis14` = "uaxis" · `lalign_group0` = "575v2-3 576v2-3 577v2-3 578v2-3 579v2-3 580v2-3 581v2-3 582v2-3 583v2-3 584v2-3 585v2-3 586v2-3 587v2-3 588v2-3 589v2-3 590v2-3 591v2-3 592v2-3 593v2-3 594v2-3 595v2-3 596v2-3 597v2-3 598v2-3 599v2-3 600v2-3 601v2-3 602v2-3 603v2-3 604v2-3 605v2-3 606v2-3 607v2-3 608v2-3 609v2-3 610v2-3 611v2-3 612v2-3 613v2-3 614v2-3 615v2-3 616v2-3 617v2-3 618v2-3 619v2-3 620v2-3 621v2-3 622v2-3 623v0-1 624v0-1 625v0-1 626v0-1 627v0-1 628v0-1 629v0-1 630v0-1 631v0-1 632v0-1 633v0-1 634v0-1 635v0-1 636v0-1 637v0-1 638v0-1 639v0-1 640v0-1 641v0-1 642v0-1 643v0-1 644v0-1 645v0-1 646v0-1 647v0-1 648v0-1 649v0-1 650v0-1 651v0-1 652v0-1 653v0-1 654v0-1 655v0-1 656v0-1 657v0-1 658v0-1 659v0-1 660v0-1 661v0-1 662v0-1 663v0-1 664v0-1 665v0-1 666v0-1 667v0-1 668v0-1 669v0-1 670v0-1 " · `lalign_axis0` = "uaxis" · `lalign_group1` = "527v2-3 528v2-3 529v2-3 530v2-3 531v2-3 532v2-3 533v2-3 534v2-3 535v2-3 536v2-3 537v2-3 538v2-3 539v2-3 540v2-3 541v2-3 542v2-3 543v2-3 544v2-3 545v2-3 546v2-3 547v2-3 548v2-3 549v2-3 550v2-3 551v2-3 552v2-3 553v2-3 554v2-3 555v2-3 556v2-3 557v2-3 558v2-3 559v2-3 560v2-3 561v2-3 562v2-3 563v2-3 564v2-3 565v2-3 566v2-3 567v2-3 568v2-3 569v2-3 570v2-3 571v2-3 572v2-3 573v2-3 574v2-3 575v0-1 576v0-1 577v0-1 578v0-1 579v0-1 580v0-1 581v0-1 582v0-1 583v0-1 584v0-1 585v0-1 586v0-1 587v0-1 588v0-1 589v0-1 590v0-1 591v0-1 592v0-1 593v0-1 594v0-1 595v0-1 596v0-1 597v0-1 598v0-1 599v0-1 600v0-1 601v0-1 602v0-1 603v0-1 604v0-1 605v0-1 606v0-1 607v0-1 608v0-1 609v0-1 610v0-1 611v0-1 612v0-1 613v0-1 614v0-1 615v0-1 616v0-1 617v0-1 618v0-1 619v0-1 620v0-1 621v0-1 622v0-1 " · `lalign_axis1` = "uaxis" · `lalign_group2` = "479v2-3 480v2-3 481v2-3 482v2-3 483v2-3 484v2-3 485v2-3 486v2-3 487v2-3 488v2-3 489v2-3 490v2-3 491v2-3 492v2-3 493v2-3 494v2-3 495v2-3 496v2-3 497v2-3 498v2-3 499v2-3 500v2-3 501v2-3 502v2-3 503v2-3 504v2-3 505v2-3 506v2-3 507v2-3 508v2-3 509v2-3 510v2-3 511v2-3 512v2-3 513v2-3 514v2-3 515v2-3 516v2-3 517v2-3 518v2-3 519v2-3 520v2-3 521v2-3 522v2-3 523v2-3 524v2-3 525v2-3 526v2-3 527v0-1 528v0-1 529v0-1 530v0-1 531v0-1 532v0-1 533v0-1 534v0-1 535v0-1 536v0-1 537v0-1 538v0-1 539v0-1 540v0-1 541v0-1 542v0-1 543v0-1 544v0-1 545v0-1 546v0-1 547v0-1 548v0-1 549v0-1 550v0-1 551v0-1 552v0-1 553v0-1 554v0-1 555v0-1 556v0-1 557v0-1 558v0-1 559v0-1 560v0-1 561v0-1 562v0-1 563v0-1 564v0-1 565v0-1 566v0-1 567v0-1 568v0-1 569v0-1 570v0-1 571v0-1 572v0-1 573v0-1 574v0-1 " · `lalign_axis2` = "uaxis" · `lalign_group3` = "431v2-3 432v2-3 433v2-3 434v2-3 435v2-3 436v2-3 437v2-3 438v2-3 439v2-3 440v2-3 441v2-3 442v2-3 443v2-3 444v2-3 445v2-3 446v2-3 447v2-3 448v2-3 449v2-3 450v2-3 451v2-3 452v2-3 453v2-3 454v2-3 455v2-3 456v2-3 457v2-3 458v2-3 459v2-3 460v2-3 461v2-3 462v2-3 463v2-3 464v2-3 465v2-3 466v2-3 467v2-3 468v2-3 469v2-3 470v2-3 471v2-3 472v2-3 473v2-3 474v2-3 475v2-3 476v2-3 477v2-3 478v2-3 479v0-1 480v0-1 481v0-1 482v0-1 483v0-1 484v0-1 485v0-1 486v0-1 487v0-1 488v0-1 489v0-1 490v0-1 491v0-1 492v0-1 493v0-1 494v0-1 495v0-1 496v0-1 497v0-1 498v0-1 499v0-1 500v0-1 501v0-1 502v0-1 503v0-1 504v0-1 505v0-1 506v0-1 507v0-1 508v0-1 509v0-1 510v0-1 511v0-1 512v0-1 513v0-1 514v0-1 515v0-1 516v0-1 517v0-1 518v0-1 519v0-1 520v0-1 521v0-1 522v0-1 523v0-1 524v0-1 525v0-1 526v0-1 " · `lalign_axis3` = "uaxis" · `lalign_group4` = "383v2-3 384v2-3 385v2-3 386v2-3 387v2-3 388v2-3 389v2-3 390v2-3 391v2-3 392v2-3 393v2-3 394v2-3 395v2-3 396v2-3 397v2-3 398v2-3 399v2-3 400v2-3 401v2-3 402v2-3 403v2-3 404v2-3 405v2-3 406v2-3 407v2-3 408v2-3 409v2-3 410v2-3 411v2-3 412v2-3 413v2-3 414v2-3 415v2-3 416v2-3 417v2-3 418v2-3 419v2-3 420v2-3 421v2-3 422v2-3 423v2-3 424v2-3 425v2-3 426v2-3 427v2-3 428v2-3 429v2-3 430v2-3 431v0-1 432v0-1 433v0-1 434v0-1 435v0-1 436v0-1 437v0-1 438v0-1 439v0-1 440v0-1 441v0-1 442v0-1 443v0-1 444v0-1 445v0-1 446v0-1 447v0-1 448v0-1 449v0-1 450v0-1 451v0-1 452v0-1 453v0-1 454v0-1 455v0-1 456v0-1 457v0-1 458v0-1 459v0-1 460v0-1 461v0-1 462v0-1 463v0-1 464v0-1 465v0-1 466v0-1 467v0-1 468v0-1 469v0-1 470v0-1 471v0-1 472v0-1 473v0-1 474v0-1 475v0-1 476v0-1 477v0-1 478v0-1 " · `lalign_axis4` = "uaxis" · `lalign_group5` = "335v2-3 336v2-3 337v2-3 338v2-3 339v2-3 340v2-3 341v2-3 342v2-3 343v2-3 344v2-3 345v2-3 346v2-3 347v2-3 348v2-3 349v2-3 350v2-3 351v2-3 352v2-3 353v2-3 354v2-3 355v2-3 356v2-3 357v2-3 358v2-3 359v2-3 360v2-3 361v2-3 362v2-3 363v2-3 364v2-3 365v2-3 366v2-3 367v2-3 368v2-3 369v2-3 370v2-3 371v2-3 372v2-3 373v2-3 374v2-3 375v2-3 376v2-3 377v2-3 378v2-3 379v2-3 380v2-3 381v2-3 382v2-3 383v0-1 384v0-1 385v0-1 386v0-1 387v0-1 388v0-1 389v0-1 390v0-1 391v0-1 392v0-1 393v0-1 394v0-1 395v0-1 396v0-1 397v0-1 398v0-1 399v0-1 400v0-1 401v0-1 402v0-1 403v0-1 404v0-1 405v0-1 406v0-1 407v0-1 408v0-1 409v0-1 410v0-1 411v0-1 412v0-1 413v0-1 414v0-1 415v0-1 416v0-1 417v0-1 418v0-1 419v0-1 420v0-1 421v0-1 422v0-1 423v0-1 424v0-1 425v0-1 426v0-1 427v0-1 428v0-1 429v0-1 430v0-1 " · `lalign_axis5` = "uaxis" · `lalign_group6` = "287v2-3 288v2-3 289v2-3 290v2-3 291v2-3 292v2-3 293v2-3 294v2-3 295v2-3 296v2-3 297v2-3 298v2-3 299v2-3 300v2-3 301v2-3 302v2-3 303v2-3 304v2-3 305v2-3 306v2-3 307v2-3 308v2-3 309v2-3 310v2-3 311v2-3 312v2-3 313v2-3 314v2-3 315v2-3 316v2-3 317v2-3 318v2-3 319v2-3 320v2-3 321v2-3 322v2-3 323v2-3 324v2-3 325v2-3 326v2-3 327v2-3 328v2-3 329v2-3 330v2-3 331v2-3 332v2-3 333v2-3 334v2-3 335v0-1 336v0-1 337v0-1 338v0-1 339v0-1 340v0-1 341v0-1 342v0-1 343v0-1 344v0-1 345v0-1 346v0-1 347v0-1 348v0-1 349v0-1 350v0-1 351v0-1 352v0-1 353v0-1 354v0-1 355v0-1 356v0-1 357v0-1 358v0-1 359v0-1 360v0-1 361v0-1 362v0-1 363v0-1 364v0-1 365v0-1 366v0-1 367v0-1 368v0-1 369v0-1 370v0-1 371v0-1 372v0-1 373v0-1 374v0-1 375v0-1 376v0-1 377v0-1 378v0-1 379v0-1 380v0-1 381v0-1 382v0-1 " · `lalign_axis6` = "uaxis" · `lalign_group7` = "239v2-3 240v2-3 241v2-3 242v2-3 243v2-3 244v2-3 245v2-3 246v2-3 247v2-3 248v2-3 249v2-3 250v2-3 251v2-3 252v2-3 253v2-3 254v2-3 255v2-3 256v2-3 257v2-3 258v2-3 259v2-3 260v2-3 261v2-3 262v2-3 263v2-3 264v2-3 265v2-3 266v2-3 267v2-3 268v2-3 269v2-3 270v2-3 271v2-3 272v2-3 273v2-3 274v2-3 275v2-3 276v2-3 277v2-3 278v2-3 279v2-3 280v2-3 281v2-3 282v2-3 283v2-3 284v2-3 285v2-3 286v2-3 287v0-1 288v0-1 289v0-1 290v0-1 291v0-1 292v0-1 293v0-1 294v0-1 295v0-1 296v0-1 297v0-1 298v0-1 299v0-1 300v0-1 301v0-1 302v0-1 303v0-1 304v0-1 305v0-1 306v0-1 307v0-1 308v0-1 309v0-1 310v0-1 311v0-1 312v0-1 313v0-1 314v0-1 315v0-1 316v0-1 317v0-1 318v0-1 319v0-1 320v0-1 321v0-1 322v0-1 323v0-1 324v0-1 325v0-1 326v0-1 327v0-1 328v0-1 329v0-1 330v0-1 331v0-1 332v0-1 333v0-1 334v0-1 " · `lalign_axis7` = "uaxis" · `lalign_group8` = "191v2-3 192v2-3 193v2-3 194v2-3 195v2-3 196v2-3 197v2-3 198v2-3 199v2-3 200v2-3 201v2-3 202v2-3 203v2-3 204v2-3 205v2-3 206v2-3 207v2-3 208v2-3 209v2-3 210v2-3 211v2-3 212v2-3 213v2-3 214v2-3 215v2-3 216v2-3 217v2-3 218v2-3 219v2-3 220v2-3 221v2-3 222v2-3 223v2-3 224v2-3 225v2-3 226v2-3 227v2-3 228v2-3 229v2-3 230v2-3 231v2-3 232v2-3 233v2-3 234v2-3 235v2-3 236v2-3 237v2-3 238v2-3 239v0-1 240v0-1 241v0-1 242v0-1 243v0-1 244v0-1 245v0-1 246v0-1 247v0-1 248v0-1 249v0-1 250v0-1 251v0-1 252v0-1 253v0-1 254v0-1 255v0-1 256v0-1 257v0-1 258v0-1 259v0-1 260v0-1 261v0-1 262v0-1 263v0-1 264v0-1 265v0-1 266v0-1 267v0-1 268v0-1 269v0-1 270v0-1 271v0-1 272v0-1 273v0-1 274v0-1 275v0-1 276v0-1 277v0-1 278v0-1 279v0-1 280v0-1 281v0-1 282v0-1 283v0-1 284v0-1 285v0-1 286v0-1 " · `lalign_axis8` = "uaxis" · `lalign_group9` = "143v2-3 144v2-3 145v2-3 146v2-3 147v2-3 148v2-3 149v2-3 150v2-3 151v2-3 152v2-3 153v2-3 154v2-3 155v2-3 156v2-3 157v2-3 158v2-3 159v2-3 160v2-3 161v2-3 162v2-3 163v2-3 164v2-3 165v2-3 166v2-3 167v2-3 168v2-3 169v2-3 170v2-3 171v2-3 172v2-3 173v2-3 174v2-3 175v2-3 176v2-3 177v2-3 178v2-3 179v2-3 180v2-3 181v2-3 182v2-3 183v2-3 184v2-3 185v2-3 186v2-3 187v2-3 188v2-3 189v2-3 190v2-3 191v0-1 192v0-1 193v0-1 194v0-1 195v0-1 196v0-1 197v0-1 198v0-1 199v0-1 200v0-1 201v0-1 202v0-1 203v0-1 204v0-1 205v0-1 206v0-1 207v0-1 208v0-1 209v0-1 210v0-1 211v0-1 212v0-1 213v0-1 214v0-1 215v0-1 216v0-1 217v0-1 218v0-1 219v0-1 220v0-1 221v0-1 222v0-1 223v0-1 224v0-1 225v0-1 226v0-1 227v0-1 228v0-1 229v0-1 230v0-1 231v0-1 232v0-1 233v0-1 234v0-1 235v0-1 236v0-1 237v0-1 238v0-1 " · `lalign_axis9` = "uaxis" · `lalign_group10` = "95v2-3 96v2-3 97v2-3 98v2-3 99v2-3 100v2-3 101v2-3 102v2-3 103v2-3 104v2-3 105v2-3 106v2-3 107v2-3 108v2-3 109v2-3 110v2-3 111v2-3 112v2-3 113v2-3 114v2-3 115v2-3 116v2-3 117v2-3 118v2-3 119v2-3 120v2-3 121v2-3 122v2-3 123v2-3 124v2-3 125v2-3 126v2-3 127v2-3 128v2-3 129v2-3 130v2-3 131v2-3 132v2-3 133v2-3 134v2-3 135v2-3 136v2-3 137v2-3 138v2-3 139v2-3 140v2-3 141v2-3 142v2-3 143v0-1 144v0-1 145v0-1 146v0-1 147v0-1 148v0-1 149v0-1 150v0-1 151v0-1 152v0-1 153v0-1 154v0-1 155v0-1 156v0-1 157v0-1 158v0-1 159v0-1 160v0-1 161v0-1 162v0-1 163v0-1 164v0-1 165v0-1 166v0-1 167v0-1 168v0-1 169v0-1 170v0-1 171v0-1 172v0-1 173v0-1 174v0-1 175v0-1 176v0-1 177v0-1 178v0-1 179v0-1 180v0-1 181v0-1 182v0-1 183v0-1 184v0-1 185v0-1 186v0-1 187v0-1 188v0-1 189v0-1 190v0-1 " · `lalign_axis10` = "uaxis" · `lalign_group11` = "623v2-3 624v2-3 625v2-3 626v2-3 627v2-3 628v2-3 629v2-3 630v2-3 631v2-3 632v2-3 633v2-3 634v2-3 635v2-3 636v2-3 637v2-3 638v2-3 639v2-3 640v2-3 641v2-3 642v2-3 643v2-3 644v2-3 645v2-3 646v2-3 647v2-3 648v2-3 649v2-3 650v2-3 651v2-3 652v2-3 653v2-3 654v2-3 655v2-3 656v2-3 657v2-3 658v2-3 659v2-3 660v2-3 661v2-3 662v2-3 663v2-3 664v2-3 665v2-3 666v2-3 667v2-3 668v2-3 669v2-3 670v2-3 " · `lalign_axis11` = "uaxis" · `lalign_group12` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 24v0-1 25v0-1 26v0-1 27v0-1 28v0-1 29v0-1 30v0-1 31v0-1 32v0-1 33v0-1 34v0-1 35v0-1 36v0-1 37v0-1 38v0-1 39v0-1 40v0-1 41v0-1 42v0-1 43v0-1 44v0-1 45v0-1 46v0-1 671v0-1 " · `lalign_axis12` = "uaxis" · `lalign_group13` = "0v2-3 1v2-3 2v2-3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v2-3 12v2-3 13v2-3 14v2-3 15v2-3 16v2-3 17v2-3 18v2-3 19v2-3 20v2-3 21v2-3 22v2-3 23v2-3 24v2-3 25v2-3 26v2-3 27v2-3 28v2-3 29v2-3 30v2-3 31v2-3 32v2-3 33v2-3 34v2-3 35v2-3 36v2-3 37v2-3 38v2-3 39v2-3 40v2-3 41v2-3 42v2-3 43v2-3 44v2-3 45v2-3 46v2-3 47v0-1 48v0-1 49v0-1 50v0-1 51v0-1 52v0-1 53v0-1 54v0-1 55v0-1 56v0-1 57v0-1 58v0-1 59v0-1 60v0-1 61v0-1 62v0-1 63v0-1 64v0-1 65v0-1 66v0-1 67v0-1 68v0-1 69v0-1 70v0-1 71v0-1 72v0-1 73v0-1 74v0-1 75v0-1 76v0-1 77v0-1 78v0-1 79v0-1 80v0-1 81v0-1 82v0-1 83v0-1 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0-1 92v0-1 93v0-1 94v0-1 671v2-3 " · `lalign_axis13` = "uaxis" · `lalign_group14` = "47v2-3 48v2-3 49v2-3 50v2-3 51v2-3 52v2-3 53v2-3 54v2-3 55v2-3 56v2-3 57v2-3 58v2-3 59v2-3 60v2-3 61v2-3 62v2-3 63v2-3 64v2-3 65v2-3 66v2-3 67v2-3 68v2-3 69v2-3 70v2-3 71v2-3 72v2-3 73v2-3 74v2-3 75v2-3 76v2-3 77v2-3 78v2-3 79v2-3 80v2-3 81v2-3 82v2-3 83v2-3 84v2-3 85v2-3 86v2-3 87v2-3 88v2-3 89v2-3 90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v0-1 96v0-1 97v0-1 98v0-1 99v0-1 100v0-1 101v0-1 102v0-1 103v0-1 104v0-1 105v0-1 106v0-1 107v0-1 108v0-1 109v0-1 110v0-1 111v0-1 112v0-1 113v0-1 114v0-1 115v0-1 116v0-1 117v0-1 118v0-1 119v0-1 120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 142v0-1 " · `lalign_axis14` = "uaxis"

#### `/GT_plant_on_001/Int_fancy_column_001_top` — `groupcreate`
- inputs: 0 ← `uvflatten3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/GT_plant_on_001/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `Int_fancy_column_001_top`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = -1 1 1

#### `/GT_plant_on_001/convert3` — `convert`
- inputs: 0 ← `revolve2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 1 · `divv` = 2 · `orderu` = 4

#### `/GT_plant_on_001/knife5` — `knife`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = -0.0016588568687438965 1.8528556823730469 1.113761305809021 · `dir` = 0 1 0

#### `/GT_plant_on_001/blast4` — `blast`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1024)]: `group` = 0-191 · `negate` = "off"

#### `/GT_plant_on_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=2149)]: `group` = 0-23 · `dist` = 0.020914023742079735 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/GT_plant_on_001/blast5` — `blast`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=1024)]: `group` = "48-72 97" · `negate` = "off"

#### `/GT_plant_on_001/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=744)]: `splitloc` = 31e1:0.233168 · `pathtype` = "quadcut"

#### `/GT_plant_on_001/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=2149)]: `group` = "48 50 52 54 56 58 60 62 64 66 68 70 72 74 76 78 80 82 84 86 88 90 92 94" · `dist` = 0.006830414291471243 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/GT_plant_on_001/blast6` — `blast`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=1024)]: `group` = "96-112 137-145" · `negate` = "off"

#### `/GT_plant_on_001/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=744)]: `splitloc` = 91e0:0.522455 · `pathtype` = "quadcut"

#### `/GT_plant_on_001/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=2149)]: `group` = "97 99 101 103 105 107 109 111 113 115 117 119 121 123 125 127 129 131 133 135 137 139 141 143" · `dist` = 0.00828375294804573 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/GT_plant_on_001/blast7` — `blast`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=1024)]: `group` = "144-165 190-193" · `negate` = "off"

#### `/GT_plant_on_001/edit9` — `edit`
- inputs: 0 ← `blast7`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = "151-152 155 157 159-160 162 164 166 168 170 172 174 176 178 180 182 184 186 188 190 192 194 196 198" · `grouptype` = "points" · `t` = 0 -1.7197530269622803 0 · `s` = 1 1 1 · `p` = 0 1.7197530269622803 1.0294792652130127 · `leadislandhint` = 198 · `distmetric` = "surface"

#### `/GT_plant_on_001/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `edit9`
- parms [defaults: consensus(n=744)]: `splitloc` = 12e3:0.139738 · `pathtype` = "quadcut"

#### `/GT_plant_on_001/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=2149)]: `group` = "144 146 148 150 152 154 156 158 160 162 164 166 168 170 172 174 176 178 180 182 184 186 188 190" · `dist` = -0.020366419106721878 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/GT_plant_on_001/blast8` — `blast`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=1024)]: `group` = "204 229" · `negate` = "off"

#### `/GT_plant_on_001/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=385)]: `group` = p0-1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-24 · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/GT_plant_on_001/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = "" · `alignments` = 16 · `layoutseamgroup` = "" · `lalignments` = 16 · `align_group0` = "1v1-2 2v0 2v3 37v0-1 38v2-3 49v1-2 50v0 50v3 93v0-1 94v2-3 117v2-3 118v0-1 121v1-2 122v0 122v3 165v2-3 166v0-1 189v0-1 190v2-3 225v1-2 226v0 226v3 229v1-2 230v0 230v3 241v0 241v3 242v1-2 " · `align_axis0` = "uaxis" · `align_group1` = "168v1-2 169v1-2 170v1-2 171v1-2 172v1-2 173v1-2 174v1-2 175v1-2 176v1-2 177v1-2 178v1-2 179v1-2 180v1-2 181v1-2 182v1-2 183v1-2 184v1-2 185v1-2 186v1-2 187v1-2 188v1-2 189v1-2 190v1-2 191v1-2 192v2-3 193v2-3 194v2-3 195v2-3 196v2-3 197v2-3 198v2-3 199v2-3 200v2-3 201v2-3 202v2-3 203v2-3 228v2-3 229v2-3 230v2-3 231v2-3 232v2-3 233v2-3 234v2-3 235v2-3 236v2-3 237v2-3 238v2-3 239v2-3 " · `align_axis1` = "vaxis" · `align_group2` = "96v0 96v3 97v0 97v3 98v0 98v3 99v0 99v3 100v0 100v3 101v0 101v3 102v0 102v3 103v0 103v3 104v0 104v3 105v0 105v3 106v0 106v3 107v0 107v3 108v0 108v3 109v0 109v3 110v0 110v3 111v0 111v3 112v0 112v3 113v0 113v3 114v0 114v3 115v0 115v3 116v0 116v3 117v0 117v3 118v0 118v3 119v0 119v3 120v2-3 121v2-3 122v2-3 123v2-3 124v2-3 125v2-3 126v2-3 127v2-3 128v2-3 129v2-3 130v2-3 131v2-3 132v2-3 133v2-3 134v2-3 135v2-3 136v2-3 137v2-3 138v2-3 139v2-3 140v2-3 141v2-3 142v2-3 143v2-3 " · `align_axis2` = "vaxis" · `align_group3` = "22v1-2 23v0 23v3 46v2-3 47v0-1 70v1-2 71v0 71v3 74v2-3 75v0-1 98v0-1 99v2-3 142v1-2 143v0 143v3 154v0-1 155v2-3 178v2-3 179v0-1 202v1-2 203v0 203v3 204v1-2 205v0 205v3 262v0 262v3 263v1-2 " · `align_axis3` = "uaxis" · `align_group4` = "96v1-2 97v1-2 98v1-2 99v1-2 100v1-2 101v1-2 102v1-2 103v1-2 104v1-2 105v1-2 106v1-2 107v1-2 108v1-2 109v1-2 110v1-2 111v1-2 112v1-2 113v1-2 114v1-2 115v1-2 116v1-2 117v1-2 118v1-2 119v1-2 " · `align_axis4` = "vaxis" · `align_group5` = "0v1-2 1v0 1v3 38v0-1 39v2-3 48v1-2 49v0 49v3 94v0-1 95v2-3 118v2-3 119v0-1 120v1-2 121v0 121v3 166v2-3 167v0-1 190v0-1 191v2-3 226v1-2 227v0 227v3 228v1-2 229v0 229v3 240v0 240v3 241v1-2 " · `align_axis5` = "uaxis" · `align_group6` = "24v0 24v3 25v0 25v3 26v0 26v3 27v0 27v3 28v0 28v3 29v0 29v3 30v0 30v3 31v0 31v3 32v0 32v3 33v0 33v3 34v0 34v3 35v0 35v3 36v0 36v3 37v0 37v3 38v0 38v3 39v0 39v3 40v0 40v3 41v0 41v3 42v0 42v3 43v0 43v3 44v0 44v3 45v0 45v3 46v0 46v3 47v0 47v3 48v0-1 49v0-1 50v0-1 51v0-1 52v0-1 53v0-1 54v0-1 55v0-1 56v0-1 57v0-1 58v0-1 59v0-1 60v0-1 61v0-1 62v0-1 63v0-1 64v0-1 65v0-1 66v0-1 67v0-1 68v0-1 69v0-1 70v0-1 71v0-1 " · `align_axis6` = "vaxis" · `align_group7` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 240v0-1 241v0-1 242v0-1 243v0-1 244v0-1 245v0-1 246v0-1 247v0-1 248v0-1 249v0-1 250v0-1 251v0-1 252v0-1 253v0-1 254v0-1 255v0-1 256v0-1 257v0-1 258v0-1 259v0-1 260v0-1 261v0-1 262v0-1 263v0-1 " · `align_axis7` = "vaxis" · `align_group8` = "0v2-3 1v2-3 2v2-3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v2-3 12v2-3 13v2-3 14v2-3 15v2-3 16v2-3 17v2-3 18v2-3 19v2-3 20v2-3 21v2-3 22v2-3 23v2-3 24v1-2 25v1-2 26v1-2 27v1-2 28v1-2 29v1-2 30v1-2 31v1-2 32v1-2 33v1-2 34v1-2 35v1-2 36v1-2 37v1-2 38v1-2 39v1-2 40v1-2 41v1-2 42v1-2 43v1-2 44v1-2 45v1-2 46v1-2 47v1-2 " · `align_axis8` = "vaxis" · `align_group9` = "72v0 72v3 73v0 73v3 74v0 74v3 75v0 75v3 76v0 76v3 77v0 77v3 78v0 78v3 79v0 79v3 80v0 80v3 81v0 81v3 82v0 82v3 83v0 83v3 84v0 84v3 85v0 85v3 86v0 86v3 87v0 87v3 88v0 88v3 89v0 89v3 90v0 90v3 91v0 91v3 92v0 92v3 93v0 93v3 94v0 94v3 95v0 95v3 120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 142v0-1 143v0-1 " · `align_axis9` = "vaxis" · `align_group10` = "48v2-3 49v2-3 50v2-3 51v2-3 52v2-3 53v2-3 54v2-3 55v2-3 56v2-3 57v2-3 58v2-3 59v2-3 60v2-3 61v2-3 62v2-3 63v2-3 64v2-3 65v2-3 66v2-3 67v2-3 68v2-3 69v2-3 70v2-3 71v2-3 72v1-2 73v1-2 74v1-2 75v1-2 76v1-2 77v1-2 78v1-2 79v1-2 80v1-2 81v1-2 82v1-2 83v1-2 84v1-2 85v1-2 86v1-2 87v1-2 88v1-2 89v1-2 90v1-2 91v1-2 92v1-2 93v1-2 94v1-2 95v1-2 " · `align_axis10` = "vaxis" · `align_group11` = "21v1-2 22v0 22v3 45v2-3 46v0-1 69v1-2 70v0 70v3 73v2-3 74v0-1 97v0-1 98v2-3 141v1-2 142v0 142v3 153v0-1 154v2-3 177v2-3 178v0-1 201v1-2 202v0 202v3 205v1-2 206v0 206v3 261v0 261v3 262v1-2 " · `align_axis11` = "uaxis" · `align_group12` = "11v1-2 12v0 12v3 27v0-1 28v2-3 59v1-2 60v0 60v3 83v0-1 84v2-3 107v2-3 108v0-1 131v1-2 132v0 132v3 144v2-3 156v0-1 168v0-1 180v2-3 192v0 192v3 215v1-2 216v0 216v3 239v1-2 251v0 251v3 252v1-2 " · `align_axis12` = "uaxis" · `align_group13` = "0v0 0v3 39v0-1 48v0 48v3 95v0-1 119v2-3 120v0 120v3 167v2-3 191v0-1 227v1-2 228v0 228v3 240v1-2 " · `align_axis13` = "uaxis" · `align_group14` = "23v1-2 47v2-3 71v1-2 75v2-3 99v0-1 143v1-2 155v0-1 179v2-3 203v1-2 204v0 204v3 263v0 263v3 " · `align_axis14` = "uaxis" · `align_group15` = "192v0-1 193v0-1 194v0-1 195v0-1 196v0-1 197v0-1 198v0-1 199v0-1 200v0-1 201v0-1 202v0-1 203v0-1 228v0-1 229v0-1 230v0-1 231v0-1 232v0-1 233v0-1 234v0-1 235v0-1 236v0-1 237v0-1 238v0-1 239v0-1 " · `align_axis15` = "vaxis" · `lalign_group0` = "1v1-2 2v0 2v3 37v0-1 38v2-3 49v1-2 50v0 50v3 93v0-1 94v2-3 117v2-3 118v0-1 121v1-2 122v0 122v3 165v2-3 166v0-1 189v0-1 190v2-3 225v1-2 226v0 226v3 229v1-2 230v0 230v3 241v0 241v3 242v1-2 " · `lalign_axis0` = "uaxis" · `lalign_group1` = "168v1-2 169v1-2 170v1-2 171v1-2 172v1-2 173v1-2 174v1-2 175v1-2 176v1-2 177v1-2 178v1-2 179v1-2 180v1-2 181v1-2 182v1-2 183v1-2 184v1-2 185v1-2 186v1-2 187v1-2 188v1-2 189v1-2 190v1-2 191v1-2 192v2-3 193v2-3 194v2-3 195v2-3 196v2-3 197v2-3 198v2-3 199v2-3 200v2-3 201v2-3 202v2-3 203v2-3 228v2-3 229v2-3 230v2-3 231v2-3 232v2-3 233v2-3 234v2-3 235v2-3 236v2-3 237v2-3 238v2-3 239v2-3 " · `lalign_axis1` = "vaxis" · `lalign_group2` = "96v0 96v3 97v0 97v3 98v0 98v3 99v0 99v3 100v0 100v3 101v0 101v3 102v0 102v3 103v0 103v3 104v0 104v3 105v0 105v3 106v0 106v3 107v0 107v3 108v0 108v3 109v0 109v3 110v0 110v3 111v0 111v3 112v0 112v3 113v0 113v3 114v0 114v3 115v0 115v3 116v0 116v3 117v0 117v3 118v0 118v3 119v0 119v3 120v2-3 121v2-3 122v2-3 123v2-3 124v2-3 125v2-3 126v2-3 127v2-3 128v2-3 129v2-3 130v2-3 131v2-3 132v2-3 133v2-3 134v2-3 135v2-3 136v2-3 137v2-3 138v2-3 139v2-3 140v2-3 141v2-3 142v2-3 143v2-3 " · `lalign_axis2` = "vaxis" · `lalign_group3` = "22v1-2 23v0 23v3 46v2-3 47v0-1 70v1-2 71v0 71v3 74v2-3 75v0-1 98v0-1 99v2-3 142v1-2 143v0 143v3 154v0-1 155v2-3 178v2-3 179v0-1 202v1-2 203v0 203v3 204v1-2 205v0 205v3 262v0 262v3 263v1-2 " · `lalign_axis3` = "uaxis" · `lalign_group4` = "96v1-2 97v1-2 98v1-2 99v1-2 100v1-2 101v1-2 102v1-2 103v1-2 104v1-2 105v1-2 106v1-2 107v1-2 108v1-2 109v1-2 110v1-2 111v1-2 112v1-2 113v1-2 114v1-2 115v1-2 116v1-2 117v1-2 118v1-2 119v1-2 " · `lalign_axis4` = "vaxis" · `lalign_group5` = "0v1-2 1v0 1v3 38v0-1 39v2-3 48v1-2 49v0 49v3 94v0-1 95v2-3 118v2-3 119v0-1 120v1-2 121v0 121v3 166v2-3 167v0-1 190v0-1 191v2-3 226v1-2 227v0 227v3 228v1-2 229v0 229v3 240v0 240v3 241v1-2 " · `lalign_axis5` = "uaxis" · `lalign_group6` = "24v0 24v3 25v0 25v3 26v0 26v3 27v0 27v3 28v0 28v3 29v0 29v3 30v0 30v3 31v0 31v3 32v0 32v3 33v0 33v3 34v0 34v3 35v0 35v3 36v0 36v3 37v0 37v3 38v0 38v3 39v0 39v3 40v0 40v3 41v0 41v3 42v0 42v3 43v0 43v3 44v0 44v3 45v0 45v3 46v0 46v3 47v0 47v3 48v0-1 49v0-1 50v0-1 51v0-1 52v0-1 53v0-1 54v0-1 55v0-1 56v0-1 57v0-1 58v0-1 59v0-1 60v0-1 61v0-1 62v0-1 63v0-1 64v0-1 65v0-1 66v0-1 67v0-1 68v0-1 69v0-1 70v0-1 71v0-1 " · `lalign_axis6` = "vaxis" · `lalign_group7` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 240v0-1 241v0-1 242v0-1 243v0-1 244v0-1 245v0-1 246v0-1 247v0-1 248v0-1 249v0-1 250v0-1 251v0-1 252v0-1 253v0-1 254v0-1 255v0-1 256v0-1 257v0-1 258v0-1 259v0-1 260v0-1 261v0-1 262v0-1 263v0-1 " · `lalign_axis7` = "vaxis" · `lalign_group8` = "0v2-3 1v2-3 2v2-3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v2-3 12v2-3 13v2-3 14v2-3 15v2-3 16v2-3 17v2-3 18v2-3 19v2-3 20v2-3 21v2-3 22v2-3 23v2-3 24v1-2 25v1-2 26v1-2 27v1-2 28v1-2 29v1-2 30v1-2 31v1-2 32v1-2 33v1-2 34v1-2 35v1-2 36v1-2 37v1-2 38v1-2 39v1-2 40v1-2 41v1-2 42v1-2 43v1-2 44v1-2 45v1-2 46v1-2 47v1-2 " · `lalign_axis8` = "vaxis" · `lalign_group9` = "72v0 72v3 73v0 73v3 74v0 74v3 75v0 75v3 76v0 76v3 77v0 77v3 78v0 78v3 79v0 79v3 80v0 80v3 81v0 81v3 82v0 82v3 83v0 83v3 84v0 84v3 85v0 85v3 86v0 86v3 87v0 87v3 88v0 88v3 89v0 89v3 90v0 90v3 91v0 91v3 92v0 92v3 93v0 93v3 94v0 94v3 95v0 95v3 120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 142v0-1 143v0-1 " · `lalign_axis9` = "vaxis" · `lalign_group10` = "48v2-3 49v2-3 50v2-3 51v2-3 52v2-3 53v2-3 54v2-3 55v2-3 56v2-3 57v2-3 58v2-3 59v2-3 60v2-3 61v2-3 62v2-3 63v2-3 64v2-3 65v2-3 66v2-3 67v2-3 68v2-3 69v2-3 70v2-3 71v2-3 72v1-2 73v1-2 74v1-2 75v1-2 76v1-2 77v1-2 78v1-2 79v1-2 80v1-2 81v1-2 82v1-2 83v1-2 84v1-2 85v1-2 86v1-2 87v1-2 88v1-2 89v1-2 90v1-2 91v1-2 92v1-2 93v1-2 94v1-2 95v1-2 " · `lalign_axis10` = "vaxis" · `lalign_group11` = "21v1-2 22v0 22v3 45v2-3 46v0-1 69v1-2 70v0 70v3 73v2-3 74v0-1 97v0-1 98v2-3 141v1-2 142v0 142v3 153v0-1 154v2-3 177v2-3 178v0-1 201v1-2 202v0 202v3 205v1-2 206v0 206v3 261v0 261v3 262v1-2 " · `lalign_axis11` = "uaxis" · `lalign_group12` = "11v1-2 12v0 12v3 27v0-1 28v2-3 59v1-2 60v0 60v3 83v0-1 84v2-3 107v2-3 108v0-1 131v1-2 132v0 132v3 144v2-3 156v0-1 168v0-1 180v2-3 192v0 192v3 215v1-2 216v0 216v3 239v1-2 251v0 251v3 252v1-2 " · `lalign_axis12` = "uaxis" · `lalign_group13` = "0v0 0v3 39v0-1 48v0 48v3 95v0-1 119v2-3 120v0 120v3 167v2-3 191v0-1 227v1-2 228v0 228v3 240v1-2 " · `lalign_axis13` = "uaxis" · `lalign_group14` = "23v1-2 47v2-3 71v1-2 75v2-3 99v0-1 143v1-2 155v0-1 179v2-3 203v1-2 204v0 204v3 263v0 263v3 " · `lalign_axis14` = "uaxis" · `lalign_group15` = "192v0-1 193v0-1 194v0-1 195v0-1 196v0-1 197v0-1 198v0-1 199v0-1 200v0-1 201v0-1 202v0-1 203v0-1 228v0-1 229v0-1 230v0-1 231v0-1 232v0-1 233v0-1 234v0-1 235v0-1 236v0-1 237v0-1 238v0-1 239v0-1 " · `lalign_axis15` = "vaxis"

#### `/GT_plant_on_001/Int_fancy_column_001_column` — `groupcreate`
- inputs: 0 ← `uvflatten2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/GT_plant_on_001/LockedCurve2` — `subnet`
- extra files (locked/stashed data?): LockedCurve2.data

#### `/GT_plant_on_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.013 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/GT_plant_on_001/sweep1` — `sweep::2.0`
- inputs: 0 ← `LockedCurve2`; 1 ← `circle1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/GT_plant_on_001/uvtexture1` — `texture`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/GT_plant_on_001/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 30 1

#### `/GT_plant_on_001/copy1` — `copyxform`
- inputs: 0 ← `uvtransform2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 -15.034261940690614 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 1 · `newgroups` = "on" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/GT_plant_on_001/convert2` — `convert`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 5 · `orderu` = 4

#### `/GT_plant_on_001/delete1` — `delete`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=3347)]: `group` = copyGroup0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/GT_plant_on_001/knife2` — `knife`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0.529531717300415 2.4317073822021484 1.1422265768051147 · `dir` = -0.259396493434906 -1.4605134879275283e-7 0.965770959854126

#### `/GT_plant_on_001/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0.4697016179561615 2.4287755489349365 1.2715559005737305 · `dir` = -0.5005181431770325 -1.6286900006434735e-7 0.8657260537147522

#### `/GT_plant_on_001/connSeam1` — `groupcreate`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p262-263-264-265-266-267-268-269-270-271-272-273-274 p703-459-460-461-462-463-464 p850-204-205-206-207-208-209-851 p714-489-490-491-492-493-494-715 p764-639-640-641-642-643-644-765 p798-48-49-50-51-52-53-799 p742-573-574-575-576-577-578-743 p233-227-221-215-209-203-197-191-185-179-173-167-161-155-149-143-137-131-125-119-113-107-101-95-89-83-77-71-65-59-53-47-41-35-29-23-17-11-5 p820-114-115-116-117-118-119-821 p726-525-526-527-528-529-530-727 p836-162-163-164-165-166-167-837" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/GT_plant_on_001/blast1` — `blast`
- inputs: 0 ← `connSeam1`
- parms [defaults: consensus(n=1024)]: `group` = "5 11 17 23 29 35 41 47 53 59 65 71 77 83 89 95 101 107 113 119 125 131 137 143 149 155 161 167 173 179 185 191 197 203 209 215 221 227 233 241-242 250-252 262-264 274-276 286-288 298-300 310-312 322-324 334-336 346-348 358-360 370-372 382-384 394-396 406-408 418-420 429-430 436-437 443 449 455 461 467 473 479 485 491 497 503 509 515 521 527 533 539 545 551 557 563 569 575 581 587 593 599 605 611 617 623 629 635 641 647 653 659 665 671 673 678" · `negate` = "off"

#### `/GT_plant_on_001/blast9` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 195 · `negate` = "off"

#### `/GT_plant_on_001/copy3` — `copyxform`
- inputs: 0 ← `blast9`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 12 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 -15 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 1 · `newgroups` = "on" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/GT_plant_on_001/transform3` — `xform`
- inputs: 0 ← `copy3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 15 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 1

#### `/GT_plant_on_001/Int_fancy_column_001_trim` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/GT_plant_on_001/merge1` — `merge`
- inputs: 0 ← `uvtransform3`; 1 ← `Int_fancy_column_001_column`; 2 ← `Int_fancy_column_001_trim`

#### `/GT_plant_on_001/transform4` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX*.5` ƒ`1/$SIZEY` ƒ`1/$SIZEZ*.25` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/GT_plant_on_001/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 10

#### `/GT_plant_on_001/knife6` — `knife`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 5 1.058354377746582 · `dir` = 0 1 0

#### `/GT_plant_on_001/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 2.6 0 · `dir` = 0 1 0

#### `/GT_plant_on_001/connSeam2` — `groupcreate`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p349-348-347-346-345-344-343 p342-341-340-339-338-337-336-335-334-333-332-331-330 p326-325 p327-328-329 p11291-11290-11289-11288-11287-11286-11285-11284-11283-11282-11281-11280-11279-11278-11277-11276-11275-11274-11273-11272-11268-11267-11269-11270-11271 p11266-11265-11264-11263-11262-11261-11260-11259-11258-11257-11256-11255-11254-11253-11252-11251-11250-11249-11248-11247-11243-11242-11244-11245-11246" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/GT_plant_on_001/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `connSeam2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `connectivityoverrides` = 1 · `separatoredges` = connSeam* · `projoffset` = 1 · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/GT_plant_on_001/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout4`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `r` = 0 0 90 · `s` = 1 1 1

#### `/GT_plant_on_001/reverse1` — `reverse`
- inputs: 0 ← `uvtransform1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/GT_plant_on_001/color1` — `color`
- inputs: 0 ← `reverse1`
- parms: `group` = Int_fancy_column_001_column · `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/GT_plant_on_001/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = "y_column_001_column Int_fancy_column_001_top" · `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/GT_plant_on_001/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = Int_fancy_column_001_trim · `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/GT_plant_on_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=1061)]: `group1` = "copyGroup* connSeam*"

#### `/GT_plant_on_001/attribdelete4` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/GT_plant_on_001/edit1` — `edit`
- inputs: 0 ← `attribdelete4`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = p538-537-536-535-534-533-532-531-530-529-528-527-526-525-524-523-522-521-520-519-518-517-516-515-514-513-512-511-510-509-508-507-506-505-504-503-502-501-500-499-498-497-496-495-494-493-492-491-490 · `grouptype` = "edges" · `t` = 0 -0.014716148376464844 0 · `s` = 1 1 1 · `p` = 4.172325134277344e-7 9.270865440368652 14.23759651184082 · `leadislandhint` = p491-490 · `distmetric` = "surface"

#### `/GT_plant_on_001/normal4` — `normal`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/GT_plant_on_001/null2` — `null` [display, render]
- inputs: 0 ← `normal4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/GT_plant_on_001/LockedCurve1` (2 nodes, context Sop)


#### `/GT_plant_on_001/LockedCurve1/curve1` — `curve`
- extra files (locked/stashed data?): curve1.data
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0,0,1.1 0,2,1.1 0,2,1.1 0,2,1.1 0,2,1.1 0,2.4,1.1 0,2.7,1.4 0,3,1.7 0,3,2 " · `close` = "off"

#### `/GT_plant_on_001/LockedCurve1/output0` — `output` [display, render]
- inputs: 0 ← `curve1`
- parms: `outputidx` = 0

### Network `/GT_plant_on_001/LockedCurve2` (3 nodes, context Sop)


#### `/GT_plant_on_001/LockedCurve2/curve2` — `curve`
- extra files (locked/stashed data?): curve2.data
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0.0974397,1.85352,1.02611 0.103369,1.97261,1.0277 0.119465,2.11173,1.03201 0.151468,2.26072,1.04059 0.207761,2.41758,1.05567 0.297385,2.58234,1.07968 0.433431,2.75044,1.11614 0.64517,2.89887,1.17287 0.965926,3,1.25882 0.982963,3,1.12941 1,3,1 0.667929,2.89887,1 0.44872,2.75044,1 0.307876,2.58234,1 0.21509,2.41758,1 0.156811,2.26072,1 0.123679,2.11173,1 0.105193,1.97261,1.01385 0.100877,1.85352,1 " · `close` = "off"

#### `/GT_plant_on_001/LockedCurve2/edit6` — `edit` [display, render]
- inputs: 0 ← `curve2`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 8 · `grouptype` = "points" · `t` = -0.0749310851097107 -0.023624181747436523 -0.02007770538330078 · `s` = 1 1 1 · `p` = 0.9659259915351868 3 1.2588200569152832 · `leadislandhint` = 8 · `distmetric` = "surface"

#### `/GT_plant_on_001/LockedCurve2/output0` — `output`
- inputs: 0 ← `edit6`
- parms: `outputidx` = 0

### Network `/subnet1` (2 nodes, context Sop)


#### `/subnet1/file1` — `file` [display, render]
- extra files (locked/stashed data?): file1.data
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/arch/gothic/details/GT_rect_tile_01_LR.bgeo.sc · `index` = ƒ`$FF-ch("f1")`

#### `/subnet1/output0` — `output`
- inputs: 0 ← `file1`
- parms: `outputidx` = 0

### Network `/WoodPaneling_001` (83 nodes, context Sop)


#### `/WoodPaneling_001/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 9.600000187754631 2.0139612555503845 · `t` = -5.000000096857548 1.5930195152759552 0 · `r` = 0 0 0 · `rows` = 4 · `cols` = 14

#### `/WoodPaneling_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.05 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.112 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.082 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.046 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.02 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/blast1` — `blast` [template]
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=1024)]: `group` = "152-155 308-311 464-467 620-623 776-779 818 971-974" · `negate` = "on"

#### `/WoodPaneling_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WoodPaneling_001/blast3` — `blast`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1024)]: `group` = "1 3 5 7 9 11 13 15 17 19-20 22 24" · `negate` = "off"

#### `/WoodPaneling_001/color4` — `color`
- inputs: 0 ← `blast3`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WoodPaneling_001/blast4` — `blast`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1024)]: `group` = "1 3 5 7 9 11 13 15 17 19-20 22 24" · `negate` = "on"

#### `/WoodPaneling_001/blast7` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = 8-12 · `negate` = "off"

#### `/WoodPaneling_001/color5` — `color`
- inputs: 0 ← `blast7`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WoodPaneling_001/blast6` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = 8-12 · `negate` = "on"

#### `/WoodPaneling_001/color6` — `color`
- inputs: 0 ← `blast6`
- parms: `class` = 3 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WoodPaneling_001/object_merge1` — `object_merge`
- extra files (locked/stashed data?): object_merge1.data
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../../../trim/TRIM_BASE_001

#### `/WoodPaneling_001/transform3` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` ƒ`-$YMAX` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.5 · `p` = ƒ`$XMAX` ƒ`$YMIN` ƒ`$CEZ`

#### `/WoodPaneling_001/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.6000000238418579 -0.15000000596046448 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WoodPaneling_001/knife3` — `knife`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = -4.700000286102295 -0.292499840259552 -0.14999976754188538 · `dir` = 1 -6.123234262925839e-17 0

#### `/WoodPaneling_001/blast12` — `blast`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1024)]: `group` = 0-26 · `negate` = "off"

#### `/WoodPaneling_001/blast13` — `blast`
- inputs: 0 ← `blast12`
- parms [defaults: consensus(n=1024)]: `group` = 26 · `negate` = "off"

#### `/WoodPaneling_001/blast14` — `blast`
- inputs: 0 ← `blast13`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "off"

#### `/WoodPaneling_001/reverse1` — `reverse`
- inputs: 0 ← `blast14`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WoodPaneling_001/color7` — `color`
- inputs: 0 ← `reverse1`
- parms: `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WoodPaneling_001/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 4.69759176671505 0.15000033378601074 · `t` = -2.3500001430511475 2.075000047683716 -0.10000000149011612 · `r` = 0 0 0 · `rows` = 2 · `cols` = 43

#### `/WoodPaneling_001/grouprange1` — `grouprange`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/WoodPaneling_001/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=2149)]: `group` = group1 · `dist` = 0.043 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/transform6` — `xform`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=3618)]: `t` = 0.0012044906616210938 0.004863858222961426 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = -0.0012044906616210938 1.9999998807907104 -0.10000000149011612

#### `/WoodPaneling_001/blast15` — `blast`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=1024)]: `group` = "44 48 52 56 60 64 68 72 76 80 84 88 92 96 100 104 108 112 116 120 124" · `negate` = "off"

#### `/WoodPaneling_001/blast17` — `blast`
- inputs: 0 ← `blast15`
- parms [defaults: consensus(n=1024)]: `group` = "42 45 48 51 54 57 60 63 66 69 72 75 78 81 84 87 90 93 96 99 102" · `negate` = "on"

#### `/WoodPaneling_001/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `blast17`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WoodPaneling_001/blast16` — `blast`
- inputs: 0 ← `blast15`
- parms [defaults: consensus(n=1024)]: `group` = "42 45 48 51 54 57 60 63 66 69 72 75 78 81 84 87 90 93 96 99 102" · `negate` = "off"

#### `/WoodPaneling_001/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `blast16`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/WoodPaneling_001/merge4` — `merge`
- inputs: 0 ← `uvunwrap4`; 1 ← `uvflatten2`

#### `/WoodPaneling_001/color8` — `color`
- inputs: 0 ← `merge4`
- parms: `class` = 3 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WoodPaneling_001/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.3000001907348633 2.7500001192092896 0.29999998211860657 · `t` = -4.849999904632568 0.7750000357627869 -0.04999999701976776 · `divrate` = 4 4 4

#### `/WoodPaneling_001/knife5` — `knife`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -4.849999904632568 2 -0.04999999701976776 · `dir` = 6.123234262925839e-17 1 0

#### `/WoodPaneling_001/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -5.050000190734863 0 -0.04999999701976776 · `dir` = 6.123234262925839e-17 1 0

#### `/WoodPaneling_001/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=2149)]: `group` = 10 · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/polyextrude15` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=2149)]: `group` = 13 · `dist` = -0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/polyextrude16` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude15`
- parms [defaults: consensus(n=2149)]: `group` = 17 · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude16`
- parms [defaults: consensus(n=2149)]: `group` = 0 · `dist` = 0.06820252537727356 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/edit1` — `edit`
- inputs: 0 ← `polyextrude17`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = p30-29 · `grouptype` = "edges" · `t` = 0 -0.09999998613045769 0 · `s` = 1 1 1 · `p` = -4.849999904632568 -1.4901161193847656e-8 -0.2682025134563446 · `leadislandhint` = p30-29 · `distmetric` = "surface"

#### `/WoodPaneling_001/polybevel6` — `polybevel::3.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=385)]: `group` = p16-17-18-19-16 · `grouptype` = "edges" · `offset` = 0.014 · `filletshape` = "round" · `divisions` = 3

#### `/WoodPaneling_001/blast8` — `blast`
- inputs: 0 ← `polybevel6`
- parms [defaults: consensus(n=1024)]: `group` = "1 3 7 10 29" · `negate` = "off"

#### `/WoodPaneling_001/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=2149)]: `group` = 16 · `dist` = 0.018857747316360474 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = 36 · `dist` = 0.02 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/blast20` — `blast`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=1024)]: `group` = 2 · `negate` = "off"

#### `/WoodPaneling_001/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `blast20`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WoodPaneling_001/color9` — `color`
- inputs: 0 ← `uvunwrap5`
- parms: `class` = 3 · `color` = 1 0 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WoodPaneling_001/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 5 0.09999990463256836 0.3499999940395355 · `t` = -2.5 2.200000047683716 -0.07500000298023224 · `divrate` = 2 4 2 · `dodivs` = "on"

#### `/WoodPaneling_001/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=2149)]: `group` = 4 · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WoodPaneling_001/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=385)]: `group` = "p19-18 p17-16 p14-15 p9-8" · `grouptype` = "edges" · `offset` = 0.008 · `filletshape` = "round" · `divisions` = 1

#### `/WoodPaneling_001/blast18` — `blast`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=1024)]: `group` = "7-12 15 17" · `negate` = "off"

#### `/WoodPaneling_001/blast19` — `blast`
- inputs: 0 ← `blast18`
- parms [defaults: consensus(n=1024)]: `group` = 0-2 · `negate` = "off"

#### `/WoodPaneling_001/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `blast19`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/WoodPaneling_001/color10` — `color`
- inputs: 0 ← `uvflatten3`
- parms: `class` = 3 · `color` = 0.075 0.3 0.1875 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WoodPaneling_001/merge1` — `merge`
- inputs: 0 ← `color4`; 1 ← `color5`; 2 ← `color6`

#### `/WoodPaneling_001/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WoodPaneling_001/group1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p18-19 p16-17 p19-16 p17-18 p24-27-26-25-24" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WoodPaneling_001/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = group1 · `lalignments` = 0

#### `/WoodPaneling_001/LR_GRID` — `null`
- inputs: 0 ← `uvflatten1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WoodPaneling_001/copy1` — `copyxform`
- inputs: 0 ← `LR_GRID`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 14 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`-bbox("../LR_GRID", D_XSIZE)` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/WoodPaneling_001/copy2` — `copyxform`
- inputs: 0 ← `copy1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`-bbox("../LR_GRID", D_YSIZE)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/WoodPaneling_001/normal2` — `normal`
- inputs: 0 ← `copy2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WoodPaneling_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal2`
- parms: `dtldel` = "coverage numnonpacked"

#### `/WoodPaneling_001/transform1` — `xform`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/WoodPaneling_001/knife2` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 -0.30000001192092896 0 · `dir` = 1 0 0

#### `/WoodPaneling_001/transform2` — `xform`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.909 0.993 1 · `scale` = 1

#### `/WoodPaneling_001/knife1` — `knife`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = -5 0 0 · `dir` = 1 0 0

#### `/WoodPaneling_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "none" · `padding` = 0 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WoodPaneling_001/merge5` — `merge`
- inputs: 0 ← `color9`; 1 ← `color10`

#### `/WoodPaneling_001/merge3` — `merge`
- inputs: 0 ← `color7`; 1 ← `color8`; 2 ← `merge5`

#### `/WoodPaneling_001/transform5` — `xform`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.005000114440917969 -0.018999814987182617 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 -0.08100000023841858

#### `/WoodPaneling_001/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/WoodPaneling_001/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/WoodPaneling_001/merge6` — `merge`
- inputs: 0 ← `uvlayout3`; 1 ← `uvtransform1`

#### `/WoodPaneling_001/normal4` — `normal`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WoodPaneling_001/edit2` — `edit`
- inputs: 0 ← `normal4`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1-2 27-28 318-321 766-767 794-795 822-823 850-851 878-879 906-907 934-935" · `grouptype` = "points" · `t` = 0 -0.0025000302121043205 0 · `s` = 1 0 1 · `p` = -2.5 0.0025000302121043205 -0.04999999701976776 · `leadislandhint` = 795 · `distmetric` = "surface"

#### `/WoodPaneling_001/attribdelete2` — `attribdelete`
- inputs: 0 ← `edit2`
- parms: `dtldel` = *

#### `/WoodPaneling_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WoodPaneling_001/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
