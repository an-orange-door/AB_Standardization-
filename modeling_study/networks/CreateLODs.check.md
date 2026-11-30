# CreateLODs — no-hand-edits check

Source: `C:/abtmp/mx/CreateLODs_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 5 |
| INFO | I2 | 1 |
| REVIEW | R11 | 1 |
| REVIEW | R14 | 10 |

## REVIEW (11)

- **R14** _[dead branch]_ `/_MR_01` (`rop_geometry`): $JOB path in `sopoutput`: `$JOB/bgeo/$OS.bgeo.sc`
- **R14** _[dead branch]_ `/_LR_01_BAKE` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/bgeo/$OS.fbx`
- **R14** _[dead branch]_ `/_LR_01` (`rop_geometry`): $JOB path in `sopoutput`: `$JOB/bgeo/$OS.bgeo.sc`
- **R14** _[dead branch]_ `/_LR_02` (`rop_geometry`): $JOB path in `sopoutput`: `$JOB/bgeo/$OS.bgeo.sc`
- **R14** _[dead branch]_ `/_001_LR_03` (`rop_geometry`): $JOB path in `sopoutput`: `$JOB/bgeo/$OS.bgeo.sc`
- **R14** _[dead branch]_ `/_001_LR_04` (`rop_geometry`): $JOB path in `sopoutput`: `$JOB/bgeo/$OS.bgeo.sc`
- **R14** _[dead branch]_ `/_LR_02_BAKE` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/bgeo/$OS.fbx`
- **R14** _[dead branch]_ `/_LR_03_BAKE` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/bgeo/$OS.fbx`
- **R14** _[dead branch]_ `/_LR_04_BAKE` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/bgeo/$OS.fbx`
- **R14** _[dead branch]_ `/_MR_01_BAKE` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/bgeo/$OS.fbx`
- **R11** `/` (`AOD::create_ab_lod::1.0`): no Output node and the display flag is on `object_merge5`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (6)

- **I1** _[dead branch]_ `/object_merge1` (`object_merge`): object merge from `../MR_01`
- **I1** _[dead branch]_ `/object_merge2` (`object_merge`): object merge from `../LR_01`
- **I1** _[dead branch]_ `/object_merge3` (`object_merge`): object merge from `../LR_02`
- **I1** _[dead branch]_ `/object_merge4` (`object_merge`): object merge from `../LR_03`
- **I1** `/object_merge5` (`object_merge`): object merge from `../LR_03`
- **I2** `(interface)` (`DialogScript`): 1 interface parm(s) no node references: object_name
