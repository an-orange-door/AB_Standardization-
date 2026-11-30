# TowerGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityProps/AB.TowerGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/TowerGenerator_1.0/AB_8_8Sop_1TowerGenerator_8_81.0`
- operator: `AB::TowerGenerator::1.0` label "AB Tower Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 143
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `TowerBaseSize` "Tower Base Size" float · default `4` · range `0.1! 10`
- `TowerBaseHeight` "Tower Base Height" float · default `8` · range `0 10`
- `TowerBaseScale` "Tower Base Scale" float · default `0.6` · range `0 10`
- `AddeSecondaryTower` "Secondary Tower On" toggle · default `1`
- `TowerSecondaryHeight` "Tower Secondary Height" float · default `4` · range `0 10` · hidewhen `{ AddeSecondaryTower != 1 }`
- `TowerStructureDivisions` "Structure Divisions" integer · default `2` · range `0! 5`
- `VerticalSupportWidth` "Vertical Support Width" float · default `0.2` · range `0.001! 1`
- `GussetPlateWidth` "Gusset Width" float · default `0.4` · range `0.001 1`
- `GussetPlateHeight` "Gusset Height" float · default `0.4` · range `0.001 1`
- `GussetPlateDepth` "Gusset Depth" float · default `0.01` · range `0.0001! 1`
- `GussetPlateCornerBevel` "Gusset Corner Bevel" float · default `0.01` · range `0! 1`
- `GussetBevels` "Gusset Bevels" float · default `0.001` · range `0! 1`
- `GussetBevelsShape` "Bevel Shape" ordinal · default `round` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `GussetBevelsDivisions` "Divisions" integer · default `1` · range `1! 20` · disablewhen `{ filletshape == none }`
- `radius` "Wire Radius" float · default `0.04` · range `0 10`
- `div` "Divisions" integer · default `8` · range `3! 10`

## Node type census

`xform` 13, `merge` 10, `polyextrude::2.0` 9, `null` 8, `convert` 7, `object_merge` 6, `reverse` 4, `normal` 4, `knife` 4, `fuse::2.0` 4, `groupcreate` 4, `attribcreate::2.0` 4, `attribwrangle` 3, `mirror` 3, `polybevel::3.0` 3, `switch` 3, `output` 3, `uvunwrap` 3, `principledshader::2.0` 3, `skin` 2, `carve` 2, `block_begin` 2, `delete` 2, `groupdelete` 2, `aanoise` 2, `AB::MetalExtrusionMaker::2.0` 2, `color` 2, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `vectofloat` 1, `floattovec` 1, `add` 1, `block_end` 1, `polywire` 1, `grid` 1, `copytopoints::2.0` 1, `matnet` 1, `materialbuilder` 1, `global` 1, `collect` 1, `surfaceexports` 1, `displaceexports` 1, `properties` 1, `layermix` 1, `colormix` 1, `edgefalloff` 1, `luminance` 1, `pow` 1, `subtract` 1, `curvature` 1, `material` 1, `polyfill` 1, `attribdelete` 1, `attribpromote` 1

## Nested HDA types used

- `AB::MetalExtrusionMaker::2.0` ×2

## Networks

### Network `/ (asset root)` (118 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`

#### `/BaseTowerIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseTowerOut

#### `/convert2` — `convert`
- inputs: 0 ← `BaseTowerIn1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = ƒ`ch("../TowerStructureDivisions")-1` · `orderu` = 4

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/transform3` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.98 1 ƒ`ch("sx")` · `scale` = 1

#### `/convert9` — `convert`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/transform5` — `xform`
- inputs: 0 ← `convert9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.04 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/convert10` — `convert`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/normal1` — `normal`
- inputs: 0 ← `convert10`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/transform7` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/fuse4` — `fuse::2.0`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "on" · `usept0` = "on" · `pt0` = 0 0 1 · `pt1` = 1 0 1 · `pt2` = 1 0 0 · `pt3` = 0 0 0

#### `/transform9` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../TowerBaseSize")`

#### `/convert1` — `convert`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/transform1` — `xform`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../TowerBaseHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../TowerBaseScale")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/merge1` — `merge`
- inputs: 0 ← `convert1`; 1 ← `transform1`

#### `/transform4` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../TowerSecondaryHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/merge10` — `merge`
- inputs: 0 ← `merge1`; 1 ← `transform4`

#### `/switch1` — `switch`
- inputs: 0 ← `merge1`; 1 ← `merge10`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddeSecondaryTower")`

#### `/reverse1` — `reverse`
- inputs: 0 ← `switch1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/skin1` — `skin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/BaseTowerIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseTowerOut

#### `/carve1` — `carve`
- inputs: 0 ← `BaseTowerIn2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "on" "on" · `divsu` = 5 · `allubreakpoints` = "off"

#### `/transform8` — `xform`
- inputs: 0 ← `convert9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.95 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/merge7` — `merge`
- inputs: 0 ← `transform8`; 1 ← `transform5`

#### `/skin2` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/carve4` — `carve`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 5 · `allubreakpoints` = "off"

#### `/delete6` — `delete`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/convert11` — `convert`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/polywire1` — `polywire`
- inputs: 0 ← `convert11`
- parms [defaults: consensus(n=68)]: `radius` = 0.02 · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 8 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = GussetPlate

#### `/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../GussetPlateWidth")` ƒ`ch("../GussetPlateHeight")` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../GussetPlateCornerBevel")` · `filletshape` = "round" · `divisions` = 12

#### `/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../GussetPlateDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = ƒ`ch("../GussetBevels")` · `filletshape` = ƒ`ch("../GussetBevelsShape")` · `divisions` = ƒ`ch("../GussetBevelsDivisions")`

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = GussetPlate

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `attribvop1`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/transform6` — `xform`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.02 1 ƒ`ch("sx")` · `scale` = 1

#### `/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `attribcreate1`; 1 ← `transform6`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/merge8` — `merge`
- inputs: 0 ← `attribcreate2`; 1 ← `copytopoints2`

#### `/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `merge8`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/normal2` — `normal`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/transform2` — `xform`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/convert7` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/null2` — `null`
- inputs: 0 ← `convert7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/knife2` — `knife`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/knife3` — `knife`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/knife5` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/knife7` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = ƒ`-ch("../polyextrude7/translatex")` 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 ƒ`-ch("../polyextrude7/translatex")` · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/reverse2` — `reverse`
- inputs: 0 ← `polyextrude6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/merge4` — `merge`
- inputs: 0 ← `polyextrude5`; 1 ← `reverse2`

#### `/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = ƒ`ch("../VerticalSupportWidth")` 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 ƒ`-ch("../polyextrude7/translatex")` · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/reverse3` — `reverse`
- inputs: 0 ← `polyextrude7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/merge5` — `merge`
- inputs: 0 ← `reverse3`; 1 ← `polyextrude8`

#### `/fuse2` — `fuse::2.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Top1` — `groupcreate`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 12

#### `/fuse3` — `fuse::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude10/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/merge6` — `merge`
- inputs: 0 ← `Top1`; 1 ← `polyextrude11`

#### `/EdgeBev2` — `groupcreate`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 1

#### `/merge11` — `merge`
- inputs: 0 ← `merge6`; 1 ← `polybevel3`

#### `/switch3` — `switch`
- inputs: 0 ← `merge6`; 1 ← `merge11`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/mirror1` — `mirror`
- inputs: 0 ← `switch3`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../InteriorStructureOut

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainVerticalSupports

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopStructureOut

#### `/merge9` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge4`

#### `/null1` — `null`
- inputs: 0 ← `merge9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/material1` — `material`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../matnet1/Metal_GalvanizedRusty_01

#### `/switch2` — `switch`
- inputs: 0 ← `null1`; 1 ← `material1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch2`
- parms: `outputidx` = 0

#### `/BaseTowerOut` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Structure_Color1pos` = 0 · `Structure_Color1c` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `Structure_Color1interp` = "linear" · `Structure_Color2pos` = 1 · `Structure_Color2c` = 0.5 0.5 0.5 · `Structure_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Structure_Color`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribwrangle3`
- parms: `ptdel` = id

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/InteriorStructureOut` — `null`
- inputs: 0 ← `attribpromote1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MainVerticalSupports

#### `/normal3` — `normal`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/color1` — `color`
- inputs: 0 ← `normal3`
- parms: `class` = 3 · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/MainVerticalSupports` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/matnet1` — `matnet`

#### `/MetalExtrusionMaker1` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `width` = ƒ`ch("../polyextrude7/translatex")` · `height` = ƒ`ch("../polyextrude7/translatex")*2` · `thick` = ƒ`ch("../polyextrude7/translatex")*0.2`

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseTowerOut

#### `/convert3` — `convert`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/polyfill1` — `polyfill`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "quads" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/Top2` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/delete1` — `delete`
- inputs: 0 ← `Top2`
- parms [defaults: consensus(n=3347)]: `group` = Top* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/TopBoundPlane` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/transform10` — `xform`
- inputs: 0 ← `MetalExtrusionMaker1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../TopBoundPlane", D_XMIN)-0.04` ƒ`bbox("../TopBoundPlane", D_YMAX)` ƒ`bbox("../TopBoundPlane", D_ZMAX)+.1` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/reverse4` — `reverse`
- inputs: 0 ← `transform11`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`bbox("../TopBoundPlane", D_ZSIZE)+.2` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/mirror2` — `mirror`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/MetalExtrusionMaker2` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `axis` = "2" · `width` = ƒ`ch("../MetalExtrusionMaker1/width")*0.6` · `height` = ƒ`ch("../MetalExtrusionMaker1/height")*0.6` · `thick` = ƒ`ch("../MetalExtrusionMaker1/thick")*0.6`

#### `/transform12` — `xform`
- inputs: 0 ← `MetalExtrusionMaker2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../TopIbeamsOut1", D_XMIN)` ƒ`bbox("../TopIbeamsOut1", D_YMAX)` ƒ`bbox("../TopIbeamsOut1", D_ZMAX)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/TopIbeamsOut1` — `null`
- inputs: 0 ← `mirror2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`bbox("../TopIbeamsOut1", D_XSIZE)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/mirror3` — `mirror`
- inputs: 0 ← `polyextrude1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/merge12` — `merge`
- inputs: 0 ← `TopIbeamsOut1`; 1 ← `mirror3`

#### `/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = UpperStructure

#### `/color2` — `color`
- inputs: 0 ← `attribcreate4`
- parms: `class` = 3 · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/normal4` — `normal`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/TopStructureOut` — `null`
- inputs: 0 ← `normal4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/attribvop1` (4 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 8)

#### `/attribvop1/floattovec1` — `floattovec`
- inputs: 0 ← `vectofloat1`; 1 ← `vectofloat1` (out 1); 2 ← `vectofloat1` (out 2)

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 4 ← `floattovec1`

### Network `/matnet1` (2 nodes, context Vop)


#### `/matnet1/Metal_GalvanizedRusty_01` — `materialbuilder` [display, render]
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`

#### `/matnet1/principledshader1` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/matnet1/Metal_GalvanizedRusty_01` (18 nodes, context Vop)


#### `/matnet1/Metal_GalvanizedRusty_01/MechanicalsMetal` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `rough` = 0.4 · `metallic` = 1 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/matnet1/Metal_GalvanizedRusty_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/matnet1/Metal_GalvanizedRusty_01/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 0.5 0.5 0.5 · `amp` = 2 · `rough` = 0.5

#### `/matnet1/Metal_GalvanizedRusty_01/aanoise4` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 100 100 100 · `amp` = 0.01 · `rough` = 0.5

#### `/matnet1/Metal_GalvanizedRusty_01/colormix2` — `colormix`
- inputs: 2 ← `aanoise4`
- parms [defaults: consensus(n=42)]: `primary` = 0.13300000131130219 0.09063949435949326 0.04827899858355522 · `secondary` = 0.0820000022649765 0.05461199954152107 0.02722400240600109

#### `/matnet1/Metal_GalvanizedRusty_01/principledshader1` — `principledshader::2.0`
- inputs: 1 ← `colormix2`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.65 · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_type` = bump · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/matnet1/Metal_GalvanizedRusty_01/curvature1` — `curvature`
- inputs: 0 ← `global1` (out 3); 1 ← `global1` (out 8)
- parms: `mode` = 0 · `space` = 1 · `smooth` = "on" · `tolerance` = 1e-5 · `convexscale` = 0 · `convexbias` = 0 · `concavescale` = 1 · `concavebias` = 0.1 · `biasmap` = 0.5

#### `/matnet1/Metal_GalvanizedRusty_01/pow2` — `pow`
- inputs: 0 ← `curvature1`
- parms [defaults: consensus(n=46)]: `exp` = 1.25

#### `/matnet1/Metal_GalvanizedRusty_01/subtract1` — `subtract`
- inputs: 0 ← `pow2`; 1 ← `aanoise1`

#### `/matnet1/Metal_GalvanizedRusty_01/layermix1` — `layermix`
- inputs: 0 ← `principledshader1` (out 2); 1 ← `MechanicalsMetal` (out 2); 2 ← `subtract1`
- parms [defaults: consensus(n=13)]: `alpha` = 0.5 · `surfacemode` = "mix" · `dispmode` = "mix"

#### `/matnet1/Metal_GalvanizedRusty_01/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `layermix1`

#### `/matnet1/Metal_GalvanizedRusty_01/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/matnet1/Metal_GalvanizedRusty_01/displaceexports1` — `displaceexports`
- inputs: 0 ← `MechanicalsMetal` (out 2)

#### `/matnet1/Metal_GalvanizedRusty_01/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/matnet1/Metal_GalvanizedRusty_01/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/matnet1/Metal_GalvanizedRusty_01/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/matnet1/Metal_GalvanizedRusty_01/edgefalloff1` — `edgefalloff`
- inputs: 0 ← `global1` (out 5); 1 ← `global1` (out 8)
- parms [defaults: consensus(n=4)]: `basecolor` = 1 1 1 · `falloff` = 2

#### `/matnet1/Metal_GalvanizedRusty_01/luminance3` — `luminance`
- inputs: 0 ← `edgefalloff1`

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle3` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Structure_Color', r));
```
