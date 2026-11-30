# VentGenerator — no-hand-edits check

Source: `C:/abtmp/mx/VentGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 15 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 4 |
| REVIEW | R7 | 3 |

## REVIEW (7)

- **R1** `/DesignedVents/Vent_01/transform1` (`xform`): hand-typed transform: ty=0.025
- **R7** `/DesignedVents/Vent_01/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/DesignedVents/Vent_01/transform2` (`xform`): hand-typed transform: scale=0.98
- **R7** `/RoundVents/Vent_RoundWithFans/TopMovePts` (`groupcreate`): small literal index selection `basegroup` = `2 3` (holds only while upstream topology is fixed)
- **R1** `/RoundVents/Vent_RoundWithFans/transform2` (`xform`): hand-typed transform: tz=-0.01
- **R7** `/SquareVents/subnet1/TopMovePts` (`groupcreate`): small literal index selection `basegroup` = `2 3` (holds only while upstream topology is fixed)
- **R1** `/SquareVents/subnet1/transform2` (`xform`): hand-typed transform: tz=-0.034

## INFO (17)

- **I1** `/object_merge1` (`object_merge`): object merge from `../RoundVentsOut`
- **R1** `/DesignedVents/Vent_01/copy1` (`copyxform`): orientation / collapse constant: rz=90
- **I1** `/DesignedVents/object_merge1` (`object_merge`): object merge from `../VentOut_01`
- **I1** `/object_merge2` (`object_merge`): object merge from `../SquareVentsOut`
- **I1** `/RoundVents/Vent_RoundWithFans/object_merge1` (`object_merge`): object merge from `../GridBaseOut`
- **I1** `/RoundVents/Vent_RoundWithFans/object_merge2` (`object_merge`): object merge from `../VentRingOut`
- **I1** `/RoundVents/Vent_RoundWithFans/object_merge3` (`object_merge`): object merge from `../VentFans`
- **I1** `/RoundVents/Vent_RoundWithFans/object_merge4` (`object_merge`): object merge from `../GridBaseOut`
- **I1** `/RoundVents/object_merge1` (`object_merge`): object merge from `../VentOut_01`
- **I1** `/SquareVents/subnet1/object_merge2` (`object_merge`): object merge from `../VentRingOut`
- **I1** `/SquareVents/subnet1/object_merge3` (`object_merge`): object merge from `../VentFans`
- **I1** `/SquareVents/subnet1/object_merge4` (`object_merge`): object merge from `../GridBaseOut1`
- **I1** `/SquareVents/subnet1/object_merge1` (`object_merge`): object merge from `../GridBaseOut`
- **I1** `/SquareVents/subnet1/object_merge5` (`object_merge`): object merge from `../ConerBoltsOut`
- **I1** `/SquareVents/object_merge1` (`object_merge`): object merge from `../VentOut_01`
- **I1** `/object_merge3` (`object_merge`): object merge from `../DesignedVentsOut`
- **I2** `(interface)` (`DialogScript`): 5 interface parm(s) no node references: AddWasher, WasherThickness, WasherResolution, BoltHeight, BoltResolution
