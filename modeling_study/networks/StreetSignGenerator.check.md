# StreetSignGenerator — no-hand-edits check

Source: `C:/abtmp/mx/StreetSignGenerator_3.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 5 |
| INFO | I2 | 1 |
| INFO | R1 | 3 |
| REVIEW | R1 | 11 |
| REVIEW | R12 | 4 |
| REVIEW | R2 | 1 |
| REVIEW | R3 | 1 |
| REVIEW | R7 | 2 |

## REVIEW (19)

- **R2** _[dead branch]_ `/CreatePoles/add1` (`add`): family `pt` part-expression, part-literal: pt0[0]=1
- **R1** _[dead branch]_ `/CreatePoles/transform5` (`xform`): hand-typed transform: scale=5
- **R1** _[dead branch]_ `/CreatePoles/transform6` (`xform`): hand-typed transform: ty=-0.1
- **R1** _[dead branch]_ `/CreatePoles/transform7` (`xform`): hand-typed transform: scale=1.24
- **R1** _[dead branch]_ `/CreatePoles/transform8` (`xform`): hand-typed transform: ty=0.2
- **R7** _[dead branch]_ `/CreatePoles/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreatePoles/CreateRoundPole/transform2` (`xform`): hand-typed transform: scale=1.2
- **R1** `/CreatePoles/CreateRoundPole/transform3` (`xform`): hand-typed transform: ty=0.02
- **R1** `/CreatePoles/CreateRoundPole/transform4` (`xform`): hand-typed transform: scale=0.8
- **R1** `/CreatePoles/CreateRoundPole/transform5` (`xform`): hand-typed transform: ty=0.01, scale=0.95
- **R1** `/CreatePoles/CreateRoundPole/transform6` (`xform`): hand-typed transform: ty=0.026
- **R1** `/CreatePoles/CreateSquarePole/transform1` (`xform`): hand-typed transform: scale=0.8
- **R1** `/CreatePoles/CreateSquarePole/transform3` (`xform`): hand-typed transform: sy=0.95
- **R3** `/CreatePoles/CreateSquarePole/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R7** `/StreetSign/copytopoints1` (`copytopoints::2.0`): small literal index selection `targetgroup` = `1` (holds only while upstream topology is fixed)
- **R12** `/CreatePoles/CreateRoundPole/switch2` (`switch`): menu `MaterialStyle` has 3 entries but this Switch has 2 inputs
- **R12** `/CreatePoles/CreateSquarePole/switch4` (`switch`): menu `MaterialStyle` has 3 entries but this Switch has 2 inputs
- **R12** `/StreetSign/switch1` (`switch`): menu `st_pole_shape` has 3 entries but this Switch has 2 inputs
- **R12** `/StreetSign/switch5` (`switch`): menu `MaterialStyle` has 3 entries but this Switch has 2 inputs

## INFO (9)

- **R1** _[dead branch]_ `/CreatePoles/transform9` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/CreatePoles/CreateRoundPole/transform6` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/CreatePoles/CreateSquarePole/transform4` (`xform`): orientation / collapse constant: ry=90
- **I1** _[dead branch]_ `/CreatePoles/CreateSquarePole/SquarePoleIn` (`object_merge`): object merge from `../SquarePoleOut`
- **I1** _[dead branch]_ `/CreatePoles/CreateSquarePole/SquarePoleHollowIn` (`object_merge`): object merge from `../SquarePoleHollowOut`
- **I1** `/CreatePoles/CreateSquarePole/SquarePoleHollowIn1` (`object_merge`): object merge from `../SquarePoleHollowHoles`
- **I1** `/StreetSign/object_merge1` (`object_merge`): object merge from `../../CreatePoles/CreateRoundPole/RoundPoleOut`
- **I1** `/StreetSign/object_merge2` (`object_merge`): object merge from `../../CreatePoles/CreateSquarePole/PoleSquareOut`
- **I2** `(interface)` (`DialogScript`): 10 interface parm(s) no node references: AddUVLayout, DCCEngine, VisUVs, AddNameAndPack, DelMatPaths, ColorMaterialID, ToolModeOn, second_angle_translater, PrimarySignScale, SecondarySignScale
