# ShippingContainers — no-hand-edits check

Source: `C:/abtmp/mx/ShippingContainers_4.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 30 |
| REVIEW | R1 | 1 |

## REVIEW (1)

- **R1** `/subnet1/transform1` (`xform`): hand-typed transform: sx=0.5

## INFO (30)

- **I1** `/object_merge1` (`object_merge`): object merge from `../ConstructSideFrame/SIDE_FRAME_OUT`
- **I1** `/object_merge2` (`object_merge`): object merge from `../ConstructSideFrame/SIDE_WALL_EXT_OUT`
- **I1** `/object_merge3` (`object_merge`): object merge from `../ConstructTop/TOP_FRAME_OUT`
- **I1** `/object_merge4` (`object_merge`): object merge from `../ConstructTop/TOP_WALL_EXT_OUT`
- **I1** `/object_merge5` (`object_merge`): object merge from `../ConstructBack/BACK_FRAME_OUT`
- **I1** `/object_merge6` (`object_merge`): object merge from `../ConstructFront/FRONT_FRAME_OUT`
- **I1** `/object_merge8` (`object_merge`): object merge from `../ConstructFront/FRONT_DOOR_OUT`
- **I1** `/object_merge9` (`object_merge`): object merge from `../ConstructBack/BACK_EXT_OUT`
- **I1** `/object_merge19` (`object_merge`): object merge from `../floor_const/FLOOR_OUT`
- **I1** `/object_merge20` (`object_merge`): object merge from `../interior/OUT`
- **I1** _[dead branch]_ `/CreateBase/object_merge1` (`object_merge`): object merge from `../ext_walls`
- **I1** _[dead branch]_ `/CreateBase/object_merge2` (`object_merge`): object merge from `../null6`
- **I1** `/CreateBase/object_merge3` (`object_merge`): object merge from `../../BaseOut`
- **I1** `/CreateFrame/object_merge3` (`object_merge`): object merge from `../../BaseOut`
- **I1** _[dead branch]_ `/subnet1/object_merge15` (`object_merge`): object merge from `../../BBOX`
- **I1** `/object_merge10` (`object_merge`): object merge from `../CONT_BASE_OUT`
- **I1** `/object_merge11` (`object_merge`): object merge from `../CONT_BASE_OUT`
- **I1** `/object_merge12` (`object_merge`): object merge from `../CONT_BASE_OUT`
- **I1** `/object_merge13` (`object_merge`): object merge from `../CONT_BASE_OUT`
- **I1** `/object_merge14` (`object_merge`): object merge from `../CONT_BASE_OUT`
- **I1** `/CONT_SIZE_IN` (`object_merge`): object merge from `../CONT_SIZE_OUT`
- **I1** `/ConstructSideFrame/object_merge15` (`object_merge`): object merge from `../../SIDE_FRAME_OUT_CU`
- **I1** `/ConstructTop/object_merge16` (`object_merge`): object merge from `../../TOP_FRAME_OUT_CU`
- **I1** `/ConstructFront/object_merge17` (`object_merge`): object merge from `../../FRONT_BASE_OUT_CU`
- **I1** `/ConstructFront/object_merge1` (`object_merge`): object merge from `../../subnet1/OUT_WINDOW_BASE`
- **I1** `/ConstructBack/object_merge18` (`object_merge`): object merge from `../../BACK_FRAME_OUT_CU`
- **I1** `/floor_const/object_merge7` (`object_merge`): object merge from `../../FLOOR_BASE_OUT`
- **I1** `/interior/object_merge15` (`object_merge`): object merge from `../../INTERIOR_BASE`
- **I1** `/CreateEntrance/object_merge3` (`object_merge`): object merge from `../../BaseOut`
- **I1** `/CreateBottom/object_merge3` (`object_merge`): object merge from `../../BaseOut`
