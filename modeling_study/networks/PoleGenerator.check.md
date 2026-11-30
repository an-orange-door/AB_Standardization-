# PoleGenerator — no-hand-edits check

Source: `C:/abtmp/mx/PoleGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 5 |
| INFO | R1 | 1 |
| REVIEW | R1 | 10 |
| REVIEW | R3 | 1 |
| REVIEW | R8 | 1 |

## REVIEW (12)

- **R8** _[dead branch]_ `/ImageProcessing/SignMaker__4_8_Metal_RuggedIron_2k_s_tga` (`file`): stored COP/CHOP data: SignMaker__4_8_Metal_RuggedIron_2k_s_tga.cop2
- **R1** `/CreateRoundPole/transform2` (`xform`): hand-typed transform: scale=1.2
- **R1** `/CreateRoundPole/transform4` (`xform`): hand-typed transform: scale=0.80000000000000004
- **R1** _[dead branch]_ `/CreateRoundPole/transform5` (`xform`): hand-typed transform: scale=0
- **R1** _[dead branch]_ `/CreateRoundPole/transform6` (`xform`): hand-typed transform: scale=1.2
- **R1** _[dead branch]_ `/CreateRoundPole/transform7` (`xform`): hand-typed transform: scale=0.80000000000000004
- **R1** _[dead branch]_ `/CreateRoundPole/transform8` (`xform`): hand-typed transform: ty=0.20000000000000001
- **R1** `/CreateRoundPole/transform10` (`xform`): hand-typed transform: scale=0.90000000000000002
- **R1** `/CreateRoundPole/transform11` (`xform`): hand-typed transform: scale=0
- **R1** `/CreateSquarePole/transform1` (`xform`): hand-typed transform: scale=0.80000000000000004
- **R1** `/CreateSquarePole/transform3` (`xform`): hand-typed transform: sy=0.94999999999999996
- **R3** `/CreateSquarePole/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1

## INFO (6)

- **I1** `/CreateRoundPole/MainPoleIn1` (`object_merge`): object merge from `../MainPoleOut`
- **I1** `/CreateRoundPole/MainPoleIn2` (`object_merge`): object merge from `../PoleTopOut`
- **R1** `/CreateSquarePole/transform4` (`xform`): orientation constant: ry=90
- **I1** _[dead branch]_ `/CreateSquarePole/SquarePoleIn` (`object_merge`): object merge from `../SquarePoleOut`
- **I1** _[dead branch]_ `/CreateSquarePole/SquarePoleHollowIn` (`object_merge`): object merge from `../SquarePoleHollowOut`
- **I1** `/CreateSquarePole/SquarePoleHollowIn1` (`object_merge`): object merge from `../SquarePoleHollowHoles`
