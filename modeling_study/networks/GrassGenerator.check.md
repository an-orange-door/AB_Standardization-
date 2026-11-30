# GrassGenerator — no-hand-edits check

Source: `C:/abtmp/mx/GrassGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 1 |
| REVIEW | R1 | 2 |
| REVIEW | R7 | 1 |

## FAIL (1)

- **H1** `/attribpaint1` (`attribpaint`): hand-edit node type

## REVIEW (3)

- **R7** `/transform1` (`xform`): small literal index selection `group` = `0 2` (holds only while upstream topology is fixed)
- **R1** `/transform1` (`xform`): hand-typed transform: tx=0.0050000000000000001
- **R1** `/transform2` (`xform`): hand-typed transform: scale=50
