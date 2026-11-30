# AwningGenerator — no-hand-edits check

Source: `C:/abtmp/mx/AwningGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 2 |
| INFO | R1 | 1 |
| REVIEW | R1 | 6 |
| REVIEW | R7 | 1 |

## REVIEW (7)

- **R1** `/Style_02/transform8` (`xform`): hand-typed transform: ty=-0.001
- **R7** _[dead branch]_ `/Style_01/delete1` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R1** `/Style_01/transform3` (`xform`): hand-typed transform: sy=0
- **R1** _[dead branch]_ `/Style_01/transform5` (`xform`): hand-typed transform: sy=0
- **R1** _[dead branch]_ `/Style_01/transform7` (`xform`): hand-typed transform: sy=0
- **R1** `/Style_01/transform8` (`xform`): hand-typed transform: ty=-0.001
- **R1** `/Style_01/transform10` (`xform`): hand-typed transform: ty=-0.10000000000000001

## INFO (3)

- **I1** `/Style_02/AngledSupportsIn` (`object_merge`): object merge from `../../AngledSupportsOut`
- **R1** `/Style_01/transform1` (`xform`): orientation constant: ry=180
- **I1** `/Style_01/AngledSupportsIn` (`object_merge`): object merge from `../../AngledSupportsOut`
