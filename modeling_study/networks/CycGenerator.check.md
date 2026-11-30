# CycGenerator — no-hand-edits check

Source: `C:/abtmp/mx/CycGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 1 |
| INFO | R1 | 2 |
| REVIEW | R7 | 1 |

## FAIL (1)

- **H1** `/uvtransform1` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (1)

- **R7** `/polybevel1` (`polybevel::2.0`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)

## INFO (2)

- **R1** `/transform1` (`xform`): orientation constant: ry=-90
- **R1** `/transform2` (`xform`): orientation constant: ry=180
