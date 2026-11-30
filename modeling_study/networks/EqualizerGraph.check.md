# EqualizerGraph — no-hand-edits check

Source: `C:/abtmp/mx/EqualizerGraph_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I2 | 1 |
| REVIEW | R6 | 1 |

## REVIEW (1)

- **R6** `/vopsop4` (`vopsop`): time-dependent expression in `offset`: `$F * 0.01`

## INFO (1)

- **I2** `(interface)` (`DialogScript`): 5 interface parm(s) no node references: freq, offset, amp, rough, maxoctave
