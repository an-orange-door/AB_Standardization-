# AirConCondeserGenerator — no-hand-edits check

Source: `C:/abtmp/mx/AirConCondeserGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 3 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 3 |
| REVIEW | R3 | 1 |
| REVIEW | R7 | 1 |

## REVIEW (5)

- **R1** `/create_ac_condensers/create_fans/transform6` (`xform`): hand-typed transform: scale=0.69999999999999996
- **R1** `/create_ac_condensers/create_fans/transform8` (`xform`): hand-typed transform: scale=0.69999999999999996
- **R3** `/create_ac_condensers/AC_create_base/box1` (`box`): family `size` part-expression, part-literal: size[0]=2.3500000000000001, size[2]=1
- **R7** `/create_ac_condensers/create_cutters/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/create_ac_condensers/create_cutters/transform3` (`xform`): hand-typed transform: tz=0.13495723307132712

## INFO (5)

- **I1** `/create_ac_condensers/object_merge2` (`object_merge`): object merge from `../AC_BASE_OUT`
- **R1** `/create_ac_condensers/transform5` (`xform`): orientation / collapse constant: ry=180
- **I1** `/create_ac_condensers/CUTTER_IN` (`object_merge`): object merge from `../CUTTERS_OUT`
- **I1** `/create_ac_condensers/create_cutters/object_merge1` (`object_merge`): object merge from `../../AC_BASE_OUT`
- **I2** `(interface)` (`DialogScript`): 4 interface parm(s) no node references: MaterialStyle, PropTypeToolMode, uv_layout_on, light_map_uvs
