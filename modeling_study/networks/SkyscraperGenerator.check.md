# SkyscraperGenerator — no-hand-edits check

Source: `C:/abtmp/mx/SkyscraperGenerator_2.1` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 4 |
| FAIL | H3 | 2 |
| INFO | I1 | 57 |
| INFO | I2 | 1 |
| INFO | R1 | 41 |
| REVIEW | R1 | 16 |
| REVIEW | R11 | 5 |
| REVIEW | R12 | 1 |
| REVIEW | R2 | 3 |
| REVIEW | R3 | 2 |
| REVIEW | R7 | 56 |
| REVIEW | R9 | 2 |

## FAIL (6)

- **H1** _[dead branch]_ `/RN_bld_001/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/RN_bld_001/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/RN_bld_001/edit1` (`edit`): literal component list in `group` = `2-4`
- **H1** _[dead branch]_ `/RN_BLD_001/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/RN_BLD_001/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/RN_BLD_001/edit1` (`edit`): literal component list in `group` = `2-4`

## REVIEW (85)

- **R7** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/delete6` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform2` (`xform`): small literal index selection `group` = `1 2` (holds only while upstream topology is fixed)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform2` (`xform`): hand-typed transform: sx=2.9
- **R7** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform3` (`xform`): small literal index selection `group` = `1 2` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform6` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform6` (`xform`): hand-typed transform: ty=60
- **R7** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_01/ProcessBuilding/CreatCornerCurves/delete5` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R2** `/Skyscraper_01/CreateFootprint/curve1` (`curve`): hand-drawn Curve SOP coords `-1,8.74228e-08,1 -1,4.37114e-08,0 0,0,0 1.91069e-15,4.37114e-08,1 `
- **R7** `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/EndPtsLine` (`groupcreate`): small literal index selection `basegroup` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform2` (`xform`): small literal index selection `group` = `1 2` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform2` (`xform`): hand-typed transform: sx=2.9
- **R7** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform3` (`xform`): small literal index selection `group` = `1 2` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform6` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform6` (`xform`): hand-typed transform: ty=60
- **R7** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_03/ProcessBuilding/CreatCornerCurves/delete5` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_03/CreateFootprint/delete1` (`delete`): small literal index selection `group` = `2 3` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_03/CreateFootprint/delete6` (`delete`): small literal index selection `group` = `5 6` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_03/CreateFootprint/delete7` (`delete`): small literal index selection `group` = `8 9` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_03/CreateFootprint/delete8` (`delete`): small literal index selection `group` = `11 0` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_03/CreateFootprint/transform4` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_03/CreateFootprint/transform5` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_03/CreateFootprint/transform6` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_03/CreateFootprint/transform7` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_03/CreateFootprint/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_03/CreateFootprint/delete11` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_03/CreateSideSupports/EndPtsLine` (`groupcreate`): small literal index selection `basegroup` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform2` (`xform`): small literal index selection `group` = `1 2` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform2` (`xform`): hand-typed transform: sx=2.9
- **R7** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform3` (`xform`): small literal index selection `group` = `1 2` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform6` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform6` (`xform`): hand-typed transform: ty=60
- **R7** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/CreatCornerCurves/delete5` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/CreateFootprint/delete1` (`delete`): small literal index selection `group` = `2 3` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/CreateFootprint/delete6` (`delete`): small literal index selection `group` = `5 6` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/CreateFootprint/delete7` (`delete`): small literal index selection `group` = `8 9` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/CreateFootprint/delete8` (`delete`): small literal index selection `group` = `11 0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/CreateFootprint/transform4` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/CreateFootprint/transform5` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/CreateFootprint/transform6` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/CreateFootprint/transform7` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/CreateFootprint/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_04/CreateFootprint/delete11` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_04/CreateSideSupports/EndPtsLine` (`groupcreate`): small literal index selection `basegroup` = `1` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_02/CreateFootprint/delete3` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_02/CreateFootprint/delete4` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_02/CreateFootprint/delete5` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_02/CreateFootprint/delete7` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_02/CreateFootprint/delete8` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_02/CreateFootprint/delete10` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_02/CreateFootprint/delete11` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Skyscraper_02/CreateFootprint/delete12` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform2` (`xform`): small literal index selection `group` = `1 2` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform2` (`xform`): hand-typed transform: sx=2.9
- **R7** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform3` (`xform`): small literal index selection `group` = `1 2` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform6` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform6` (`xform`): hand-typed transform: ty=60
- **R7** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/CreatCornerCurves/delete5` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R3** _[dead branch]_ `/RN_bld_001/circle1` (`circle`): family `rad` part-expression, part-literal: rad[0]=100
- **R1** _[dead branch]_ `/RN_bld_001/transform1` (`xform`): hand-typed transform: ty=15
- **R1** _[dead branch]_ `/RN_bld_001/copy1` (`copyxform`): hand-typed transform: ty=5
- **R2** _[dead branch]_ `/RN_bld_001/curve1` (`curve`): hand-drawn Curve SOP coords `85,0,0 85,15,0 95,15,0 95,14,0 92.5,13,0 90,13,0 88.5,11.5,0 88,11.5,0 88,5,0 87,4,0 87,0,0 `
- **R1** _[dead branch]_ `/RN_bld_001/copy2` (`copyxform`): hand-typed transform: ry=36
- **R1** _[dead branch]_ `/RN_bld_001/transform4` (`xform`): hand-typed transform: ty=5
- **R3** _[dead branch]_ `/RN_BLD_001/circle1` (`circle`): family `rad` part-expression, part-literal: rad[0]=100
- **R1** _[dead branch]_ `/RN_BLD_001/transform1` (`xform`): hand-typed transform: ty=15
- **R1** _[dead branch]_ `/RN_BLD_001/copy1` (`copyxform`): hand-typed transform: ty=5
- **R2** _[dead branch]_ `/RN_BLD_001/curve1` (`curve`): hand-drawn Curve SOP coords `85,0,0 85,15,0 95,15,0 95,14,0 92.5,13,0 90,13,0 88.5,11.5,0 88,11.5,0 88,5,0 87,4,0 87,0,0 `
- **R1** _[dead branch]_ `/RN_BLD_001/copy2` (`copyxform`): hand-typed transform: ry=36
- **R1** _[dead branch]_ `/RN_BLD_001/transform4` (`xform`): hand-typed transform: ty=5
- **R9** _[dead branch]_ `/RN_bld_001/copy1` (`copyxform`): `ncy` references `../../../../num_mid_floors`, which climbs above the asset root
- **R9** _[dead branch]_ `/RN_BLD_001/copy1` (`copyxform`): `ncy` references `../../../../num_mid_floors`, which climbs above the asset root
- **R11** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateFlatRoof` (`subnet`): no Output node and the display flag is on `ROOF_PLANE_IN`, which feeds other nodes - the network returns it and bypasses what follows
- **R12** `/Skyscraper_01/CreateBuilding_LR/switch4` (`switch`): menu `MaterialStyle` has 3 entries but this Switch has 2 inputs
- **R11** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof` (`subnet`): no Output node and the display flag is on `ROOF_PLANE_IN`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof` (`subnet`): no Output node and the display flag is on `ROOF_PLANE_IN`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/Skyscraper_02` (`subnet`): no Output node and the display flag is on `ProcessBuilding`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof` (`subnet`): no Output node and the display flag is on `ROOF_PLANE_IN`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (99)

- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/transform3` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_MF/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/transform3` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_TF/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/transform3` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_GF/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateGuardRail/object_merge1` (`object_merge`): object merge from `../../ROOF_OUT`
- **I1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/ProcessRoof/object_merge1` (`object_merge`): object merge from `../../ROOF_OUT`
- **I1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateRoofExtrudes/object_merge1` (`object_merge`): object merge from `../../ROOF_IN`
- **I1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateFlatRoof/object_merge1` (`object_merge`): object merge from `../../ROOF_IN`
- **I1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/object_merge1` (`object_merge`): object merge from `../../ROOF_IN`
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform7` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/transform8` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **I1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/Process_Roof/CreateBarrelVault/object_merge2` (`object_merge`): object merge from `../ROOF_PLANE_IN`
- **I1** `/Skyscraper_01/ProcessBuilding/ProcessFloors/object_merge1` (`object_merge`): object merge from `../../PRE_TWIST`
- **I1** `/Skyscraper_01/ProcessBuilding/object_merge1` (`object_merge`): object merge from `../../FOOTPRINT_OUT`
- **I1** `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/object_merge1` (`object_merge`): object merge from `../../../BUILDING_OUT`
- **I1** `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/object_merge2` (`object_merge`): object merge from `../BASE_CURVE_IN`
- **I1** `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/CircleIn1` (`object_merge`): object merge from `../SWEEP_SHAPE`
- **I1** `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/CircleIn2` (`object_merge`): object merge from `../SWEEP_SHAPE`
- **I1** `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/BaseCurveIn1` (`object_merge`): object merge from `../BASE_CURVE_IN`
- **I1** `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/SupportInteriorIn` (`object_merge`): object merge from `../SUPPORT_INTERIOR`
- **I1** `/Skyscraper_01/CreateBuilding_LR/CreateSideSupports/SupportInteriorIn1` (`object_merge`): object merge from `../SWEEP_SHAPE2`
- **I1** `/Skyscraper_01/CreateBuilding_LR/BuildingInjest/object_merge2` (`object_merge`): object merge from `../../../BUILDING_OUT`
- **I1** `/Skyscraper_01/CreateBuilding_MR/Building_LR_IN` (`object_merge`): object merge from `../../Building_LR_OUT`
- **I1** `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/object_merge1` (`object_merge`): object merge from `../../ROOF_OUT`
- **I1** `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/object_merge1` (`object_merge`): object merge from `../../ROOF_OUT`
- **I1** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/object_merge1` (`object_merge`): object merge from `../../ROOF_IN`
- **I1** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/object_merge1` (`object_merge`): object merge from `../../ROOF_IN`
- **I1** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/object_merge1` (`object_merge`): object merge from `../../ROOF_IN`
- **R1** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform7` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform8` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **I1** _[dead branch]_ `/Skyscraper_03/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/object_merge2` (`object_merge`): object merge from `../ROOF_PLANE_IN`
- **I1** `/Skyscraper_03/ProcessBuilding/ProcessFloors/object_merge1` (`object_merge`): object merge from `../../PRE_TWIST`
- **I1** `/Skyscraper_03/ProcessBuilding/object_merge1` (`object_merge`): object merge from `../../FOOTPRINT_OUT`
- **R1** `/Skyscraper_03/CreateFootprint/transform1` (`xform`): orientation / collapse constant: ry=-90
- **R1** `/Skyscraper_03/CreateFootprint/transform2` (`xform`): orientation / collapse constant: ry=-180
- **R1** `/Skyscraper_03/CreateFootprint/transform3` (`xform`): orientation / collapse constant: ry=-270
- **I1** `/Skyscraper_03/CreateSideSupports/object_merge1` (`object_merge`): object merge from `../../BUILDING_OUT`
- **I1** `/Skyscraper_03/CreateSideSupports/object_merge2` (`object_merge`): object merge from `../BASE_CURVE_IN`
- **I1** `/Skyscraper_03/CreateSideSupports/CircleIn1` (`object_merge`): object merge from `../SWEEP_SHAPE`
- **I1** `/Skyscraper_03/CreateSideSupports/CircleIn2` (`object_merge`): object merge from `../SWEEP_SHAPE`
- **I1** `/Skyscraper_03/CreateSideSupports/BaseCurveIn1` (`object_merge`): object merge from `../BASE_CURVE_IN`
- **I1** `/Skyscraper_03/CreateSideSupports/SupportInteriorIn` (`object_merge`): object merge from `../SUPPORT_INTERIOR`
- **I1** `/Skyscraper_03/CreateSideSupports/SupportInteriorIn1` (`object_merge`): object merge from `../SWEEP_SHAPE2`
- **I1** `/Skyscraper_03/BuildingInjest/object_merge2` (`object_merge`): object merge from `../../BUILDING_OUT`
- **I1** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/object_merge1` (`object_merge`): object merge from `../../ROOF_OUT`
- **I1** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/object_merge1` (`object_merge`): object merge from `../../ROOF_OUT`
- **I1** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/object_merge1` (`object_merge`): object merge from `../../ROOF_IN`
- **I1** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/object_merge1` (`object_merge`): object merge from `../../ROOF_IN`
- **I1** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/object_merge1` (`object_merge`): object merge from `../../ROOF_IN`
- **R1** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform7` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform8` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **I1** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/object_merge2` (`object_merge`): object merge from `../ROOF_PLANE_IN`
- **I1** _[dead branch]_ `/Skyscraper_04/ProcessBuilding/ProcessFloors/object_merge1` (`object_merge`): object merge from `../../PRE_TWIST`
- **I1** `/Skyscraper_04/ProcessBuilding/object_merge1` (`object_merge`): object merge from `../../FOOTPRINT_OUT`
- **R1** _[dead branch]_ `/Skyscraper_04/CreateFootprint/transform1` (`xform`): orientation / collapse constant: ry=-90
- **R1** _[dead branch]_ `/Skyscraper_04/CreateFootprint/transform2` (`xform`): orientation / collapse constant: ry=-180
- **R1** _[dead branch]_ `/Skyscraper_04/CreateFootprint/transform3` (`xform`): orientation / collapse constant: ry=-270
- **I1** `/Skyscraper_04/CreateSideSupports/object_merge1` (`object_merge`): object merge from `../../BUILDING_OUT`
- **I1** `/Skyscraper_04/CreateSideSupports/object_merge2` (`object_merge`): object merge from `../BASE_CURVE_IN`
- **I1** `/Skyscraper_04/CreateSideSupports/CircleIn1` (`object_merge`): object merge from `../SWEEP_SHAPE`
- **I1** `/Skyscraper_04/CreateSideSupports/CircleIn2` (`object_merge`): object merge from `../SWEEP_SHAPE`
- **I1** `/Skyscraper_04/CreateSideSupports/BaseCurveIn1` (`object_merge`): object merge from `../BASE_CURVE_IN`
- **I1** `/Skyscraper_04/CreateSideSupports/SupportInteriorIn` (`object_merge`): object merge from `../SUPPORT_INTERIOR`
- **I1** `/Skyscraper_04/CreateSideSupports/SupportInteriorIn1` (`object_merge`): object merge from `../SWEEP_SHAPE2`
- **I1** `/Skyscraper_04/BuildingInjest/object_merge2` (`object_merge`): object merge from `../../BUILDING_OUT`
- **R1** `/Skyscraper_02/CreateFootprint/transform4` (`xform`): orientation / collapse constant: ry=90
- **R1** `/Skyscraper_02/CreateFootprint/transform7` (`xform`): orientation / collapse constant: ry=-90
- **R1** `/Skyscraper_02/CreateFootprint/transform9` (`xform`): orientation / collapse constant: ry=180
- **R1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/transform3` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessMF/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/transform3` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessTF/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/transform3` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessGF/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateGuardRail/object_merge1` (`object_merge`): object merge from `../../ROOF_OUT`
- **I1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/ProcessRoof/object_merge1` (`object_merge`): object merge from `../../ROOF_OUT`
- **I1** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateRoofExtrudes/object_merge1` (`object_merge`): object merge from `../../ROOF_IN`
- **I1** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateFlatRoof/object_merge1` (`object_merge`): object merge from `../../ROOF_IN`
- **I1** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/object_merge1` (`object_merge`): object merge from `../../ROOF_IN`
- **R1** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform7` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/transform8` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **I1** _[dead branch]_ `/Skyscraper_02/ProcessBuilding/ProcessFloors/ProcessRoof/CreateBarrelVault/object_merge2` (`object_merge`): object merge from `../ROOF_PLANE_IN`
- **I1** `/Skyscraper_02/ProcessBuilding/ProcessFloors/object_merge1` (`object_merge`): object merge from `../../PRE_TWIST`
- **I1** `/Skyscraper_02/ProcessBuilding/object_merge1` (`object_merge`): object merge from `../../FOOTPRINT_OUT`
- **I2** `(interface)` (`DialogScript`): 2 interface parm(s) no node references: AddBuildingBase, BldCornerSize
