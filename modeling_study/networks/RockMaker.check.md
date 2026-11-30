# RockMaker — no-hand-edits check

Source: `C:/abtmp/mx/RockMaker_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 4 |

## INFO (4)

- **I1** `/object_merge1` (`object_merge`): object merge from `../Rock_01_HR`
- **I1** `/object_merge2` (`object_merge`): object merge from `../Rock_01_LR`
- **I1** `/object_merge3` (`object_merge`): object merge from `../AgateOut_HR`
- **I1** `/object_merge4` (`object_merge`): object merge from `../AgateOut_LR`
