# BillboardGenerator — no-hand-edits check

Source: `C:/abtmp/mx/BillboardGenerator_2.1` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H5 | 1 |
| INFO | I1 | 35 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 6 |
| REVIEW | R10 | 1 |
| REVIEW | R12 | 1 |
| REVIEW | R3 | 3 |
| REVIEW | R7 | 7 |
| REVIEW | R9 | 3 |

## FAIL (1)

- **H5** `/measure_curvature1` (`labs::measure_curvature::3.0`): non-AB namespaced type (labs)

## REVIEW (21)

- **R10** `/MetalExtrusionProfiles/add1` (`add`): fused literal in `pt1`: `ch("../CONTROL/ExtrusionThickness")0000000000000001`
- **R3** `/grid1` (`grid`): family `size` part-expression, part-literal: size[1]=3
- **R1** `/transform9` (`xform`): hand-typed transform: scale=0.8
- **R7** `/delete1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/transform1` (`xform`): hand-typed transform: tx=-0.1
- **R7** `/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/transform12` (`xform`): hand-typed transform: ty=0.4
- **R7** `/copytopoints4` (`copytopoints::2.0`): small literal index selection `targetgroup` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/copytopoints8` (`copytopoints::2.0`): small literal index selection `targetgroup` = `1 2` (holds only while upstream topology is fixed)
- **R1** `/MirrorOperation/transform24` (`xform`): hand-typed transform: ry=26
- **R1** `/transform36` (`xform`): hand-typed transform: scale=0.96
- **R7** `/delete31` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/polybevel10` (`polybevel::3.0`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R3** `/line6` (`line`): family `origin` part-expression, part-literal: origin[2]=0.2
- **R7** `/delete33` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/transform38` (`xform`): hand-typed transform: tx=-0.01
- **R3** `/MainSupportCleanUp/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R9** `/transform7` (`xform`): `t` references node `/polywire1`, which does not exist - evaluates to 0
- **R9** `/transform11` (`xform`): `t` references node `/polywire1`, which does not exist - evaluates to 0
- **R9** `/transform13` (`xform`): `t` references node `/polywire1`, which does not exist - evaluates to 0
- **R12** `/MetalExtrusionProfiles/switch1` (`switch`): menu `PlatformMetalSyle` has 2 entries but this Switch has 1 inputs

## INFO (37)

- **R1** `/MetalExtrusionProfiles/transform2` (`xform`): orientation / collapse constant: rx=90
- **I1** `/BillboardSignIn2` (`object_merge`): object merge from `../BillboardSignOut1`
- **I1** `/BackVerticalSupportsIn` (`object_merge`): object merge from `../BackVerticalSupportsOut`
- **I1** `/BackHorizontalSupportsIn` (`object_merge`): object merge from `../BackHorizontalSupportsOut`
- **I1** `/HorizontalSupportBaseCurveIn1` (`object_merge`): object merge from `../HorizontalSupportBaseCurveOut`
- **I1** `/HorizontalSupportAttatchIn1` (`object_merge`): object merge from `../HorizontalSupportAttatchOut`
- **I1** `/HorizontalSupportAttatchIn2` (`object_merge`): object merge from `../HorizontalSupportAttatchOut`
- **I1** `/BaseShapeIn4` (`object_merge`): object merge from `../BaseShapeOut`
- **I1** `/TorsionTubeIn` (`object_merge`): object merge from `../TorsionTubeOut`
- **I1** `/LowerSupportBottom1` (`object_merge`): object merge from `../LowerSupportBottomOut`
- **I1** `/LowerSupportTop1` (`object_merge`): object merge from `../LowerSupportTopOut`
- **I1** `/SupportBracketBoltsIn1` (`object_merge`): object merge from `../SupportBracketBoltsOut`
- **I1** `/WeldLineIn1` (`object_merge`): object merge from `../WeldLineOut`
- **I1** `/TorsionTubeNurbsIn` (`object_merge`): object merge from `../TorsionTubeNurbsOut`
- **I1** `/PlatformIn` (`object_merge`): object merge from `../PlatformOut`
- **I1** `/object_merge1` (`object_merge`): object merge from `../SupportCurve_01`
- **I1** `/object_merge2` (`object_merge`): object merge from `../SupportCurve_02`
- **I1** `/object_merge3` (`object_merge`): object merge from `../SupportCurve_03`
- **I1** `/object_merge4` (`object_merge`): object merge from `../UpperSupportBottomOut`
- **I1** `/object_merge5` (`object_merge`): object merge from `../UpperSupportTopOut`
- **I1** `/PlatformCurveIn1` (`object_merge`): object merge from `../PlatformCurveOut`
- **I1** `/MetalExtrusionIn1` (`object_merge`): object merge from `../MetalExtrusionOut`
- **I1** `/PlatformSupportsIn1` (`object_merge`): object merge from `../PlatformSupportsOut`
- **I1** `/BillboardSignIn1` (`object_merge`): object merge from `../BillboardSignOut`
- **I1** `/object_merge6` (`object_merge`): object merge from `../PlatformOut`
- **I1** `/RailingIn1` (`object_merge`): object merge from `../RailingOut`
- **I1** `/object_merge7` (`object_merge`): object merge from `../OutToMaterialCleanUp`
- **I1** `/object_merge8` (`object_merge`): object merge from `../ToolOut`
- **I1** `/object_merge9` (`object_merge`): object merge from `../BaseCircleOut`
- **I1** `/BaseShapeIn` (`object_merge`): object merge from `../BaseShapeOut`
- **I1** `/object_merge10` (`object_merge`): object merge from `../LadderOut`
- **I1** `/MainSupportIn1` (`object_merge`): object merge from `../MainSupportOut`
- **I1** `/LowerSupportBracketIn` (`object_merge`): object merge from `../LowerSupportBracketOut`
- **I1** `/HorizontalSupportAttatchIN` (`object_merge`): object merge from `../HorizontalSupportAttatchOut`
- **I1** `/UpperSupportSupportBracketIn` (`object_merge`): object merge from `../UpperSupportSupportBracketOut`
- **I1** `/UpperReturnIn` (`object_merge`): object merge from `../UpperReturnOut`
- **I2** `(interface)` (`DialogScript`): 2 interface parm(s) no node references: SupportBevelsShape, WeldLineDiv
