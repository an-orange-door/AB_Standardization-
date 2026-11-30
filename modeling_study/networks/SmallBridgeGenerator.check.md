# SmallBridgeGenerator — no-hand-edits check

Source: `C:/abtmp/mx/SmallBridgeGenerator_0.5` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I2 | 1 |
| REVIEW | R1 | 1 |
| REVIEW | R10 | 1 |
| REVIEW | R15 | 1 |
| REVIEW | R7 | 2 |

## REVIEW (5)

- **R7** `/trans_pts` (`groupcreate`): small literal index selection `basegroup` = `1` (holds only while upstream topology is fixed)
- **R10** `/transform1` (`xform`): fused literal in `t`: `ch("../arc_height")0000000000000002`
- **R1** `/transform1` (`xform`): hand-typed transform: pz=0.5
- **R15** `/group1` (`groupcreate`): group by bounding box with typed size/centre: 0.5008319616317749 1.4514274001121521 5.2987393736839294 1.1697067022323608 0.22
- **R7** `/ctr_pts` (`groupcreate`): small literal index selection `basegroup` = `1` (holds only while upstream topology is fixed)

## INFO (1)

- **I2** `(interface)` (`DialogScript`): 1 interface parm(s) no node references: bev_amt
