# TrashCanGenerator — no-hand-edits check

Source: `C:/abtmp/mx/TrashCanGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 2 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 2 |

## REVIEW (2)

- **R1** `/CreateTrashCan_01/create_graphic/transform2` (`xform`): hand-typed transform: scale=1.35
- **R1** `/CreateTrashCan_01/create_graphic/transform3` (`xform`): hand-typed transform: scale=1.2

## INFO (4)

- **R1** `/CreateTrashCan_01/create_graphic/transform4` (`xform`): orientation / collapse constant: ry=-90
- **I1** `/CreateTrashCan_01/create_graphic/object_merge1` (`object_merge`): object merge from `../../TRASH_BASE_OUT`
- **I1** `/CreateTrashCan_01/trash_can_cu/object_merge1` (`object_merge`): object merge from `../../TRASH_BASE_OUT`
- **I2** `(interface)` (`DialogScript`): 2 interface parm(s) no node references: work_mode, tool_mode_on
