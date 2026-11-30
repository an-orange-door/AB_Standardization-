# ModernLightGenerator — no-hand-edits check

Source: `C:/abtmp/mx/ModernLightGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 3 |
| INFO | I1 | 3 |
| REVIEW | R1 | 3 |
| REVIEW | R14 | 4 |

## FAIL (3)

- **H1** `/TableLights/CreateTableLight_001/curve1` (`curve::2.0`): hand-drawn Curve SOP: point positions are stored in the node (savedstashgeo)
- **H1** `/TableLights/CreateTableLight_002/curve1` (`curve::2.0`): hand-drawn Curve SOP: point positions are stored in the node (savedstashgeo)
- **H1** `/TableLights/CreateTableLight_003/curve1` (`curve::2.0`): hand-drawn Curve SOP: point positions are stored in the node (savedstashgeo)

## REVIEW (7)

- **R1** _[dead branch]_ `/TableLights/transform3` (`xform`): hand-typed transform: scale=100
- **R1** _[dead branch]_ `/TableLights/transform4` (`xform`): hand-typed transform: scale=100
- **R1** _[dead branch]_ `/TableLights/transform5` (`xform`): hand-typed transform: scale=100
- **R14** _[dead branch]_ `/TableLights/PH_TableLights_FP_v001` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/fbx/SetDressing/$OS.fbx`
- **R14** _[dead branch]_ `/TableLights/FT_TableLights_001` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/fbx/SetDressing/$OS.fbx`
- **R14** _[dead branch]_ `/TableLights/FT_TableLights_002` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/fbx/SetDressing/$OS.fbx`
- **R14** _[dead branch]_ `/TableLights/FT_TableLights_003` (`rop_fbx`): $JOB path in `sopoutput`: `$JOB/fbx/SetDressing/$OS.fbx`

## INFO (3)

- **I1** `/TableLights/object_merge5` (`object_merge`): object merge from `../TableLightOut_001`
- **I1** `/TableLights/object_merge6` (`object_merge`): object merge from `../TableLightOut_002`
- **I1** `/TableLights/object_merge7` (`object_merge`): object merge from `../TableLightOut_003`
