# WoodFractue — no-hand-edits check

Source: `C:/abtmp/mx/WoodFractue_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 2 |
| INFO | I2 | 1 |
| REVIEW | R1 | 1 |
| REVIEW | R11 | 1 |
| REVIEW | R6 | 1 |

## REVIEW (3)

- **R1** `/toDestory/scale` (`xform`): hand-typed transform: sx=4, sy=0.5, sz=4
- **R6** `/theDestroyer` (`geo`): keyframed channel `tx` (2 segments)
- **R11** `/toDestory` (`geo`): no Output node and the display flag is on `invert_scale`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (3)

- **I1** `/AutoDopNetwork/remove_broken/relationship_geometry` (`object_merge`): object merge from ``stamps("..", "DATAPATH", chsop("relnode") + ":Relationships/" + chs(chsop("relnode") + "/relname") + "/" + chs(chsop("relnode") + "/relationship/dataname") + "/Geometry")``
- **I1** _[dead branch]_ `/groundplane_object1/import_groundplane` (`object_merge`): object merge from `../../AutoDopNetwork/groundplane1/display`
- **I2** `(interface)` (`DialogScript`): 33 interface parm(s) no node references: xOrd, rOrd, t, r, pr, pre_xform, keeppos, childcomp, constraints_on, constraints_path, lookatpath, lookupobjpath, lookup, pathobjpath, roll, pos, uparmtype, pathorient, up, bank, label1, label2, label3, label4, tdisplay, display, outputobj, visibleobjects, picking, pickscript, caching, use_dcolor, dcolor
