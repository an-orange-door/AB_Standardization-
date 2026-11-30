# AwningGenerator — no-hand-edits check

Source: `C:/abtmp/mx/AwningGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 2 |
| INFO | I2 | 1 |
| INFO | R1 | 4 |
| REVIEW | R1 | 3 |
| REVIEW | R12 | 1 |
| REVIEW | R7 | 1 |

## REVIEW (5)

- **R1** `/Style_02/transform8` (`xform`): hand-typed transform: ty=-0.001
- **R7** `/Style_01/delete1` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R1** `/Style_01/transform8` (`xform`): hand-typed transform: ty=-0.001
- **R1** `/Style_01/transform10` (`xform`): hand-typed transform: ty=-0.10000000000000001
- **R12** `/switch4` (`switch`): menu `AwningStyle` has 3 entries but this Switch has 2 inputs

## INFO (7)

- **I1** `/Style_02/AngledSupportsIn` (`object_merge`): object merge from `../../AngledSupportsOut`
- **R1** `/Style_01/transform3` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** _[dead branch]_ `/Style_01/transform5` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** `/Style_01/transform1` (`xform`): orientation / collapse constant: ry=180
- **R1** _[dead branch]_ `/Style_01/transform7` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **I1** `/Style_01/AngledSupportsIn` (`object_merge`): object merge from `../../AngledSupportsOut`
- **I2** `(interface)` (`DialogScript`): 4 interface parm(s) no node references: MaterialStyle, lightmaps_on, vis_uv, use_color
