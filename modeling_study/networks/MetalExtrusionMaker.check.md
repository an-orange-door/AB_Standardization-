# MetalExtrusionMaker — no-hand-edits check

Source: `C:/abtmp/mx/MetalExtrusionMaker_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 5 |
| INFO | R1 | 2 |
| REVIEW | R12 | 2 |
| REVIEW | R2 | 2 |

## REVIEW (4)

- **R2** _[dead branch]_ `/add5` (`add`): family `pt` part-expression, part-literal: pt1[1]=1, pt2[0]=1
- **R2** _[dead branch]_ `/add6` (`add`): family `pt` part-expression, part-literal: pt1[1]=1, pt2[0]=1
- **R12** _[dead branch]_ `/switchExtrusionType` (`switch`): menu `ext_type` has 10 entries but this Switch has 5 inputs
- **R12** `/SwitchPlacement/switchPlacement` (`switch`): menu `pivot` has 5 entries but this Switch has 4 inputs

## INFO (7)

- **I1** _[dead branch]_ `/object_merge1` (`object_merge`): object merge from `../I_BEAM_CURVE_OUT`
- **I1** _[dead branch]_ `/object_merge2` (`object_merge`): object merge from `../C_CHANNEL_CURVE_OUT`
- **I1** _[dead branch]_ `/object_merge3` (`object_merge`): object merge from `../SQUARE_CURVE_OUT`
- **I1** _[dead branch]_ `/object_merge4` (`object_merge`): object merge from `../T_BEAM_CURVE_OUT`
- **I1** _[dead branch]_ `/object_merge5` (`object_merge`): object merge from `../ANGLE_CURVE_OUT`
- **R1** `/SwitchAxis/trans_zx` (`xform`): orientation / collapse constant: rx=-90
- **R1** `/SwitchAxis/trans_xy` (`xform`): orientation / collapse constant: ry=90
