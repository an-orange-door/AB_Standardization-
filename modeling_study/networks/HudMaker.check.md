# HudMaker — no-hand-edits check

Source: `C:/abtmp/mx/HudMaker_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H3 | 2 |
| INFO | I1 | 8 |
| INFO | R1 | 9 |
| REVIEW | R1 | 13 |
| REVIEW | R7 | 5 |
| REVIEW | R8 | 41 |
| REVIEW | R9 | 15 |

## FAIL (2)

- **H3** `/CarvedCircles/delete2` (`delete`): literal component list in `group` = `0-2`
- **H3** `/Orbit/delete2` (`delete`): literal component list in `group` = `0-2`

## REVIEW (74)

- **R1** _[dead branch]_ `/CarvedCircles/xform16` (`xform`): hand-typed transform: scale=0.9
- **R1** `/CarvedCircles/xform1` (`xform`): hand-typed transform: px=0.5, py=0.5
- **R1** `/CarvedCircles/transform2` (`xform`): hand-typed transform: tx=-0.5004373490810394, ty=-0.5009936094284058, px=0.5004373490810394, py=0.5009936094284058
- **R1** `/HexPattern_01/xform4` (`xform`): hand-typed transform: rz=18
- **R1** `/HexPattern_01/xform11` (`xform`): hand-typed transform: ty=0.04, scale=0.9
- **R1** `/HexPattern_01/box_grid_out/xform4` (`xform`): hand-typed transform: tx=1
- **R1** `/HexPattern_01/box_grid_out/xform5` (`xform`): hand-typed transform: ty=1
- **R7** `/GridOut/delete1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/Orbit/xform16` (`xform`): hand-typed transform: scale=0.9
- **R1** `/Orbit/xform3` (`xform`): hand-typed transform: rx=40, rz=-0.89
- **R1** `/Orbit/xform20` (`xform`): hand-typed transform: tz=-0.5
- **R1** `/Orbit/box_grid_out1/xform4` (`xform`): hand-typed transform: tx=1
- **R1** `/Orbit/box_grid_out1/xform5` (`xform`): hand-typed transform: ty=1
- **R7** `/CreateBoxGrid/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateBoxGrid/delete5` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateBoxGrid/delete8` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateBoxGrid/delete9` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/CreateBoxGrid/transform1` (`xform`): hand-typed transform: scale=0.5
- **R8** _[dead branch]_ `/chops/trigger3` (`trigger`): stored COP/CHOP data: trigger3.chop
- **R8** _[dead branch]_ `/chops/TRIGGER_OUT` (`null`): stored COP/CHOP data: TRIGGER_OUT.chop
- **R8** _[dead branch]_ `/chops/math15` (`math`): stored COP/CHOP data: math15.chop
- **R8** _[dead branch]_ `/chops/constant4` (`constant`): stored COP/CHOP data: constant4.chop
- **R8** _[dead branch]_ `/chops/copy4` (`copy`): stored COP/CHOP data: copy4.chop
- **R8** _[dead branch]_ `/chops/constant5` (`constant`): stored COP/CHOP data: constant5.chop
- **R8** _[dead branch]_ `/chops/sequence1` (`sequence`): stored COP/CHOP data: sequence1.chop
- **R8** _[dead branch]_ `/chops/shift3` (`shift`): stored COP/CHOP data: shift3.chop
- **R8** _[dead branch]_ `/chops/trim1` (`trim`): stored COP/CHOP data: trim1.chop
- **R8** _[dead branch]_ `/chops/trigger4` (`trigger`): stored COP/CHOP data: trigger4.chop
- **R8** _[dead branch]_ `/chops/TRIGGER_OUT1` (`null`): stored COP/CHOP data: TRIGGER_OUT1.chop
- **R8** _[dead branch]_ `/chops/math16` (`math`): stored COP/CHOP data: math16.chop
- **R8** _[dead branch]_ `/chops/constant6` (`constant`): stored COP/CHOP data: constant6.chop
- **R8** _[dead branch]_ `/chops/copy5` (`copy`): stored COP/CHOP data: copy5.chop
- **R8** _[dead branch]_ `/chops/constant7` (`constant`): stored COP/CHOP data: constant7.chop
- **R8** _[dead branch]_ `/chops/sequence2` (`sequence`): stored COP/CHOP data: sequence2.chop
- **R8** _[dead branch]_ `/chops/shift4` (`shift`): stored COP/CHOP data: shift4.chop
- **R8** _[dead branch]_ `/chops/trim2` (`trim`): stored COP/CHOP data: trim2.chop
- **R8** _[dead branch]_ `/chops/TRIGGER_OUT2` (`null`): stored COP/CHOP data: TRIGGER_OUT2.chop
- **R8** _[dead branch]_ `/chops/delay1` (`delay`): stored COP/CHOP data: delay1.chop
- **R8** _[dead branch]_ `/chops/pulse1` (`pulse`): stored COP/CHOP data: pulse1.chop
- **R8** _[dead branch]_ `/chops/pulse2` (`pulse`): stored COP/CHOP data: pulse2.chop
- **R8** _[dead branch]_ `/chops/PULSE_01_OUT` (`null`): stored COP/CHOP data: PULSE_01_OUT.chop
- **R8** _[dead branch]_ `/chops/trigger1` (`trigger`): stored COP/CHOP data: trigger1.chop
- **R8** _[dead branch]_ `/chops/shift1` (`shift`): stored COP/CHOP data: shift1.chop
- **R8** _[dead branch]_ `/chops/noise1` (`noise`): stored COP/CHOP data: noise1.chop
- **R8** _[dead branch]_ `/chops/filter1` (`filter`): stored COP/CHOP data: filter1.chop
- **R8** _[dead branch]_ `/chops/math3` (`math`): stored COP/CHOP data: math3.chop
- **R8** _[dead branch]_ `/chops/limit1` (`limit`): stored COP/CHOP data: limit1.chop
- **R8** _[dead branch]_ `/chops/math1` (`math`): stored COP/CHOP data: math1.chop
- **R8** _[dead branch]_ `/chops/math4` (`math`): stored COP/CHOP data: math4.chop
- **R8** _[dead branch]_ `/chops/math5` (`math`): stored COP/CHOP data: math5.chop
- **R8** _[dead branch]_ `/chops/constant1` (`constant`): stored COP/CHOP data: constant1.chop
- **R8** _[dead branch]_ `/chops/noise2` (`noise`): stored COP/CHOP data: noise2.chop
- **R8** _[dead branch]_ `/chops/hold1` (`hold`): stored COP/CHOP data: hold1.chop
- **R8** _[dead branch]_ `/chops/copy1` (`copy`): stored COP/CHOP data: copy1.chop
- **R8** _[dead branch]_ `/chops/math6` (`math`): stored COP/CHOP data: math6.chop
- **R8** _[dead branch]_ `/chops/trigger2` (`trigger`): stored COP/CHOP data: trigger2.chop
- **R8** _[dead branch]_ `/chops/shift2` (`shift`): stored COP/CHOP data: shift2.chop
- **R8** _[dead branch]_ `/chops/ROT_01_OUT` (`null`): stored COP/CHOP data: ROT_01_OUT.chop
- **R8** _[dead branch]_ `/chops/math7` (`math`): stored COP/CHOP data: math7.chop
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp1pos` references asset parm `ramp2_1pos` (via `../../ramp2_1pos`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp1c` references asset parm `ramp2_1cr` (via `../../ramp2_1cr`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp1c` references asset parm `ramp2_1cg` (via `../../ramp2_1cg`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp1c` references asset parm `ramp2_1cb` (via `../../ramp2_1cb`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp1interp` references asset parm `ramp2_1interp` (via `../../ramp2_1interp`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp2pos` references asset parm `ramp2_2pos` (via `../../ramp2_2pos`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp2c` references asset parm `ramp2_2cr` (via `../../ramp2_2cr`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp2c` references asset parm `ramp2_2cg` (via `../../ramp2_2cg`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp2c` references asset parm `ramp2_2cb` (via `../../ramp2_2cb`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp2interp` references asset parm `ramp2_2interp` (via `../../ramp2_2interp`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp3pos` references asset parm `ramp2_3pos` (via `../../ramp2_3pos`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp3c` references asset parm `ramp2_3cr` (via `../../ramp2_3cr`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp3c` references asset parm `ramp2_3cg` (via `../../ramp2_3cg`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp3c` references asset parm `ramp2_3cb` (via `../../ramp2_3cb`) which is NOT on the interface - evaluates to 0
- **R9** `/Orbit/vopsop6` (`vopsop`): `ramp3interp` references asset parm `ramp2_3interp` (via `../../ramp2_3interp`) which is NOT on the interface - evaluates to 0

## INFO (17)

- **R1** `/HexPattern_01/box_grid_out/xform6` (`xform`): orientation constant: ry=90
- **R1** `/HexPattern_01/box_grid_out/xform7` (`xform`): orientation constant: ry=180
- **R1** `/HexPattern_01/box_grid_out/xform8` (`xform`): orientation constant: rx=90
- **R1** `/HexPattern_01/box_grid_out/xform9` (`xform`): orientation constant: rx=-90
- **R1** `/Orbit/box_grid_out1/xform6` (`xform`): orientation constant: ry=90
- **R1** `/Orbit/box_grid_out1/xform7` (`xform`): orientation constant: ry=180
- **R1** `/Orbit/box_grid_out1/xform8` (`xform`): orientation constant: rx=90
- **R1** `/Orbit/box_grid_out1/xform9` (`xform`): orientation constant: rx=-90
- **I1** `/CreateBoxGrid/object_merge1` (`object_merge`): object merge from `../OUT_GNOMONS`
- **R1** `/CreateBoxGrid/xform14` (`xform`): orientation constant: ry=180
- **I1** _[dead branch]_ `/CreateBoxGrid/object_merge4` (`object_merge`): object merge from `../OUT_GNOMONS`
- **I1** _[dead branch]_ `/CreateBoxGrid/object_merge_SMALL_DIVS` (`object_merge`): object merge from `../SMALL_DIVISIONS_OUT`
- **I1** `/CreateBoxGrid/object_merge_GNOMONS` (`object_merge`): object merge from `../MAIN_GNOMONS_OUT`
- **I1** _[dead branch]_ `/CreateBoxGrid/object_merge_GUIDE_BOUNDS` (`object_merge`): object merge from `../GUIDE_BOUNDS_OUT`
- **I1** `/CreateBoxGrid/object_merge5` (`object_merge`): object merge from `../LENGTH_LINES_OUT`
- **I1** `/CreateBoxGrid/object_merge6` (`object_merge`): object merge from `../LARGE_GRID_OUT`
- **I1** `/CreateBoxGrid/object_merge7` (`object_merge`): object merge from `../DEPTH_LINES_OUT`
