# StairGenerator — no-hand-edits check

Source: `C:/abtmp/mx/StairGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 2 |
| FAIL | H2 | 1 |
| FAIL | H3 | 7 |
| FAIL | H5 | 3 |
| INFO | I1 | 20 |
| INFO | R1 | 11 |
| REVIEW | R1 | 4 |
| REVIEW | R11 | 2 |
| REVIEW | R14 | 2 |
| REVIEW | R15 | 1 |
| REVIEW | R2 | 2 |
| REVIEW | R3 | 4 |
| REVIEW | R6 | 1 |
| REVIEW | R7 | 31 |

## FAIL (13)

- **H3** `/create_landing_top/blast3` (`blast`): literal component list in `group` = `0-3`
- **H3** `/create_landing_top/blast4` (`blast`): literal component list in `group` = `0-3`
- **H5** _[dead branch]_ `/create_landing_base/connect_and_partition1` (`AOD::connect_and_partition::1.0`): non-AB namespaced type (AOD)
- **H1** `/create_stair_tread/stair_tread_001/subnet1/edit9` (`edit`): hand-edit node type
- **H1** `/create_stair_tread/stair_tread_001/subnet1/edit9` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H2** `/create_bannister/bannister_base_create/bannister_detail_01/file2` (`file`): saved data files: file2.data
- **H3** `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/blast2` (`blast`): literal component list in `group` = `0-3`
- **H3** `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/polybridge1` (`polybridge`): literal component list in `srcgroup` = `p3-7 p5-1`
- **H3** `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/polybridge1` (`polybridge`): literal component list in `dstgroup` = `p6-2 p0-4`
- **H3** `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/blast4` (`blast`): literal component list in `group` = `9 11 13 15`
- **H3** `/create_bannister/bannister_base_create/bannister_detail_01/subnet2/blast1` (`blast`): literal component list in `group` = `0-3`
- **H5** _[dead branch]_ `/assemble_multi_stair/connect_and_partition1` (`AOD::connect_and_partition::1.0`): non-AB namespaced type (AOD)
- **H5** `/create_posts/connect_and_partition1` (`AOD::connect_and_partition::1.0`): non-AB namespaced type (AOD)

## REVIEW (47)

- **R1** `/assemble_circular_stair/copy3` (`copyxform`): hand-typed transform: ty=0.20000000000000001, ry=7.7000000000000002
- **R7** `/assemble_circular_stair/subnet1/delete1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/assemble_circular_stair/subnet1/delete2` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R7** `/assemble_circular_stair/subnet1/delete3` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/assemble_circular_stair/subnet1/delete4` (`delete`): small literal index selection `group` = `2 3` (holds only while upstream topology is fixed)
- **R7** `/assemble_circular_stair/subnet1/delete5` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/assemble_circular_stair/topPts` (`groupcreate`): small literal index selection `basegroup` = `1` (holds only while upstream topology is fixed)
- **R15** `/assemble_circular_stair/group1` (`groupcreate`): group by bounding box with typed size/centre: 1.8487998247146606 1 19.901540756225586 -0.0087935924530029297 0 9.4507703781127
- **R7** `/create_landing_top/attribwrangle1` (`attribwrangle`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_landing_top/attribwrangle2` (`attribwrangle`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/create_landing_top/attribwrangle3` (`attribwrangle`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R3** `/create_landing_top/box1` (`box`): family `size` part-expression, part-literal: size[1]=0.20000000000000001
- **R7** `/create_landing_top/color2` (`color`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_landing_top/color3` (`color`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/create_landing_top/color4` (`color`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** `/create_landing_top/color5` (`color`): small literal index selection `group` = `3` (holds only while upstream topology is fixed)
- **R7** `/create_landing_top/color6` (`color`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_landing_top/color7` (`color`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/create_landing_top/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_landing_top/delete2` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_landing_base/delete2` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R3** `/create_landing_base/box2` (`box`): family `t` part-expression, part-literal: t[2]=-1
- **R7** _[dead branch]_ `/create_landing_base/delete1` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R3** `/create_colliders/box1` (`box`): family `size` part-expression, part-literal: size[1]=0.20000000298023224, size[2]=0.40000000000000002
- **R3** `/create_colliders/box1` (`box`): family `t` part-expression, part-literal: t[1]=0.10000000149011612
- **R2** `/create_stair_tread/stair_tread_001/subnet1/curve1` (`curve`): hand-drawn Curve SOP coords `0.05,0,0 0.05,0.15,0 0,0.15,0 0,0.2,0 0.4,0.2,0 `
- **R1** `/create_stair_tread/stair_tread_001/subnet1/transform8` (`xform`): hand-typed transform: tx=-0.05000000074505806
- **R7** `/create_stair_tread/stair_tread_001/subnet1/edit9` (`edit`): small literal index selection `group` = `4` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_stair_tread/stair_tread_001/polybevel1` (`polybevel::3.0`): small literal index selection `group` = `3` (holds only while upstream topology is fixed)
- **R14** _[dead branch]_ `/create_bannister/bannister_base_create/bannister_detail_01/GT_bannister_detail_001_LR_v002` (`rop_geometry`): $JOB path in `sopoutput`: `$JOB/bgeo/arch/gothic/stairs/bannister_details/$OS.bgeo.sc`
- **R14** `/create_bannister/bannister_base_create/bannister_detail_01/file2` (`file`): $JOB path in `file`: `$JOB/bgeo/arch/gothic/stairs/bannister_details/GT_bannister_detail_001_LR_v002.bgeo.sc`
- **R6** `/create_bannister/bannister_base_create/bannister_detail_01/file2` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R7** `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/blast3` (`blast`): small literal index selection `group` = `0 2` (holds only while upstream topology is fixed)
- **R7** `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/polyextrude1` (`polyextrude::2.0`): small literal index selection `group` = `3 6` (holds only while upstream topology is fixed)
- **R7** `/create_bannister/bannister_base_create/bannister_detail_01/subnet1/top_banPTs` (`groupcreate`): small literal index selection `basegroup` = `0 2` (holds only while upstream topology is fixed)
- **R7** `/create_bannister/bannister_base_create/bannister_detail_01/subnet2/bot_banPts` (`groupcreate`): small literal index selection `basegroup` = `259 369` (holds only while upstream topology is fixed)
- **R7** `/create_bannister/create_attatchPts/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/create_bannister/transform3` (`xform`): hand-typed transform: ty=-0.40000000000000002
- **R2** `/create_bannister/bannister_curve_001/curve2` (`curve`): hand-drawn Curve SOP coords `0,-0.05,-0.125 0,-0.025,-0.125 0,-0.025,-0.15 0,0,-0.175 0,0.025,-0.15 0,0.05,-0.15 0,0.05,-0.125 0,0.075,-0.125 0,0.075`
- **R1** `/create_bannister/bannister_curve_001/transform7` (`xform`): hand-typed transform: tx=-0.375, ty=0.80000001192092896
- **R7** `/assemble_multi_stair/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/assemble_multi_stair/delete3` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/assemble_multi_stair/delete4` (`delete`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_posts/delete1` (`delete`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** `/create_posts/delete2` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R11** `/create_bannister/bannister_base_create` (`subnet`): no Output node and the display flag is on `copy3`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/assemble_multi_stair` (`subnet`): no Output node and the display flag is on `STAIR_MOD_02`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (31)

- **I1** _[dead branch]_ `/create_landing_top/object_merge1` (`object_merge`): object merge from `../../MAIN_POST`
- **I1** _[dead branch]_ `/create_landing_base/object_merge1` (`object_merge`): object merge from `../../MAIN_POST`
- **I1** _[dead branch]_ `/create_landing_base/object_merge2` (`object_merge`): object merge from `../../create_bannister/BANN_BOUND_RIGHT`
- **R1** _[dead branch]_ `/create_landing_base/transform2` (`xform`): orientation / collapse constant: sx=0 (collapse/flatten), sy=0 (collapse/flatten), sz=0 (collapse/flatten)
- **R1** `/create_stair_tread/stair_tread_001/transform1` (`xform`): orientation / collapse constant: ry=90
- **R1** `/create_stair_tread/copyPt/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/create_bannister/bannister_base_create/bannister_detail_01/file2` (`file`): File SOP reads `$JOB/bgeo/arch/gothic/stairs/bannister_details/GT_bannister_detail_001_LR_v002.bgeo.sc`
- **R1** `/create_bannister/bannister_base_create/bannister_detail_01/transform3` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/create_bannister/bannister_base_create/bannister_detail_01/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/create_bannister/bannister_curve_001/transform2` (`xform`): orientation / collapse constant: rx=90, rz=90
- **I1** `/create_bannister/object_merge1` (`object_merge`): object merge from `../BCURVE1`
- **I1** `/assemble_straight_stair/object_merge2` (`object_merge`): object merge from `../../STAIR_LANDING_BASE`
- **I1** `/assemble_straight_stair/object_merge4` (`object_merge`): object merge from `../../STAIR_COLL_OUT`
- **I1** `/assemble_straight_stair/object_merge6` (`object_merge`): object merge from `../../BANNISTER_OUT`
- **I1** `/assemble_straight_stair/object_merge7` (`object_merge`): object merge from `../../STAIR_TREAD`
- **I1** `/assemble_straight_stair/object_merge9` (`object_merge`): object merge from `../../STAIR_TREAD`
- **I1** `/assemble_straight_stair/object_merge1` (`object_merge`): object merge from `../../MAIN_POST`
- **R1** `/assemble_straight_stair/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/assemble_multi_stair/transform1` (`xform`): orientation / collapse constant: ry=90
- **I1** `/assemble_multi_stair/object_merge1` (`object_merge`): object merge from `../../ASSEMBLE_OUT1`
- **R1** `/assemble_multi_stair/transform8` (`xform`): orientation / collapse constant: ry=-90
- **I1** _[dead branch]_ `/assemble_multi_stair/object_merge3` (`object_merge`): object merge from `../STAIR_MOD_02`
- **I1** `/assemble_multi_stair/object_merge4` (`object_merge`): object merge from `../../STAIR_LANDING_TOP`
- **I1** `/object_merge1` (`object_merge`): object merge from `../ASSEMBLE_OUT`opdigits(".")`
- **I1** `/object_merge2` (`object_merge`): object merge from `../ASSEMBLE_OUT`opdigits(".")`
- **I1** `/object_merge3` (`object_merge`): object merge from `../ASSEMBLE_OUT`opdigits(".")`
- **R1** `/create_posts/transform1` (`xform`): orientation / collapse constant: rx=90
- **I1** `/create_posts/object_merge1` (`object_merge`): object merge from `../POST_OUT`
- **I1** `/create_posts/object_merge2` (`object_merge`): object merge from `../../create_bannister/BANN_BOUND_RIGHT`
- **R1** `/create_posts/transform2` (`xform`): orientation / collapse constant: sx=0 (collapse/flatten), sy=0 (collapse/flatten), sz=0 (collapse/flatten)
- **I1** _[dead branch]_ `/create_posts/object_merge3` (`object_merge`): object merge from `../../STAIR_LANDING_BASE`
