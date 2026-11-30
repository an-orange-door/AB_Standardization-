# FuturisticBuildings — no-hand-edits check

Source: `C:/abtmp/mx/FuturisticBuildings_2.2` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 2 |
| FAIL | H2 | 1 |
| FAIL | H3 | 6 |
| INFO | I1 | 17 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 7 |
| REVIEW | R11 | 1 |
| REVIEW | R14 | 2 |
| REVIEW | R3 | 1 |
| REVIEW | R6 | 1 |
| REVIEW | R7 | 6 |

## FAIL (9)

- **H1** _[dead branch]_ `/WallMod_003/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/WallMod_003/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/WallMod_003/edit1` (`edit`): literal component list in `group` = `0-599 677-704`
- **H3** _[dead branch]_ `/WallMod_003/group1` (`groupcreate`): literal component list in `basegroup` = `556-557 568 123 574-577 571-573 569-570 125 558-567 124 136 535-541`
- **H3** _[dead branch]_ `/WallMod_003/group2` (`groupcreate`): literal component list in `basegroup` = `371-372 443 452 368-370 416-417`
- **H3** _[dead branch]_ `/WallMod_003/group3` (`groupcreate`): literal component list in `basegroup` = `312-315 335 310-311 334`
- **H3** _[dead branch]_ `/WallMod_003/group4` (`groupcreate`): literal component list in `basegroup` = `60-65 72-73 10`
- **H3** _[dead branch]_ `/WallMod_003/EdgeConn` (`groupcreate`): literal component list in `basegroup` = `p619-605-660-661-662-663-659-657-658-656-654-655-628 p641-628 p620-606-674-673 p672-705-706-673 p669-670-671-672 p668-675-676-669 p640-664-665-666-667-668 p640-653`
- **H2** _[dead branch]_ `/WallMod_003/stash1` (`stash`): stash SOP (stored geometry)

## REVIEW (18)

- **R1** `/FT_Style_02/transform3` (`xform`): hand-typed transform: ty=-20
- **R7** _[dead branch]_ `/FT_Style_02/delete19` (`delete`): small literal index selection `group` = `4` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/FT_Style_02/transform6` (`xform`): hand-typed transform: scale=1.25
- **R1** `/FT_Style_02/transform7` (`xform`): hand-typed transform: scale=10
- **R7** _[dead branch]_ `/FT_Style_01/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/FT_Style_01/delete5` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/FT_Style_01/CreepShape/fit_to_xy_01_domain` (`xform`): hand-typed transform: tx=0.5, ty=0.5
- **R7** _[dead branch]_ `/FT_Style_01/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/FT_Style_01/transform3` (`xform`): hand-typed transform: sy=0.89, scale=1.1
- **R1** _[dead branch]_ `/FT_Style_01/rev` (`xform`): hand-typed transform: sx=2, sz=2
- **R1** _[dead branch]_ `/FT_Style_01/transform5` (`xform`): hand-typed transform: sy=1.05
- **R3** _[dead branch]_ `/FT_Style_01/CreateBuilding_01/Building_002/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R7** _[dead branch]_ `/FT_Style_01/CreateBuilding_01/Building_002/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/FT_Style_01/CreateBuilding_01/Building_001/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R14** _[dead branch]_ `/WallMod_003/file1` (`file`): $JOB path in `file`: `$JOB/bgeo/SC_Bld_tile_001.bgeo.sc`
- **R6** _[dead branch]_ `/WallMod_003/file1` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R14** _[dead branch]_ `/WallMod_003/SC_BldTile_001` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/fbx/buildingTiles/$OS/$OS.fbx`
- **R11** _[dead branch]_ `/WallMod_003` (`subnet`): no Output node and the display flag is on `OUT`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (19)

- **I1** `/FT_Style_02/object_merge3` (`object_merge`): object merge from `../OutWallsPrep`
- **I1** `/FT_Style_02/object_merge4` (`object_merge`): object merge from `../OutToRoofs`
- **I1** `/FT_Style_02/object_merge5` (`object_merge`): object merge from `../MainWallsOut`
- **I1** `/FT_Style_02/object_merge6` (`object_merge`): object merge from `../WallsCornersOut`
- **I1** _[dead branch]_ `/FT_Style_02/object_merge1` (`object_merge`): object merge from `../SWalkIn`
- **I1** _[dead branch]_ `/FT_Style_02/object_merge8` (`object_merge`): object merge from `../OutWallsPrep1`
- **I1** `/FT_Style_02/BaseIn1` (`object_merge`): object merge from `../BaseOut`
- **I1** `/FT_Style_02/BaseIn2` (`object_merge`): object merge from `../BaseOut`
- **I1** `/FT_Style_02/object_merge9` (`object_merge`): object merge from `../OutRoofs`
- **I1** _[dead branch]_ `/FT_Style_01/CreepShape/object_merge4` (`object_merge`): object merge from `../../CreateBuilding_01/Building_001/skin7`
- **I1** _[dead branch]_ `/FT_Style_01/object_merge3` (`object_merge`): object merge from `../BuildingBaseOut`
- **I1** _[dead branch]_ `/FT_Style_01/object_merge4` (`object_merge`): object merge from `../BuildingBaseOut`
- **I1** _[dead branch]_ `/FT_Style_01/CreateBuilding_01/Building_002/object_merge1` (`object_merge`): object merge from `../../Building_001/BuildingMainOut`
- **I1** `/FT_Style_01/CreateBuilding_01/Building_001/object_merge6` (`object_merge`): object merge from `../../../BuildingBaseOut`
- **I1** `/object_merge2` (`object_merge`): object merge from `../OutFT_Style_02`
- **I1** `/object_merge3` (`object_merge`): object merge from `../OutFT_Style_01`
- **I1** _[dead branch]_ `/WallMod_003/file1` (`file`): File SOP reads `$JOB/bgeo/SC_Bld_tile_001.bgeo.sc`
- **R1** _[dead branch]_ `/WallMod_003/transform6` (`xform`): orientation / collapse constant: ry=-90
- **I2** `(interface)` (`DialogScript`): 1 interface parm(s) no node references: RoofModuleSize
