# UtilityPolesGenerator — no-hand-edits check

Source: `C:/abtmp/mx/UtilityPolesGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 13 |
| INFO | R1 | 1 |
| REVIEW | R1 | 2 |
| REVIEW | R2 | 1 |
| REVIEW | R3 | 2 |
| REVIEW | R7 | 5 |
| REVIEW | R9 | 1 |

## REVIEW (11)

- **R7** `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/delete5` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateRoad/CreateUtilityPoles/CreateWires/transform1` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateRoad/CreateUtilityPoles/CreateWires/transform2` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/CreateRoad/CreateUtilityPoles/CreateWires/transform2` (`xform`): hand-typed transform: ty=-2
- **R3** `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R3** `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/divide2` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R2** _[dead branch]_ `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/add9` (`add`): family `pt` part-expression, part-literal: pt1[1]=-1
- **R7** _[dead branch]_ `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/transform5` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/transform5` (`xform`): hand-typed transform: ty=1
- **R9** _[dead branch]_ `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/switch_MaterialStyle` (`switch`): `input` references `MaterialStyle` on `/CreateRoad`, which has no such parm - evaluates to 0

## INFO (14)

- **I1** `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/object_merge4` (`object_merge`): object merge from `../../../CreateMainRoad/EdgeCurvesOut_01`
- **R1** `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/transform1` (`xform`): orientation constant: ry=180
- **I1** `/CreateRoad/CreateUtilityPoles/CreateWires/object_merge5` (`object_merge`): object merge from `../../WirePointsLeftOut`
- **I1** `/CreateRoad/CreateUtilityPoles/CreateWires/number_of_instances` (`object_merge`): object merge from `../../CreateUtilityPoles/add1`
- **I1** `/CreateRoad/CreateUtilityPoles/CreateWires/object_merge6` (`object_merge`): object merge from `../../WirePointsRightOut`
- **I1** `/CreateRoad/CreateUtilityPoles/CreateWires/number_of_instances1` (`object_merge`): object merge from `../../CreateUtilityPoles/add1`
- **I1** `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/object_merge1` (`object_merge`): object merge from `../../UtilityPoleOut`
- **I1** `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/object_merge2` (`object_merge`): object merge from `../../WiresOut`
- **I1** `/CreateRoad/CreateMainRoad/object_merge1` (`object_merge`): object merge from `../../../MasterCurveIn`
- **I1** _[dead branch]_ `/CreateRoad/CreateMainRoad/MainCurveIn1` (`object_merge`): object merge from `../MainCurveOut`
- **I1** `/CreateRoad/CreateMainRoad/MainCurveIn2` (`object_merge`): object merge from `../MainCurveOut`
- **I1** _[dead branch]_ `/CreateRoad/CreateMainRoad/MainCurveIn3` (`object_merge`): object merge from `../MainCurveOut`
- **I1** `/CreateRoad/object_merge4` (`object_merge`): object merge from `../UtilityPolesOut`
- **I1** `/object_merge6` (`object_merge`): object merge from `../RoadOut`
