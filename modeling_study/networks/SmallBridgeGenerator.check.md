# SmallBridgeGenerator — no-hand-edits check

Source: `C:/abtmp/mx/SmallBridgeGenerator_0.5` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| REVIEW | R1 | 1 |
| REVIEW | R7 | 2 |

## REVIEW (3)

- **R7** `/trans_pts` (`groupcreate`): small literal index selection `basegroup` = `1` (holds only while upstream topology is fixed)
- **R1** `/transform1` (`xform`): hand-typed transform: pz=0.5
- **R7** `/ctr_pts` (`groupcreate`): small literal index selection `basegroup` = `1` (holds only while upstream topology is fixed)
