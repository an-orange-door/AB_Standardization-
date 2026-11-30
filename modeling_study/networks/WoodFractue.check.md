# WoodFractue — no-hand-edits check

Source: `C:/abtmp/mx/WoodFractue_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 2 |
| REVIEW | R1 | 1 |
| REVIEW | R6 | 1 |

## REVIEW (2)

- **R1** `/toDestory/scale` (`xform`): hand-typed transform: sx=4, sy=0.5, sz=4
- **R6** `/theDestroyer` (`geo`): keyframed channel `tx` (2 segments)

## INFO (2)

- **I1** `/AutoDopNetwork/remove_broken/relationship_geometry` (`object_merge`): object merge from ``stamps("..", "DATAPATH", chsop("relnode") + ":Relationships/" + chs(chsop("relnode") + "/relname") + "/" + chs(chsop("relnode") + "/relationship/dataname") + "/Geometry")``
- **I1** _[dead branch]_ `/groundplane_object1/import_groundplane` (`object_merge`): object merge from `../../AutoDopNetwork/groundplane1/display`
