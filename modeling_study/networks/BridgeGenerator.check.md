# BridgeGenerator — no-hand-edits check

Source: `C:/abtmp/mx/BridgeGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H3 | 6 |
| FAIL | H5 | 1 |
| INFO | I1 | 43 |
| INFO | I2 | 1 |
| INFO | R1 | 2 |
| REVIEW | R1 | 31 |
| REVIEW | R10 | 1 |
| REVIEW | R12 | 2 |
| REVIEW | R3 | 1 |
| REVIEW | R7 | 51 |

## FAIL (7)

- **H5** _[dead branch]_ `/CreateArched/measure_curvature1` (`labs::measure_curvature::3.0`): non-AB namespaced type (labs)
- **H3** `/CreateCableArch/CreateMainSupport/delete1` (`delete`): literal component list in `group` = `0-3`
- **H3** `/CreateCableArch/CreateMainSupport/delete4` (`delete`): literal component list in `group` = `0-3`
- **H3** `/CreateCableArch/CreateMainSupport/deatil_base/extGrp1` (`groupcreate`): literal component list in `basegroup` = `24-203`
- **H3** `/CreateCableArch/CreateMainSupport/deatil_base/polybevel1` (`polybevel::3.0`): literal component list in `group` = `p25-26-27-28-29-30-31-32-33-34-35-24-25`
- **H3** `/CreateCableArch/CreateMainSupport/deatil_base/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p13-12-23-22-21-20-19-18-17-16-15-14-13`
- **H3** `/CreateCableArch/CreateInnerCables/movPts` (`groupcreate`): literal component list in `basegroup` = `1 3 5 7`

## REVIEW (86)

- **R1** `/CreateStraightTruss/xform_SUPPORT_HEIGHT_BOTTOM` (`xform`): hand-typed transform: ty=-5
- **R7** `/CreateStraightTruss/left_bridge_curve1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateStraightTruss/right_bridge_curve1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateStraightTruss/left_bottom_railing` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateStraightTruss/right_bottom_railing` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/CreateStraightTruss/xform_SUPPORT_HEIGHT_TOP` (`xform`): hand-typed transform: ty=-1
- **R7** `/CreateStraightTruss/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateStraightTruss/delete4` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreateStraightTruss/transform3` (`xform`): hand-typed transform: sx=10, sy=10
- **R7** `/CreateArched/subnet1/left_bottom_arch1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateArched/subnet1/left_arch1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateArched/subnet1/top` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateArched/subnet1/bottom` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreateArched/subnet1/xform_top_points` (`xform`): hand-typed transform: ty=0.5
- **R1** `/CreateArched/subnet1/xform_bottom_points4` (`xform`): hand-typed transform: ty=-0.20000000000000001
- **R1** `/CreateArched/subnet1/xform_end_points1` (`xform`): hand-typed transform: sz=0.99980000000000002
- **R1** `/CreateArched/subnet1/xform_top_points1` (`xform`): hand-typed transform: ty=-0.10000000000000001
- **R7** `/CreateArched/subnet1/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R10** `/CreateArched/subnet2/CreateCrossSupports/xform_end_primitive` (`xform`): fused literal in `t`: `-ch("../../ProcessVerticalPosts/polyextrude14/translatez")1`
- **R1** `/CreateArched/subnet2/CreateCrossSupports/transform1` (`xform`): hand-typed transform: sz=1.1000000000000001
- **R7** `/CreateArched/subnet2/CreateVerticalSupportLines/left_bridge_curve2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateArched/subnet2/CreateVerticalSupportLines/right_bridge_curve2` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateArched/subnet2/CreateVerticalSupportLines/left_support_railing` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateArched/subnet2/CreateVerticalSupportLines/right_support_railing` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/CreateArched/subnet2/CreateSideSupports/transform1` (`xform`): hand-typed transform: sx=0.98999999999999999
- **R1** `/CreateArched/subnet2/CreateSideSupports/transform3` (`xform`): hand-typed transform: sx=0.94999999999999996
- **R7** `/CreateArched/subnet2/CreateSideSupports/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreateArched/subnet3/xform_outer_pieces` (`xform`): hand-typed transform: sz=0.995
- **R1** `/CreateArched/subnet3/xform_start_point` (`xform`): hand-typed transform: ty=0.10000000000000001
- **R1** `/CreateArched/subnet3/xform_end_point` (`xform`): hand-typed transform: ty=0.10000000000000001
- **R7** `/CreateArched/subnet3/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R3** _[dead branch]_ `/CreateArched/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=10
- **R7** _[dead branch]_ `/create_stayed_cable_bridge/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_stayed_cable_bridge/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_stayed_cable_bridge/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_stayed_cable_bridge/delete4` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_stayed_cable_bridge/delete5` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_stayed_cable_bridge/delete6` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_stayed_cable_bridge/delete7` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_stayed_cable_bridge/delete18` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_stayed_cable_bridge/delete27` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_stayed_cable_bridge/delete28` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_stayed_cable_bridge/delete12` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/create_stayed_cable_bridge/delete13` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/create_stayed_cable_bridge/transform2` (`xform`): hand-typed transform: ty=-10.016056169128419
- **R1** _[dead branch]_ `/create_stayed_cable_bridge/transform3` (`xform`): hand-typed transform: sy=0.34999999999999998
- **R1** `/CreateCableArch/CreateMainSupport/transform1` (`xform`): hand-typed transform: sz=0.97999999999999998, pry=2.8500000000000001
- **R1** `/CreateCableArch/CreateMainSupport/transform2` (`xform`): hand-typed transform: ty=-0.59999999999999998, sx=4, sz=3
- **R7** `/CreateCableArch/CreateMainSupport/delete7` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R7** `/CreateCableArch/CreateMainSupport/delete8` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R7** `/CreateCableArch/CreateMainSupport/deatil_base/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateCableArch/CreateInnerCables/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateCableArch/CreateInnerCables/delete4` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateCableArch/CreateInnerCables/delete5` (`delete`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** `/CreateCableArch/CreateInnerCables/delete6` (`delete`): small literal index selection `group` = `3` (holds only while upstream topology is fixed)
- **R1** `/CreateCableArch/CreateInnerCables/transform5` (`xform`): hand-typed transform: scale=0.80000000000000004
- **R1** `/CreateCableArch/CreateInnerCables/transform6` (`xform`): hand-typed transform: scale=1.5
- **R7** `/CreateCableArch/CreateInnerCables/delete10` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateCableArch/CreateInnerCables/delete11` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateCableArch/CreateInnerCables/delete12` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreateCableArch/CreateInnerCables/transform7` (`xform`): hand-typed transform: scale=0.5
- **R7** `/CreateCableArch/CreateInnerCables/delete13` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/CreateCableArch/CreateInnerCables/transform8` (`xform`): hand-typed transform: scale=0.5
- **R7** `/CreateCableArch/CreateInnerCables/delete14` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/CreateCableArch/CreateInnerCables/transform9` (`xform`): hand-typed transform: scale=1.2
- **R1** `/CreateCableArch/CreateInnerCables/transform12` (`xform`): hand-typed transform: ty=30
- **R1** `/CreateCableArch/CreateInnerCables/transform13` (`xform`): hand-typed transform: sx=1.2, sz=1.2
- **R1** `/create_tied_arch_bridge/tied_arch_bridge_inv_ucurve_height1` (`xform`): hand-typed transform: ty=90
- **R1** `/create_tied_arch_bridge/tied_arch_bridge_y_location1` (`xform`): hand-typed transform: ty=-20
- **R7** `/create_tied_arch_bridge/left_curve1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_tied_arch_bridge/left_bridge1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_tied_arch_bridge/right_curve1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/create_tied_arch_bridge/xform_arch_y_coords1` (`xform`): hand-typed transform: ty=-10
- **R7** `/create_tied_arch_bridge/left_bottom1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_tied_arch_bridge/delete20` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_tied_arch_bridge/delete21` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_tied_arch_bridge/delete23` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_tied_arch_bridge/delete24` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_tied_arch_bridge/delete26` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_tied_arch_bridge/delete27` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/create_tied_arch_bridge/xform_top_points` (`xform`): hand-typed transform: ty=1
- **R1** `/create_tied_arch_bridge/xform_bottom_points` (`xform`): hand-typed transform: ty=-1
- **R1** `/create_tied_arch_bridge/xform_bottom_points2` (`xform`): hand-typed transform: ty=-0.59999999999999998
- **R1** `/create_tied_arch_bridge/xform_top_points4` (`xform`): hand-typed transform: ty=-0.5
- **R12** `/CreateArched/switch1` (`switch`): menu `BR_MaterialStyle` has 3 entries but this Switch has 2 inputs
- **R12** `/CreateBridgeRoad/switch1` (`switch`): menu `BR_MaterialStyle` has 3 entries but this Switch has 2 inputs

## INFO (46)

- **I1** `/CreateStraightTruss/object_merge1` (`object_merge`): object merge from `../../ROAD_IN`
- **I1** `/CreateArched/object_merge12` (`object_merge`): object merge from `../LARGE_ARCH_OUT`
- **I1** `/CreateArched/object_merge13` (`object_merge`): object merge from `../SMALL_ARCH_OUT`
- **I1** `/CreateArched/object_merge14` (`object_merge`): object merge from `../subnet2/ARCH_VERTICAL_SUPPORT_OUT`
- **I1** `/CreateArched/object_merge3` (`object_merge`): object merge from `../subnet3/ARCH_BOOLEAN_REFERENCE`
- **I1** `/CreateArched/subnet1/object_merge6` (`object_merge`): object merge from `../../subnet2/CreateVerticalSupportLines/ARCH_CURVE_IN`
- **I1** `/CreateArched/subnet1/object_merge7` (`object_merge`): object merge from `../TRUSSED_ARCH_IN`
- **I1** `/CreateArched/subnet1/object_merge8` (`object_merge`): object merge from `../object_merge7`
- **I1** `/CreateArched/subnet2/CreateCrossSupports/object_merge4` (`object_merge`): object merge from `../../ProcessVerticalPosts/grouprange7`
- **I1** `/CreateArched/subnet2/CreateVerticalSupportLines/object_merge15` (`object_merge`): object merge from `../../../../ROAD_IN`
- **I1** `/CreateArched/subnet2/ProcessVerticalPosts/object_merge1` (`object_merge`): object merge from `../../../LARGE_ARCH_OUT`
- **I1** `/CreateArched/subnet2/ProcessVerticalPosts/object_merge5` (`object_merge`): object merge from `../../VERT_LINES_OUT`
- **I1** `/CreateArched/subnet2/CreateSideSupports/object_merge3` (`object_merge`): object merge from `../../ProcessVerticalPosts/VERT_SUPPORT_MOD_OUT_1`
- **I1** `/CreateArched/subnet2/CreateSideSupports/object_merge4` (`object_merge`): object merge from `../../VERT_LINES_OUT`
- **I1** `/CreateArched/subnet3/object_merge2` (`object_merge`): object merge from `../../subnet2/CreateVerticalSupportLines/ARCH_CURVE_IN`
- **I1** _[dead branch]_ `/create_stayed_cable_bridge/object_merge4` (`object_merge`): object merge from `../BRIDGE_TOWER_OUT`
- **I1** _[dead branch]_ `/create_stayed_cable_bridge/object_merge5` (`object_merge`): object merge from `../ALL_CABLES_OUT`
- **R1** _[dead branch]_ `/create_stayed_cable_bridge/transform1` (`xform`): orientation / collapse constant: rx=90
- **I1** _[dead branch]_ `/create_stayed_cable_bridge/object_merge1` (`object_merge`): object merge from `../ROAD_IN`
- **I1** _[dead branch]_ `/create_stayed_cable_bridge/object_merge6` (`object_merge`): object merge from `../../ROAD_IN`
- **I1** `/CreateCableArch/CreateMainSupport/object_merge7` (`object_merge`): object merge from `../../CreateInnerCables/SUPPORT_CURVES_OUT`
- **I1** `/CreateCableArch/CreateMainSupport/object_merge1` (`object_merge`): object merge from `../MAIN_SUPP_CURVES`
- **I1** `/CreateCableArch/CreateMainSupport/MAIN_CURVE_IN_1` (`object_merge`): object merge from `../MAIN_CURVE`
- **I1** `/CreateCableArch/CreateMainSupport/object_merge6` (`object_merge`): object merge from `../../../ROAD_IN`
- **I1** `/CreateCableArch/CreateMainSupport/object_merge2` (`object_merge`): object merge from `../BR_MAIN_SUPP_OUT`
- **I1** `/CreateCableArch/CreateMainSupport/object_merge3` (`object_merge`): object merge from `../BR_MAIN_SUPP_BASE_OUT`
- **I1** `/CreateCableArch/CreateInnerCables/object_merge1` (`object_merge`): object merge from `../BRIDGE_SUPP_CURVES`
- **I1** `/CreateCableArch/CreateInnerCables/object_merge4` (`object_merge`): object merge from `../ROAD_TOP_OUT`
- **R1** `/CreateCableArch/CreateInnerCables/transform12` (`xform`): orientation / collapse constant: sx=0 (collapse/flatten)
- **I1** `/CreateCableArch/CreateInnerCables/object_merge5` (`object_merge`): object merge from `../ROAD_CURVES_OUT`
- **I1** `/CreateCableArch/CreateInnerCables/object_merge6` (`object_merge`): object merge from `../../../ROAD_IN`
- **I1** `/object_merge1` (`object_merge`): object merge from `../BRIDGE_SUPPORT_OUT`
- **I1** `/CreateBridgeRoad/object_merge2` (`object_merge`): object merge from `../../ROAD_IN`
- **I1** `/object_merge2` (`object_merge`): object merge from `../ROAD_OUT`
- **I1** _[dead branch]_ `/create_tied_arch_bridge/object_merge9` (`object_merge`): object merge from `../SOILD_TIED_ARCH_OUT1`
- **I1** `/create_tied_arch_bridge/object_merge10` (`object_merge`): object merge from `../TIED_ARCH_VERTICAL_CABLE_AND_BEAM_OUT`
- **I1** `/create_tied_arch_bridge/object_merge12` (`object_merge`): object merge from `../TRUSSED_ARCH_OUT`
- **I1** `/create_tied_arch_bridge/object_merge13` (`object_merge`): object merge from `../TRUSSED_TIED_ARCH_HORZ_LINES_OUT`
- **I1** `/create_tied_arch_bridge/object_merge15` (`object_merge`): object merge from `../TRUSSED_TIED_ARCH_OUT1`
- **I1** `/create_tied_arch_bridge/object_merge16` (`object_merge`): object merge from `../SOLID_TIED_ARCH_IN`
- **I1** `/create_tied_arch_bridge/object_merge17` (`object_merge`): object merge from `../SOLID_TIED_ARCH_IN`
- **I1** `/create_tied_arch_bridge/object_merge18` (`object_merge`): object merge from `../SOILD_TIED_ARCH_OUT1`
- **I1** `/create_tied_arch_bridge/object_merge19` (`object_merge`): object merge from `../TRUSSED_ARCH_BOOL_REF`
- **I1** `/create_tied_arch_bridge/object_merge21` (`object_merge`): object merge from `../SOLID_TIED_ARCH_NO_CROSS_OUT1`
- **I1** `/create_tied_arch_bridge/object_merge1` (`object_merge`): object merge from `../../ROAD_IN`
- **I2** `(interface)` (`DialogScript`): 1 interface parm(s) no node references: BR_LightmapsOn
