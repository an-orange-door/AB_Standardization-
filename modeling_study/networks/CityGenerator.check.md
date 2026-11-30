# CityGenerator — no-hand-edits check

Source: `C:/abtmp/mx/CityGenerator_2.5` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 55 |
| INFO | I2 | 1 |
| REVIEW | R11 | 1 |
| REVIEW | R3 | 2 |
| REVIEW | R7 | 12 |

## REVIEW (15)

- **R7** `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateRoof/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/ProcessBuildings/CreateBuildings/CreateProxies/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/delete2` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/delete5` (`delete`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/process_building_planes/delete1` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R3** `/divide2` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R3** `/divide3` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R11** `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight` (`subnet`): no Output node and the display flag is on `get_radiant`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (56)

- **I1** `/ProcessBuildings/CreateBuildings/object_merge9` (`object_merge`): object merge from `../../ProcessBuildingHeightsOut`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/object_merge3` (`object_merge`): object merge from `../../BuildingPlanesOut`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_LR/CreateBuildings/CreateRoof/object_merge1` (`object_merge`): object merge from `../../TP_MAIN_OUT`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/object_merge1` (`object_merge`): object merge from `../../BuildingPlanesOut`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_MR/CreateBuildings/CreateRoof/object_merge1` (`object_merge`): object merge from `../../TP_MAIN_OUT`
- **I1** `/ProcessBuildings/CreateBuildings/Process_LR/BuildingBaseIn3` (`object_merge`): object merge from `../../Building_LR_Out`
- **I1** `/ProcessBuildings/CreateBuildings/Process_MR/BuildingBaseIn1` (`object_merge`): object merge from `../../Building_MR_Out`
- **I1** `/ProcessBuildings/CreateBuildings/Process_HR/BuildingBaseIn2` (`object_merge`): object merge from `../../Building_HR_Out`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof/object_merge1` (`object_merge`): object merge from `../../TP_MAIN_OUT`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuildingPlanesIN_01` (`object_merge`): object merge from `../OutToLarge`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuildingPlanesIN_02` (`object_merge`): object merge from `../OutToXtraLarge`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof1/object_merge1` (`object_merge`): object merge from `../../TP_MAIN_OUT1`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge2` (`object_merge`): object merge from `../LargeBuildingsOut`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge3` (`object_merge`): object merge from `../XtraLargeBuildingsOut`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuildingPlanesIN_03` (`object_merge`): object merge from `../OutToSkyscrapers`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof2/object_merge1` (`object_merge`): object merge from `../../TP_MAIN_OUT2`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge4` (`object_merge`): object merge from `../SkyScrapersOut`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof3/object_merge1` (`object_merge`): object merge from `../../TP_MAIN_OUT3`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuildingPlanesIN_04` (`object_merge`): object merge from `../OutToMedium`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/CreateRoof4/object_merge1` (`object_merge`): object merge from `../../TP_MAIN_OUT4`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/BuildingPlanesIN_05` (`object_merge`): object merge from `../OutToSmall`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge5` (`object_merge`): object merge from `../MediumBuildigsOut`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge6` (`object_merge`): object merge from `../SmallBuildigsOut`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge9` (`object_merge`): object merge from `../../../ProcessBuildingHeightsOut`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge1` (`object_merge`): object merge from `../OutToAttributes`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge7` (`object_merge`): object merge from `../OutToAttributes`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge10` (`object_merge`): object merge from `../OutToAttributes`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge11` (`object_merge`): object merge from `../OutToAttributes`
- **I1** `/ProcessBuildings/CreateBuildings/CreateBuilding_HR/object_merge12` (`object_merge`): object merge from `../OutToAttributes`
- **I1** `/ProcessBuildings/CreateBuildings/CreateProxies/object_merge3` (`object_merge`): object merge from `../../BuildingPlanesOut`
- **I1** `/ProcessBuildings/CreateBuildings/CreateProxies/object_merge4` (`object_merge`): object merge from `../BaseCityOut`
- **I1** `/ProcessBuildings/CreateBuildings/VisualizeParts/object_merge1` (`object_merge`): object merge from `../../CreateBuilding_LR/CreateBuildings/ColorCoded_LR`
- **I1** `/ProcessBuildings/CreateBuildings/VisualizeParts/object_merge2` (`object_merge`): object merge from `../../CreateBuilding_MR/CreateBuildings/ColorCoded_MR`
- **I1** `/ProcessBuildings/CreateBuildings/VisualizeParts/object_merge3` (`object_merge`): object merge from `../../CreateBuilding_HR/LargeBuildingsOut`
- **I1** `/ProcessBuildings/CreateBuildings/VisualizeBuildingColor/object_merge1` (`object_merge`): object merge from `../../Building_LR_Out`
- **I1** `/ProcessBuildings/CreateBuildings/VisualizeBuildingColor/object_merge2` (`object_merge`): object merge from `../../Building_MR_Out`
- **I1** `/ProcessBuildings/CreateBuildings/VisualizeBuildingColor/object_merge3` (`object_merge`): object merge from `../../Building_HR_Out`
- **I1** `/ProcessBuildings/CreateBuildings/subnet1/object_merge1` (`object_merge`): object merge from `../../BuildingFinal`
- **I1** _[dead branch]_ `/ProcessBuildings/ProcessBuildingPlanes/object_merge7` (`object_merge`): object merge from `../../../PreProcessBlocksOut`
- **I1** `/ProcessBuildings/ProcessBuildingPlanes/object_merge1` (`object_merge`): object merge from `../prep_bld_planes/BLD_PLANES_OUT`
- **I1** `/ProcessBuildings/ProcessBuildingPlanes/object_merge2` (`object_merge`): object merge from `../prep_split_planes/BLACK_TO_BLD_OUT`
- **I1** `/ProcessBuildings/ProcessBuildingPlanes/object_merge3` (`object_merge`): object merge from `../prep_split_planes/GREEN_TO_BLD_OUT`
- **I1** `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/PREP_IN1` (`object_merge`): object merge from `../../../ProcessBuildingPlanesOut`
- **I1** `/ProcessBuildings/ProcessBuildingHeights/PointBasedHeight/PREP_IN2` (`object_merge`): object merge from `../../../ProcessBuildingPlanesOut`
- **I1** `/ProcessBuildings/ProcessBuildingHeights/RampBasedHeight/PREP_IN3` (`object_merge`): object merge from `../../../ProcessBuildingPlanesOut`
- **I1** `/ProcessBuildings/ProcessBuildingHeights/RadialBasedHeight/PREP_IN4` (`object_merge`): object merge from `../../../ProcessBuildingPlanesOut`
- **I1** `/ProcessBuildings/ProcessBuildingHeights/object_merge2` (`object_merge`): object merge from `../PointBasedHeightOut`
- **I1** `/ProcessBuildings/ProcessBuildingHeights/object_merge3` (`object_merge`): object merge from `../RampBasedHeightOut`
- **I1** `/ProcessBuildings/ProcessBuildingHeights/object_merge4` (`object_merge`): object merge from `../RadialBasedHeightOut`
- **I1** `/ProcessBuildings/ProcessBuildingHeights/object_merge8` (`object_merge`): object merge from `../../ProcessBuildingPlanesOut`
- **I1** _[dead branch]_ `/PreProcessBlocks/object_merge3` (`object_merge`): object merge from `../../PROCESS_BLOCK`
- **I1** _[dead branch]_ `/process_building_planes/object_merge8` (`object_merge`): object merge from `../../process_intake/BUILDING_PLANE_IN`
- **I1** _[dead branch]_ `/object_merge1` (`object_merge`): object merge from `../ProcessBuildingsOut`
- **I1** `/object_merge2` (`object_merge`): object merge from `../ProcessBuildingsOut`
- **I1** `/object_merge3` (`object_merge`): object merge from `../ProcessBuildingsOut`
- **I2** `(interface)` (`DialogScript`): 9 interface parm(s) no node references: vis_uv, turn_off_color, LG_CornerSize_HR, Gen_CornerSize, Gen_GroundFloorBelowWindows, Gen_RoofDepth, Gen_GroundFloorWindowHeight, Gen_WindowInset, Gen_DoorHeight
