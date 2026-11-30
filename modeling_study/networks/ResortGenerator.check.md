# ResortGenerator — no-hand-edits check

Source: `C:/abtmp/mx/ResortGenerator_3.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H3 | 1 |
| INFO | I1 | 14 |
| REVIEW | R1 | 3 |
| REVIEW | R7 | 8 |
| REVIEW | R9 | 1 |

## FAIL (1)

- **H3** `/CreateModules/Roof/create_roof_pool/selectRoofTiles` (`groupcreate`): literal component list in `basegroup` = `1 3 6`

## REVIEW (12)

- **R7** _[dead branch]_ `/DefineFootprintModules/delete1` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/DefineFootprintModules/transform6` (`xform`): hand-typed transform: sx=0, sy=0, sz=0
- **R7** _[dead branch]_ `/CreateModules/create_access_shafts/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateModules/Roof/create_clubhouse/BB_resampleWithCorner/delete6` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** `/CreateModules/Roof/create_clubhouse/RT_roof/delete9` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/subnet1/delete7` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/transform3` (`xform`): hand-typed transform: scale=0
- **R7** `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/delete9` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreateModules/GroundFloor/GF_LR/transform3` (`xform`): hand-typed transform: scale=0
- **R7** `/CreateModules/GroundFloor/GF_LR/subnet1/delete7` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateModules/GroundFloor/GF_LR/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R9** `/CreateModules/Roof/create_clubhouse/switch_ADD_UV_LAYOUT` (`switch`): `input` references `../../../../../../BD_industrial_buildings1/uv_layout`, which climbs above the asset root

## INFO (14)

- **I1** `/DefineFootprintModules/object_merge8` (`object_merge`): object merge from `../../CreateFootprint/BLD_SHAPE_OUT`
- **I1** _[dead branch]_ `/DefineFootprintModules/object_merge9` (`object_merge`): object merge from `../../RESORT_BLOCKS_IN`
- **I1** _[dead branch]_ `/DefineFootprintModules/object_merge3` (`object_merge`): object merge from `../OUT_BBOX`
- **I1** `/object_merge3` (`object_merge`): object merge from `../CreateModules/ROOF_OUT`
- **I1** `/object_merge4` (`object_merge`): object merge from `../CreateModules/MF_OUT`
- **I1** `/object_merge5` (`object_merge`): object merge from `../CreateModules/GF_OUT`
- **I1** _[dead branch]_ `/CreateModules/create_access_shafts/object_merge1` (`object_merge`): object merge from `../../GF_OUT`
- **I1** `/CreateModules/Roof/object_merge1` (`object_merge`): object merge from `../ROOF_OUT`
- **I1** `/CreateModules/Roof/create_clubhouse/object_merge2` (`object_merge`): object merge from `../../create_roof_pool/ROOF_TILES`
- **I1** `/CreateModules/Roof/object_merge2` (`object_merge`): object merge from `../CLUBHOUSE_OUT`
- **I1** `/CreateModules/MidFloor/MF_MOD_HR/object_merge1` (`object_merge`): object merge from `../../MF_MOD_OUT`
- **I1** `/CreateModules/MidFloor/MF_MOD_LR/MF_LR/object_merge9` (`object_merge`): object merge from `../../../../../FootprintOut`
- **I1** `/CreateModules/GroundFloor/GF_LR/object_merge1` (`object_merge`): object merge from `../../../../FootprintOut`
- **I1** `/CreateModules/GroundFloor/GF_HR/object_merge1` (`object_merge`): object merge from `../../GF_LR`
