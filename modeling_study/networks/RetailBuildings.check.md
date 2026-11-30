# RetailBuildings — no-hand-edits check

Source: `C:/abtmp/mx/RetailBuildings_3.2` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H3 | 1 |
| INFO | I1 | 10 |
| INFO | I2 | 1 |
| REVIEW | R1 | 4 |
| REVIEW | R10 | 1 |
| REVIEW | R12 | 1 |
| REVIEW | R2 | 1 |
| REVIEW | R3 | 1 |
| REVIEW | R7 | 14 |

## FAIL (1)

- **H3** `/CeateBuildingFacadeTop/delete1` (`delete`): literal component list in `group` = `0 1 7 8`

## REVIEW (22)

- **R2** `/add3` (`add`): family `pt` part-expression, part-literal: pt1[2]=10
- **R7** `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/delete13` (`delete`): small literal index selection `group` = `0 2` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/delete14` (`delete`): small literal index selection `group` = `0 2` (holds only while upstream topology is fixed)
- **R7** `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/delete1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateFacade/CreateEntrance_HR/entrance_above_door/delete1` (`delete`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R1** `/CreateFacade/CreateEntrance_HR/entrance_above_door/transform1` (`xform`): hand-typed transform: sx=0.9, sy=0.2
- **R7** `/CreateFacade/CreateEntrance_HR/door_spacers/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateFacade/CreateEntrance_HR/doors/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R10** `/CreateFacade/CreateEntrance_HR/windows_above_door/polyextrude2` (`polyextrude::2.0`): fused literal in `inset`: `ch("../polyextrude1/inset")0000000000000001`
- **R1** `/CreateFacade/CreateEntrance_HR/entrance_sides/transform2` (`xform`): hand-typed transform: tz=0.07
- **R7** `/CreateFacade/subnet2/delete6` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateFacade/subnet2/subnet1/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateFacade/subnet2/subnet2/delete7` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateFacade/subnet2/subnet2/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateRoof/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_base/delete1` (`delete`): small literal index selection `group` = `4` (holds only while upstream topology is fixed)
- **R3** `/create_base/grid1` (`grid`): family `size` part-expression, part-literal: size[1]=4
- **R7** `/create_base/transform4` (`xform`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R1** `/create_base/transform4` (`xform`): hand-typed transform: ty=-2
- **R7** `/create_base/transform5` (`xform`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R1** `/create_base/transform5` (`xform`): hand-typed transform: ty=-2
- **R12** _[dead branch]_ `/CreateFacade/CreateEntrance_HR/entrance_above_door/subnet1/switch1` (`switch`): menu `above_door_decor` has 1 entries but this Switch has 0 inputs

## INFO (11)

- **I1** `/CreateFacade/create_entrance/object_merge1` (`object_merge`): object merge from `../../subnet2/subnet1/ENT_WALL_OUT`
- **I1** `/CreateFacade/CreateEntrance_HR/object_merge1` (`object_merge`): object merge from `../../ENTRANCE_LR_OUT`
- **I1** `/CreateFacade/CreateEntrance_HR/door_spacers/object_merge1` (`object_merge`): object merge from `../delete4`
- **I1** `/CreateBuildingBase/object_merge4` (`object_merge`): object merge from `../../BLD_FOOTPRINT`
- **I1** `/CeateBuildingFacadeTop/object_merge4` (`object_merge`): object merge from `../../BLD_FOOTPRINT`
- **I1** `/CreateRoof/object_merge1` (`object_merge`): object merge from `../../BuildingBaseOut`
- **I1** `/create_base/object_merge1` (`object_merge`): object merge from `../../BUILDING_OUT`
- **I1** `/CreateUpperDetail/object_merge3` (`object_merge`): object merge from `../../BuildingFacadeTopOut`
- **I1** `/clean_up/object_merge1` (`object_merge`): object merge from `../../BUILDING_OUT`
- **I1** `/group_walls/object_merge2` (`object_merge`): object merge from `../../BuildingBaseOut`
- **I2** `(interface)` (`DialogScript`): 9 interface parm(s) no node references: work_mode, use_color2, lightmaps_on, vis_uv_, door_style, handle_side, door_stile_width, door_base_width, up_win_div1
