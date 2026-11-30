# DoorsCreateCopies — no-hand-edits check

Source: `C:/abtmp/mx/DoorsCreateCopies_1.2` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 7 |
| INFO | R1 | 6 |

## INFO (13)

- **I1** `/object_merge1` (`object_merge`): object merge from `../DoorWalls`
- **R1** `/CreateDoorWallDivs/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/CreateDoorWallDivs/transform5` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/CreateDoorWallDivs/transform6` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/transform7` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/object_merge2` (`object_merge`): object merge from `../DoorPlanes1`
- **I1** `/object_merge5` (`object_merge`): object merge from `../DoorsOut`
- **I1** `/object_merge6` (`object_merge`): object merge from `../WallsOut`
- **I1** `/object_merge3` (`object_merge`): object merge from `../DoorWalls`
- **I1** `/object_merge8` (`object_merge`): object merge from `../DoorPlanes`
- **R1** `/transform8` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/object_merge9` (`object_merge`): object merge from `../AttatchPointsOut`
