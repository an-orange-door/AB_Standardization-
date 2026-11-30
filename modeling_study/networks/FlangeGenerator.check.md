# FlangeGenerator — no-hand-edits check

Source: `C:/abtmp/mx/FlangeGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | R1 | 1 |
| REVIEW | R2 | 1 |
| REVIEW | R9 | 1 |

## REVIEW (2)

- **R2** `/add4` (`add`): family `pt` part-expression, part-literal: pt1[0]=0.90000000000000002, pt3[0]=0.5
- **R9** `/polybevel1` (`polybevel`): `group` references asset parm `polybevel1_group` (via `../polybevel1_group`) which is NOT on the interface - evaluates to 0

## INFO (1)

- **R1** `/xform2` (`xform`): orientation / collapse constant: ry=-90
