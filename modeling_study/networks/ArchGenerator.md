# ArchGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.ArchGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/ArchGenerator_2.0/AB_8_8Sop_1ArchGenerator_8_82.0`
- operator: `AB::ArchGenerator::2.0` label "AB Arch Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 138
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `AddWall` "Add Wall" toggle · default `1`
- `AddDoor` "Add Door" toggle · default `1`
- `AddDetailedDoor` "Detailed Door On" toggle · default `0` · hidewhen `{ AddDoor != 1 }`
- `adjPtX` "X Point Adj" float · default `0` · range `-1 1`
- `adjPtY2` "Y Point Adj" float · default `0` · range `-1 1`
- `center_main_width` "Center Width" float · default `0.2` · range `1e-05! 1`
- `ncy` "Total Number" integer · default `1` · range `0! 20`
- `return_len` "Return Length" float · default `0.1` · range `0 10`
- `ArchRes` "Arch Resolution" integer · default `100` · range `1! 200`

## Node type census

`convert` 12, `merge` 10, `object_merge` 9, `xform` 8, `null` 8, `parameter` 6, `polyextrude::2.0` 5, `switch` 5, `add` 4, `mirror` 4, `uvunwrap` 4, `carve` 4, `knife` 3, `line` 3, `normal` 3, `attribcreate::2.0` 3, `skin` 3, `output` 2, `importattrib` 2, `constant` 2, `join` 2, `grouprange` 2, `copytopoints::2.0` 2, `groupdelete` 2, `reverse` 2, `fuse::2.0` 2, `vopsop` 1, `subtract` 1, `multiply` 1, `normalize` 1, `twoway` 1, `sweep::2.0` 1, `attribcopy` 1, `resample` 1, `sort` 1, `uvlayout::3.0` 1, `attribdelete` 1, `ends` 1, `AB::FancyCurves::2.0` 1, `polyfill` 1, `delete` 1, `divide` 1, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `aanoise` 1, `vectofloat` 1, `floattovec` 1, `boolean::2.0` 1, `AB::HardwareMaker::2.0` 1, `clean` 1

## Nested HDA types used

- `AB::FancyCurves::2.0` ×1
- `AB::HardwareMaker::2.0` ×1

## Networks

### Network `/ (asset root)` (115 nodes, context Sop)

- dots: __dot1 ← add1 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`, `__netbox6`

#### `/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 4.4 0 · `pt1` = ƒ`ch("../adjPtX")-2` ƒ`ch("../adjPtY2")+2.8` 0 · `pt2` = -2 1 0 · `pt3` = -2 0 0

#### `/add_A` — `add`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `remove` = "on" · `closedall` = "off" · `prim0` = "0 1" · `usept0` = "off"

#### `/attribcopy_A` — `attribcopy`
- inputs: 0 ← `add_A`; 1 ← `add_A`
- parms [defaults: consensus(n=71)]: `srcgroup` = 0 · `srcgrouptype` = "points" · `destgroup` = 1 · `destgrouptype` = "points" · `attribname` = "" · `copyp` = "off" · `usenewname` = "off" · `newname` = ""

#### `/extend_A` — `vopsop`
- inputs: 0 ← `attribcopy_A`
- parms [defaults: consensus(n=18)]: `vex_group` = 1 · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -r -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `length` = 0.906
- spare parms: `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `normalize`, `length`

#### `/SweepIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SweepOut

#### `/convert8` — `convert`
- inputs: 0 ← `SweepIn1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/knife1` — `knife`
- inputs: 0 ← `convert8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/mirror1` — `mirror`
- inputs: 0 ← `knife1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 5 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SweepCurveOut

#### `/FancyCurves2` — `AB::FancyCurves::2.0`
- nested HDA instance, locked (matches definition)
- parms: `planeSet` = "0" · `sepparm` =  · `ncy` = ƒ`ch("../ncy")` · `center_main_width` = ƒ`ch("../center_main_width")` · `return_len` = ƒ`ch("../return_len")` · `sepparm2` = 

#### `/transform1` — `xform`
- inputs: 0 ← `FancyCurves2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 0.614

#### `/ends1` — `ends`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/convert6` — `convert`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/sweep1` — `sweep::2.0`
- inputs: 0 ← `object_merge1`; 1 ← `convert6`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `uvscale_folder` = 1 · `attributes_folder` = 1

#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 -1 0 · `dist` = 3 · `points` = 2 · `order` = 4

#### `/convert2` — `convert`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/convert3` — `convert`
- inputs: 0 ← `extend_A`
- parms [defaults: consensus(n=785)]: `fromtype` = "poly" · `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/merge4` — `merge`
- inputs: 0 ← `convert2`; 1 ← `convert3`

#### `/join1` — `join`
- inputs: 0 ← `merge4`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "on" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/resample2` — `resample`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../ArchRes")`

#### `/grouprange1` — `grouprange`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `line1`; 1 ← `grouprange1`
- parms [defaults: consensus(n=335)]: `targetgroup` = group1 · `idattrib` = variant

#### `/merge6` — `merge`
- inputs: 0 ← `copytopoints1`; 1 ← `grouprange1`

#### `/convert4` — `convert`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=785)]: `fromtype` = "poly" · `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/sort1` — `sort`
- inputs: 0 ← `convert4`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "byy" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/join2` — `join`
- inputs: 0 ← `sort1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/convert5` — `convert`
- inputs: 0 ← `join2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/transform3` — `xform`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/convert1` — `convert`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/SweepCurveOut` — `null`
- inputs: 0 ← `convert1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/knife2` — `knife`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ARC_CURVE

#### `/mirror5` — `mirror`
- inputs: 0 ← `object_merge2`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "noreverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/ARC_CURVE` — `null`
- inputs: 0 ← `knife2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArchIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ArchOut

#### `/WallIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WallOut

#### `/merge10` — `merge`
- inputs: 0 ← `ArchIn1`; 1 ← `WallIn1`

#### `/switch_AddWall` — `switch`
- inputs: 0 ← `ArchIn1`; 1 ← `merge10`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddWall")`

#### `/DoorPlaneIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorPlaneOut

#### `/DoorIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorOut

#### `/switch5` — `switch`
- inputs: 0 ← `DoorPlaneIn1`; 1 ← `DoorIn1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/merge17` — `merge`
- inputs: 0 ← `switch_AddWall`; 1 ← `switch5`

#### `/switch_AddDoor` — `switch` [display, render]
- inputs: 0 ← `switch_AddWall`; 1 ← `merge17`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddDoor")`

#### `/output0` — `output`
- inputs: 0 ← `switch_AddDoor`
- parms: `outputidx` = 0

#### `/reverse1` — `reverse`
- inputs: 0 ← `mirror1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/delete1` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/divide1` — `divide`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/merge1` — `merge`
- inputs: 0 ← `fuse1`; 1 ← `divide1`

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = group1

#### `/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Arch` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/SweepIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SweepOut

#### `/carve1` — `carve`
- inputs: 0 ← `SweepIn2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.01 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve2` — `carve`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/convert7` — `convert`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/knife3` — `knife`
- inputs: 0 ← `convert7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/transform4` — `xform`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=3618)]: `t` = -5 0 0 · `r` = 0 0 0 · `s` = 0 1 1 · `scale` = 1

#### `/convert9` — `convert`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/convert10` — `convert`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/merge7` — `merge`
- inputs: 0 ← `convert9`; 1 ← `convert10`

#### `/skin1` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/carve3` — `carve`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/transform5` — `xform`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=3618)]: `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/merge8` — `merge`
- inputs: 0 ← `carve3`; 1 ← `transform5`

#### `/skin2` — `skin`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/reverse2` — `reverse`
- inputs: 0 ← `skin2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/merge9` — `merge`
- inputs: 0 ← `skin1`; 1 ← `reverse2`

#### `/convert11` — `convert`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/mirror2` — `mirror`
- inputs: 0 ← `convert11`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `mirror2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/transform6` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/merge11` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `mirror5`

#### `/skin3` — `skin`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/convert12` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/transform7` — `xform`
- inputs: 0 ← `convert12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/line4` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = ƒ`-ch("dist")*0.5` 0 0 · `dir` = 1 0 0 · `dist` = ƒ`bbox("../DoorPlaneOut", D_XSIZE)+1` · `points` = 7 · `order` = 4

#### `/NoisePts1` — `grouprange`
- inputs: 0 ← `line4`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `NoisePts1`
- parms [defaults: consensus(n=121)]: `bindgroup` = NoisePts* · `bindgrouptype` = "points" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `amp` = 0.673 · `rough` = 0.48
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`

#### `/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 10 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/DoorPlaneIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorPlaneOut

#### `/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `DoorPlaneIn2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 20 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/fuse5` — `fuse::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/transform13` — `xform`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 12 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/boolean1` — `boolean::2.0`
- inputs: 0 ← `polyextrude5`; 1 ← `polyextrude4`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/transform8` — `xform`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/DoorOut` — `null`
- inputs: 0 ← `transform8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 1 0 · `dist` = 1 · `points` = 3 · `order` = 2

#### `/carve4` — `carve`
- inputs: 0 ← `line3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/HardwareMaker1` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `HardwareStyle` = "3" · `FinalScale` = 1 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` =  · `HingeSwitch` = 1

#### `/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker1`; 1 ← `carve4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/mirror6` — `mirror`
- inputs: 0 ← `copytopoints2`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/switch4` — `switch`
- inputs: 0 ← `mirror6`; 1 ← `copytopoints2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/merge16` — `merge`
- inputs: 0 ← `DoorOut`; 1 ← `switch4`

#### `/switch3` — `switch`
- inputs: 0 ← `DoorOut`; 1 ← `merge16`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/DoorPlane` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/normal3` — `normal`
- inputs: 0 ← `DoorPlane`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/DoorPlaneOut` — `null`
- inputs: 0 ← `normal3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/DoorOut1` — `null`
- inputs: 0 ← `groupdelete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/clean1` — `clean`
- inputs: 0 ← `transform6`
- parms: `fusepts` = "on" · `make_manifold` = "on"

#### `/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Wall` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/normal2` — `normal`
- inputs: 0 ← `Wall`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WallOut` — `null`
- inputs: 0 ← `normal2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ArchOut` — `null`
- inputs: 0 ← `Arch`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SweepOut` — `null`
- inputs: 0 ← `sweep1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/extend_A` (12 nodes, context Vop)


#### `/extend_A/ptnum` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "int" · `floatdef` = 0 · `intdef` = 0 · `constname` = ptnum · `constlabel` = "Point Number"

#### `/extend_A/P_0` — `importattrib`
- inputs: 2 ← `ptnum`
- parms [defaults: consensus(n=16)]: `signature` = default · `attrib` = P · `input_index` = 0

#### `/extend_A/in_normalize` — `parameter`
- parms [defaults: consensus(n=423)]: `parmscope` = shaderparm · `parmaccess` = "" · `parmname` = "`strreplace(strreplace(opname("."), opdigits(opname(".")), ""), "in_", "")`" · `parmprefix` = "" · `parmpostfix` = "" · `parmlabel` = `chs("parmname")` · `showlabel` = "on" · `parmtype` = "toggle" · `parmtypename` = "" · `floatdef` = 0 · `intdef` = 0 · `toggledef` = "off" · `angledef` = 0 · `logfloatdef` = 0 · `float2def` = 0 0 · `float3def` = 0 0 0 · `vectordef` = 0 0 0 · `normaldef` = 0 0 0 · `pointdef` = 0 0 0 · `directiondef` = 1 0 0 · `float4def` = 0 0 0 0 · `floatm2def` = 1 0 0 1 · `float9def` = 1 0 0 0 1 0 0 0 1 · `float16def` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `stringdef` = "" · `filedef` = "" · `imagedef` = "" · `geometrydef` = "" · `colordef` = 0 0 0 · `color4def` = 0 0 0 0 · `bsdfdef` = "" · `dictdef` = "" · `coshaderdef` = "" · `surfacedef` = "" · `displacementdef` = "" · `atmospheredef` = "" · `lightdef` = "" · `lightfilterdef` = "" · `coshaderadef` = "" · `structdef` = "" · `rangeflt` = 0 1 · `rangeint` = 0 10 · `stringtype` = off · `opfilter` = !!OBJ/LIGHT!! · `parmcomment` = "" · `useasparmdefiner` = "off" · `useownexportcontext` = "off" · `parmuniform` = "on" · `usebound` = "off" · `hasconnector` = "on" · `exportparm` = "off" · `exportcontext` = sop · `providemenu` = "off" · `menuchoices` = "" · `menuscript` = "" · `menuscriptlanguage` = "hscript" · `invisible` = "off" · `joinnext` = "off" · `disablewhen` = "" · `hidewhen` = "" · `callback` = "" · `tags` = "" · `help` = ""
- spare parms: `parmname`, `parmlabel`, `showlabel`, `parmtype`, `floatdef`, `rangeflt`, `intdef`, `rangeint`, `toggledef`, `angledef`, `float3def`, `vectordef`, `normaldef`, `pointdef`, `directiondef`, `float4def`, `float9def`, `float16def`, `stringdef`, `stringtype`, `opfilter`, `filedef`, `imagedef`, `geometrydef`, `colordef`, `color4def`, `separator1`, `useasparmdefiner`, `parmuniform`, `usebound`, `exportparm`, `exportcontext`, `providemenu`, `menuchoices`, `invisible`, `joinnext`, `disablewhen`, `callback`, `help`, `separator2`, `logfloatdef`, `hidewhen`, `parmscope`, `parmaccess`, `parmprefix`, `parmpostfix`, `parmtypename`, `coshaderdef`, `vectoradef`, `coshaderadef`, `structdef`, `parmcomment`, `float2def`, `floatm2def`, `bsdfdef`, `surfacedef`, `displacementdef`, `atmospheredef`, `floatadef`, `intadef`, `vector2adef`, `pointadef`, `normaladef`, `coloradef`, `floatm2adef`, `float4adef`, `float9adef`, `float16adef`, `stringadef`, `useownexportcontext`, `hasconnector`, `menuscript`, `menuscriptlanguage`, `tags`, `dictdef`, `dictadef`, `lightdef`, `lightfilterdef`

#### `/extend_A/ptnum1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "int" · `floatdef` = 0 · `intdef` = 1 · `constname` = ptnum · `constlabel` = "Point Number"

#### `/extend_A/P_1` — `importattrib`
- inputs: 2 ← `ptnum1`
- parms [defaults: consensus(n=16)]: `signature` = default · `attrib` = P · `input_index` = 0

#### `/extend_A/subtract1` — `subtract`
- inputs: 0 ← `P_0` (out 1); 1 ← `P_1` (out 1)

#### `/extend_A/normalize1` — `normalize` [display, render]
- inputs: 0 ← `subtract1`

#### `/extend_A/twoway1` — `twoway`
- inputs: 0 ← `in_normalize`; 1 ← `normalize1`; 2 ← `subtract1`
- parms [defaults: consensus(n=7)]: `signature` = n · `condtype` = 0 · `input2` = 0 · `input2_i` = 0 · `input2_s` = "" · `input2_u` = 0 0 · `input2_v` = 0 0 0 · `input2_p` = 0 0 0 · `input2_n` = 0 0 0 · `input2_c` = 1 1 1 · `input2_v4` = 0 0 0 0 · `input2_m2` = 1 0 0 1 · `input2_m3` = 1 0 0 0 1 0 0 0 1 · `input2_m` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `input2_uf` = 0 · `input2_uv` = 0 0 0 · `input2_up` = 0 0 0 · `input2_un` = 0 0 0 · `input2_uc` = 0 0 0 · `input2_um` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1

#### `/extend_A/in_length` — `parameter`
- parms [defaults: consensus(n=423)]: `parmscope` = shaderparm · `parmaccess` = "" · `parmname` = "`strreplace(strreplace(opname("."), opdigits(opname(".")), ""), "in_", "")`" · `parmprefix` = "" · `parmpostfix` = "" · `parmlabel` = `chs("parmname")` · `showlabel` = "on" · `parmtype` = "float" · `parmtypename` = "" · `floatdef` = 1 · `intdef` = 0 · `toggledef` = "off" · `angledef` = 0 · `logfloatdef` = 0 · `float2def` = 0 0 · `float3def` = 0 0 0 · `vectordef` = 0 0 0 · `normaldef` = 0 0 0 · `pointdef` = 0 0 0 · `directiondef` = 1 0 0 · `float4def` = 0 0 0 0 · `floatm2def` = 1 0 0 1 · `float9def` = 1 0 0 0 1 0 0 0 1 · `float16def` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `stringdef` = "" · `filedef` = "" · `imagedef` = "" · `geometrydef` = "" · `colordef` = 0 0 0 · `color4def` = 0 0 0 0 · `bsdfdef` = "" · `dictdef` = "" · `coshaderdef` = "" · `surfacedef` = "" · `displacementdef` = "" · `atmospheredef` = "" · `lightdef` = "" · `lightfilterdef` = "" · `coshaderadef` = "" · `structdef` = "" · `rangeflt` = 0 10 · `rangeint` = 0 10 · `stringtype` = off · `opfilter` = !!OBJ/LIGHT!! · `parmcomment` = "" · `useasparmdefiner` = "off" · `useownexportcontext` = "off" · `parmuniform` = "on" · `usebound` = "off" · `hasconnector` = "on" · `exportparm` = "off" · `exportcontext` = sop · `providemenu` = "off" · `menuchoices` = "" · `menuscript` = "" · `menuscriptlanguage` = "hscript" · `invisible` = "off" · `joinnext` = "off" · `disablewhen` = "" · `hidewhen` = "" · `callback` = "" · `tags` = "" · `help` = ""
- spare parms: `parmname`, `parmlabel`, `showlabel`, `parmtype`, `floatdef`, `rangeflt`, `intdef`, `rangeint`, `toggledef`, `angledef`, `float3def`, `vectordef`, `normaldef`, `pointdef`, `directiondef`, `float4def`, `float9def`, `float16def`, `stringdef`, `stringtype`, `opfilter`, `filedef`, `imagedef`, `geometrydef`, `colordef`, `color4def`, `separator1`, `useasparmdefiner`, `parmuniform`, `usebound`, `exportparm`, `exportcontext`, `providemenu`, `menuchoices`, `invisible`, `joinnext`, `disablewhen`, `callback`, `help`, `separator2`, `logfloatdef`, `hidewhen`, `parmscope`, `parmaccess`, `parmprefix`, `parmpostfix`, `parmtypename`, `coshaderdef`, `vectoradef`, `coshaderadef`, `structdef`, `parmcomment`, `float2def`, `floatm2def`, `bsdfdef`, `surfacedef`, `displacementdef`, `atmospheredef`, `floatadef`, `intadef`, `vector2adef`, `pointadef`, `normaladef`, `coloradef`, `floatm2adef`, `float4adef`, `float9adef`, `float16adef`, `stringadef`, `useownexportcontext`, `hasconnector`, `menuscript`, `menuscriptlanguage`, `tags`, `dictdef`, `dictadef`, `lightdef`, `lightfilterdef`

#### `/extend_A/multiply1` — `multiply`
- inputs: 0 ← `twoway1`; 1 ← `in_length`

#### `/extend_A/add1` — `add`
- inputs: 0 ← `P_0` (out 1); 1 ← `multiply1`

#### `/extend_A/output1` — `output`
- inputs: 0 ← `add1`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

### Network `/attribvop1` (10 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/attribvop1/add1` — `add`
- inputs: 0 ← `vectofloat1`; 1 ← `aanoise1`

#### `/attribvop1/floattovec1` — `floattovec`
- inputs: 0 ← `add1`; 1 ← `vectofloat1` (out 1); 2 ← `vectofloat1` (out 2)

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

## Code (wrangles, Python, multi-line strings) in full
