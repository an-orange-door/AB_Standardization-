# WaterTankGenerator — no-hand-edits check

Source: `C:/abtmp/mx/WaterTankGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H5 | 1 |
| INFO | I1 | 21 |
| INFO | R1 | 4 |
| REVIEW | R1 | 8 |
| REVIEW | R2 | 1 |
| REVIEW | R3 | 1 |
| REVIEW | R7 | 3 |

## FAIL (1)

- **H5** `/WaterTank_02/measure_curvature1` (`labs::measure_curvature::3.0`): non-AB namespaced type (labs)

## REVIEW (13)

- **R1** `/WaterTank_02/transform8` (`xform`): hand-typed transform: ty=0.5
- **R1** `/WaterTank_02/transform9` (`xform`): hand-typed transform: ty=1, scale=0.75
- **R1** `/WaterTank_02/transform11` (`xform`): hand-typed transform: ty=0.5
- **R7** `/WaterTank_02/polybevel3` (`polybevel::3.0`): small literal index selection `group` = `2 3` (holds only while upstream topology is fixed)
- **R7** `/WaterTank_02/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/WaterTank_01/transform35` (`xform`): hand-typed transform: ty=-0.1, scale=1.1
- **R3** `/WaterTank_01/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R2** `/WaterTank_01/add1` (`add`): family `pt` part-expression, part-literal: pt1[2]=0.5, pt2[1]=-0.5
- **R7** `/WaterTank_01/group1` (`groupcreate`): small literal index selection `basegroup` = `2` (holds only while upstream topology is fixed)
- **R1** `/WaterTank_01/transform3` (`xform`): hand-typed transform: ry=0.064
- **R1** `/WaterTank_01/transform4` (`xform`): hand-typed transform: ty=0.04
- **R1** `/WaterTank_01/transform5` (`xform`): hand-typed transform: scale=0.6
- **R1** `/WaterTank_01/transform7` (`xform`): hand-typed transform: scale=1.4

## INFO (25)

- **R1** `/WaterTank_02/transform10` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/WaterTank_02/transform13` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **I1** `/WaterTank_02/object_merge1` (`object_merge`): object merge from `../LowerStrapOut`
- **I1** `/WaterTank_02/object_merge2` (`object_merge`): object merge from `../LowerPipeOut`
- **I1** `/WaterTank_02/object_merge3` (`object_merge`): object merge from `../MainReducerOut`
- **I1** `/WaterTank_02/object_merge4` (`object_merge`): object merge from `../MainTankOut`
- **I1** `/WaterTank_02/object_merge5` (`object_merge`): object merge from `../MainTankNurbsOut`
- **I1** `/WaterTank_02/object_merge6` (`object_merge`): object merge from `../MainTankNurbsOut`
- **I1** `/WaterTank_02/object_merge8` (`object_merge`): object merge from `../LowerMainTankNurbsOut`
- **I1** `/WaterTank_02/object_merge9` (`object_merge`): object merge from `../MainTankTopOut`
- **I1** `/WaterTank_02/object_merge10` (`object_merge`): object merge from `../MidStrapOut`
- **I1** `/WaterTank_02/object_merge11` (`object_merge`): object merge from `../MainTankBandOut`
- **I1** `/WaterTank_02/object_merge7` (`object_merge`): object merge from `../MainTankNurbsOut`
- **I1** `/WaterTank_02/object_merge12` (`object_merge`): object merge from `../MainTankTopNurbsOut`
- **I1** `/WaterTank_02/object_merge13` (`object_merge`): object merge from `../TopStrapOut`
- **I1** `/WaterTank_02/object_merge14` (`object_merge`): object merge from `../LowerStrapOut1`
- **R1** `/WaterTank_02/copy1` (`copyxform`): orientation / collapse constant: ry=90
- **I1** `/WaterTank_02/WaterTankLegsIn` (`object_merge`): object merge from `../WaterTankLegsOut`
- **R1** `/WaterTank_01/transform36` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/WaterTank_01/WaterTankBodyIn1` (`object_merge`): object merge from `../WaterTankBodyOut`
- **I1** `/WaterTank_01/RoofIn1` (`object_merge`): object merge from `../RoofOut`
- **I1** `/WaterTank_01/RoofIn2` (`object_merge`): object merge from `../WaterTowerBaseOut`
- **I1** `/WaterTank_01/RoofIn3` (`object_merge`): object merge from `../RoofOut`
- **I1** `/WaterTank_01/LadderIn1` (`object_merge`): object merge from `../LadderOut`
- **I1** `/WaterTank_01/MainWaterPipeIn1` (`object_merge`): object merge from `../MainWaterPipeOut`
