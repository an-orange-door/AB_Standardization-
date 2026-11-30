# ModuleAssembler — no-hand-edits check

Source: `C:/abtmp/mx/ModuleAssembler_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 3 |
| INFO | R1 | 3 |
| REVIEW | R2 | 1 |

## REVIEW (1)

- **R2** `/add1` (`add`): family `pt` part-expression, part-literal: pt1[0]=120, pt2[2]=145

## INFO (6)

- **I1** `/object_merge1` (`object_merge`): object merge from `../GF_IN`
- **R1** `/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/object_merge2` (`object_merge`): object merge from `../MF_IN`
- **I1** `/object_merge3` (`object_merge`): object merge from `../TF_IN`
- **R1** `/transform7` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
