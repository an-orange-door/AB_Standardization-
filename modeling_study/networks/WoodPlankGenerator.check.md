# WoodPlankGenerator — no-hand-edits check

Source: `C:/abtmp/mx/WoodPlankGenerator_1.0.1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 2 |
| REVIEW | R7 | 2 |

## FAIL (2)

- **H1** `/edit1` (`edit`): hand-edit node type
- **H1** `/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (2)

- **R7** `/blast2` (`blast`): small literal index selection `group` = `65` (holds only while upstream topology is fixed)
- **R7** `/edit1` (`edit`): small literal index selection `group` = `64` (holds only while upstream topology is fixed)
