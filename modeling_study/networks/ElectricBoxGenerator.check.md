# ElectricBoxGenerator — no-hand-edits check

Source: `C:/abtmp/mx/ElectricBoxGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| REVIEW | R1 | 1 |
| REVIEW | R7 | 2 |

## REVIEW (3)

- **R7** `/CreateElectricBoxes/delete7` (`delete`): small literal index selection `group` = `17` (holds only while upstream topology is fixed)
- **R7** `/CreateElectricBoxes/delete8` (`delete`): small literal index selection `group` = `17` (holds only while upstream topology is fixed)
- **R1** `/CreateElectricBoxes/subnet1/transform3` (`xform`): hand-typed transform: scale=0
