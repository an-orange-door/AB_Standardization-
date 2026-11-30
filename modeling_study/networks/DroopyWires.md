# DroopyWires 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.DroopyWires.1.0.hda`
- extracted: `C:/abtmp/mx/DroopyWires_1.0/AB_8_8Sop_1DroopyWires_8_81.0`
- operator: `AB::DroopyWires::1.0` label "AB Droopy Wires"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 153
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `WireCreationStyle` "Wire Creation Style" ordinal · default `1` · menu: 0 `0` Two Objects, 1 `1` Two Grids
- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `resetcookpass` "Reset Cached Pass" button · default `0`
- `PackGeo` "Pack Geo" toggle · default `1`
- `sepparm5` "Spacer" separator · default ``
- `Wire_CreationOptions` "Wire Creation" label · default `Wire Creation`
- `VisualizeGrids2` "Visualize Grids" toggle · default `0`
- `NumberOfWires` "Number Of Wires" integer · default `20` · range `1 100`
- `divs` "Divisions" integer · default `6` · range `1! 50`
- `objpath1` "Object One" oppath · default `` · hidewhen `{ WireCreationStyle != 0 }`
- `objpath2` "Object Two" oppath · default `` · hidewhen `{ WireCreationStyle != 0 }`
- `UseSoftTransform` "Soft Transform" toggle · default `0`
- `BaseSizeLeft` "Left Size" vector2 size 2 · default `2 1` · range `0.0001! 10`
- `BaseSizeRight` "Right Size" vector2 size 2 · default `2 1` · range `0.0001! 10`
- `Length` "Base Length" float · default `6` · range `1 20` · hidewhen `{ WireCreationStyle != 1 }`
- `sepparm4` "Spacer" separator · default ``
- `SizeOptions` "Size Options" label · default `Size Options`
- `DrropAmount` "Droop Amount Range" vector2 size 2 · default `0.01 2` · range `-1 1`
- `WireThicknessRange` "Wire Thickness Range" vector2 size 2 · default `0.04 0.2` · range `0.0001! 1`
- `sepparm3` "Spacer" separator · default ``
- `SimulationSettings` "Simulation Settings" label · default `Simulation Settings` · hidewhen `{ SimOn != 1 }`
- `SimOn` "Sim On" toggle · default `0`
- `resimulate` "Reset Simulation" button · default `0` · hidewhen `{ SimOn != 1 }`
- `substeps` "Substeps" integer · default `5` · range `1 10` · hidewhen `{ SimOn != 1 }`
- `niter` "Constraint Iterations" integer · default `200` · range `0 200` · hidewhen `{ SimOn != 1 }`
- `smoothiter` "Smoothing Iterations" integer · default `20` · range `0 50` · hidewhen `{ SimOn != 1 }`
- `collisionsiter` "Collision Passes" integer · default `10` · range `0 10` · hidewhen `{ SimOn != 1 }`
- `ColorOptions` "Color Options" label · default `Color Options`
- `WireRampColor` "Wire Color" ramp_rgb · default `2` · range `1! 10`
- `input` "Select Input" integer · default `0` · range `0! 10`

## Node type census

`null` 12, `xform` 11, `object_merge` 9, `switch` 8, `merge` 8, `attribcreate::2.0` 7, `block_begin` 6, `resample` 6, `convert` 6, `delete` 6, `bind` 5, `color` 5, `block_end` 4, `attribdelete` 3, `attribwrangle` 3, `attribpromote` 3, `grouprange` 2, `attribvop` 2, `geometryvopglobal::2.0` 2, `geometryvopoutput` 2, `line` 2, `softxform` 2, `groupcreate` 2, `grid` 2, `scatter::2.0` 2, `texture` 2, `skin` 2, `vellumconstraints` 1, `vellumsolver` 1, `uvcoords::2.0` 1, `rampparm` 1, `multiply` 1, `constant` 1, `luminance` 1, `groupdelete` 1, `sweep::2.0` 1, `circle` 1, `output` 1, `copytopoints::2.0` 1, `polywire` 1, `sort` 1, `importpoint` 1, `vectofloat` 1, `add` 1, `measure::2.0` 1, `normal` 1, `pack` 1, `polyextrude::2.0` 1, `timeshift` 1, `fuse::2.0` 1, `polyframe` 1, `reverse` 1, `carve` 1, `attribcopy` 1, `vellumpostprocess` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (136 nodes, context Sop)

- dots: __dot1 ← measure1 0 1; __dot2 ← convert8 0 1; __dot3 ← transform2 0 1; __dot4 ← transform1 0 1; __dot5 ← fuse1 0 1; __dot6 ← (__dot2) 0 1; __dot7 ← sweep2 0 1; __dot8 ← sweep2 0 1; __dot9 ← CurvesIn2 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`

#### `/CurvesIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CurvesOut

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `CurvesIn1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/grouprange2` — `grouprange`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=378)]: `groupname1` = last_pts · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 3 · `ramp1pos` = 0.0099999997764825821 · `ramp1c` = 1 1 1 · `ramp1interp` = "linear" · `ramp2pos` = 0.49429658055305481 · `ramp2c` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp2interp` = "linear" · `ramp3pos` = 0.99000000953674316 · `ramp3c` = 1 1 1 · `ramp3interp` = "linear"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp`

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=179)]: `inname` = WireThickness · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `attribpromote1`; 1 ← `attribpromote1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = WireThickness · `usenewname` = "on" · `newname` = pscale

#### `/CURVES_OUT` — `null`
- inputs: 0 ← `attribcopy1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/vellumhair2` — `vellumconstraints`
- inputs: 0 ← `CURVES_OUT`
- parms: `constrainttype` = "hair" · `grouptype` = "prims" · `sepparm` =  · `domass` = "on" · `density` = 0.001 · `scaledensitymode` = "none" · `thickness` = ƒ`point("../CURVES_OUT", 0, "WireThickness", 0)` · `thicknessscale` = 1 · `scalethicknessmode` = "none" · `scalethicknessattrib` = "" · `vizthickness` = "on" · `sepparm2` =  · `targetgrouptype` = "prims" · `pingroup` = last_pts · `pintype` = "hard" · `pinrotation` = "soft" · `slidingscalemode` = "none" · `stretchstiffnessexp` = "2" · `stretchstiffnessscalemode` = "attrib" · `stretchrestscale` = 1.1000000000000001 · `stretchvelblendscalemode` = "none" · `dostretchgrp` = "on" · `bendstiffnessexp` = "2" · `bendstiffnessscalemode` = "attrib" · `benddampingratio` = 0.050000000000000003 · `bendrestscale` = 2 · `dobendgrp` = "on"

#### `/vellumsolver2` — `vellumsolver`
- inputs: 0 ← `vellumhair2`; 1 ← `vellumhair2` (out 1)
- parms: `resimulate` = ƒ`ch("../resimulate")` · `substeps` = ƒ`ch("../substeps")` · `niter` = ƒ`ch("../niter")` · `smoothiter` = ƒ`ch("../smoothiter")` · `collisionsiter` = ƒ`ch("../collisionsiter")` · `wind` = ƒ`ch("windy")` KEYFRAMED(3 seg) bezier(); bezier(); bezier() 0 · `sepparm` =  · `targetmethod` = "first" · `showguide` = "on" · `guide_showthickness` = "off" · `guide_thicknesscolor` = 0 0.90000000000000002 0 · `guide_showthicknessextrude` = "off" · `guide_showfailedself` = "off" · `guide_failedself` = 0.90000000000000002 0 0 · `guide_showfailedexternal` = "off" · `guide_failedexternal` = 0.90000000000000002 0.45000000000000001 0 · `guide_showwelds` = "off" · `guide_weldcolor` = 0 0.90000000000000002 0.45000000000000001 · `guide_colvisscale` = 1 · `guide_usegroup` = "off" · `guide_constraintgroup` = "" · `guide_showpin` = "off" · `guide_pincolor` = 0.25 0 0.5 · `guide_showstitch` = "off" · `guide_stitchcolor` = 0.90000000000000002 0.90000000000000002 0 · `guide_showattach` = "off" · `guide_attachcolor` = 0 0.45000000000000001 0.90000000000000002 · `guide_constraintvisradius` = 0.01 · `vis_mode` = "none" · `vis_displaygeo` = "on" · `vis_maxstretchstress` = 0.01 · `vis_maxbendstress` = 0.001 · `vis_maxstretchdistance` = 0.01 · `vis_maxstretchratio` = 0.10000000000000001 · `vis_maxbendangle` = 5 · `vis_maxstretchplasticflow` = 1 · `vis_maxbendplasticflow` = 10 · `vis_maxvolumestress` = 0.01 · `vis_maxvolumedistance` = 0.0001 · `vis_maxvolumeratio` = 0.10000000000000001

#### `/delete4` — `delete`
- inputs: 0 ← `(__dot5)`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/color4` — `color`
- inputs: 0 ← `delete4`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/reverse1` — `reverse` [bypass]
- inputs: 0 ← `(__dot8)`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/convert8` — `convert`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/grouprange1` — `grouprange`
- inputs: 0 ← `convert8`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = ƒ`ch("../circle2/divs")` · `selecttotal1` = ƒ`ch("selectamount1")*prim("../foreachCreateWireGeo", 0, "WireType", 0)`

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/delete3` — `delete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = TubeExtrusions · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = TubeExtrusions

#### `/null1` — `null`
- inputs: 0 ← `polyextrude1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete1` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = TubeExtrusions · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/color2` — `color`
- inputs: 0 ← `delete1`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/delete2` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = TubeExtrusions · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/color3` — `color`
- inputs: 0 ← `delete2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/merge3` — `merge`
- inputs: 0 ← `color2`; 1 ← `color3`

#### `/carve1` — `carve`
- inputs: 0 ← `(__dot7)`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/null2` — `null`
- inputs: 0 ← `carve1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete5` — `delete`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/transform3` — `xform`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.080000000000000002 · `r` = 0 0 0 · `s` = 1 1 0 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/merge6` — `merge`
- inputs: 0 ← `delete5`; 1 ← `transform3`

#### `/skin1` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/delete6` — `delete`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/transform4` — `xform`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../transform3/tz")` · `r` = 0 0 0 · `s` = 1 1 0 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/merge7` — `merge`
- inputs: 0 ← `delete6`; 1 ← `transform4`

#### `/skin2` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/merge8` — `merge`
- inputs: 0 ← `skin1`; 1 ← `skin2`

#### `/color5` — `color`
- inputs: 0 ← `merge8`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/merge4` — `merge`
- inputs: 0 ← `color4`; 1 ← `merge3`; 2 ← `color5`

#### `/switch6` — `switch`
- inputs: 0 ← `(__dot6)`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `switch6`; 1 ← `foreach_begin2_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreachCreateWireGeo · `templatepath` = ../foreachCreateWireGeo

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CurvesFinalOut

#### `/polyframe1` — `polyframe`
- inputs: 0 ← `object_merge1`

#### `/attribcreate8` — `attribcreate::2.0`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = RandomInsets · `class1` = "point" · `type1` = "float" · `string1` = ""

#### `/convert7` — `convert`
- inputs: 0 ← `attribcreate8`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/attribcreate9` — `attribcreate::2.0`
- inputs: 0 ← `convert7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = WireType · `type1` = "int" · `value1v` = ƒ`abs(rint(rand($PT)*4-1))` 0 0 0 · `string1` = ""

#### `/foreachCreateWireGeo` — `block_begin`
- inputs: 0 ← `attribcreate9`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/vellumpostprocess1` — `vellumpostprocess`
- inputs: 0 ← `vellumsolver2`; 1 ← `vellumsolver2` (out 1); 2 ← `vellumsolver2` (out 2)
- parms: `spatialblur` = 1 · `subdivide` = "catmull" · `detangle_pass` = 2 · `showguide` = "on" · `guide_showthickness` = "off" · `guide_thicknesscolor` = 0 0.90000000000000002 0 · `guide_showthicknessextrude` = "off" · `guide_showfailedself` = "off" · `guide_failedself` = 0.90000000000000002 0 0 · `guide_showfailedexternal` = "off" · `guide_failedexternal` = 0.90000000000000002 0.45000000000000001 0 · `guide_showwelds` = "off" · `guide_weldcolor` = 0 0.90000000000000002 0.45000000000000001 · `guide_colvisscale` = 1 · `guide_usegroup` = "off" · `guide_constraintgroup` = "" · `guide_showpin` = "off" · `guide_pincolor` = 0.25 0 0.5 · `guide_showstitch` = "off" · `guide_stitchcolor` = 0.90000000000000002 0.90000000000000002 0 · `guide_showattach` = "off" · `guide_attachcolor` = 0 0.45000000000000001 0.90000000000000002 · `guide_constraintvisradius` = 0.01 · `vis_mode` = "none" · `vis_displaygeo` = "on" · `vis_maxstretchstress` = 0.01 · `vis_maxbendstress` = 0.001 · `vis_maxstretchdistance` = 0.01 · `vis_maxstretchratio` = 0.10000000000000001 · `vis_maxbendangle` = 5 · `vis_maxstretchplasticflow` = 1 · `vis_maxbendplasticflow` = 10 · `vis_maxvolumestress` = 0.01 · `vis_maxvolumedistance` = 0.0001 · `vis_maxvolumeratio` = 0.10000000000000001

#### `/VellumOut` — `null`
- inputs: 0 ← `vellumpostprocess1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `VellumOut`
- parms: `ptdel` = "* ^P ^WireThickness" · `primdel` = "dopobject perimeter" · `dtldel` = *

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`point("../foreachCreateWireGeo", 0, "WireThickness", 0)*0.4` · `order` = 2 · `divs` = 24 · `arc` = "openarc" · `angle` = 0 360

#### `/sweep2` — `sweep::2.0`
- inputs: 0 ← `foreachCreateWireGeo`; 1 ← `circle2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/attribwrangle2` — `attribwrangle` [display, render]
- inputs: 0 ← `foreach_end2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color` = ƒ`ch("../WireRampColor")` · `Ramp_Color1pos` = ƒ`ch("../WireRampColor1pos")` · `Ramp_Color1c` = ƒ`ch("../WireRampColor1cr")` ƒ`ch("../WireRampColor1cg")` ƒ`ch("../WireRampColor1cb")` · `Ramp_Color1interp` = ƒ`ch("../WireRampColor1interp")` · `Ramp_Color2pos` = ƒ`ch("../WireRampColor2pos")` · `Ramp_Color2c` = ƒ`ch("../WireRampColor2cr")` ƒ`ch("../WireRampColor2cg")` ƒ`ch("../WireRampColor2cb")` · `Ramp_Color2interp` = ƒ`ch("../WireRampColor2interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/attribdelete3` — `attribdelete`
- inputs: 0 ← `attribpromote2`
- parms: `ptdel` = "* ^P" · `primdel` = "WireThickness perimeter"

#### `/normal2` — `normal`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Wires

#### `/pack1` — `pack`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = ""

#### `/switch7` — `switch`
- inputs: 0 ← `attribcreate1`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../GridOut1

#### `/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../GridOut2

#### `/merge1` — `merge`
- inputs: 0 ← `object_merge5`; 1 ← `object_merge6`

#### `/color1` — `color`
- inputs: 0 ← `merge1`
- parms: `deleteallcolorattribs` = "on" · `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/merge2` — `merge`
- inputs: 0 ← `switch7`; 1 ← `color1`

#### `/switch8` — `switch`
- inputs: 0 ← `switch7`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../VisualizeGrids2")`

#### `/output0` — `output`
- inputs: 0 ← `switch8`
- parms: `outputidx` = 0

#### `/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 2 · `points` = 10 · `order` = 4

#### `/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `line3`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `line2`; 1 ← `attribwrangle4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/transform9` — `xform`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = DroopAmount · `type1` = "float" · `value1v` = ƒ`fit01(rand($PR) ,0.01, 0.3)` 0 0 0 · `string1` = ""

#### `/foreach_begin3` — `block_begin`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/resample1` — `resample`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/convert4` — `convert`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/resample3` — `resample`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 44

#### `/CurveIn` — `null`
- inputs: 0 ← `resample3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/XformPts1` — `groupcreate`
- inputs: 0 ← `CurveIn`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.01 0.01 0.01 · `t` = ƒ`centroid("../CurveIn", D_X)` ƒ`centroid("../CurveIn", D_Y)` ƒ`centroid("../CurveIn", D_Z)` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/softtransform1` — `softxform`
- inputs: 0 ← `XformPts1`
- parms [defaults: consensus(n=3)]: `group` = XformPts1 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 ƒ`-prim("../foreach_begin3", 0, "DroopAmount", 0)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `pr` = 0 0 0 · `distmetric` = "surface" · `applyrolloff` = "off" · `distattr` = "" · `rad` = ƒ`ch("../line2/dist")*0.5` · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `attribs` = * · `updatenmls` = "off" · `updateaffectednmls` = "on" · `vlength` = "on" · `visualizefalloff` = "state" · `localspace` = "off" · `upvector` = 0 1 0

#### `/transform10` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 ƒ`-prim("../foreach_begin3", 0, "DroopAmount", 0)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/convert3` — `convert`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/resample4` — `resample`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 44

#### `/polywire1` — `polywire`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=68)]: `radius` = 0.0043 · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 12 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/switch1` — `switch`
- inputs: 0 ← `softtransform1`; 1 ← `polywire1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/foreach_end3` — `block_end`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../BaseSizeLeftx")` ƒ`ch("../BaseSizeLefty")` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../BaseSizeRightx")` ƒ`ch("../BaseSizeRighty")` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/transform11` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../Length")*0.5` · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/ObjectIn_01` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ƒ`chsop("../objpath1")`

#### `/transform15` — `xform`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../transform11/tz")` · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/GridOut1` — `null`
- inputs: 0 ← `transform15`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch3` — `switch`
- inputs: 0 ← `ObjectIn_01`; 1 ← `GridOut1`; 2 ← `(__dot3)`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../WireCreationStyle")`

#### `/scatter1` — `scatter::2.0`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../NumberOfWires")` · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/ObjectIn_02` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ƒ`chsop("../objpath2")`

#### `/GridOut2` — `null`
- inputs: 0 ← `transform11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/transform1` — `xform`
- inputs: 0 ← `GridOut2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.94999999999999996 0.94999999999999996 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/switch4` — `switch`
- inputs: 0 ← `ObjectIn_02`; 1 ← `transform1`; 2 ← `(__dot4)`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../WireCreationStyle")`

#### `/scatter2` — `scatter::2.0`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../scatter1/npts")` · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/sort1` — `sort`
- inputs: 0 ← `scatter2`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "seed" · `pointseed` = 122 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/attribvop3` — `attribvop`
- inputs: 0 ← `scatter1`; 1 ← `sort1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/transform13` — `xform`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 ƒ`-point("../foreach_begin4", 0, "DroopAmount", 0)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/convert6` — `convert`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/uvtexture4` — `texture`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/resample6` — `resample`
- inputs: 0 ← `uvtexture4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 100

#### `/ScattersIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ScattersOut

#### `/foreach_begin4` — `block_begin`
- inputs: 0 ← `ScattersIn`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4 · `resetcookpass` = ƒ`ch("../resetcookpass")`

#### `/transform14` — `xform`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/transform12` — `xform`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`point("../foreach_begin4", 0, "P2X", 0)` ƒ`point("../foreach_begin4", 0, "P2Y", 0)` ƒ`point("../foreach_begin4", 0, "P2Z", 0)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/merge5` — `merge`
- inputs: 0 ← `foreach_begin4`; 1 ← `transform12`

#### `/add1` — `add`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/resample5` — `resample`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/measure1` — `measure::2.0`
- inputs: 0 ← `resample5`
- parms [defaults: consensus(n=21)]: `measure` = "perimeter" · `attribname` = perimeter · `totalattribname` = totalperimeter · `colorramp2c` = 1 1 1

#### `/convert5` — `convert`
- inputs: 0 ← `measure1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/uvtexture5` — `texture`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/resample7` — `resample`
- inputs: 0 ← `uvtexture5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../resample6/segs")`

#### `/CurveIn1` — `null`
- inputs: 0 ← `resample7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/XformPts2` — `groupcreate`
- inputs: 0 ← `CurveIn1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.01 0.01 0.01 · `t` = ƒ`centroid("../CurveIn1", D_X)` ƒ`centroid("../CurveIn1", D_Y)` ƒ`centroid("../CurveIn1", D_Z)` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/softtransform2` — `softxform`
- inputs: 0 ← `XformPts2`
- parms [defaults: consensus(n=3)]: `group` = XformPts* · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 ƒ`-point("../foreach_begin4", 0, "DroopAmount", 0)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `pr` = 0 0 0 · `distmetric` = "surface" · `applyrolloff` = "off" · `distattr` = "" · `rad` = ƒ`prim("../CurveIn1", 0, "perimeter", 0)*.48` · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `attribs` = * · `updatenmls` = "off" · `updateaffectednmls` = "on" · `vlength` = "on" · `visualizefalloff` = "state" · `localspace` = "off" · `upvector` = 0 1 0

#### `/switch2` — `switch`
- inputs: 0 ← `resample6`; 1 ← `softtransform2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UseSoftTransform")`

#### `/foreach_end4` — `block_end`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `attribvop3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = DroopAmount · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`fit01(rand($PT) , ch("../DrropAmountx"), ch("../DrropAmounty"))` 0 0 0 · `string1` = ""

#### `/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = WireThickness · `type1` = "float" · `value1v` = ƒ`fit01(rand($PR) , ch("../WireThicknessRangex"), ch("../WireThicknessRangey"))` 0 0 0 · `string1` = ""

#### `/CurvesIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CurvesOut

#### `/attribpromote3` — `attribpromote`
- inputs: 0 ← `CurvesIn`
- parms [defaults: consensus(n=179)]: `inname` = WireThickness · `inclass` = "primitive" · `outclass` = "point" · `method` = "mean"

#### `/switch5` — `switch`
- inputs: 0 ← `attribpromote3`; 1 ← `(__dot9)`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../SimOn")`

#### `/attribcreate7` — `attribcreate::2.0` [bypass]
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = WireThickness · `type1` = "float" · `value1v` = ƒ`fit01(rand($PR) , ch("../WireThicknessRangex"), ch("../WireThicknessRangey"))` 0 0 0 · `string1` = ""

#### `/CurvesFinalOut` — `null`
- inputs: 0 ← `switch5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/timeshift1` — `timeshift`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=9)]: `method` = "byframe" · `frame` = ƒ`$F+100` · `integerframe` = "on" · `time` = ƒ`$T` · `rangeclamp` = "none" · `frange` = ƒ`$FSTART` ƒ`$FEND` · `trange` = ƒ`$TSTART` ƒ`$TEND`

#### `/transform2` — `xform`
- inputs: 0 ← `GridOut1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`ch("../transform1/sx")` ƒ`ch("../transform1/sy")` 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/ScattersOut` — `null`
- inputs: 0 ← `attribcreate5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribcreate6`
- parms: `ptdel` = "P2* DroopAmount"

#### `/CurvesOut` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/foreach_begin4_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end4

#### `/SimulationOut` — `null`
- inputs: 0 ← `groupdelete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CurvesIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SimulationOut

### Network `/attribvop1` (9 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`

#### `/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop1/const1` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "float" · `floatdef` = 1 · `intdef` = 0 · `constname` = Value · `constlabel` = Constant

#### `/attribvop1/multiply1` — `multiply`
- inputs: 0 ← `ramp1`; 1 ← `const1`

#### `/attribvop1/luminance1` — `luminance`
- inputs: 0 ← `multiply1`

#### `/attribvop1/bind1` — `bind`
- inputs: 0 ← `luminance1`
- parms [defaults: consensus(n=51)]: `parmname` = stretchstiffness · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

#### `/attribvop1/bind2` — `bind`
- inputs: 0 ← `luminance1`
- parms [defaults: consensus(n=51)]: `parmname` = bendstiffness · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/attribvop3` (7 nodes, context Vop)


#### `/attribvop3/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop3/geometryvopoutput1` — `geometryvopoutput`

#### `/attribvop3/importpoint1` — `importpoint`
- parms: `signature` = v · `opinput` = opinput:1

#### `/attribvop3/vectofloat1` — `vectofloat`
- inputs: 0 ← `importpoint1`

#### `/attribvop3/bind1` — `bind`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=51)]: `parmname` = P2X · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

#### `/attribvop3/bind2` — `bind`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=51)]: `parmname` = P2Y · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

#### `/attribvop3/bind3` — `bind`
- inputs: 0 ← `vectofloat1` (out 2)
- parms [defaults: consensus(n=51)]: `parmname` = P2Z · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle5` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```
