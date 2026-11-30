# RoadTerrainGenerator — no-hand-edits check

Source: `C:/abtmp/mx/RoadTerrainGenerator_2.9` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 4 |
| FAIL | H3 | 1 |
| FAIL | H5 | 2 |
| INFO | I1 | 57 |
| INFO | R1 | 4 |
| REVIEW | R1 | 7 |
| REVIEW | R11 | 3 |
| REVIEW | R14 | 1 |
| REVIEW | R2 | 1 |
| REVIEW | R7 | 16 |

## FAIL (7)

- **H5** `/CreateUtilityPoles/create_utility_pole_instances/UtilityPoleKaker1` (`AOD::MOD::UtilityPoleKaker::2.5`): non-AB namespaced type (AOD)
- **H1** `/CreatePostPart/subnet1/edit1` (`edit`): hand-edit node type
- **H1** `/CreatePostPart/subnet1/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/CreatePostPart/polybevel1` (`polybevel::3.0`): literal component list in `group` = `p5-1 p6-2 p0-4 p7-3 p1-0 p2-1 p3-2 p0-3 p4-5-8 p4-9 p6-7 p11-10 p11-7 p12-11 p9-8 p12-9 p13-12 p6-10 p13-8 p10-13`
- **H1** `/CreateGuardRailCurve/edit1` (`edit`): hand-edit node type
- **H1** `/CreateGuardRailCurve/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H5** `/SideRailsCurves/connect_and_partition1` (`AOD::connect_and_partition::1.0`): non-AB namespaced type (AOD)

## REVIEW (28)

- **R1** `/CreateGuardRails/transform12` (`xform`): hand-typed transform: sx=-1
- **R7** _[dead branch]_ `/StreetCurves/delete1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/StreetCurves/delete2` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/StreetCurves/transform1` (`xform`): hand-typed transform: ty=1
- **R14** _[dead branch]_ `/CreateRoad/rop_fbx1` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/fbx/desert/FAB_desert_road_temp_v003.fbx`
- **R7** `/CreateRoad/create_bridge1/subnet1/left_bridge_curve1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateRoad/create_bridge1/subnet1/right_bridge_curve1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateRoad/create_bridge1/subnet1/left_bottom_railing` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateRoad/create_bridge1/subnet1/right_bottom_railing` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/CreateRoad/create_bridge1/subnet1/xform_SUPPORT_HEIGHT` (`xform`): hand-typed transform: ty=-5
- **R1** `/CreateRoad/create_bridge1/create_vert_supports/wire_to_height` (`xform`): hand-typed transform: ty=50
- **R1** `/CreateRoad/create_bridge1/create_vert_supports/wire_droop_height` (`xform`): hand-typed transform: ty=-90
- **R7** `/CreateRoad/create_bridge1/create_vert_supports/left_wire` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateRoad/create_bridge1/create_vert_supports/right_wire` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateRoad/create_bridge1/create_vert_supports/left_bridge_curve` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateRoad/create_bridge1/create_vert_supports/right_bridge_curve` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/curveAnalysis/transform1` (`xform`): hand-typed transform: ty=100
- **R7** `/CreateUtilityPoles/create_utility_pole_instances/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateUtilityPoles/create_wires/transform1` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreatePostPart/subnet1/polyextrude1` (`polyextrude::2.0`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** `/CreatePostPart/subnet1/polyextrude2` (`polyextrude::2.0`): small literal index selection `group` = `7` (holds only while upstream topology is fixed)
- **R7** `/CreatePostPart/subnet1/edit1` (`edit`): small literal index selection `group` = `11` (holds only while upstream topology is fixed)
- **R2** `/CreateGuardRailCurve/curve1` (`curve`): hand-drawn Curve SOP coords `0.7,0,0 1,0,0 1,-0.3,0 1,-0.6,0 0.7,-0.8,0 0.7,-1.1,0 0.7,-1.4,0 1,-1.7,0 1,-2,0 1,-2.3,0 0.7,-2.6,0 0.7,-2.9,0 0.7,-3.3`
- **R7** `/CreateGuardRailCurve/edit1` (`edit`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreateGuardRailCurve/transform4` (`xform`): hand-typed transform: ty=-0.13, scale=0.14000000000000001
- **R11** `/CreateGuardRails/siderail0` (`subnet`): no Output node and the display flag is on `delete4`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/CreateSidePosts/subnet17` (`subnet`): no Output node and the display flag is on `attribwrangle1`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/CreatePostPart` (`subnet`): no Output node and the display flag is on `subnet1`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (61)

- **I1** `/CreateGuardRails/siderail0/object_merge1` (`object_merge`): object merge from `../../../SideRailsCurves/OUT`
- **I1** `/CreateGuardRails/siderail1/object_merge1` (`object_merge`): object merge from `../../../SideRailsCurves/OUT`
- **I1** `/CreateGuardRails/siderail2/object_merge1` (`object_merge`): object merge from `../../../SideRailsCurves/OUT`
- **I1** `/CreateGuardRails/siderail3/object_merge1` (`object_merge`): object merge from `../../../SideRailsCurves/OUT`
- **I1** `/CreateGuardRails/object_merge5` (`object_merge`): object merge from `../../GuardRailCurveOut`
- **I1** `/CreateGuardRails/object_merge6` (`object_merge`): object merge from `../../GuardRailCurveOut`
- **I1** `/CreateGuardRails/object_merge8` (`object_merge`): object merge from `../../GuardRailCurveOut`
- **I1** `/CreateGuardRails/object_merge9` (`object_merge`): object merge from `../../GuardRailCurveOut`
- **I1** `/CreateGuardRails/object_merge12` (`object_merge`): object merge from `../SIDE_CURVE_01`
- **I1** `/CreateGuardRails/object_merge13` (`object_merge`): object merge from `../SIDE_CURVE_02`
- **I1** `/CreateGuardRails/object_merge14` (`object_merge`): object merge from `../SIDE_CURVE_03`
- **I1** `/CreateGuardRails/object_merge15` (`object_merge`): object merge from `../SIDE_CURVE_04`
- **I1** `/CreateGuardRails/object_merge24` (`object_merge`): object merge from `../SIDE_RAIL_01`
- **I1** `/CreateGuardRails/object_merge25` (`object_merge`): object merge from `../SIDE_RAIL_02`
- **I1** `/CreateGuardRails/object_merge26` (`object_merge`): object merge from `../SIDE_RAIL_03`
- **I1** `/CreateGuardRails/object_merge27` (`object_merge`): object merge from `../SIDE_RAIL_04`
- **I1** _[dead branch]_ `/CreateSidePosts/subnet17/object_merge32` (`object_merge`): object merge from `../../../RoadOut`
- **I1** `/CreateSidePosts/object_merge2` (`object_merge`): object merge from `../../SidePostPartOut`
- **I1** `/CreateSidePosts/object_merge3` (`object_merge`): object merge from `../../SidePostPartOut`
- **I1** `/CreateSidePosts/object_merge4` (`object_merge`): object merge from `../../SidePostPartOut`
- **I1** `/CreateSidePosts/object_merge7` (`object_merge`): object merge from `../../SidePostPartOut`
- **I1** `/CreateSidePosts/object_merge16` (`object_merge`): object merge from `../../CreateGuardRails/SIDE_RAIL_01`
- **I1** `/CreateSidePosts/object_merge17` (`object_merge`): object merge from `../SUPPORT_CURVE_OUT_01`
- **R1** `/CreateSidePosts/transform6` (`xform`): orientation / collapse constant: ry=180
- **I1** `/CreateSidePosts/object_merge18` (`object_merge`): object merge from `../../CreateGuardRails/SIDE_RAIL_02`
- **I1** `/CreateSidePosts/object_merge19` (`object_merge`): object merge from `../SUPPORT_CURVE_OUT_02`
- **I1** `/CreateSidePosts/object_merge20` (`object_merge`): object merge from `../../CreateGuardRails/SIDE_RAIL_03`
- **I1** `/CreateSidePosts/object_merge21` (`object_merge`): object merge from `../SUPPORT_CURVE_OUT_03`
- **I1** `/CreateSidePosts/object_merge22` (`object_merge`): object merge from `../../CreateGuardRails/SIDE_RAIL_04`
- **I1** `/CreateSidePosts/object_merge23` (`object_merge`): object merge from `../SUPPORT_CURVE_OUT_04`
- **I1** `/CreateSidePosts/object_merge28` (`object_merge`): object merge from `../RAIL_SUPPORT_01`
- **I1** `/CreateSidePosts/object_merge29` (`object_merge`): object merge from `../RAIL_SUPPORT_02`
- **I1** `/CreateSidePosts/object_merge30` (`object_merge`): object merge from `../RAIL_SUPPORT_03`
- **I1** `/CreateSidePosts/object_merge31` (`object_merge`): object merge from `../RAIL_SUPPORT_04`
- **R1** `/CreateSidePosts/transform9` (`xform`): orientation / collapse constant: ry=180
- **I1** `/StreetCurves/object_merge1` (`object_merge`): object merge from `../../CreateRoad/OUT_NURBS_ROAD`
- **I1** `/CreateRoad/object_merge1` (`object_merge`): object merge from `../../MASTER_CURVE`
- **I1** `/CreateRoad/object_merge2` (`object_merge`): object merge from `../ROAD_PROJECT_OUT1`
- **I1** `/CreateRoad/create_bridge1/object_merge6` (`object_merge`): object merge from `../ROAD_IN`
- **I1** `/CreateRoad/create_bridge1/object_merge8` (`object_merge`): object merge from `../create_vert_supports/MAIN_SUPPORT_CABLES_OUT`
- **I1** _[dead branch]_ `/CreateRoad/create_bridge1/object_merge9` (`object_merge`): object merge from `../create_vert_supports/BRIDGE_TOWER_OUT`
- **I1** `/CreateRoad/create_bridge1/object_merge10` (`object_merge`): object merge from `../create_vert_supports/BRIDGE_VERTICAL_WIRES_OUT`
- **I1** `/CreateRoad/create_bridge1/object_merge11` (`object_merge`): object merge from `../RAILING_OUT`
- **I1** `/CreateRoad/create_bridge1/subnet1/object_merge1` (`object_merge`): object merge from `../BR_LOWER_SUPPORTS_L`
- **I1** `/CreateRoad/create_bridge1/subnet1/object_merge2` (`object_merge`): object merge from `../BR_LOWER_SUPPORTS_R`
- **I1** _[dead branch]_ `/CreateRoad/create_bridge1/object_merge1` (`object_merge`): object merge from `../ROAD_IN`
- **I1** `/curveAnalysis/object_merge4` (`object_merge`): object merge from `../../RoadCurveIn`
- **I1** `/curveAnalysis/object_merge5` (`object_merge`): object merge from `../../TerrainIn`
- **I1** `/curveAnalysis/object_merge6` (`object_merge`): object merge from `../../TerrainIn`
- **I1** `/CreateUtilityPoles/create_utility_pole_instances/object_merge4` (`object_merge`): object merge from `../../../CreateRoad/OUT_EDGE_CURVES`
- **R1** `/CreateUtilityPoles/create_utility_pole_instances/transform2` (`xform`): orientation / collapse constant: rx=90
- **I1** `/CreateUtilityPoles/create_wires/object_merge5` (`object_merge`): object merge from `../../UT_POLE_IN`
- **I1** `/CreateUtilityPoles/create_wires/number_of_instances` (`object_merge`): object merge from `../../create_utility_pole_instances/add1`
- **I1** `/CreateUtilityPoles/final_geo/object_merge1` (`object_merge`): object merge from `../../UT_POLE_IN`
- **I1** `/CreateUtilityPoles/final_geo/object_merge2` (`object_merge`): object merge from `../../OUT_WIRES`
- **I1** `/object_merge1` (`object_merge`): object merge from `../RoadOut`
- **I1** `/object_merge2` (`object_merge`): object merge from `../GuardRailsOut`
- **I1** `/object_merge3` (`object_merge`): object merge from `../SidePostsOut`
- **R1** `/CreatePostPart/subnet1/transform2` (`xform`): orientation / collapse constant: ry=90
- **I1** `/SideRailsCurves/object_merge3` (`object_merge`): object merge from `../../StreetCurves/OUTER_LINE_OUT`
- **I1** `/object_merge4` (`object_merge`): object merge from `../UtilityPolesOut`
