# SateliteDishGenerator — no-hand-edits check

Source: `C:/abtmp/mx/SateliteDishGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I2 | 1 |
| REVIEW | R1 | 8 |
| REVIEW | R7 | 1 |

## REVIEW (9)

- **R7** `/CreateSateliteDish/transform1` (`xform`): small literal index selection `group` = `0 2` (holds only while upstream topology is fixed)
- **R1** `/CreateSateliteDish/transform1` (`xform`): hand-typed transform: tz=0.40000000000000002
- **R1** `/CreateSateliteDish/transform3` (`xform`): hand-typed transform: tz=-0.02
- **R1** `/CreateSateliteDish/transform4` (`xform`): hand-typed transform: tz=0.040000000000000001
- **R1** `/CreateSateliteDish/transform5` (`xform`): hand-typed transform: tz=-0.040000000000000001
- **R1** `/CreateSateliteDish/transform6` (`xform`): hand-typed transform: tz=-0.01, scale=0.90000000000000002
- **R1** `/CreateSateliteDish/transform7` (`xform`): hand-typed transform: scale=0.64200000000000002
- **R1** `/CreateSateliteDish/transform8` (`xform`): hand-typed transform: tz=-0.5
- **R1** `/CreateSateliteDish/transform12` (`xform`): hand-typed transform: tz=0.78787754103541374

## INFO (1)

- **I2** `(interface)` (`DialogScript`): 4 interface parm(s) no node references: MaterialStyle, PropTypeToolMode, uv_layout_on, light_map_uvs
