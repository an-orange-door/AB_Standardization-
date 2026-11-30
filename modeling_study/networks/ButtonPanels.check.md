# ButtonPanels — no-hand-edits check

Source: `C:/abtmp/mx/ButtonPanels_1.1` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 2 |
| REVIEW | R7 | 1 |

## FAIL (2)

- **H1** `/edit1` (`edit`): hand-edit node type
- **H1** `/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (1)

- **R7** `/edit1` (`edit`): small literal index selection `group` = `116` (holds only while upstream topology is fixed)
