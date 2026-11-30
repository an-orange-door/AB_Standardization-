# CreateCircuitCurves 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Curves/AB.CreateCircuitCurves.2.0.hda`
- extracted: `C:/abtmp/mx/CreateCircuitCurves_2.0/AB_8_8Sop_1CreateCircuitCurves_8_82.0`
- operator: `AB::CreateCircuitCurves::2.0` label "AB Circuit Curves"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `IconSVG`, `ViewerStateName.orig`, `ExtraFileOptions`, `HDA_CircuitCurves.svg`
- node count (incl. root, excl. locked nested HDA contents): 31
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `AdEndPointGeo` "Add End Shape" toggle · default `1`
- `ColorOn` "Color On" toggle · default `1`
- `dist` "Length" float · default `1.5` · range `0 1`
- `NumOfCircuits` "Num of Circuits" integer · default `20` · range `2! 20`
- `CarveMin` "Carve Min" float · default `0.25` · range `0! 1!`
- `CarveMax` "Carve Max" float · default `0.8` · range `0! 1!`
- `ColorRamp` "Color Ramp" ramp_rgb · default `2` · range `1! 10` · hidewhen `{ ColorOn !=1 }`

## Node type census

`convert` 3, `switch` 3, `carve` 2, `circle` 2, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `uvcoords::2.0` 1, `rampparm` 1, `line` 1, `sweep::2.0` 1, `attribrandomize` 1, `block_end` 1, `block_begin` 1, `grouprange` 1, `copytopoints::2.0` 1, `merge` 1, `xform` 1, `polyframe` 1, `texture` 1, `output` 1, `attribdelete` 1, `groupdelete` 1, `null` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (26 nodes, context Sop)


#### `/INPUT_1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 1 · `order` = 4 · `divs` = 200 · `arc` = "closed" · `angle` = 0 360

#### `/switch4` — `switch`
- inputs: 0 ← `INPUT_1`; 1 ← `circle1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`npoints("../INPUT_1/") == 0`

#### `/convert1` — `convert`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = ƒ`-ch("dist")*0.5` 0 0 · `dir` = 1 0 0 · `dist` = ƒ`ch("../dist")` · `points` = 2 · `order` = 4

#### `/convert2` — `convert`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/sweep1` — `sweep::2.0`
- inputs: 0 ← `convert1`; 1 ← `convert2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/carve1` — `carve`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../NumOfCircuits")` · `allubreakpoints` = "off"

#### `/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `carve1`
- parms: `class` = "primitive" · `name` = CarveLength · `dimensions` = 1 · `min` = ƒ`ch("../CarveMin")` 0 0 0 · `max` = ƒ`ch("../CarveMax")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 6246 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribrandomize1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/carve2` — `carve`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = ƒ`prim("../foreach_begin1", 0, "CarveLength", 0)` · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/uvtexture1` — `texture`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "saverage" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/convert3` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/polyframe1` — `polyframe`
- inputs: 0 ← `convert3`

#### `/grouprange1` — `grouprange`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPts · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`(ch("../line1/dist")/ch("../carve1/divsu"))*0.4` · `order` = 4 · `divs` = 24 · `arc` = "openarc" · `angle` = 0 360

#### `/transform2` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `grouprange1`
- parms [defaults: consensus(n=335)]: `targetgroup` = EndPts · `idattrib` = name

#### `/merge7` — `merge`
- inputs: 0 ← `copytopoints2`; 1 ← `grouprange1`

#### `/switch1` — `switch`
- inputs: 0 ← `grouprange1`; 1 ← `merge7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AdEndPointGeo")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch1`
- parms: `ptdel` = "N tangentu" · `primdel` = CarveLength

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = ƒ`ch("../ColorRamp")` · `ramp1pos` = ƒ`ch("../ColorRamp1pos")` · `ramp1c` = ƒ`ch("../ColorRamp1cr")` ƒ`ch("../ColorRamp1cg")` ƒ`ch("../ColorRamp1cb")` · `ramp1interp` = ƒ`ch("../ColorRamp1interp")` · `ramp2pos` = ƒ`ch("../ColorRamp2pos")` · `ramp2c` = ƒ`ch("../ColorRamp2cr")` ƒ`ch("../ColorRamp2cg")` ƒ`ch("../ColorRamp2cb")` · `ramp2interp` = ƒ`ch("../ColorRamp2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp`

#### `/switch5` — `switch`
- inputs: 0 ← `foreach_end1`; 1 ← `attribvop1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../ColorOn")`

#### `/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `switch5`
- parms [defaults: consensus(n=1061)]: `group1` = EndPts

#### `/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/attribvop1` (4 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1pos` = 0.08781225979328156 · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

## Code (wrangles, Python, multi-line strings) in full
