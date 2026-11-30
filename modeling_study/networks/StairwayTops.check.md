# StairwayTops — no-hand-edits check

Source: `C:/abtmp/mx/StairwayTops_3.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | R1 | 1 |
| REVIEW | R1 | 3 |
| REVIEW | R7 | 1 |

## REVIEW (4)

- **R7** `/RoofFinalCleanUp/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/WindowsAndDoorCleanUp/CreateDoor/transform1` (`xform`): hand-typed transform: sx=0, sy=0, sz=0
- **R1** `/CreateWindowWall/CreateVentedWindows/transform4` (`xform`): hand-typed transform: scale=0
- **R1** `/transform4` (`xform`): hand-typed transform: ty=0.10000000000000001

## INFO (1)

- **R1** `/transform5` (`xform`): orientation constant: ry=180
