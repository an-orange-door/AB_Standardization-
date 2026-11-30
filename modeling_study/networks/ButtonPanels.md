# ButtonPanels 1.1 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.ButtonPanels.1.1.hda`
- extracted: `C:/abtmp/mx/ButtonPanels_1.1/AB_8_8Sop_1ButtonPanels_8_81.1`
- operator: `AB::ButtonPanels::1.1` label "AB Button Panels"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 49
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `BaseSizeX` "Width" float · default `0.04` · range `0.001! 0.1`
- `BaseSizeY` "Height" float · default `0.02` · range `0.0001 0.1`
- `ButtonAmountHeight` "Button Amoun tHeight" integer · default `10` · range `1! 20`
- `inset` "Inset" float · default `0.001` · range `1e-05 0.1`
- `offset` "Round Corners" float · default `0.006` · range `0.0001! 0.1`
- `ButtonRimHeight` "Button Rim Height" float · default `0.007` · range `-1 1`
- `ButtonRimBevel` "Button Rim Bevel" float · default `0.001` · range `0.0001! 0.1`
- `ButtonRimDiv` "Button Rim Bev Div" integer · default `1` · range `0.0001! 0.1`
- `ButtonInset` "Button Inset" float · default `0.002` · range `0.0001 0.1`
- `ButtonHeight` "Button Height" float · default `0.0026` · range `1e-05 0.1`
- `RampColorType` "Ramp Color Type" ordinal · default `1` · menu: 0 `0` Random, 1 `1` Vertical Rap
- `ButtonRampColor1` "Button Ramp" ramp_rgb · default `2` · range `1! 10` · hidewhen `{ RampColorType != 0 }`
- `ButtonRampColor2` "Button Ramp" ramp_rgb · default `2` · range `1! 10` · hidewhen `{ RampColorType != 1 }`
- `MetalRimColor` "Metal Rim" ramp_rgb · default `2` · range `1! 10`

## Node type census

`delete` 5, `polyextrude::2.0` 4, `polybevel::3.0` 3, `attribwrangle` 3, `attribdelete` 3, `block_begin` 2, `groupcreate` 2, `fuse::2.0` 2, `attribcreate::2.0` 2, `merge` 2, `uvflatten::3.0` 2, `attribpromote` 2, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `importpoint` 1, `rampparm` 1, `vectofloat` 1, `grid` 1, `block_end` 1, `null` 1, `uvlayout::3.0` 1, `output` 1, `edit` 1, `texture` 1, `switch` 1, `groupdelete` 1, `normal` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (43 nodes, context Sop)

- dots: __dot1 ← uvlayout1 0 1; __dot2 ← uvlayout1 0 1

#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../BaseSizeX")` ƒ`ch("../BaseSizeY") * ch("../ButtonAmountHeight")` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 10 · `cols` = 2

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../offset")` · `filletshape` = "round" · `divisions` = 12

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../ButtonRimHeight")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.0001 · `deldegenpoints` = "on"

#### `/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = " extrudeFront" · `dist` = 0 · `inset` = ƒ`ch("../ButtonInset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../ButtonHeight")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/delete3` — `delete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeSide1" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/polybevel_` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = "guess" · `offset` = ƒ`ch("../ButtonRimBevel")` · `filletshape` = "round" · `divisions` = ƒ`ch("../ButtonRimDiv")`

#### `/fuse2` — `fuse::2.0`
- inputs: 0 ← `polybevel_`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.0001 · `deldegenpoints` = "on"

#### `/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/edit1` — `edit`
- inputs: 0 ← `uvflatten2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 116 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0.08077777922153473 0.007000000216066837 · `leadislandhint` = 116 · `distmetric` = "surface"

#### `/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Kitchen/ButtonPlatsic

#### `/delete4` — `delete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeSide1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/EdgeBev2` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/polybevel7` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = "edges" · `offset` = 0.0005 · `filletshape` = "round" · `divisions` = 4

#### `/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `polybevel7`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Kitchen/ButtonRim

#### `/merge5` — `merge`
- inputs: 0 ← `attribcreate5`; 1 ← `attribcreate2`

#### `/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `merge5`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/delete6` — `delete`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=3347)]: `group` = @name=Kitchen/ButtonPlatsic · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/uvtexture1` — `texture`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv1 · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = ƒ`ch("../ButtonRampColor2")` · `ramp1pos` = ƒ`ch("../ButtonRampColor2_1pos")` · `ramp1c` = ƒ`ch("../ButtonRampColor2_1cr")` ƒ`ch("../ButtonRampColor2_1cg")` ƒ`ch("../ButtonRampColor2_1cb")` · `ramp1interp` = ƒ`ch("../ButtonRampColor2_1interp")` · `ramp2pos` = ƒ`ch("../ButtonRampColor2_2pos")` · `ramp2c` = ƒ`ch("../ButtonRampColor2_2cr")` ƒ`ch("../ButtonRampColor2_2cg")` ƒ`ch("../ButtonRampColor2_2cb")` · `ramp2interp` = ƒ`ch("../ButtonRampColor2_2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`

#### `/delete1` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = @name=Kitchen/ButtonPlatsic · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `delete1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color` = ƒ`ch("../ButtonRampColor1")` · `Ramp_Color1pos` = ƒ`ch("../ButtonRampColor1_1pos")` · `Ramp_Color1c` = ƒ`ch("../ButtonRampColor1_1cr")` ƒ`ch("../ButtonRampColor1_1cg")` ƒ`ch("../ButtonRampColor1_1cb")` · `Ramp_Color1interp` = ƒ`ch("../ButtonRampColor1_1interp")` · `Ramp_Color2pos` = ƒ`ch("../ButtonRampColor1_2pos")` · `Ramp_Color2c` = ƒ`ch("../ButtonRampColor1_2cr")` ƒ`ch("../ButtonRampColor1_2cg")` ƒ`ch("../ButtonRampColor1_2cb")` · `Ramp_Color2interp` = ƒ`ch("../ButtonRampColor1_2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/switch1` — `switch`
- inputs: 0 ← `attribwrangle3`; 1 ← `attribvop1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../RampColorType")`

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "max"

#### `/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "point" · `method` = "max"

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribpromote2`
- parms: `ptdel` = "id uv1"

#### `/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = @name=Kitchen/ButtonRim · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `delete2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color` = ƒ`ch("../MetalRimColor")` · `Ramp_Color1pos` = ƒ`ch("../MetalRimColor1pos")` · `Ramp_Color1c` = ƒ`ch("../MetalRimColor1cr")` ƒ`ch("../MetalRimColor1cg")` ƒ`ch("../MetalRimColor1cb")` · `Ramp_Color1interp` = ƒ`ch("../MetalRimColor1interp")` · `Ramp_Color2pos` = ƒ`ch("../MetalRimColor2pos")` · `Ramp_Color2c` = ƒ`ch("../MetalRimColor2cr")` ƒ`ch("../MetalRimColor2cg")` ƒ`ch("../MetalRimColor2cb")` · `Ramp_Color2interp` = ƒ`ch("../MetalRimColor2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `attribwrangle4`
- parms: `ptdel` = id

#### `/merge1` — `merge`
- inputs: 0 ← `attribdelete1`; 1 ← `attribdelete2`

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribdelete3` — `attribdelete`
- inputs: 0 ← `groupdelete2`
- parms: `dtldel` = *

#### `/normal1` — `normal`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/ButtonPanelOut_01` — `null` [display, render]
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output`
- inputs: 0 ← `ButtonPanelOut_01`
- parms: `outputidx` = 0

### Network `/attribvop1` (5 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/importpoint1` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:0 · `attribute` = uv1

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `importpoint1`

#### `/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle3` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```
