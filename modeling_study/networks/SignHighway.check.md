# SignHighway — no-hand-edits check

Source: `C:/abtmp/mx/SignHighway_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 9 |
| INFO | R1 | 4 |
| REVIEW | R1 | 4 |
| REVIEW | R11 | 1 |
| REVIEW | R12 | 1 |
| REVIEW | R7 | 1 |

## REVIEW (7)

- **R1** `/Parts/LightSign_001/CreateTopDetails/transform1` (`xform`): hand-typed transform: ty=0.02
- **R1** `/Parts/LightSign_001/transform4` (`xform`): hand-typed transform: ty=-0.039661706890910864
- **R1** `/transform6` (`xform`): hand-typed transform: sx=1.02, scale=0.96
- **R7** `/group2` (`groupcreate`): small literal index selection `basegroup` = `1` (holds only while upstream topology is fixed)
- **R1** `/transform17` (`xform`): hand-typed transform: scale=1.4
- **R11** _[dead branch]_ `/Parts` (`subnet`): no Output node and the display flag is on `LightSign_001`, which feeds other nodes - the network returns it and bypasses what follows
- **R12** `/switch6` (`switch`): menu `MaterialStyle` has 3 entries but this Switch has 2 inputs

## INFO (13)

- **R1** `/Parts/LightSign_001/transform1` (`xform`): orientation / collapse constant: ry=90
- **R1** `/Parts/LightSign_001/transform17` (`xform`): orientation / collapse constant: ry=180
- **I1** `/PlatformIn1` (`object_merge`): object merge from `../PlatformOut`
- **I1** `/SignBaseIn1` (`object_merge`): object merge from `../SignBaseOut`
- **I1** `/ReflectiveBorderIn` (`object_merge`): object merge from `../ReflectiveBorderOut`
- **I1** `/object_merge3` (`object_merge`): object merge from `../HorizontalBackSupportsOut`
- **I1** `/LightsIn1` (`object_merge`): object merge from `../LightsOut`
- **I1** `/object_merge1` (`object_merge`): object merge from `../SignIn`
- **R1** `/transform15` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/transform16` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/LightsIn` (`object_merge`): object merge from `../Parts/LightSignOut_001`
- **I1** `/PlatformSupportProfilesIn1` (`object_merge`): object merge from `../PlatformSupportProfiles`
- **I1** `/PlatformSupportProfilesIn2` (`object_merge`): object merge from `../PlatformSupportProfiles`
