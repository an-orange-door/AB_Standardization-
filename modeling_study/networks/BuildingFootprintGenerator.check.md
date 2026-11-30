# BuildingFootprintGenerator — no-hand-edits check

Source: `C:/abtmp/mx/BuildingFootprintGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 8 |
| INFO | R1 | 1 |
| REVIEW | R7 | 2 |

## REVIEW (2)

- **R7** `/FootprintRoundCorner/delete1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/FootprintRoundCorner/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)

## INFO (9)

- **I1** _[dead branch]_ `/FootprintRoundCorner/object_merge1` (`object_merge`): object merge from `../../FootprintSquare`
- **I1** `/FootprintRoundCorner/Corner_01_IN` (`object_merge`): object merge from `../Corner_01`
- **R1** `/FootprintRoundCorner/transform10` (`xform`): orientation constant: ry=180
- **I1** _[dead branch]_ `/SquareFootprintIn` (`object_merge`): object merge from `../SquareFootprintOut`
- **I1** `/SquareTrimIn` (`object_merge`): object merge from `../SquareTrimOut`
- **I1** _[dead branch]_ `/LFootprintIn` (`object_merge`): object merge from `../LFootprintOut`
- **I1** `/LTrimIn` (`object_merge`): object merge from `../LTrimOut1`
- **I1** _[dead branch]_ `/RoundedFootprintIn` (`object_merge`): object merge from `../RoundedFootprintOut`
- **I1** `/RoundedTrimIn` (`object_merge`): object merge from `../RoundedTrimOut`
