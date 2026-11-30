# HangingClothGenerator — no-hand-edits check

Source: `C:/abtmp/mx/HangingClothGenerator_1.5` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 4 |
| INFO | I2 | 1 |
| REVIEW | R1 | 1 |
| REVIEW | R6 | 2 |

## REVIEW (3)

- **R6** `/process_final_geo/timeshift1` (`timeshift`): time-dependent expression in `time`: `$T`
- **R6** `/sim_geo/vellumsolver2` (`vellumsolver`): keyframed channel `windz` (2 segments)
- **R1** `/sim_geo/transform3` (`xform`): hand-typed transform: ty=0.17051947116851807

## INFO (5)

- **I1** `/process_final_geo/object_merge2` (`object_merge`): object merge from `../../SIM_OUT`
- **I1** _[dead branch]_ `/sim_geo/object_merge1` (`object_merge`): object merge from `../../prep_geometry/OUT_TO_VELLUM`
- **I1** `/sim_geo/object_merge2` (`object_merge`): object merge from `../../prep_geometry/OUT_TO_CLOTH`
- **I1** `/sim_geo/object_merge3` (`object_merge`): object merge from `chsop("../../objpath1")`
- **I2** `(interface)` (`DialogScript`): 1 interface parm(s) no node references: newparameter
