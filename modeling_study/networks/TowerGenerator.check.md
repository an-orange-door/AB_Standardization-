# TowerGenerator — no-hand-edits check

Source: `C:/abtmp/mx/TowerGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 6 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 4 |
| REVIEW | R7 | 2 |

## REVIEW (6)

- **R1** `/transform5` (`xform`): hand-typed transform: scale=0.04
- **R7** `/delete6` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/transform8` (`xform`): hand-typed transform: scale=0.95
- **R1** `/transform3` (`xform`): hand-typed transform: sx=0.98
- **R1** `/transform6` (`xform`): hand-typed transform: sx=1.02
- **R7** `/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)

## INFO (8)

- **R1** `/transform7` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/BaseTowerIn1` (`object_merge`): object merge from `../BaseTowerOut`
- **I1** `/BaseTowerIn2` (`object_merge`): object merge from `../BaseTowerOut`
- **I1** `/object_merge1` (`object_merge`): object merge from `../InteriorStructureOut`
- **I1** `/object_merge2` (`object_merge`): object merge from `../MainVerticalSupports`
- **I1** `/object_merge3` (`object_merge`): object merge from `../BaseTowerOut`
- **I1** `/object_merge4` (`object_merge`): object merge from `../TopStructureOut`
- **I2** `(interface)` (`DialogScript`): 2 interface parm(s) no node references: radius, div
