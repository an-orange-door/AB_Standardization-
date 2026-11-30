# RoofVentGenerator — no-hand-edits check

Source: `C:/abtmp/mx/RoofVentGenerator_3.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H3 | 1 |
| INFO | I1 | 3 |
| INFO | I2 | 1 |
| REVIEW | R7 | 4 |

## FAIL (1)

- **H3** `/CreateVents/VentStyle_01/chamferEdge` (`groupcreate`): literal component list in `basegroup` = `p2-3 p11-10`

## REVIEW (4)

- **R7** `/CreateVents/VentStyle_01/polyextrude1` (`polyextrude::2.0`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateVents/VentStyle_02/polybevel1` (`polybevel::3.0`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateVents/VentStyle_02/polyextrude1` (`polyextrude::2.0`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateVents/VentStyle_03/polyextrude1` (`polyextrude::2.0`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)

## INFO (4)

- **I1** `/CreateVents/VENT_IN_01` (`object_merge`): object merge from `../VENT_OUT_01`
- **I1** `/CreateVents/VENT_IN_02` (`object_merge`): object merge from `../VentStyle_02`
- **I1** `/CreateVents/VENT_IN_03` (`object_merge`): object merge from `../VentStyle_03`
- **I2** `(interface)` (`DialogScript`): 4 interface parm(s) no node references: MaterialStyle, PropTypeToolMode, uv_layout_on, light_map_uvs
