# ElectricBoxGenerator — no-hand-edits check

Source: `C:/abtmp/mx/ElectricBoxGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R7 | 2 |

## REVIEW (2)

- **R7** `/CreateElectricBoxes/delete7` (`delete`): small literal index selection `group` = `17` (holds only while upstream topology is fixed)
- **R7** `/CreateElectricBoxes/delete8` (`delete`): small literal index selection `group` = `17` (holds only while upstream topology is fixed)

## INFO (2)

- **R1** `/CreateElectricBoxes/subnet1/transform3` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I2** `(interface)` (`DialogScript`): 2 interface parm(s) no node references: tool_mode_on, mbox_leg_height
