# ModernLightGenerator — no-hand-edits check

Source: `C:/abtmp/mx/ModernLightGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 3 |
| REVIEW | R1 | 3 |

## REVIEW (3)

- **R1** _[dead branch]_ `/TableLights/transform3` (`xform`): hand-typed transform: scale=100
- **R1** _[dead branch]_ `/TableLights/transform4` (`xform`): hand-typed transform: scale=100
- **R1** _[dead branch]_ `/TableLights/transform5` (`xform`): hand-typed transform: scale=100

## INFO (3)

- **I1** `/TableLights/object_merge5` (`object_merge`): object merge from `../TableLightOut_001`
- **I1** `/TableLights/object_merge6` (`object_merge`): object merge from `../TableLightOut_002`
- **I1** `/TableLights/object_merge7` (`object_merge`): object merge from `../TableLightOut_003`
