# CameraPathToUE — no-hand-edits check

Source: `C:/abtmp/mx/CameraPathToUE_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 3 |
| REVIEW | R8 | 5 |

## REVIEW (5)

- **R8** _[dead branch]_ `/cameraExport/chopnet1/object1` (`object`): stored COP/CHOP data: object1.chop
- **R8** _[dead branch]_ `/cameraExport/chopnet1/vopchop1` (`vopchop`): stored COP/CHOP data: vopchop1.chop
- **R8** _[dead branch]_ `/cameraExport/chopnet1/export1` (`export`): stored COP/CHOP data: export1.chop
- **R8** _[dead branch]_ `/cameraAnim/cam1/constraints/getworldspace` (`constraintgetworldspace`): stored COP/CHOP data: getworldspace.chop
- **R8** _[dead branch]_ `/cameraAnim/cam1/constraints/path` (`constraintpath`): stored COP/CHOP data: path.chop

## INFO (3)

- **I1** _[dead branch]_ `/cameraExport/camExport/file1` (`file`): File SOP reads `defcam.bgeo`
- **I1** `/CameraCurve/object_merge2` (`object_merge`): object merge from `chsop("../../CurveInput")`
- **I1** `/cameraAnim/cam1/file1` (`file`): File SOP reads `defcam.bgeo`
