# Flocking — no-hand-edits check

Source: `C:/abtmp/mx/Flocking_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H3 | 1 |
| INFO | I1 | 3 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 1 |
| REVIEW | R7 | 1 |

## FAIL (1)

- **H3** `/create_boid/group1` (`groupcreate`): literal component list in `basegroup` = `0-48`

## REVIEW (2)

- **R7** `/create_boid/polyextrude1` (`polyextrude::2.0`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/create_boid/transform2` (`xform`): hand-typed transform: scale=0.29999999999999999

## INFO (5)

- **R1** `/create_boid/transform2` (`xform`): orientation / collapse constant: ry=180
- **I1** `/object_merge1` (`object_merge`): object merge from `../FLOCK_OUT`
- **I1** `/object_merge2` (`object_merge`): object merge from `../BOID_OUT`
- **I1** `/object_merge3` (`object_merge`): object merge from `../FLOCK_OUT`
- **I2** `(interface)` (`DialogScript`): 11 interface parm(s) no node references: min_dist, max_dist, max_accel, align_weight, max_neighbors, min_dist2, max_dist2, min_speed_limit, max_speed_limit, min_accel_limit, max_accel_limit
