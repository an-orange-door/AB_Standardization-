# WiresWithRings — no-hand-edits check

Source: `C:/abtmp/mx/WiresWithRings_1.0.1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 1 |
| REVIEW | R9 | 2 |

## FAIL (1)

- **H1** `/uvtransform1` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (2)

- **R9** `/group1` (`group`): `select` references `../../select1`, which climbs above the asset root
- **R9** `/group1` (`group`): `select` references `../../select2`, which climbs above the asset root
