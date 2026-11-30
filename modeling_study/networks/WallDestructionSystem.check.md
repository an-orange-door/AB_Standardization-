# WallDestructionSystem — no-hand-edits check

Source: `C:/abtmp/mx/WallDestructionSystem_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 2 |
| FAIL | H3 | 1 |
| INFO | I1 | 8 |
| REVIEW | R1 | 3 |
| REVIEW | R4 | 2 |
| REVIEW | R6 | 3 |

## FAIL (3)

- **H1** `/RBDStatic/edit1` (`edit`): hand-edit node type
- **H1** `/RBDStatic/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/RBDStatic/edit1` (`edit`): literal component list in `group` = `12-17`

## REVIEW (8)

- **R1** `/RBD/transform1` (`xform`): hand-typed transform: scale=100
- **R4** _[dead branch]_ `/RBDStatic/attribcreate1` (`attribcreate::2.0`): absolute node path in `string1`: `/obj/AutoDopNetwork/rbd_static`
- **R1** `/RBDStatic/transform1` (`xform`): hand-typed transform: tx=12.338019132614136, tz=-6.769750595092773
- **R6** `/Breaker/transform1` (`xform`): keyframed channel `tx` (2 segments)
- **R6** `/Breaker/transform1` (`xform`): keyframed channel `ty` (2 segments)
- **R6** `/Breaker/transform1` (`xform`): keyframed channel `tz` (2 segments)
- **R1** `/Breaker/transform1` (`xform`): hand-typed transform: scale=2
- **R4** _[dead branch]_ `/Breaker/attribcreate1` (`attribcreate::2.0`): absolute node path in `string1`: `/obj/AutoDopNetwork/breaker`

## INFO (8)

- **I1** `/WallSystem/wall_fracture/object_merge1` (`object_merge`): object merge from `../../WallOut`
- **I1** `/RBD/object_merge1` (`object_merge`): object merge from `../../WallSystem/OUT_wall_fracture`
- **I1** `/RBD/object_merge2` (`object_merge`): object merge from `../../WallSystem/POST_OUT_rbd`
- **I1** `/RBDStatic/object_merge1` (`object_merge`): object merge from `../../WallSystem/POST_OUT_rbd`
- **I1** _[dead branch]_ `/AutoDopNetwork/remove_broken/relationship_geometry` (`object_merge`): object merge from ``stamps("..", "DATAPATH", chsop("relnode") + ":Relationships/" + chs(chsop("relnode") + "/relname") + "/" + chs(chsop("relnode") + "/relationship/dataname") + "/Geometry")``
- **I1** _[dead branch]_ `/groundplane_object1/import_groundplane` (`object_merge`): object merge from `../../AutoDopNetwork/groundplane1/display`
- **I1** `/groundplane_object2/import_groundplane` (`object_merge`): object merge from `../../AutoDopNetwork/groundplane1/display`
- **I1** `/groundplane_object3/import_groundplane` (`object_merge`): object merge from `../../AutoDopNetwork/groundplane1/display`
