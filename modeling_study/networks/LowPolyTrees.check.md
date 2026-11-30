# LowPolyTrees — no-hand-edits check

Source: `C:/abtmp/mx/LowPolyTrees_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H5 | 1 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 7 |

## FAIL (1)

- **H5** `/sop_calculate_occlusion1` (`labs::calculate_occlusion`): non-AB namespaced type (labs)

## REVIEW (7)

- **R1** `/transform1` (`xform`): hand-typed transform: ty=4
- **R1** `/transform3` (`xform`): hand-typed transform: scale=1.24
- **R1** `/transform4` (`xform`): hand-typed transform: ty=3.4
- **R1** `/transform5` (`xform`): hand-typed transform: ty=0.3
- **R1** `/transform6` (`xform`): hand-typed transform: ty=3.6
- **R1** `/transform7` (`xform`): hand-typed transform: ty=0.4, scale=2.48
- **R1** `/transform8` (`xform`): hand-typed transform: ty=7

## INFO (2)

- **R1** `/transform8` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I2** `(interface)` (`DialogScript`): 3 interface parm(s) no node references: amount, lBound, hBound
