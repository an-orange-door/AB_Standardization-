# NeonRainbows — no-hand-edits check

Source: `C:/abtmp/mx/NeonRainbows_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 1 |
| REVIEW | R6 | 2 |

## REVIEW (2)

- **R6** `/timeshift1` (`timeshift`): time-dependent expression in `frame`: `$F-(detail("../foreach_begin1_metadata1/","iteration", 0)*ch("../time_offset"))`
- **R6** `/timeshift1` (`timeshift`): time-dependent expression in `time`: `$T`

## INFO (1)

- **I1** `/CURVES_IN` (`object_merge`): object merge from `../CURVES_OUT`
