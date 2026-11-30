# BlocksRGB — no-hand-edits check

Source: `C:/abtmp/mx/BlocksRGB_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H5 | 1 |
| INFO | I1 | 16 |
| INFO | I2 | 1 |
| INFO | R1 | 3 |
| REVIEW | R1 | 4 |
| REVIEW | R12 | 1 |
| REVIEW | R3 | 4 |
| REVIEW | R7 | 11 |
| REVIEW | R9 | 1 |

## FAIL (1)

- **H5** `/process_blocks/BlockSingle1` (`AOD::BlockSingle::1.3`): non-AB namespaced type (AOD)

## REVIEW (21)

- **R7** _[dead branch]_ `/final_assembly/process_roads_fn/delete8` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** `/process_roads/processVertRoads/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/process_roads/processVertRoads/delete4` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/process_roads/processVertRoads/delete5` (`delete`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R1** `/process_roads/processVertRoads/transform1` (`xform`): hand-typed transform: ty=0.01
- **R7** `/process_roads/processHorizRoads/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/process_roads/processHorizRoads/delete4` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/process_roads/processHorizRoads/delete5` (`delete`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R1** `/process_roads/processHorizRoads/transform1` (`xform`): hand-typed transform: ty=0.01
- **R7** `/subnet1/delete15` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** `/subnet2/delete14` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** `/subnet3/delete12` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** `/subnet4/delete10` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/border_parks/transform1` (`xform`): hand-typed transform: scale=0.01
- **R1** _[dead branch]_ `/border_parks/transform2` (`xform`): hand-typed transform: scale=100
- **R3** `/intake/MAP_GRID_MASTER` (`grid`): family `size` part-expression, part-literal: size[0]=4096
- **R3** `/intake/MAP_GRID_MASTER1` (`grid`): family `size` part-expression, part-literal: size[0]=2048
- **R3** `/intake/MAP_GRID_MASTER2` (`grid`): family `size` part-expression, part-literal: size[0]=1024
- **R3** `/intake/MAP_GRID_MASTER3` (`grid`): family `size` part-expression, part-literal: size[0]=512
- **R9** `/process_roads/processHorizRoads/transform1` (`xform`): `t` references node `/process_roads/processHorizRoads/polyextrude1`, which does not exist - evaluates to 0
- **R12** `/final_assembly/switch1` (`switch`): menu `MaterialStyle` has 3 entries but this Switch has 2 inputs

## INFO (20)

- **I1** `/final_assembly/object_merge2` (`object_merge`): object merge from `../../BLD_ROADS`
- **I1** `/process_roads/processVertRoads/object_merge2` (`object_merge`): object merge from `../../../ROADS_VERT`
- **I1** `/process_roads/processHorizRoads/object_merge3` (`object_merge`): object merge from `../../../ROADS_HORIZ`
- **I1** `/process_roads/processIntersections/object_merge4` (`object_merge`): object merge from `../../../ROADS_INTERSECTIONS`
- **R1** `/process_roads/processIntersections/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/process_roads/inputBlocks/object_merge1` (`object_merge`): object merge from `../../../process_blocks/BLOCK_CLEANED_OUT`
- **I1** `/subnet1/object_merge1` (`object_merge`): object merge from `../../GROUP_BY_COLOR_OUT`
- **I1** `/subnet2/object_merge1` (`object_merge`): object merge from `../../GROUP_BY_COLOR_OUT`
- **I1** `/subnet3/object_merge1` (`object_merge`): object merge from `../../GROUP_BY_COLOR_OUT`
- **I1** `/subnet4/object_merge1` (`object_merge`): object merge from `../../GROUP_BY_COLOR_OUT`
- **I1** _[dead branch]_ `/border_parks/object_merge4` (`object_merge`): object merge from `../../GROUP_BY_COLOR_OUT`
- **I1** `/intake/process_grps/object_merge1` (`object_merge`): object merge from `../../INPUT_GRID`
- **I1** `/process_blocks/object_merge1` (`object_merge`): object merge from `../../BLOCK_PLANES_OUT`
- **R1** `/process_blocks/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/process_blocks/transform2` (`xform`): orientation / collapse constant: rx=90
- **I1** _[dead branch]_ `/concrete_borders/object_merge5` (`object_merge`): object merge from `../../GROUP_BY_COLOR_OUT`
- **I1** _[dead branch]_ `/process_empty_blocks/object_merge9` (`object_merge`): object merge from `../../GROUP_BY_COLOR_OUT`
- **I1** _[dead branch]_ `/subnet6/object_merge10` (`object_merge`): object merge from `../../GROUP_BY_COLOR_OUT`
- **I1** _[dead branch]_ `/subnet7/object_merge8` (`object_merge`): object merge from `../../GROUP_BY_COLOR_OUT`
- **I2** `(interface)` (`DialogScript`): 13 interface parm(s) no node references: work_mode, NB_map, use_color, building_plane_color, sidewalk_color, curbs_color, asphalt_color, crosswalk_clr, manhole_clr, streetlinmes_clr, streets_ctr_line_clr, con_pad_clr, wharf_clr
