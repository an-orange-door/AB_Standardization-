# RooftopProcessor — no-hand-edits check

Source: `C:/abtmp/mx/RooftopProcessor_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 6 |
| INFO | R1 | 1 |
| REVIEW | R3 | 3 |

## REVIEW (3)

- **R3** `/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=3, size[1]=5
- **R3** `/divide2` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R3** `/divide_DefineLargeSize` (`divide`): family `size` part-expression, part-literal: size[0]=10

## INFO (7)

- **I1** `/ProcessPoints/RoofForProcessingIn` (`object_merge`): object merge from `../../RoofForProcessingOut`
- **R1** `/ProcessPoints/transform11` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** _[dead branch]_ `/BorderIn1` (`object_merge`): object merge from `../Border`
- **I1** `/BorderIn2` (`object_merge`): object merge from `../Border`
- **I1** _[dead branch]_ `/BorderIn3` (`object_merge`): object merge from `../NgonsOut`
- **I1** _[dead branch]_ `/object_merge1` (`object_merge`): object merge from `../Square`
- **I1** _[dead branch]_ `/object_merge2` (`object_merge`): object merge from `../RoofForProcessingOut`
