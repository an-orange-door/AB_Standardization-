# ExtendedSweep — no-hand-edits check

Source: `C:/abtmp/mx/ExtendedSweep_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 2 |
| INFO | I1 | 10 |
| REVIEW | R1 | 2 |

## FAIL (2)

- **H1** _[dead branch]_ `/create_end_caps/uvtransform2` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/create_main_sweep/uvtransform1` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (2)

- **R1** `/xform4` (`xform`): hand-typed transform: ty=1
- **R1** `/create_end_caps/transform5` (`xform`): hand-typed transform: ty=1

## INFO (10)

- **I1** `/PROFILE_CURVE_IN_1` (`object_merge`): object merge from `../PROFILE_CURVE_OUT`
- **I1** `/object_merge2` (`object_merge`): object merge from `../SWEEP_CURVE_OUT`
- **I1** `/object_merge4` (`object_merge`): object merge from `../create_end_caps/END_CAPS_OUT`
- **I1** `/object_merge5` (`object_merge`): object merge from `../create_main_sweep/SWEEP_OUT`
- **I1** `/create_end_caps/SWEEP_CURVE_IN_1` (`object_merge`): object merge from `../../SWEEP_CURVE_OUT`
- **I1** `/create_end_caps/object_merge1` (`object_merge`): object merge from `../../PROFILE_CURVE_FINAL`
- **I1** `/create_main_sweep/SWEEP_CURVE_IN_3` (`object_merge`): object merge from `../../SWEEP_CURVE_OUT`
- **I1** `/create_main_sweep/SWEEP_CURVE_IN_4` (`object_merge`): object merge from `../../BBONE_CURVE_OUT`
- **I1** `/create_main_sweep/object_merge3` (`object_merge`): object merge from `../../process_sweep_curve/SWEEP_CURVE_FINAL`
- **I1** `/process_sweep_curve/PROFILE_CURVE_IN_2` (`object_merge`): object merge from `../../PROFILE_CURVE_OUT`
