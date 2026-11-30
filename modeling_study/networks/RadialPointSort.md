# RadialPointSort 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.RadialPointSort.1.0.hda`
- extracted: `C:/abtmp/mx/RadialPointSort_1.0/AB_8_8Sop_1RadialPointSort_8_81.0`
- operator: `AB::RadialPointSort::1.0` label "Radial Point Sort"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 13
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `importpoint` 1, `negate` 1, `add` 1, `vectofloat` 1, `atan` 1, `bind` 1, `sort` 1, `extractcentroid` 1, `fuse::2.0` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (4 nodes, context Sop)


#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/extractcentroid1` — `extractcentroid`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1)]: `partitiontype` = "pieces" · `pieceattrib` = "" · `class` = "prim" · `method` = "com" · `output` = "points" · `centroidattrib` = centroid · `transferattributes` = "" · `transfergroups` = ""

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `fuse1`; 1 ← `extractcentroid1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/sort1` — `sort` [display, render]
- inputs: 0 ← `attribvop1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "attribute" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = radial_sort · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = radial_sort · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "off"

### Network `/attribvop1` (8 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`

#### `/attribvop1/importpoint1` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:1

#### `/attribvop1/negate1` — `negate`
- inputs: 0 ← `importpoint1`
- parms [defaults: consensus(n=8)]: `signature` = v

#### `/attribvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `negate1`

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `add1`

#### `/attribvop1/atan1` — `atan`
- inputs: 0 ← `vectofloat1`; 1 ← `vectofloat1` (out 2)
- parms [defaults: consensus(n=1)]: `y` = 0 · `x` = 1

#### `/attribvop1/bind1` — `bind`
- inputs: 0 ← `atan1`
- parms [defaults: consensus(n=51)]: `parmname` = radial_sort · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

## Code (wrangles, Python, multi-line strings) in full
