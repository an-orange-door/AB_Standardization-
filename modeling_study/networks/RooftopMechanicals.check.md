# RooftopMechanicals — no-hand-edits check

Source: `C:/abtmp/mx/RooftopMechanicals_3.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H3 | 1 |
| FAIL | H5 | 1 |
| INFO | I1 | 9 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 5 |
| REVIEW | R3 | 1 |
| REVIEW | R7 | 6 |

## FAIL (2)

- **H3** `/CreateFanGrate/delete3` (`delete`): literal component list in `group` = `0 1 8`
- **H5** `/measure_curvature1` (`labs::measure_curvature::3.0`): non-AB namespaced type (labs)

## REVIEW (12)

- **R3** `/CreatePipes/CreatePipePoints/divide3` (`divide`): family `size` part-expression, part-literal: size[0]=0.5
- **R1** `/CreatePipes/CreatePipePoints/transform1` (`xform`): hand-typed transform: sy=0.75
- **R1** `/CreatePipes/CreatePipePoints/transform2` (`xform`): hand-typed transform: sy=0.8
- **R1** `/CreatePipes/CreatePipePoints/transform3` (`xform`): hand-typed transform: sx=0.9
- **R1** `/CreatePipes/CreatePipePoints/transform4` (`xform`): hand-typed transform: sz=0.9
- **R7** `/CreatePipes/delete8` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreatePipes/delete10` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreatePipes/polybevel3` (`polybevel::3.0`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateFanBezel/polyextrude1` (`polyextrude::2.0`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreateFanGrate/transform11` (`xform`): hand-typed transform: scale=0.2
- **R7** `/CreateFanGrate/delete4` (`delete`): small literal index selection `group` = `8` (holds only while upstream topology is fixed)
- **R7** `/CreateFanGrate/delete5` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)

## INFO (11)

- **I1** `/FanGrateIn` (`object_merge`): object merge from `../FanGrateOut`
- **I1** `/FanBezelIn` (`object_merge`): object merge from `../FanBezelOut`
- **I1** `/BodyIn` (`object_merge`): object merge from `../BodyOut`
- **I1** `/PipesIn` (`object_merge`): object merge from `../PipesOut`
- **R1** `/CreateMainBody/ProcessFanBase/ProcessTop/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/CreateMainBody/object_merge1` (`object_merge`): object merge from `../MainBodyOut`
- **I1** `/CreateMainBody/object_merge2` (`object_merge`): object merge from `../FanBaseOut`
- **I1** `/CreatePipes/CreatePipePoints/object_merge6` (`object_merge`): object merge from `../../../BodyOut`
- **I1** `/CreateFanBezel/object_merge6` (`object_merge`): object merge from `../../CreateMainBody/FanBaseOut`
- **I1** `/CreateFanGrate/object_merge7` (`object_merge`): object merge from `../../CreateMainBody/FanBaseOut`
- **I2** `(interface)` (`DialogScript`): 4 interface parm(s) no node references: PropTypeToolMode, light_map_uvs, vis_uvs, use_color
