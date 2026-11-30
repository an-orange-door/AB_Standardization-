# GrowthFromPoints — no-hand-edits check

Source: `C:/abtmp/mx/GrowthFromPoints_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 6 |

## INFO (6)

- **I1** `/in_seed` (`object_merge`): object merge from `../OUT_SEED`
- **I1** `/in_food` (`object_merge`): object merge from `../OUT_FOOD`
- **I1** `/object_merge1` (`object_merge`): object merge from `../OUT_FOOD`
- **I1** `/in_food1` (`object_merge`): object merge from `../OUT_FOOD`
- **I1** _[dead branch]_ `/object_merge2` (`object_merge`): object merge from `../OutPolyPath`
- **I1** `/object_merge3` (`object_merge`): object merge from `../OutPolyPath`
