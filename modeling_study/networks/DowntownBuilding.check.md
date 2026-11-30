# DowntownBuilding — no-hand-edits check

Source: `C:/abtmp/mx/DowntownBuilding_3.6` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 89 |
| INFO | I2 | 1 |
| INFO | R1 | 22 |
| REVIEW | R1 | 9 |
| REVIEW | R12 | 2 |
| REVIEW | R3 | 3 |
| REVIEW | R5 | 1 |
| REVIEW | R7 | 4 |

## REVIEW (19)

- **R7** `/Classical/ProcessRoofs/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R3** `/Classical/ProcessRoofs/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=3, size[1]=5
- **R3** `/Classical/ProcessRoofs/divide2` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R3** `/Classical/ProcessRoofs/divide_DefineLargeSize` (`divide`): family `size` part-expression, part-literal: size[0]=10
- **R1** _[dead branch]_ `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/transform1` (`xform`): hand-typed transform: sx=0.95, sy=0.1, sz=10
- **R1** _[dead branch]_ `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/AboveWallsDetails/transform2` (`xform`): hand-typed transform: ty=0.5
- **R1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/transform2` (`xform`): hand-typed transform: tz=0.1
- **R1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/transform2` (`xform`): hand-typed transform: tz=0.1
- **R1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/transform5` (`xform`): hand-typed transform: sy=-1
- **R1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/transform6` (`xform`): hand-typed transform: scale=0.4
- **R5** `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1` (`AB::WindowsCreateCopies::2.0`): nested HDA instance is UNLOCKED (edited in place)
- **R1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform7` (`xform`): hand-typed transform: sy=-1
- **R1** `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/transform10` (`xform`): hand-typed transform: sy=-1
- **R1** `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/transform3` (`xform`): hand-typed transform: scale=0.5
- **R7** `/SimpleModern/CreateBldBase/MF_Walls/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateBldBase/FootprintRoundCorner/delete1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateBldBase/FootprintRoundCorner/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R12** `/CreateBldBase/switch1` (`switch`): menu `BuildingShape` has 5 entries but this Switch has 3 inputs
- **R12** `/CreateBldBase/switch4` (`switch`): menu `BuildingShape` has 5 entries but this Switch has 3 inputs

## INFO (112)

- **I1** `/Classical/ProcessRoofs/object_merge1` (`object_merge`): object merge from `../../../BuildingBaseOut`
- **I1** `/Classical/ProcessRoofs/RoofIn1` (`object_merge`): object merge from `../RoofOut`
- **I1** `/Classical/ProcessRoofs/RoofIn2` (`object_merge`): object merge from `../RoofOut`
- **I1** `/Classical/ProcessRoofs/RoofParapit` (`object_merge`): object merge from `../RoofParapetOut`
- **I1** `/Classical/ProcessRoofs/RoofForProcessingIn` (`object_merge`): object merge from `../RoofForProcessingOut`
- **R1** `/Classical/ProcessRoofs/transform9` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Classical/ProcessRoofs/transform10` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Classical/ProcessRoofs/transform11` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/Classical/ProcessWalls/ProcessCorners/object_merge1` (`object_merge`): object merge from `../../BuildingBaseIn`
- **R1** `/Classical/ProcessWalls/ProcessCorners/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Classical/ProcessWalls/ProcessCorners/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/Classical/ProcessWalls/ProcessCorners/ExtrudedCornerSidesIn` (`object_merge`): object merge from `../ExtrudedCornerSidesOut`
- **I1** `/Classical/ProcessWalls/ProcessCorners/CornerFacesIn` (`object_merge`): object merge from `../CornerFacesOut`
- **I1** `/Classical/ProcessWalls/ProcessCorners/object_merge2` (`object_merge`): object merge from `../CornerFacesOut`
- **I1** `/Classical/ProcessWalls/ProcessCorners/object_merge3` (`object_merge`): object merge from `../ExtrudedCornerSidesOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/object_merge5` (`object_merge`): object merge from `../LowerWallsOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/object_merge6` (`object_merge`): object merge from `../UpperWallsOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays/object_merge1` (`object_merge`): object merge from `../../LowerWalls/SolidBayOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/SolidBays/object_merge2` (`object_merge`): object merge from `../../UpperWalls/SolidBayOut2`
- **R1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/UpperWalls/object_merge1` (`object_merge`): object merge from `../../IN`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateDoorWalls/object_merge1` (`object_merge`): object merge from `../../DoorWallsOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateWindowWalls/object_merge1` (`object_merge`): object merge from `../../WindowWallsOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/object_merge1` (`object_merge`): object merge from `../../SolidWallsOut`
- **R1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/CreateSolidWall/object_merge2` (`object_merge`): object merge from `../SolidWallAttachPts`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWallAttachPts/AttachPointsSwitches/object_merge1` (`object_merge`): object merge from `../../../CreateDoorWalls/DoorAttachPts`
- **I1** _[dead branch]_ `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupRanges/GroupedWallsIn1` (`object_merge`): object merge from `../../GroupedWallsOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessWindowWalls/object_merge4` (`object_merge`): object merge from `../../ProcessFrontWallPlanes/FrontWallWindows`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessWindowWalls/object_merge5` (`object_merge`): object merge from `../../GroupRanges/GroupRange1`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessWindowWalls/object_merge1` (`object_merge`): object merge from `../../GroupedWalls/ArcOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWalls/object_merge3` (`object_merge`): object merge from `../../ProcessFrontWallPlanes/FrontWallDoors`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessDoorWalls/object_merge1` (`object_merge`): object merge from `../../GroupRanges/GroupRange2`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessFrontWallPlanes/GroupedWallsIn2` (`object_merge`): object merge from `../../GroupedWallsOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/ProcessSolidWalls/object_merge6` (`object_merge`): object merge from `../../GroupRanges/GroupRange2`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/object_merge1` (`object_merge`): object merge from `../LowerWallsOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/object_merge2` (`object_merge`): object merge from `../DoorWallAttachPts`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/GroupedWalls/object_merge4` (`object_merge`): object merge from `../../LowerWallPlanesIn`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SolidBays/object_merge3` (`object_merge`): object merge from `../../LowerWallPlanesIn`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/LowerWalls/SeparateWalls/object_merge3` (`object_merge`): object merge from `../../../IN`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/object_merge1` (`object_merge`): object merge from `../../WallsOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/object_merge2` (`object_merge`): object merge from `../../../../../../CreateBldBase/BuildingTrimLineOut`
- **R1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/transform1` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/transform3` (`xform`): orientation / collapse constant: ry=-90
- **I1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/object_merge3` (`object_merge`): object merge from `../../../../../../BaseFromCurve/BuildingTrimLineOut`
- **R1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/transform4` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** `/Classical/ProcessWalls/ProcessWalls/GF_walls/CreateCornice/transform5` (`xform`): orientation / collapse constant: ry=-90
- **I1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/object_merge3` (`object_merge`): object merge from `../../WallsOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/object_merge1` (`object_merge`): object merge from `../../../../../CreateBldBase/BuildingTrimLineOut`
- **R1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform3` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **I1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/MiddleFloorIn1` (`object_merge`): object merge from `../MiddleFloorOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/MiddleTrimIn` (`object_merge`): object merge from `../MiddleTrimOut`
- **R1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/object_merge1` (`object_merge`): object merge from `../WinWalls`
- **R1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/transform7` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/object_merge2` (`object_merge`): object merge from `../WinPlanes`
- **I1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/object_merge5` (`object_merge`): object merge from `../WindowPlanesOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowsCreateCopies1/object_merge6` (`object_merge`): object merge from `../WindowWallsOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowBaseIn1` (`object_merge`): object merge from `../WindowBaseOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/WindowBaseIn2` (`object_merge`): object merge from `../WindowBaseOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/SolidBays/object_merge1` (`object_merge`): object merge from `../../SolidBayOut1`
- **R1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform5` (`xform`): orientation / collapse constant: ry=-90
- **I1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/object_merge4` (`object_merge`): object merge from `../../../../../BaseFromCurve/BuildingTrimLineOut`
- **R1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform6` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** `/Classical/ProcessWalls/ProcessWalls/MF_walls/transform7` (`xform`): orientation / collapse constant: ry=-90
- **I1** `/Classical/ProcessWalls/ProcessWalls/TF_top/object_merge4` (`object_merge`): object merge from `../../WallsOut`
- **I1** `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/object_merge4` (`object_merge`): object merge from `../../../../../../CreateBldBase/BuildingTrimLineOut`
- **R1** `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/transform8` (`xform`): orientation / collapse constant: ry=-90
- **I1** `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/object_merge5` (`object_merge`): object merge from `../../../../../../BaseFromCurve/BuildingTrimLineOut`
- **R1** `/Classical/ProcessWalls/ProcessWalls/TF_top/CreateCornice/transform10` (`xform`): orientation / collapse constant: ry=-90
- **R1** `/Classical/ProcessWalls/ProcessWalls/TF_top/PrepPts/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/Classical/ProcessWalls/ProcessWalls/TF_top/SolidBays3/object_merge1` (`object_merge`): object merge from `../../SolidBays`
- **I1** `/Classical/ProcessWalls/ProcessWalls/object_merge1` (`object_merge`): object merge from `../../BuildingBaseIn`
- **I1** `/Classical/ProcessWalls/object_merge1` (`object_merge`): object merge from `../../../BuildingBaseOut`
- **I1** `/Classical/object_merge1` (`object_merge`): object merge from `../WallsOut`
- **I1** `/Classical/object_merge2` (`object_merge`): object merge from `../RoofOut`
- **I1** `/Classical/object_merge3` (`object_merge`): object merge from `../RoofPtsOut`
- **I1** `/SimpleModern/ProcessCorners/object_merge1` (`object_merge`): object merge from `../../BuildingBaseOut`
- **I1** `/SimpleModern/ProcessWalls/GF_walls/object_merge1` (`object_merge`): object merge from `../../../BuildingBaseOut`
- **I1** `/SimpleModern/ProcessWalls/MF_walls/object_merge1` (`object_merge`): object merge from `../../../BuildingBaseOut`
- **I1** `/SimpleModern/ProcessWalls/MZ_walls/object_merge1` (`object_merge`): object merge from `../../../BuildingBaseOut`
- **I1** `/SimpleModern/ProcessWalls/TF_walls/object_merge1` (`object_merge`): object merge from `../../../BuildingBaseOut`
- **I1** `/SimpleModern/ProcessWalls/TP_walls/object_merge1` (`object_merge`): object merge from `../../../BuildingBaseOut`
- **I1** `/SimpleModern/ProcessFloorSlabs/object_merge1` (`object_merge`): object merge from `../../BuildingBaseOut`
- **I1** `/SimpleModern/CreateBldBase/GF_Walls/object_merge2` (`object_merge`): object merge from `../../../../CreateBldBase/BLD_FOOTPRINT_IN`
- **I1** `/SimpleModern/CreateBldBase/TF_ModBase/object_merge3` (`object_merge`): object merge from `../../../../CreateBldBase/BLD_FOOTPRINT_IN`
- **I1** `/SimpleModern/CreateBldBase/MF_Walls/object_merge4` (`object_merge`): object merge from `../../../../CreateBldBase/BLD_FOOTPRINT_IN`
- **I1** `/SimpleModern/CreateBldBase/MF_Walls/object_merge5` (`object_merge`): object merge from `../../../../CreateBldBase/BuildingTrimLineOut`
- **I1** `/SimpleModern/ProcessRoof/object_merge1` (`object_merge`): object merge from `../../BuildingBaseOut`
- **I1** `/SimpleModern/ProcessBase/object_merge1` (`object_merge`): object merge from `../../BuildingBaseOut`
- **I1** `/SimpleModern/object_merge1` (`object_merge`): object merge from `../CornersOut`
- **I1** `/SimpleModern/object_merge2` (`object_merge`): object merge from `../WallsOut`
- **I1** `/SimpleModern/object_merge3` (`object_merge`): object merge from `../FloorSlabsOut`
- **I1** `/SimpleModern/object_merge4` (`object_merge`): object merge from `../RoofsOut`
- **I1** `/SimpleModern/object_merge5` (`object_merge`): object merge from `../BaseOut`
- **I1** `/CreateBldBase/GF_ModBase/object_merge2` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** `/CreateBldBase/TF_ModBase/object_merge3` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** `/CreateBldBase/MF_ModBase/object_merge4` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** `/CreateBldBase/FootprintRoundCorner/object_merge1` (`object_merge`): object merge from `../../FootprintSquare`
- **I1** `/CreateBldBase/FootprintRoundCorner/Corner_01_IN` (`object_merge`): object merge from `../Corner_01`
- **R1** `/CreateBldBase/FootprintRoundCorner/transform10` (`xform`): orientation / collapse constant: ry=180
- **I1** `/CreateBldBase/SquareFootprintIn` (`object_merge`): object merge from `../SquareFootprintOut`
- **I1** `/CreateBldBase/SquareTrimIn` (`object_merge`): object merge from `../SquareTrimOut`
- **I1** `/CreateBldBase/LFootprintIn` (`object_merge`): object merge from `../LFootprintOut`
- **I1** `/CreateBldBase/LTrimIn` (`object_merge`): object merge from `../LTrimOut1`
- **I1** `/CreateBldBase/RoundedFootprintIn` (`object_merge`): object merge from `../RoundedFootprintOut`
- **I1** `/CreateBldBase/RoundedTrimIn` (`object_merge`): object merge from `../RoundedTrimOut`
- **I1** `/BaseFromCurve/GF_ModBase/object_merge2` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** `/BaseFromCurve/TF_ModBase/object_merge3` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** `/BaseFromCurve/MF_ModBase/object_merge4` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I2** `(interface)` (`DialogScript`): 5 interface parm(s) no node references: WinWallBaseHeight2, handle_side, RS_HandleStyle, RS_DoorStyle, bld_mod_size
