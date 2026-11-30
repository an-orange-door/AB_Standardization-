# VexBrancher — no-hand-edits check

Source: `C:/abtmp/mx/VexBrancher_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H3 | 1 |
| REVIEW | R3 | 1 |

## FAIL (1)

- **H3** `/attribwrangle1` (`attribwrangle`): literal component list in `group` = `200 7900 4000`

## REVIEW (1)

- **R3** `/grid1` (`grid`): family `size` part-expression, part-literal: size[0]=10
