# VisTools — no-hand-edits check

Source: `C:/abtmp/mx/VisTools_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H3 | 4 |
| REVIEW | R1 | 1 |

## FAIL (4)

- **H3** `/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `4-5`
- **H3** `/polyextrude2` (`polyextrude::2.0`): literal component list in `group` = `0-3`
- **H3** `/group1` (`groupcreate`): literal component list in `basegroup` = `10 12 14-17 22-25`
- **H3** `/group2` (`groupcreate`): literal component list in `basegroup` = `11 13 18-21 26-29`

## REVIEW (1)

- **R1** `/transform2` (`xform`): hand-typed transform: scale=3.3999999999999999
