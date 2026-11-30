# SplashTool — no-hand-edits check

Source: `C:/abtmp/mx/SplashTool_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 1 |
| REVIEW | R15 | 1 |

## REVIEW (1)

- **R15** `/group2` (`groupcreate`): group by bounding box with typed size/centre: 1.4 3.4 1.5 0 1.4 0

## INFO (1)

- **I1** _[dead branch]_ `/dopnet1/fill_holes/relationship_geometry` (`object_merge`): object merge from ``stamps("..", "DATAPATH", chsop("relnode") + ":Relationships/" + chs(chsop("relnode") + "/relname") + "/" + chs(chsop("relnode") + "/relationship/dataname") + "/Geometry")``
