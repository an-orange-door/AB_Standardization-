# FloatingIslands — no-hand-edits check

Source: `C:/abtmp/mx/FloatingIslands_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H6 | 1 |
| INFO | I1 | 8 |

## FAIL (1)

- **H6** `(interface)` (`DialogScript`): absolute path default `D:/projects/014_MS_dragon_drive/04_project_files/houdini/bgeo/fl_island_HR.bgeo.sc`

## INFO (8)

- **I1** `/HR_IN` (`object_merge`): object merge from `../HR_MASTER_OUT`
- **I1** `/LR_IN` (`object_merge`): object merge from `../FL_01_LR_OUT`
- **I1** `/object_merge3` (`object_merge`): object merge from `../INITIAL_SHAPE_OUT`
- **I1** `/object_merge4` (`object_merge`): object merge from `../GRASS_OUT`
- **I1** `/object_merge5` (`object_merge`): object merge from `../create_grass/DENSITY_VIS`
- **I1** `/create_HR/object_merge2` (`object_merge`): object merge from `../../INITIAL_SHAPE_OUT`
- **I1** `/create_lr/object_merge1` (`object_merge`): object merge from `../../HR_MASTER_OUT`
- **I1** `/create_grass/HR_IN1` (`object_merge`): object merge from `../../FL_01_LR_OUT`
