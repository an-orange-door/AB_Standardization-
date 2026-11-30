# CreateLODs — no-hand-edits check

Source: `C:/abtmp/mx/CreateLODs_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 5 |

## INFO (5)

- **I1** _[dead branch]_ `/object_merge1` (`object_merge`): object merge from `../MR_01`
- **I1** _[dead branch]_ `/object_merge2` (`object_merge`): object merge from `../LR_01`
- **I1** _[dead branch]_ `/object_merge3` (`object_merge`): object merge from `../LR_02`
- **I1** _[dead branch]_ `/object_merge4` (`object_merge`): object merge from `../LR_03`
- **I1** `/object_merge5` (`object_merge`): object merge from `../LR_03`
