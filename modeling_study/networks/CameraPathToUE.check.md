# CameraPathToUE — no-hand-edits check

Source: `C:/abtmp/mx/CameraPathToUE_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 3 |
| INFO | I2 | 1 |
| REVIEW | R11 | 1 |
| REVIEW | R6 | 3 |
| REVIEW | R8 | 5 |

## REVIEW (9)

- **R6** _[dead branch]_ `/cameraExport/camExport/file1` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R8** _[dead branch]_ `/cameraExport/chopnet1/object1` (`object`): stored COP/CHOP data: object1.chop
- **R8** _[dead branch]_ `/cameraExport/chopnet1/vopchop1` (`vopchop`): stored COP/CHOP data: vopchop1.chop
- **R8** _[dead branch]_ `/cameraExport/chopnet1/export1` (`export`): stored COP/CHOP data: export1.chop
- **R6** `/cameraAnim/cam1/file1` (`file`): time-dependent expression in `index`: `$FF-ch("f1")`
- **R8** _[dead branch]_ `/cameraAnim/cam1/constraints/getworldspace` (`constraintgetworldspace`): stored COP/CHOP data: getworldspace.chop
- **R8** _[dead branch]_ `/cameraAnim/cam1/constraints/path` (`constraintpath`): stored COP/CHOP data: path.chop
- **R6** _[dead branch]_ `/cameraAnim/cam1/constraints/path` (`constraintpath`): time-dependent expression in `pos`: `$FF/$RFEND`
- **R11** `/cameraAnim` (`subnet`): no Output node and the display flag is on `cam1`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (4)

- **I1** _[dead branch]_ `/cameraExport/camExport/file1` (`file`): File SOP reads `defcam.bgeo`
- **I1** `/CameraCurve/object_merge2` (`object_merge`): object merge from `chsop("../../CurveInput")`
- **I1** `/cameraAnim/cam1/file1` (`file`): File SOP reads `defcam.bgeo`
- **I2** `(interface)` (`DialogScript`): 34 interface parm(s) no node references: xOrd, rOrd, t, r, s, p, pr, scale, pre_xform, keeppos, childcomp, constraints_on, constraints_path, lookatpath, lookupobjpath, lookup, pathobjpath, roll, pos, uparmtype, pathorient, up, bank, label1, label2, label3, label4, tdisplay, display, outputobj, visibleobjects, picking, pickscript, caching
