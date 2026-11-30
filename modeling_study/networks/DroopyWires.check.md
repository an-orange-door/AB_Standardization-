# DroopyWires — no-hand-edits check

Source: `C:/abtmp/mx/DroopyWires_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 9 |
| INFO | I2 | 1 |
| INFO | R1 | 4 |
| REVIEW | R1 | 2 |
| REVIEW | R6 | 3 |
| REVIEW | R7 | 4 |

## REVIEW (9)

- **R6** `/vellumsolver2` (`vellumsolver`): keyframed channel `windy` (3 segments)
- **R7** _[dead branch]_ `/transform10` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/transform13` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R6** _[dead branch]_ `/timeshift1` (`timeshift`): time-dependent expression in `frame`: `$F+100`
- **R6** _[dead branch]_ `/timeshift1` (`timeshift`): time-dependent expression in `time`: `$T`
- **R1** `/transform1` (`xform`): hand-typed transform: sx=0.94999999999999996, sy=0.94999999999999996
- **R7** `/delete5` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/delete6` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/transform3` (`xform`): hand-typed transform: tz=0.080000000000000002

## INFO (14)

- **R1** `/transform11` (`xform`): orientation / collapse constant: ry=180
- **I1** `/ObjectIn_01` (`object_merge`): object merge from `chsop("../objpath1")`
- **I1** `/ObjectIn_02` (`object_merge`): object merge from `chsop("../objpath2")`
- **R1** `/transform15` (`xform`): orientation / collapse constant: ry=180
- **I1** `/object_merge1` (`object_merge`): object merge from `../CurvesFinalOut`
- **I1** `/object_merge5` (`object_merge`): object merge from `../GridOut1`
- **I1** `/object_merge6` (`object_merge`): object merge from `../GridOut2`
- **I1** `/ScattersIn` (`object_merge`): object merge from `../ScattersOut`
- **I1** `/CurvesIn` (`object_merge`): object merge from `../CurvesOut`
- **I1** `/CurvesIn1` (`object_merge`): object merge from `../CurvesOut`
- **I1** `/CurvesIn2` (`object_merge`): object merge from `../SimulationOut`
- **R1** `/transform3` (`xform`): orientation / collapse constant: sz=0 (collapse/flatten)
- **R1** `/transform4` (`xform`): orientation / collapse constant: sz=0 (collapse/flatten)
- **I2** `(interface)` (`DialogScript`): 3 interface parm(s) no node references: MaterialStyle, PackGeo, input
