# FireEscapeGenerator — no-hand-edits check

Source: `C:/abtmp/mx/FireEscapeGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 2 |
| INFO | I1 | 20 |
| INFO | R1 | 2 |
| REVIEW | R1 | 4 |
| REVIEW | R7 | 7 |

## FAIL (2)

- **H1** _[dead branch]_ `/create_base/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/create_base/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (11)

- **R1** `/create_stairs/copy1` (`copyxform`): hand-typed transform: tx=0.20000000000000001, ty=0.20000000000000001
- **R1** `/create_stairs/transform3` (`xform`): hand-typed transform: sz=-1
- **R7** _[dead branch]_ `/create_stairs/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_base/add2` (`add`): small literal index selection `group` = `0 2` (holds only while upstream topology is fixed)
- **R7** `/create_base/add3` (`add`): small literal index selection `group` = `1 3` (holds only while upstream topology is fixed)
- **R7** `/create_base/add4` (`add`): small literal index selection `group` = `2 3` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/create_base/transform2` (`xform`): hand-typed transform: ty=-2
- **R7** _[dead branch]_ `/create_base/edit1` (`edit`): small literal index selection `group` = `1 3` (holds only while upstream topology is fixed)
- **R7** `/create_base/create_rail/delete1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/create_base/create_rail/delete2` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/CreateTopModule/transform1` (`xform`): hand-typed transform: tx=4

## INFO (22)

- **I1** `/create_base/object_merge7` (`object_merge`): object merge from `../CURVE_01`
- **I1** `/create_base/object_merge8` (`object_merge`): object merge from `../CURVE_02`
- **I1** `/create_base/object_merge9` (`object_merge`): object merge from `../CURVE_03`
- **I1** `/create_base/create_floor_slats/object_merge3` (`object_merge`): object merge from `../../CURVE_01`
- **I1** _[dead branch]_ `/create_base/create_floor_slats/object_merge1` (`object_merge`): object merge from `../../STAIRS_IN`
- **I1** _[dead branch]_ `/create_base/create_floor_slats/object_merge4` (`object_merge`): object merge from `../../../create_stairs/STAIR_RAIL_THICK`
- **I1** `/create_base/create_upright_supports/object_merge1` (`object_merge`): object merge from `../PROFILE_OUT`
- **I1** `/create_base/create_upright_supports/object_merge2` (`object_merge`): object merge from `../../CURVE_01`
- **I1** `/create_base/create_upright_supports/object_merge4` (`object_merge`): object merge from `../../CURVE_03`
- **I1** `/create_base/create_upright_supports/object_merge5` (`object_merge`): object merge from `../../CURVE_02`
- **R1** `/create_base/create_upright_supports/transform1` (`xform`): orientation constant: rz=90
- **I1** `/create_base/create_rail/object_merge6` (`object_merge`): object merge from `../../CURVE_ALL`
- **I1** `/create_base/create_base_supports/object_merge10` (`object_merge`): object merge from `../../BASE_IN`
- **I1** `/object_merge2` (`object_merge`): object merge from `../FE_BASE_OUT`
- **I1** `/object_merge3` (`object_merge`): object merge from `../TOP_OUT`
- **I1** _[dead branch]_ `/object_merge4` (`object_merge`): object merge from `../TOP_OUT`
- **I1** `/CreateTopModule/object_merge1` (`object_merge`): object merge from `../../BASE_OUT`
- **I1** `/CreateTopModule/object_merge2` (`object_merge`): object merge from `../../ANGLE_SUPPORTS_OUT`
- **R1** `/CreateTopModule/transform1` (`xform`): orientation constant: ry=180
- **I1** _[dead branch]_ `/establish_bounds/object_merge1` (`object_merge`): object merge from `../../BASE_OUT`
- **I1** _[dead branch]_ `/establish_bounds/object_merge5` (`object_merge`): object merge from `../../STAIRS_OUT`
- **I1** _[dead branch]_ `/subnet2/object_merge1` (`object_merge`): object merge from `../../BASE_OUT`
