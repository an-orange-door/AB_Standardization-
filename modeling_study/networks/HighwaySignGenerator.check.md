# HighwaySignGenerator — no-hand-edits check

Source: `C:/abtmp/mx/HighwaySignGenerator_5.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H5 | 1 |
| FAIL | H6 | 4 |
| INFO | I1 | 14 |
| INFO | I2 | 1 |
| INFO | R1 | 14 |
| REVIEW | R1 | 11 |
| REVIEW | R11 | 1 |
| REVIEW | R2 | 4 |
| REVIEW | R3 | 3 |
| REVIEW | R7 | 8 |

## FAIL (5)

- **H5** _[dead branch]_ `/HighwaySigns/HwyStyle_01/measure_curvature1` (`labs::measure_curvature::3.0`): non-AB namespaced type (labs)
- **H6** `/HighwaySigns/HwyStyle_02/PrimarySignLib` (`AB::SignLibrary::1.0`): absolute file path in `LibraryFile`: `U:/Git/AssetBashTools/config/signs_library.csv`
- **H6** `/HighwaySigns/HwyStyle_02/PrimarySignLib` (`AB::SignLibrary::1.0`): absolute file path in `TracedDir`: `U:/Textures/SignsSymbols/_Traced`
- **H6** `/HighwaySigns/HwyStyle_02/SecondarySignLib` (`AB::SignLibrary::1.0`): absolute file path in `LibraryFile`: `U:/Git/AssetBashTools/config/signs_library.csv`
- **H6** `/HighwaySigns/HwyStyle_02/SecondarySignLib` (`AB::SignLibrary::1.0`): absolute file path in `TracedDir`: `U:/Textures/SignsSymbols/_Traced`

## REVIEW (27)

- **R1** `/HighwaySigns/HwyStyle_01/CreateSigns/transform1` (`xform`): hand-typed transform: scale=0.9
- **R3** _[dead branch]_ `/HighwaySigns/HwyStyle_01/CreateSigns/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=0.25
- **R1** `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/transform7` (`xform`): hand-typed transform: scale=0.85
- **R7** `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/attribwrangle3` (`attribwrangle`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/attribwrangle4` (`attribwrangle`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/HighwaySigns/HwyStyle_01/CreateMainTube/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/HighwaySigns/HwyStyle_01/CreateFooter/transform5` (`xform`): hand-typed transform: scale=0.8
- **R1** `/HighwaySigns/HwyStyle_01/CreateFooter/transform6` (`xform`): hand-typed transform: scale=1.1
- **R7** `/HighwaySigns/HwyStyle_01/CreateFooter/WedgeAdjPts` (`groupcreate`): small literal index selection `basegroup` = `10 11` (holds only while upstream topology is fixed)
- **R1** `/HighwaySigns/HwyStyle_01/CreateFooter/transform1` (`xform`): hand-typed transform: tz=-0.1
- **R3** `/HighwaySigns/HwyStyle_01/CreateFooter/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R1** `/HighwaySigns/HwyStyle_02/CreateFooter/transform5` (`xform`): hand-typed transform: scale=0.8
- **R1** `/HighwaySigns/HwyStyle_02/CreateFooter/transform6` (`xform`): hand-typed transform: scale=1.1
- **R7** `/HighwaySigns/HwyStyle_02/CreateFooter/WedgeAdjPts` (`groupcreate`): small literal index selection `basegroup` = `10 11` (holds only while upstream topology is fixed)
- **R1** `/HighwaySigns/HwyStyle_02/CreateFooter/transform1` (`xform`): hand-typed transform: tz=-0.1
- **R3** `/HighwaySigns/HwyStyle_02/CreateFooter/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R7** `/HighwaySigns/HwyStyle_02/CreateStructure/delete1` (`delete`): small literal index selection `group` = `1 2` (holds only while upstream topology is fixed)
- **R7** `/HighwaySigns/HwyStyle_02/CreateStructure/delete2` (`delete`): small literal index selection `group` = `1 3` (holds only while upstream topology is fixed)
- **R7** `/HighwaySigns/HwyStyle_02/CreateStructure/transform6` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/HighwaySigns/HwyStyle_02/CreateStructure/transform7` (`xform`): hand-typed transform: sz=-1
- **R1** `/HighwaySigns/HwyStyle_02/CreateStructure/transform22` (`xform`): hand-typed transform: tx=0.02
- **R2** _[dead branch]_ `/CurveTypes/add1` (`add`): family `pt` part-expression, part-literal: pt5[1]=1, pt6[0]=1, pt6[1]=1, pt7[0]=1, pt10[0]=1
- **R2** _[dead branch]_ `/CurveTypes/add3` (`add`): family `pt` part-expression, part-literal: pt1[1]=1, pt2[0]=1, pt6[0]=1, pt7[0]=1
- **R2** _[dead branch]_ `/CurveTypes/add5` (`add`): family `pt` part-expression, part-literal: pt1[1]=1, pt2[0]=1
- **R2** _[dead branch]_ `/CurveTypes/add7` (`add`): family `pt` part-expression, part-literal: pt2[1]=1, pt3[1]=1, pt4[0]=1, pt5[0]=1
- **R1** _[dead branch]_ `/Parts/LightSign_001/CreateTopDetails/transform1` (`xform`): hand-typed transform: ty=0.02
- **R11** _[dead branch]_ `/Parts` (`subnet`): no Output node and the display flag is on `LightSign_001`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (29)

- **I1** `/HighwaySigns/HwyStyle_01/CreateSigns/object_merge5` (`object_merge`): object merge from `../../StructureWithLine`
- **R1** `/HighwaySigns/HwyStyle_01/CreateSigns/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/HighwaySigns/HwyStyle_01/CreateSigns/object_merge1` (`object_merge`): object merge from `../MainSignCurve`
- **R1** `/HighwaySigns/HwyStyle_01/CreateSigns/transform11` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/object_merge1` (`object_merge`): object merge from `../../CreateMainTube/ArcOut`
- **R1** `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/copy1` (`copyxform`): orientation / collapse constant: ry=180
- **R1** `/HighwaySigns/HwyStyle_01/CreateSupportBrackets/copy2` (`copyxform`): orientation / collapse constant: ry=180
- **R1** `/HighwaySigns/HwyStyle_01/CreateMainTube/XformCreateSignWidth` (`xform`): orientation / collapse constant: ry=180
- **I1** `/HighwaySigns/HwyStyle_01/CreateMainTube/object_merge1` (`object_merge`): object merge from `../line1`
- **R1** `/HighwaySigns/HwyStyle_01/CreateMainTube/XformCreateSignWidth1` (`xform`): orientation / collapse constant: ry=180
- **I1** `/HighwaySigns/HwyStyle_01/object_merge1` (`object_merge`): object merge from `../MainTubeOut`
- **I1** `/HighwaySigns/HwyStyle_01/object_merge2` (`object_merge`): object merge from `../SupportBracketsOut`
- **I1** `/HighwaySigns/HwyStyle_01/object_merge3` (`object_merge`): object merge from `../FooterOut`
- **I1** `/HighwaySigns/HwyStyle_01/object_merge5` (`object_merge`): object merge from `../SignsOut`
- **I1** `/HighwaySigns/HwyStyle_01/object_merge4` (`object_merge`): object merge from `../MainTubeAttachPtsOut`
- **R1** `/HighwaySigns/HwyStyle_01/transform2` (`xform`): orientation / collapse constant: ry=180
- **I1** `/HighwaySigns/HwyStyle_02/CreateStructure/object_merge1` (`object_merge`): object merge from `../SignsOut`
- **R1** `/HighwaySigns/HwyStyle_02/CreateStructure/CreateSigns/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/HighwaySigns/HwyStyle_02/CreateStructure/object_merge2` (`object_merge`): object merge from `../MainSupport`
- **I1** `/HighwaySigns/HwyStyle_02/CreateStructure/MainStructureIN1` (`object_merge`): object merge from `../MainStructurePreOut`
- **I1** `/HighwaySigns/HwyStyle_02/CreateStructure/SignsFinalIn` (`object_merge`): object merge from `../SignsFinalOut`
- **I1** `/HighwaySigns/HwyStyle_02/CreateStructure/MainStructureIn` (`object_merge`): object merge from `../MainStructureOut`
- **R1** `/HighwaySigns/HwyStyle_02/transform1` (`xform`): orientation / collapse constant: ry=180
- **R1** _[dead branch]_ `/CurveTypes/xform3` (`xform`): orientation / collapse constant: rx=-90
- **R1** _[dead branch]_ `/CurveTypes/xform5` (`xform`): orientation / collapse constant: rx=-90
- **R1** _[dead branch]_ `/CurveTypes/xform6` (`xform`): orientation / collapse constant: rx=-90
- **R1** _[dead branch]_ `/CurveTypes/xform7` (`xform`): orientation / collapse constant: rx=-90
- **R1** _[dead branch]_ `/Parts/LightSign_001/transform1` (`xform`): orientation / collapse constant: ry=90
- **I2** `(interface)` (`DialogScript`): 8 interface parm(s) no node references: DCCEngine, VisUVs, PrepUSD, ColorMaterialID, second_angle_translater, SecondarySignRotateY2, AddFrontBolts, PrimarySignRotateY
