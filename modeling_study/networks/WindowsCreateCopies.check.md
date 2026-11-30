# WindowsCreateCopies — no-hand-edits check

Source: `C:/abtmp/mx/WindowsCreateCopies_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 4 |
| REVIEW | R1 | 2 |

## REVIEW (2)

- **R1** `/transform4` (`xform`): hand-typed transform: scale=0
- **R1** `/transform7` (`xform`): hand-typed transform: scale=0

## INFO (4)

- **I1** `/object_merge1` (`object_merge`): object merge from `../WinWalls`
- **I1** `/object_merge2` (`object_merge`): object merge from `../WinPlanes`
- **I1** `/object_merge5` (`object_merge`): object merge from `../WindowPlanesOut`
- **I1** `/object_merge6` (`object_merge`): object merge from `../WindowWallsOut`
