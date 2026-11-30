# PipeCreator — no-hand-edits check

Source: `C:/abtmp/mx/PipeCreator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 7 |
| INFO | I2 | 1 |
| REVIEW | R2 | 1 |

## REVIEW (1)

- **R2** `/curve1` (`curve`): hand-drawn Curve SOP coords `0,0,0 -1.91069e-15,-4.37114e-08,-1 1,-1.31134e-07,-2 2,-1.74846e-07,-2 2,-1.31134e-07,-1 3,-1.74846e-07,-1 `

## INFO (8)

- **I1** `/object_merge1` (`object_merge`): object merge from `../CURVES_IN`
- **I1** `/object_merge3` (`object_merge`): object merge from `../FLANGE_OUT`
- **I1** `/ProcessCurveForFlange/object_merge2` (`object_merge`): object merge from `../../CURVES_IN`
- **I1** `/object_merge4` (`object_merge`): object merge from `../CURVE_FOR_FLANGE`
- **I1** `/PipesIn` (`object_merge`): object merge from `../PipesOut`
- **I1** `/PipesIn1` (`object_merge`): object merge from `../PipesOut1`
- **I1** `/PipeFlangesIn` (`object_merge`): object merge from `../PipeFlangesOut`
- **I2** `(interface)` (`DialogScript`): 1 interface parm(s) no node references: FlangeHeight
