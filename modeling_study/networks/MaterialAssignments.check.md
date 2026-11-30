# MaterialAssignments — no-hand-edits check

Source: `C:/abtmp/mx/MaterialAssignments_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| REVIEW | R9 | 1 |

## REVIEW (1)

- **R9** `/switch1` (`switch`): `input` references `../../../MaterialStyle`, which climbs above the asset root
