# BalconyGenerator — no-hand-edits check

Source: `C:/abtmp/mx/BalconyGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 8 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 7 |
| REVIEW | R7 | 2 |
| REVIEW | R9 | 1 |

## REVIEW (10)

- **R7** `/delete1` (`delete`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R1** `/CreateFloorPlate/transform8` (`xform`): hand-typed transform: sx=1.05, sz=1.05
- **R1** `/transform1` (`xform`): hand-typed transform: ty=0.10000000000000001
- **R1** `/transform3` (`xform`): hand-typed transform: sx=2, sy=1.5
- **R1** `/transform4` (`xform`): hand-typed transform: sx=0.80000000000000004, sy=0.90000000000000002, scale=0.80000000000000004
- **R7** `/CreateBannisters/prep_sweep_curve/polybevel1` (`polybevel::2.0`): small literal index selection `group` = `1 2` (holds only while upstream topology is fixed)
- **R1** `/CreateBannisters/CreateBannisterMounts/transform7` (`xform`): hand-typed transform: sx=1.1000000000000001, scale=1.1000000000000001
- **R1** `/CreateBannisters/CreateBannisterMounts/transform8` (`xform`): hand-typed transform: sx=1.1000000000000001, scale=1.1000000000000001
- **R1** `/CreateBannisters/transform7` (`xform`): hand-typed transform: sx=0.94999999999999996
- **R9** `/CreateBannisters/prep_sweep_curve/transform4` (`xform`): `t` references node `/MD_metal_extrusion_maker1`, which does not exist - evaluates to 0

## INFO (10)

- **I1** `/BalconyStructureIn` (`object_merge`): object merge from `../BalconyStructureOut`
- **I1** `/BalconyStructureIn1` (`object_merge`): object merge from `../BalconyStructureOut`
- **I1** `/CreateFloorPlate/BaseBoundsIn2` (`object_merge`): object merge from `../../BaseBoundsOut`
- **I1** `/object_merge3` (`object_merge`): object merge from `../OUT_base`
- **R1** `/transform9` (`xform`): orientation / collapse constant: ry=180
- **I1** `/BannistersIn` (`object_merge`): object merge from `../BannistersOut`
- **I1** `/LowerSupportsIn` (`object_merge`): object merge from `../LowerSupportsOut`
- **I1** `/FloorPlateIn` (`object_merge`): object merge from `../FloorPlateOut`
- **I1** `/CreateBannisters/BaseBoundsIn1` (`object_merge`): object merge from `../../BaseBoundsOut`
- **I2** `(interface)` (`DialogScript`): 3 interface parm(s) no node references: add_pack, add_bevels, FinalScale
