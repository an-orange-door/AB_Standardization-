# ModulesSkyscrapers 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modules/AB.ModulesSkyscrapers.2.0.hda`
- extracted: `C:/abtmp/mx/ModulesSkyscrapers_2.0/AB_8_8Sop_1ModulesSkyscrapers_8_82.0`
- operator: `AB::ModulesSkyscrapers::2.0` label "Modules Skyscrapers"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 56
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`polysplit::2.0` 18, `edit` 6, `blast` 5, `merge` 3, `dissolve::2.0` 3, `fuse::2.0` 3, `polyextrude::2.0` 3, `groupcreate` 3, `color` 2, `copyxform` 2, `delete` 2, `grid` 1, `xform` 1, `polydoctor` 1, `polybevel::3.0` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (55 nodes, context Sop)


#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 1 1 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 3 · `cols` = 5

#### `/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=744)]: `splitloc` = 0e3:0.801377 · `pathtype` = "quadcut"

#### `/edit1` — `edit`
- inputs: 0 ← `polysplit1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p15-16 p17-15 p18-17 p19-18" · `grouptype` = "edges" · `t` = 0 0.0006885230541229248 0 · `s` = 1 1 1 · `p` = 0 -0.40068849921226501 0 · `leadislandhint` = p19-18 · `distmetric` = "surface"

#### `/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 5e0:0.101345 · `pathtype` = "quadcut"

#### `/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 9e0:0.892893 · `pathtype` = "quadcut"

#### `/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 4e2:0.876181 · `pathtype` = "quadcut"

#### `/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = 16e2:0.985887 · `pathtype` = "quadcut"

#### `/edit2` — `edit`
- inputs: 0 ← `polysplit5`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "p8-38 p13-8 p38-33-18-23-28-3" · `grouptype` = "edges" · `t` = 0.0025000125169754028 0 0 · `s` = 1 1 1 · `p` = -0.25 0 0 · `leadislandhint` = p28-3 · `distmetric` = "surface"

#### `/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 26e1:0.980554 · `pathtype` = "quadcut"

#### `/edit3` — `edit`
- inputs: 0 ← `polysplit6`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = p11-6-35-30-15-20-25-1 · `grouptype` = "edges" · `t` = -0.0025000125169754028 0 0 · `s` = 1 1 1 · `p` = 0.25 0 0 · `leadislandhint` = p25-1 · `distmetric` = "surface"

#### `/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 15e1:0.010077 · `pathtype` = "quadcut"

#### `/edit4` — `edit`
- inputs: 0 ← `polysplit7`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-1 14-15 28-29" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0.25 0 · `leadislandhint` = 29 · `distmetric` = "surface"

#### `/blast1` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = "0-1 14-15 28-29" · `negate` = "off"

#### `/edit5` — `edit`
- inputs: 0 ← `blast1`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = p19-39-18-17-15-46-16 · `grouptype` = "edges" · `t` = 0 -0.0048655271530151367 0 · `s` = 1 1 1 · `p` = 0 -0.41013446450233459 0 · `leadislandhint` = p46-16 · `distmetric` = "surface"

#### `/edit6` — `edit`
- inputs: 0 ← `edit5`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = p24-40-23-22-20-47-21 · `grouptype` = "edges" · `t` = 0 0.004999995231628418 0 · `s` = 1 1 1 · `p` = 0 -0.48999997973442078 0 · `leadislandhint` = p47-21 · `distmetric` = "surface"

#### `/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=744)]: `splitloc` = 27e3:0.732552 · `pathtype` = "quadcut"

#### `/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = 40e2:0.344642 · `pathtype` = "quadcut"

#### `/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = 30e1:0.252393 · `pathtype` = "quadcut"

#### `/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = 43e0:0.663383 · `pathtype` = "quadcut"

#### `/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = 22e1:0.169299 · `pathtype` = "quadcut"

#### `/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = 57e0:0.806875 · `pathtype` = "quadcut"

#### `/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = 19e1:0.169756 · `pathtype` = "quadcut"

#### `/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=744)]: `splitloc` = 73e0:0.801854 · `pathtype` = "quadcut"

#### `/polysplit16` — `polysplit::2.0`
- inputs: 0 ← `polysplit15`
- parms [defaults: consensus(n=744)]: `splitloc` = 92e1:0.258986 · `pathtype` = "quadcut"

#### `/polysplit17` — `polysplit::2.0`
- inputs: 0 ← `polysplit16`
- parms [defaults: consensus(n=744)]: `splitloc` = 105e0:0.681249 · `pathtype` = "quadcut"

#### `/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `polysplit17`
- parms [defaults: consensus(n=160)]: `group` = "p130-131-132-133-134-135-136-137-138-139-140 p141-130 p142-141 p107-106-117-130-105-104-103-102-101-99-100 p116-115-128-141-114-113-112-111-110-108-109 p98-97-120-133-96-95-94-93-92-90-91 p89-88-121-134-87-86-85-84-83-81-82 p62-56-75-66-57-58-59-137-124-60-61 p54-53-125-138-52-51-50-65-74-49-55"

#### `/fuse2` — `fuse::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "24-48 50 52" · `dist` = 0.004999999888241291 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "2-7 9-10" · `dist` = -0.0080430600792169571 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/blast6` — `blast`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=1024)]: `group` = "51 61 67 77 87 97 120 125 127-128 131 134-135 139" · `negate` = "off"

#### `/polysplit19` — `polysplit::2.0`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=744)]: `splitloc` = 57e2:0.661667 · `pathtype` = "quadcut"

#### `/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polysplit19`
- parms [defaults: consensus(n=2149)]: `group` = "7 9 120 124" · `dist` = -0.0049901502206921577 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/blast3` — `blast`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1024)]: `group` = "142 150" · `negate` = "off"

#### `/dissolve3` — `dissolve::2.0`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=160)]: `group` = p134-133-29-67-70-24-130-129-9-97-98-14-19-117-118-2

#### `/blast9` — `blast`
- inputs: 0 ← `dissolve3`
- parms [defaults: consensus(n=1024)]: `group` = "66-69 134-135" · `negate` = "off"

#### `/polydoctor1` — `polydoctor`
- inputs: 0 ← `blast9`
- parms [defaults: consensus(n=23)]: `pairoverlaps` = "on" · `intersect` = "repair" · `fixwindings` = "off" · `deletesmallmanifolds` = "off"

#### `/BK_Metal` — `groupcreate`
- inputs: 0 ← `polydoctor1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/color1` — `color`
- inputs: 0 ← `BK_Metal`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/blast8` — `blast`
- inputs: 0 ← `dissolve3`
- parms [defaults: consensus(n=1024)]: `group` = "66-69 134-135" · `negate` = "on"

#### `/BK_Glass` — `groupcreate`
- inputs: 0 ← `blast8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/color2` — `color`
- inputs: 0 ← `BK_Glass`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color2`

#### `/transform1` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.49999997019767761 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `merge2`

#### `/copy1` — `copyxform`
- inputs: 0 ← `merge1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 5 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 1 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/copy2` — `copyxform`
- inputs: 0 ← `copy1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 5 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 1 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/fuse3` — `fuse::2.0` [display, render]
- inputs: 0 ← `copy2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/delete1` — `delete`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=3347)]: `group` = BK_Glass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.00040000000000000002 · `filletshape` = "round" · `divisions` = 12

#### `/delete2` — `delete`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=3347)]: `group` = BK_Glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/fuse5` — `fuse::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/dissolve4` — `dissolve::2.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=160)]: `group` = "p673-679 p659-653 p259-253 p459-453 p479-473 p43-44 p47-40 p23-16 p19-20 p91-92 p95-88 p67-68 p71-64 p139-140 p143-136 p115-116 p119-112 p187-188 p191-184 p163-164 p167-160 p235-236 p239-232 p211-212 p215-208 p279-273 p699-693 p719-713 p519-513 p319-313 p299-293 p356-357 p359-353 p336-337 p339-333 p396-397 p399-393 p376-377 p379-373 p579-573 p636-637 p639-633 p576-577 p596-597 p539-533 p599-593 p536-537 p559-553 p556-557 p496-497 p499-493 p676-677 p476-477 p276-277 p756-757 p759-753 p736-737 p739-733 p796-797 p799-793 p776-777 p779-773 p836-837 p839-833 p816-817 p819-813 p616-617 p619-613 p416-417 p419-413 p436-437 p439-433"

#### `/merge4` — `merge`
- inputs: 0 ← `polybevel2`; 1 ← `dissolve4`

#### `/output0` — `output`
- inputs: 0 ← `fuse3`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
