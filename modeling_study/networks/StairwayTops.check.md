# StairwayTops — no-hand-edits check

Source: `C:/abtmp/mx/StairwayTops_3.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I2 | 1 |
| INFO | R1 | 3 |
| REVIEW | R1 | 1 |
| REVIEW | R7 | 1 |

## REVIEW (2)

- **R7** `/RoofFinalCleanUp/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/transform4` (`xform`): hand-typed transform: ty=0.10000000000000001

## INFO (4)

- **R1** `/WindowsAndDoorCleanUp/CreateDoor/transform1` (`xform`): orientation / collapse constant: sx=0 (collapse/flatten), sy=0 (collapse/flatten), sz=0 (collapse/flatten)
- **R1** `/CreateWindowWall/CreateVentedWindows/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/transform5` (`xform`): orientation / collapse constant: ry=180
- **I2** `(interface)` (`DialogScript`): 8 interface parm(s) no node references: PropTypeToolMode, vis_uvs, use_color, CM_DoorFrameColor, CM_DoorGlassColor, ConcreteStepUEMat, RoofUE_Mat, DoorPlaneUEMat
