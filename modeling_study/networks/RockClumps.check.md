# RockClumps — no-hand-edits check

Source: `C:/abtmp/mx/RockClumps_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H5 | 1 |

## FAIL (1)

- **H5** `/measure_curvature1` (`labs::measure_curvature::3.0`): non-AB namespaced type (labs)
