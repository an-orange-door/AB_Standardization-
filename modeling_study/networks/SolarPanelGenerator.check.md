# SolarPanelGenerator — no-hand-edits check

Source: `C:/abtmp/mx/SolarPanelGenerator_3.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 3 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 3 |
| REVIEW | R7 | 2 |

## REVIEW (5)

- **R7** `/create_solar_panels/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/create_solar_panels/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/create_solar_panels/transform3` (`xform`): hand-typed transform: sx=0.69999999999999996, sy=2
- **R1** `/create_solar_panels/transform5` (`xform`): hand-typed transform: sx=1.3
- **R1** `/create_solar_panels/create_legs/transform12` (`xform`): hand-typed transform: sy=2

## INFO (5)

- **I1** `/create_solar_panels/object_merge1` (`object_merge`): object merge from `../GRID_OUT`
- **I1** `/create_solar_panels/object_merge2` (`object_merge`): object merge from `../PANEL_GRID_OUT`
- **R1** `/create_solar_panels/create_legs/transform9` (`xform`): orientation / collapse constant: rx=90
- **I1** `/create_solar_panels/create_legs/object_merge3` (`object_merge`): object merge from `../../CUTER`
- **I2** `(interface)` (`DialogScript`): 2 interface parm(s) no node references: MaterialStyle, PropTypeToolMode
