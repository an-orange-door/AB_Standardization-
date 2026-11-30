# SingleBlockGenerator — no-hand-edits check

Source: `C:/abtmp/mx/SingleBlockGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 18 |
| INFO | I2 | 1 |
| INFO | R1 | 9 |
| REVIEW | R1 | 14 |
| REVIEW | R12 | 1 |
| REVIEW | R15 | 1 |
| REVIEW | R3 | 3 |
| REVIEW | R6 | 3 |
| REVIEW | R7 | 6 |

## REVIEW (28)

- **R1** `/transform1` (`xform`): hand-typed transform: scale=0.2
- **R1** `/transform2` (`xform`): hand-typed transform: ty=-0.2
- **R7** _[dead branch]_ `/delete22` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/delete23` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/delete24` (`delete`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/delete25` (`delete`): small literal index selection `group` = `3` (holds only while upstream topology is fixed)
- **R1** `/transform21` (`xform`): hand-typed transform: rz=45
- **R7** `/delete8` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/transform22` (`xform`): hand-typed transform: ty=2
- **R1** `/transform23` (`xform`): hand-typed transform: rz=45
- **R1** `/transform24` (`xform`): hand-typed transform: ty=2
- **R1** `/transform27` (`xform`): hand-typed transform: ty=-0.004
- **R3** `/divide2` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R15** `/group6` (`groupcreate`): group by bounding box with typed size/centre: 10000 100 20 0 0 0
- **R1** `/transform8` (`xform`): hand-typed transform: scale=0.9999
- **R1** `/transform10` (`xform`): hand-typed transform: scale=0.9999
- **R1** `/transform28` (`xform`): hand-typed transform: scale=0.9999
- **R1** `/transform29` (`xform`): hand-typed transform: scale=0.9999
- **R7** `/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R3** `/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=2
- **R3** `/divide7` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R6** _[dead branch]_ `/transform30` (`xform`): keyframed channel `tx` (2 segments)
- **R6** _[dead branch]_ `/transform30` (`xform`): keyframed channel `ty` (2 segments)
- **R6** _[dead branch]_ `/transform30` (`xform`): keyframed channel `tz` (2 segments)
- **R1** _[dead branch]_ `/transform30` (`xform`): hand-typed transform: sy=0.3778250156909268, sz=2.7825597991911106
- **R1** `/transform31` (`xform`): hand-typed transform: ty=-0.1
- **R1** `/transform32` (`xform`): hand-typed transform: ty=0.07
- **R12** `/switch6` (`switch`): menu `MaterialStyle` has 3 entries but this Switch has 2 inputs

## INFO (28)

- **I1** `/AntiSlipPads1` (`object_merge`): object merge from `../AntiSlipPadsOut`
- **I1** `/StreetEdgeSignIn` (`object_merge`): object merge from `../StreetEdgeSignOut`
- **R1** `/CreateCurves/transform5` (`xform`): orientation / collapse constant: ry=90
- **R1** `/CreateCurves/transform7` (`xform`): orientation / collapse constant: ry=180
- **R1** `/CreateCurves/transform8` (`xform`): orientation / collapse constant: ry=180
- **I1** `/SidewalkFinalIn` (`object_merge`): object merge from `../SidewalkFinalOut`
- **I1** _[dead branch]_ `/SidewalkCurvesIn` (`object_merge`): object merge from `../SidewalkProjectNurbsOut`
- **R1** `/transform25` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/SidewalkNurbsIn1` (`object_merge`): object merge from `../SidewalkProjectNurbsOut`
- **I1** `/SidewalkNurbsIn2` (`object_merge`): object merge from `../SidewalkOut`
- **I1** `/CurveIn_01` (`object_merge`): object merge from `../SidewalkProjectNurbsOut`
- **R1** `/transform26` (`xform`): orientation / collapse constant: rx=90
- **I1** `/object_merge1` (`object_merge`): object merge from `../CreateCurves/Curve_02`
- **I1** `/object_merge2` (`object_merge`): object merge from `../CreateCurves/Curve_04`
- **I1** `/object_merge3` (`object_merge`): object merge from `../CreateCurves/Curve_06`
- **I1** `/object_merge4` (`object_merge`): object merge from `../CreateCurves/Curve_08`
- **R1** `/transform7` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** `/transform9` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** `/transform11` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** `/transform12` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **I1** `/SidewalkNurbsIn3` (`object_merge`): object merge from `../SidewalkOut`
- **I1** `/SidewalkProcessingIn1` (`object_merge`): object merge from `../OutToSidewalkProcessing`
- **I1** `/SidewalkProcessingIn2` (`object_merge`): object merge from `../OutToSidewalkProcessing`
- **I1** `/urbProcessingIn` (`object_merge`): object merge from `../OutToCurbProcessing`
- **I1** `/CurbsProccesedIn1` (`object_merge`): object merge from `../CurbsProccesedOut`
- **I1** `/ProcessedSidewalksIn` (`object_merge`): object merge from `../ProcessedSidewalksOut`
- **I1** `/BuildingBlockIn1` (`object_merge`): object merge from `../ProcessedBuildingBlockOut`
- **I2** `(interface)` (`DialogScript`): 2 interface parm(s) no node references: PackOn, UVLayoutOn
