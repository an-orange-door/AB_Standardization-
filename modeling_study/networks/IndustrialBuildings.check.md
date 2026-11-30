# IndustrialBuildings — no-hand-edits check

Source: `C:/abtmp/mx/IndustrialBuildings_2.1` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 5 |
| INFO | I2 | 1 |
| INFO | R1 | 5 |
| REVIEW | R1 | 1 |
| REVIEW | R10 | 1 |
| REVIEW | R12 | 1 |
| REVIEW | R2 | 4 |
| REVIEW | R7 | 14 |
| REVIEW | R9 | 2 |

## REVIEW (23)

- **R7** `/CreateLoft/MR/delete7` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateClearStory/ClearStoryBase/color2` (`color`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateClearStory/ClearStoryBase/color3` (`color`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** `/CreateClearStory/ClearStoryBase/color4` (`color`): small literal index selection `group` = `4` (holds only while upstream topology is fixed)
- **R7** `/CreateClearStory/ClearStoryBase/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateClearStory/ClearStory_MR/lower_window_wall/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateClearStory/ClearStory_MR/upper_window_wall/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R10** `/CreateClearStory/ClearStory_MR/RoofLower/polyextrude5` (`polyextrude::2.0`): fused literal in `dist`: `ch("../../RoofMain/polyextrude3/dist")0000000000000001`
- **R7** `/CreateClearStory/ClearStory_HR/CreateLowerWindows/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateClearStory/ClearStory_HR/CreateUpperWindows/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateClearStory/ClearStory_HR/UpperRoofDetails/delete1` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R1** `/CreateClearStory/ClearStory_HR/UpperRoofDetails/transform1` (`xform`): hand-typed transform: scale=0.8
- **R7** `/CreatePeaked/create_peaked_base/subnet1/color1` (`color`): small literal index selection `group` = `0 4` (holds only while upstream topology is fixed)
- **R7** `/CreatePeaked/create_peaked_base/subnet1/color2` (`color`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** `/CreatePeaked/create_peaked_base/subnet1/color3` (`color`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreatePeaked/create_peaked_base/subnet1/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R2** _[dead branch]_ `/i_beam_curve` (`curve`): hand-drawn Curve SOP coords `20,0,-20 30,0,-20 30,0,-19 26,0,-19 26,0,-11 30,0,-11 30,0,-10 20,0,-10 20,0,-11 24,0,-11 24,0,-19 20,0,-19 `
- **R2** _[dead branch]_ `/curve1` (`curve`): hand-drawn Curve SOP coords `30,0,-15 30,0,-10 40,0,-10 40,0,-15 39,0,-15 39,0,-11 31,0,-11 31,0,-15 `
- **R2** _[dead branch]_ `/curve2` (`curve`): hand-drawn Curve SOP coords `40,0,-20 40,0,-10 50,0,-10 50,0,-20 `
- **R2** _[dead branch]_ `/curve3` (`curve`): hand-drawn Curve SOP coords `51,0,-20 50,0,-19 50,0,-11 51,0,-10 59,0,-10 60,0,-11 60,0,-19 59,0,-20 `
- **R9** `/CreateLoft/MR/WindowGenerator1` (`AB::WindowGenerator::3.1`): `CasingDepth` references `../../../../../win_wall_open_z`, which climbs above the asset root
- **R9** `/CreateLoft/MR/WindowGenerator1` (`AB::WindowGenerator::3.1`): `CasingWidth` references `../../../../../win_casing_thick`, which climbs above the asset root
- **R12** `/CreateLoft/switch1` (`switch`): menu `MainRes` has 3 entries but this Switch has 2 inputs

## INFO (11)

- **R1** `/CreateLoft/MR/transform5` (`xform`): orientation / collapse constant: ry=90
- **I1** `/CreateLoft/MR/object_merge1` (`object_merge`): object merge from `../../build_base_out`
- **I1** `/CreateLoft/LR/object_merge1` (`object_merge`): object merge from `../../build_base_out`
- **I1** `/CreateClearStory/ClearStory_MR/object_merge2` (`object_merge`): object merge from `../../ClearStoryBase_OUT`
- **R1** `/CreateClearStory/ClearStory_MR/lower_window_wall/transform1` (`xform`): orientation / collapse constant: ry=90
- **R1** `/CreateClearStory/ClearStory_MR/upper_window_wall/transform1` (`xform`): orientation / collapse constant: ry=90
- **R1** `/CreateClearStory/ClearStory_HR/CreateLowerWindows/transform1` (`xform`): orientation / collapse constant: ry=90
- **R1** `/CreateClearStory/ClearStory_HR/CreateUpperWindows/transform1` (`xform`): orientation / collapse constant: ry=90
- **I1** `/CreateClearStory/ClearStory_HR/object_merge1` (`object_merge`): object merge from `../../ClearStoryBase_MR`
- **I1** _[dead branch]_ `/CreatePeaked/subnet1/object_merge1` (`object_merge`): object merge from `../../PEAK_OUT_LR`
- **I2** `(interface)` (`DialogScript`): 16 interface parm(s) no node references: add_winsill, window_type, win_div_y, win_div_x, window_main_thick, add_winsill2, window_type2, win_wall_open_z2, win_casing_thick2, win_div_y2, win_div_x2, window_main_thick2, irregularity, cluster_lots, number_of_clusters, vertical_bias
