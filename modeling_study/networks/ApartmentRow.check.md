# ApartmentRow — no-hand-edits check

Source: `C:/abtmp/mx/ApartmentRow_1.2` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 86 |
| INFO | I2 | 1 |
| INFO | R1 | 23 |
| REVIEW | R1 | 6 |
| REVIEW | R3 | 2 |
| REVIEW | R5 | 1 |
| REVIEW | R7 | 7 |
| REVIEW | R9 | 8 |

## REVIEW (24)

- **R5** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1` (`AB::DoorsCreateCopies::1.0`): nested HDA instance is UNLOCKED (edited in place)
- **R7** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/delete2` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/copy1` (`copyxform`): hand-typed transform: ty=-0.15, tz=0.3
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform7` (`xform`): hand-typed transform: ty=-0.15
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform8` (`xform`): hand-typed transform: tz=0.3
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform14` (`xform`): hand-typed transform: ty=0.2
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/transform2` (`xform`): hand-typed transform: ty=-0.1
- **R7** `/ProcessRoofs/CreateCornice/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R3** `/ProcessRoofs/CreateCornice/divide2` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R7** `/ProcessRoofs/CreateFlatRoof/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R3** `/ProcessRoofs/CreateFlatRoof/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=4, size[1]=2
- **R1** `/ProcessRoofs/CreateFlatRoof/transform5` (`xform`): hand-typed transform: sx=0.8, sz=0.8
- **R7** `/ProcessRoofs/CreateFlatRoof/delete4` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/ProcessRoofs/CreatePeakedRoof/transform10` (`xform`): small literal index selection `group` = `1 4` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateBldBase/FootprintRoundCorner/delete1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateBldBase/FootprintRoundCorner/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R9** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1` (`AB::DoorsCreateCopies::1.0`): `AboveWindowHeight` references node `/ProcessWalls/ProcessWalls/EntryLevelWalls/MD_WindowsCreateCopies1`, which does not exist - evaluates to 0
- **R9** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/knife1` (`knife`): `origin` references node `/ProcessWalls/ProcessWalls/EntryLevelWalls/MD_WindowsCreateCopies1`, which does not exist - evaluates to 0
- **R9** _[dead branch]_ `/ProcessWalls/ProcessWalls/MidFloorWalls/transform2` (`xform`): `t` references node `/ProcessWalls/ProcessWalls/MidFloorWalls/FancyCurves1`, which does not exist - evaluates to 0
- **R9** `/ProcessWalls/ProcessWalls/MidFloorWalls/transform4` (`xform`): `t` references node `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowsCreateCopies1`, which does not exist - evaluates to 0
- **R9** `/ProcessWalls/ProcessWalls/MidFloorWalls/transform5` (`xform`): `t` references node `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowsCreateCopies1`, which does not exist - evaluates to 0
- **R9** _[dead branch]_ `/ProcessWalls/ProcessWalls/MezzanineWalls/transform2` (`xform`): `t` references node `/ProcessWalls/ProcessWalls/MezzanineWalls/FancyCurves1`, which does not exist - evaluates to 0
- **R9** `/ProcessRoofs/CreateCornice/FancyCurves2` (`AB::FancyCurves::2.0`): `LowerFaceDepth` references `../../../../ProcessCorners/polyextrude2/dist`, which climbs above the asset root
- **R9** _[dead branch]_ `/BaseFromCurve/resample1` (`resample`): `length` references `../../../ApartmentRow1/base_mod_size`, which climbs above the asset root

## INFO (110)

- **I1** `/ProcessWalls/ProcessCorners/object_merge1` (`object_merge`): object merge from `../../BuildingBaseIn`
- **R1** `/ProcessWalls/ProcessCorners/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/ProcessWalls/ProcessCorners/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/ProcessWalls/ProcessCorners/ExtrudedCornerSidesIn` (`object_merge`): object merge from `../ExtrudedCornerSidesOut`
- **I1** `/ProcessWalls/ProcessCorners/CornerFacesIn` (`object_merge`): object merge from `../CornerFacesOut`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/object_merge1` (`object_merge`): object merge from `../../WallsOut`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/object_merge1` (`object_merge`): object merge from `../../DoorWallsOut`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/object_merge1` (`object_merge`): object merge from `../DoorWalls`
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/transform5` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/CreateWindowWallDivs/transform6` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/transform7` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/object_merge2` (`object_merge`): object merge from `../DoorPlanes1`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/object_merge5` (`object_merge`): object merge from `../DoorPlanesOut`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/object_merge6` (`object_merge`): object merge from `../WindowWallsOut`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/object_merge3` (`object_merge`): object merge from `../DoorWalls`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/object_merge8` (`object_merge`): object merge from `../DoorPlanes`
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/DoorsCreateCopies1/transform8` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/CreateDoorWalls/CeateSteps/object_merge1` (`object_merge`): object merge from `../PlatformOut`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/ProcessDoorWallAttatchPts/AttatchPointsSwitches/object_merge1` (`object_merge`): object merge from `../../../CreateDoorWalls/DoorsCreateCopies1/AttatchPointsOut`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/WindowBaseIn3` (`object_merge`): object merge from `../EntryLevelWindowWalls`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/WindowBaseIn4` (`object_merge`): object merge from `../EntryLevelWindowWalls`
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/transform6` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/object_merge2` (`object_merge`): object merge from `../EntryLevelFrontWalls`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/object_merge3` (`object_merge`): object merge from `../WindowWallsOut`
- **R1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/object_merge4` (`object_merge`): object merge from `../EntryLevelSolidWalls`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelFrontIn` (`object_merge`): object merge from `../EntryLevelFrontOut`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelSidesIn` (`object_merge`): object merge from `../EntryLevelSidesOut`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelSidesBayIn1` (`object_merge`): object merge from `../EntryLevelSidesBayOut1`
- **I1** `/ProcessWalls/ProcessWalls/EntryLevelWalls/EntryLevelSidesIn1` (`object_merge`): object merge from `../EntryLevelBack`
- **I1** `/ProcessWalls/ProcessWalls/MidFloorWalls/object_merge3` (`object_merge`): object merge from `../../WallsOut`
- **I1** _[dead branch]_ `/ProcessWalls/ProcessWalls/MidFloorWalls/object_merge1` (`object_merge`): object merge from `../../../../CreateBldBase/BuidlingTrimLineOut`
- **R1** _[dead branch]_ `/ProcessWalls/ProcessWalls/MidFloorWalls/transform3` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **I1** `/ProcessWalls/ProcessWalls/MidFloorWalls/MiddleFloorFront_IN` (`object_merge`): object merge from `../MiddleFloorFront_OUT`
- **I1** `/ProcessWalls/ProcessWalls/MidFloorWalls/MiddleFloorSides_IN` (`object_merge`): object merge from `../MiddleFloorSides_OUT`
- **I1** `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowBaseIn1` (`object_merge`): object merge from `../MidFloorFrontBaseOut`
- **I1** `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowBaseIn2` (`object_merge`): object merge from `../MidFloorFrontBaseOut`
- **I1** `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowBaseIn3` (`object_merge`): object merge from `../MidFloorSidesBaseOut`
- **I1** `/ProcessWalls/ProcessWalls/MidFloorWalls/WindowBaseIn4` (`object_merge`): object merge from `../MidFloorSidesBaseOut`
- **I1** `/ProcessWalls/ProcessWalls/MidFloorWalls/object_merge4` (`object_merge`): object merge from `../MidFloorBackWalls`
- **I1** `/ProcessWalls/ProcessWalls/TopFloorWalls/object_merge4` (`object_merge`): object merge from `../../WallsOut`
- **R1** `/ProcessWalls/ProcessWalls/TopFloorWalls/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorSidesIn1` (`object_merge`): object merge from `../TopFloorSidesOut`
- **I1** `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorSidesIn2` (`object_merge`): object merge from `../TopFloorSidesOut`
- **R1** `/ProcessWalls/ProcessWalls/TopFloorWalls/transform6` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorFrontIn1` (`object_merge`): object merge from `../TopFloorFrontOut`
- **I1** `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorSideWallsIn` (`object_merge`): object merge from `../TopFloorSideWallsOut`
- **I1** `/ProcessWalls/ProcessWalls/TopFloorWalls/TopFloorFrontWallIn` (`object_merge`): object merge from `../TopFloorFrontWallOut`
- **I1** `/ProcessWalls/ProcessWalls/TopFloorWalls/object_merge1` (`object_merge`): object merge from `../TopFloorBackWalls`
- **I1** `/ProcessWalls/ProcessWalls/LowerWalls/object_merge1` (`object_merge`): object merge from `../../WallsOut`
- **I1** `/ProcessWalls/ProcessWalls/MezzanineWalls/object_merge3` (`object_merge`): object merge from `../../WallsOut`
- **I1** _[dead branch]_ `/ProcessWalls/ProcessWalls/MezzanineWalls/object_merge1` (`object_merge`): object merge from `../../../../CreateBldBase/BuidlingTrimLineOut`
- **R1** _[dead branch]_ `/ProcessWalls/ProcessWalls/MezzanineWalls/transform3` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **I1** `/ProcessWalls/ProcessWalls/MezzanineWalls/MiddleFloorIn1` (`object_merge`): object merge from `../MiddleFloorOut`
- **R1** `/ProcessWalls/ProcessWalls/MezzanineWalls/transform1` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/ProcessWalls/ProcessWalls/MezzanineWalls/WindowBaseIn1` (`object_merge`): object merge from `../WindowBaseOut`
- **I1** `/ProcessWalls/ProcessWalls/MezzanineWalls/WindowBaseIn2` (`object_merge`): object merge from `../WindowBaseOut`
- **I1** `/ProcessWalls/ProcessWalls/MezzanineWalls/WindowBaseIn3` (`object_merge`): object merge from `../WindowBaseSidesOut`
- **I1** `/ProcessWalls/ProcessWalls/MezzanineWalls/WindowBaseIn4` (`object_merge`): object merge from `../WindowBaseSidesOut`
- **R1** `/ProcessWalls/ProcessWalls/MezzanineWalls/transform6` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/ProcessWalls/ProcessWalls/MezzanineWalls/MiddleFloorIn2` (`object_merge`): object merge from `../MiddleFloorOut1`
- **I1** `/ProcessWalls/ProcessWalls/MezzanineWalls/object_merge4` (`object_merge`): object merge from `../MezzanineBackWalls`
- **I1** `/ProcessWalls/ProcessWalls/TopWalls/object_merge4` (`object_merge`): object merge from `../../WallsOut`
- **I1** `/ProcessWalls/ProcessWalls/CreateBaseWalls/object_merge1` (`object_merge`): object merge from `../../../BuildingBaseIn`
- **I1** `/ProcessWalls/object_merge1` (`object_merge`): object merge from `../../BuildingBaseOut`
- **I1** `/ProcessRoofs/CreateCornice/object_merge3` (`object_merge`): object merge from `../../CreatePeakedRoof/convert2`
- **I1** `/ProcessRoofs/CreateCornice/object_merge4` (`object_merge`): object merge from `../../CreatePeakedRoof/RoofPlaneIn`
- **I1** `/ProcessRoofs/CreateFlatRoof/object_merge1` (`object_merge`): object merge from `../../../BuildingBaseOut`
- **R1** `/ProcessRoofs/CreateFlatRoof/transform2` (`xform`): orientation / collapse constant: rx=90
- **I1** `/ProcessRoofs/CreateFlatRoof/RoofIn1` (`object_merge`): object merge from `../RoofOut`
- **I1** `/ProcessRoofs/CreateFlatRoof/RoofIn2` (`object_merge`): object merge from `../RoofOut`
- **I1** `/ProcessRoofs/CreateFlatRoof/RoofParapit` (`object_merge`): object merge from `../RoofParapitOut`
- **R1** `/ProcessRoofs/CreateFlatRoof/transform3` (`xform`): orientation / collapse constant: rx=90
- **R1** `/ProcessRoofs/CreateFlatRoof/transform4` (`xform`): orientation / collapse constant: rx=90
- **R1** `/ProcessRoofs/CreateFlatRoof/transform6` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/ProcessRoofs/CreateFlatRoof/transform7` (`xform`): orientation / collapse constant: rx=90, rz=90
- **I1** `/ProcessRoofs/CreatePeakedRoof/object_merge2` (`object_merge`): object merge from `../../CreateFlatRoof/RoofPlaneOut`
- **I1** `/CreateBldBase/GroundFloor_ModBase/object_merge2` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** `/CreateBldBase/TopFloor_ModBase/object_merge3` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** `/CreateBldBase/TopFloor_ModBase/object_merge1` (`object_merge`): object merge from `../../MidFloorBaseOut`
- **I1** `/CreateBldBase/MidFloor_ModBase/object_merge4` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** _[dead branch]_ `/CreateBldBase/SquareFootprintIn` (`object_merge`): object merge from `../SquareFootprintOut`
- **I1** _[dead branch]_ `/CreateBldBase/SquareTrimIn` (`object_merge`): object merge from `../SquareTrimOut`
- **I1** `/CreateBldBase/LowerFloor_ModBase/object_merge2` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** `/CreateBldBase/Mezzanine_ModBase/object_merge2` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** `/CreateBldBase/Top_ModBase/object_merge3` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** `/CreateBldBase/Top_ModBase/object_merge1` (`object_merge`): object merge from `../../TopFloorBaseOut`
- **I1** _[dead branch]_ `/CreateBldBase/FootprintRoundCorner/object_merge1` (`object_merge`): object merge from `../../FootprintSquare1`
- **I1** _[dead branch]_ `/CreateBldBase/FootprintRoundCorner/Corner_01_IN` (`object_merge`): object merge from `../Corner_01`
- **R1** _[dead branch]_ `/CreateBldBase/FootprintRoundCorner/transform10` (`xform`): orientation / collapse constant: ry=180
- **I1** `/CreateBldBase/SquareFootprintIn1` (`object_merge`): object merge from `../SquareFootprintOut1`
- **I1** _[dead branch]_ `/CreateBldBase/SquareTrimIn1` (`object_merge`): object merge from `../SquareTrimOut1`
- **I1** _[dead branch]_ `/CreateBldBase/LFootprintIn` (`object_merge`): object merge from `../LFootprintOut`
- **I1** _[dead branch]_ `/CreateBldBase/LTrimIn` (`object_merge`): object merge from `../LTrimOut1`
- **I1** _[dead branch]_ `/CreateBldBase/RoundedFootprintIn` (`object_merge`): object merge from `../RoundedFootprintOut`
- **I1** _[dead branch]_ `/CreateBldBase/RoundedTrimIn` (`object_merge`): object merge from `../RoundedTrimOut`
- **I1** `/object_merge1` (`object_merge`): object merge from `../WallsOut`
- **I1** `/object_merge2` (`object_merge`): object merge from `../RoofOut`
- **I1** _[dead branch]_ `/BaseFromCurve/GroundFloor_ModBase/object_merge2` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** _[dead branch]_ `/BaseFromCurve/TopFloor_ModBase/object_merge3` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** _[dead branch]_ `/BaseFromCurve/TopFloor_ModBase/object_merge1` (`object_merge`): object merge from `../../MidFloorBaseOut`
- **I1** _[dead branch]_ `/BaseFromCurve/MidFloor_ModBase/object_merge4` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** _[dead branch]_ `/BaseFromCurve/LowerFloor_ModBase/object_merge2` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** _[dead branch]_ `/BaseFromCurve/Mezzanine_ModBase/object_merge2` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** _[dead branch]_ `/BaseFromCurve/Top_ModBase/object_merge3` (`object_merge`): object merge from `../../BLD_FOOTPRINT_IN`
- **I1** _[dead branch]_ `/BaseFromCurve/Top_ModBase/object_merge1` (`object_merge`): object merge from `../../TopFloorBaseOut`
- **I2** `(interface)` (`DialogScript`): 3 interface parm(s) no node references: LightmapsOn, vis_uv, bld_mod_size
