# ManhattenDistance — no-hand-edits check

Source: `C:/abtmp/mx/ManhattenDistance_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| REVIEW | R6 | 3 |

## REVIEW (3)

- **R6** `/carve2` (`carve`): keyframed channel `domainu2` (2 segments)
- **R6** `/timeshift1` (`timeshift`): time-dependent expression in `frame`: `$F-ch("Shift")`
- **R6** `/timeshift1` (`timeshift`): time-dependent expression in `time`: `$T`
