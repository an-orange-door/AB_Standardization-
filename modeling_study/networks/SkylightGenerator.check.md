# SkylightGenerator — no-hand-edits check

Source: `C:/abtmp/mx/SkylightGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 4 |
| INFO | I2 | 1 |
| REVIEW | R12 | 1 |

## REVIEW (1)

- **R12** `/switchMaterials` (`switch`): menu `MaterialStyle` has 3 entries but this Switch has 2 inputs

## INFO (5)

- **I1** `/BaseSkylightIn1` (`object_merge`): object merge from `../BaseSkylightOut`
- **I1** `/BaseSkylightIn2` (`object_merge`): object merge from `../BaseSkylightOut`
- **I1** `/RivetsIn1` (`object_merge`): object merge from `../RivetsOut`
- **I1** `/SkylightIn` (`object_merge`): object merge from `../SkylightOut`
- **I2** `(interface)` (`DialogScript`): 2 interface parm(s) no node references: work_mode, lightmaps_on
