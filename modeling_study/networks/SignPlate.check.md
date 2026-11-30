# SignPlate — no-hand-edits check

Source: `C:/abtmp/mx/SignPlate_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 1 |
| REVIEW | R6 | 1 |

## REVIEW (1)

- **R6** `/TracedProfile` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`

## INFO (1)

- **I1** `/TracedProfile` (`file`): File SOP reads `chs("../TracedFile")`
