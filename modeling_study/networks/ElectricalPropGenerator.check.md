# ElectricalPropGenerator — no-hand-edits check

Source: `C:/abtmp/mx/ElectricalPropGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 55 |
| INFO | I2 | 1 |
| INFO | R1 | 25 |
| REVIEW | R1 | 8 |
| REVIEW | R11 | 4 |
| REVIEW | R12 | 1 |
| REVIEW | R3 | 1 |
| REVIEW | R7 | 12 |

## REVIEW (26)

- **R7** `/elbow_create/delete8` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_h_length/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_h_length/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_clasp_01/copytopoints7` (`copytopoints`): small literal index selection `targetgroup` = `1` (holds only while upstream topology is fixed)
- **R7** `/create_clasp_01/copytopoints8` (`copytopoints`): small literal index selection `targetgroup` = `1` (holds only while upstream topology is fixed)
- **R7** `/create_clasp_01/delete13` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_clasp_01/delete14` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_v_length/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_v_length1/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R3** `/parts/electrical_meter/box4` (`box`): family `size` part-expression, part-literal: size[0]=0.5, size[1]=0.050000000000000003
- **R7** `/parts/electrical_meter/polyextrude9` (`polyextrude::2.0`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** `/parts/electrical_meter/bottom/delete2` (`delete`): small literal index selection `group` = `4` (holds only while upstream topology is fixed)
- **R1** `/parts/electrical_meter/top/transform1` (`xform`): hand-typed transform: scale=1.02
- **R1** `/parts/electrical_meter/top/create_class_dial/transform4` (`xform`): hand-typed transform: tz=0.01
- **R1** `/parts/electrical_meter/top/create_class_dial/transform5` (`xform`): hand-typed transform: scale=0.90000000000000002
- **R1** `/parts/electrical_meter/top/create_class_dial/transform6` (`xform`): hand-typed transform: scale=0.90000000000000002
- **R7** `/parts/electrical_meter/top/create_class_dial/delete4` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/parts/electrical_meter/top/create_class_dial/transform7` (`xform`): hand-typed transform: tz=0.094360113143920898, scale=0.80000000000000004
- **R1** `/parts/electrical_meter/top/create_class_dial/transform8` (`xform`): hand-typed transform: tz=0.0050000000000000001, scale=0.80000000000000004
- **R1** `/parts/electrical_meter/top/create_class_dial/transform9` (`xform`): hand-typed transform: tz=0.0050000000000000001, scale=0.80000000000000004
- **R1** `/parts/electrical_meter/top_lid/transform2` (`xform`): hand-typed transform: scale=1.01
- **R11** _[dead branch]_ `/main_elbow_attach_pts` (`subnet`): no Output node and the display flag is on `object_merge9`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** _[dead branch]_ `/v_pipe_place` (`subnet`): no Output node and the display flag is on `object_merge2`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** _[dead branch]_ `/v_attach_1` (`subnet`): no Output node and the display flag is on `object_merge1`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** _[dead branch]_ `/parts/electrical_meter` (`subnet`): no Output node and the display flag is on `object_merge4`, which feeds other nodes - the network returns it and bypasses what follows
- **R12** `/switch4` (`switch`): menu `MaterialStyle` has 4 entries but this Switch has 3 inputs

## INFO (81)

- **I1** `/elbow_create/object_merge5` (`object_merge`): object merge from `../../create_h_length/PIPE_CONN_ST_OUT`
- **R1** `/elbow_create/transform4` (`xform`): orientation / collapse constant: ry=180
- **R1** `/create_h_length/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/create_h_length/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/create_h_length/object_merge1` (`object_merge`): object merge from `../PIPE_CONN_ST_OUT`
- **I1** `/create_h_length/object_merge2` (`object_merge`): object merge from `../PIPE_CONN_ST_OUT`
- **I1** `/create_h_length/object_merge3` (`object_merge`): object merge from `../PIPE_CONN_END_OUT`
- **I1** `/create_h_length/object_merge4` (`object_merge`): object merge from `../PIPE_OUT`
- **R1** `/create_clasp_01/transform9` (`xform`): orientation / collapse constant: rz=-90
- **I1** `/main_elbow_attach_pts/object_merge1` (`object_merge`): object merge from `../../elbow_create/MetalElbowOut`
- **R1** `/main_elbow_attach_pts/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/main_elbow_attach_pts/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/main_elbow_attach_pts/object_merge8` (`object_merge`): object merge from `../../v_pipe_place/VerticalPipeOut`
- **R1** `/main_elbow_attach_pts/transform3` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/main_elbow_attach_pts/object_merge12` (`object_merge`): object merge from `../../h_pipe_place/HorizontalPipeOut`
- **R1** `/main_elbow_attach_pts/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/main_elbow_attach_pts/object_merge9` (`object_merge`): object merge from `../../h_attach/HORZ_ATTACH_OUT`
- **R1** `/main_elbow_attach_pts/transform5` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/create_v_length/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/create_v_length/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/create_v_length/object_merge1` (`object_merge`): object merge from `../PIPE_CONN_ST_OUT`
- **I1** `/create_v_length/object_merge2` (`object_merge`): object merge from `../PIPE_CONN_ST_OUT`
- **I1** `/create_v_length/object_merge3` (`object_merge`): object merge from `../PIPE_CONN_END_OUT`
- **I1** `/create_v_length/object_merge4` (`object_merge`): object merge from `../PIPE_OUT`
- **R1** _[dead branch]_ `/create_v_length1/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** _[dead branch]_ `/create_v_length1/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** _[dead branch]_ `/create_v_length1/object_merge1` (`object_merge`): object merge from `../PIPE_CONN_ST_OUT`
- **I1** _[dead branch]_ `/create_v_length1/object_merge2` (`object_merge`): object merge from `../PIPE_CONN_ST_OUT`
- **I1** _[dead branch]_ `/create_v_length1/object_merge3` (`object_merge`): object merge from `../PIPE_CONN_END_OUT`
- **I1** _[dead branch]_ `/create_v_length1/object_merge4` (`object_merge`): object merge from `../PIPE_OUT`
- **I1** `/MetalElbowIn1` (`object_merge`): object merge from `../elbow_create/MetalElbowOut`
- **I1** `/obHorizontalStrapsIn` (`object_merge`): object merge from `../h_straps_01/HorizontalStrapsOut`
- **I1** `/h_straps_01/object_merge8` (`object_merge`): object merge from `../../create_clasp_01/HORIZ_PIPE_OUT1`
- **R1** `/h_straps_01/transform8` (`xform`): orientation / collapse constant: ry=180
- **I1** `/h_straps_01/object_merge5` (`object_merge`): object merge from `../../create_h_length/LENGTH_LINE_OUT`
- **I1** `/VerticalPipeIn` (`object_merge`): object merge from `../v_pipe_place/VerticalPipeOut`
- **I1** `/HorizontalPipeIn` (`object_merge`): object merge from `../h_pipe_place/HorizontalPipeOut`
- **I1** `/v_pipe_place/object_merge2` (`object_merge`): object merge from `../../main_elbow_attach_pts/MAIN_ELBOW_ATTACH_Y`
- **R1** `/v_pipe_place/transform4` (`xform`): orientation / collapse constant: ry=180
- **I1** `/v_pipe_place/object_merge9` (`object_merge`): object merge from `../../create_v_length/HORIZ_PIPE_OUT`
- **I1** `/h_pipe_place/object_merge7` (`object_merge`): object merge from `../../create_h_length/HORIZ_PIPE_OUT`
- **R1** `/h_pipe_place/transform3` (`xform`): orientation / collapse constant: ry=180
- **I1** `/h_pipe_place/object_merge3` (`object_merge`): object merge from `../../main_elbow_attach_pts/MAIN_ELBOW_ATTACH_Z`
- **I1** `/v_straps_02/object_merge8` (`object_merge`): object merge from `../../create_clasp_01/HORIZ_PIPE_OUT1`
- **R1** `/v_straps_02/transform8` (`xform`): orientation / collapse constant: ry=180
- **I1** `/v_straps_02/object_merge5` (`object_merge`): object merge from `../../create_v_length/LENGTH_LINE_OUT`
- **I1** `/v_straps_02/object_merge2` (`object_merge`): object merge from `../../main_elbow_attach_pts/MAIN_ELBOW_ATTACH_Y`
- **R1** `/v_straps_02/transform4` (`xform`): orientation / collapse constant: ry=180, rz=180
- **I1** `/VerticalStrapsIn` (`object_merge`): object merge from `../v_straps_02/VerticalStrapsOut`
- **I1** `/object_merge11` (`object_merge`): object merge from `../v_attach/VERT_ATTACH_OUT`
- **I1** `/v_attach/object_merge8` (`object_merge`): object merge from `../../main_elbow_attach_pts/VERT_ATTACH_Y`
- **I1** _[dead branch]_ `/v_attach/object_merge1` (`object_merge`): object merge from `../../parts/pipe_end_01/OUT`
- **I1** `/v_attach/object_merge2` (`object_merge`): object merge from `../../parts/electrical_meter/OUT`
- **I1** `/h_attach/object_merge8` (`object_merge`): object merge from `../../main_elbow_attach_pts/HORZ_ATTACH_Z`
- **I1** `/h_attach/object_merge1` (`object_merge`): object merge from `../../elbow_create/MetalElbowOut`
- **R1** _[dead branch]_ `/h_attach/transform2` (`xform`): orientation / collapse constant: rz=180
- **I1** `/h_attach/object_merge2` (`object_merge`): object merge from `../../parts/electrical_meter/OUT`
- **R1** `/h_attach/transform1` (`xform`): orientation / collapse constant: rz=180
- **I1** `/h_attach/object_merge3` (`object_merge`): object merge from `../../parts/pipe_end_01/OUT`
- **I1** `/object_merge12` (`object_merge`): object merge from `../h_attach/HORZ_ATTACH_OUT`
- **I1** _[dead branch]_ `/v_pipe_place1/object_merge2` (`object_merge`): object merge from `../../main_elbow_attach_pts/MAIN_ELBOW_ATTACH_Y`
- **R1** _[dead branch]_ `/v_pipe_place1/transform4` (`xform`): orientation / collapse constant: ry=180
- **I1** _[dead branch]_ `/v_pipe_place1/object_merge9` (`object_merge`): object merge from `../../create_v_length1/HORIZ_PIPE_OUT`
- **I1** `/v_attach_1/object_merge8` (`object_merge`): object merge from `../../main_elbow_attach_pts/VERT_ATTACH_Y1`
- **I1** `/v_attach_1/object_merge1` (`object_merge`): object merge from `../../parts/pipe_end_01/OUT`
- **I1** _[dead branch]_ `/v_attach_1/object_merge2` (`object_merge`): object merge from `../../parts/electrical_meter/OUT`
- **I1** `/object_merge13` (`object_merge`): object merge from `../v_attach_1/VERT_ATTACH_OUT`
- **I1** `/parts/electrical_meter/object_merge3` (`object_merge`): object merge from `../bottom/BOTTOM_OUT`
- **I1** `/parts/electrical_meter/object_merge4` (`object_merge`): object merge from `../CENTER_BASE_OUT`
- **I1** `/parts/electrical_meter/object_merge6` (`object_merge`): object merge from `../top/TOP_OUT`
- **I1** `/parts/electrical_meter/bottom/object_merge1` (`object_merge`): object merge from `../../CENTER_BASE_OUT`
- **I1** `/parts/electrical_meter/top/object_merge2` (`object_merge`): object merge from `../../CENTER_BASE_OUT`
- **R1** `/parts/electrical_meter/top/create_class_dial/transform10` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/parts/electrical_meter/object_merge7` (`object_merge`): object merge from `../top_lid/TOP_LID_OUT`
- **I1** `/parts/electrical_meter/top_lid/object_merge5` (`object_merge`): object merge from `../../top/FOR_LID`
- **R1** `/parts/electrical_meter/transform1` (`xform`): orientation / collapse constant: rx=90
- **R1** `/parts/electrical_meter/transform2` (`xform`): orientation / collapse constant: rz=90
- **I1** `/parts/electrical_meter/object_merge5` (`object_merge`): object merge from `../../../create_h_length/PIPE_CONN_ST_OUT`
- **R1** `/parts/pipe_end_01/transform3` (`xform`): orientation / collapse constant: ry=180
- **I1** `/object_merge8` (`object_merge`): object merge from `../OUT_bsae`
- **I2** `(interface)` (`DialogScript`): 1 interface parm(s) no node references: name_pack_on
