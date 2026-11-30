# DroopyWires — no-hand-edits check

Source: `C:/abtmp/mx/DroopyWires_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 9 |
| INFO | R1 | 2 |
| REVIEW | R1 | 3 |
| REVIEW | R6 | 1 |
| REVIEW | R7 | 4 |

## REVIEW (8)

- **R6** `/vellumsolver2` (`vellumsolver`): keyframed channel `windy` (3 segments)
- **R7** _[dead branch]_ `/transform10` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/transform13` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/transform1` (`xform`): hand-typed transform: sx=0.94999999999999996, sy=0.94999999999999996
- **R7** `/delete5` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/delete6` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/transform3` (`xform`): hand-typed transform: tz=0.080000000000000002, sz=0
- **R1** `/transform4` (`xform`): hand-typed transform: sz=0

## INFO (11)

- **R1** `/transform11` (`xform`): orientation constant: ry=180
- **I1** `/ObjectIn_01` (`object_merge`): object merge from `chsop("../objpath1")`
- **I1** `/ObjectIn_02` (`object_merge`): object merge from `chsop("../objpath2")`
- **R1** `/transform15` (`xform`): orientation constant: ry=180
- **I1** `/object_merge1` (`object_merge`): object merge from `../CurvesFinalOut`
- **I1** `/object_merge5` (`object_merge`): object merge from `../GridOut1`
- **I1** `/object_merge6` (`object_merge`): object merge from `../GridOut2`
- **I1** `/ScattersIn` (`object_merge`): object merge from `../ScattersOut`
- **I1** `/CurvesIn` (`object_merge`): object merge from `../CurvesOut`
- **I1** `/CurvesIn1` (`object_merge`): object merge from `../CurvesOut`
- **I1** `/CurvesIn2` (`object_merge`): object merge from `../SimulationOut`
