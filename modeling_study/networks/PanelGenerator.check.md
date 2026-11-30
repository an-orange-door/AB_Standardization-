# PanelGenerator — no-hand-edits check

Source: `C:/abtmp/mx/PanelGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 1 |
| REVIEW | R6 | 1 |

## REVIEW (1)

- **R6** `/set_clip_pos_and_direction` (`attribwrangle`): time-dependent code in `snippet` (@Frame/@Time/$F)

## INFO (1)

- **I1** `/object_merge1` (`object_merge`): object merge from `../OUT_01`
