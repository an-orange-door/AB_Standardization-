# LightningMaker — no-hand-edits check

Source: `C:/abtmp/mx/LightningMaker_1.5` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H5 | 1 |
| INFO | I1 | 2 |
| REVIEW | R1 | 4 |
| REVIEW | R7 | 3 |
| REVIEW | R8 | 3 |

## FAIL (1)

- **H5** `/sim_lightning/popnet/popsolver` (`popsolver::2.0`): type not shipped with Houdini 22.0.368 and not AB

## REVIEW (10)

- **R1** `/geom_target/transform1` (`xform`): hand-typed transform: ty=5.136594533920288, tz=14.780521512031555
- **R1** `/geom_target/transform2` (`xform`): hand-typed transform: tx=4.416037321090698, tz=10.365331768989563
- **R1** `/geom_target/transform3` (`xform`): hand-typed transform: tx=4.416037321090698, tz=0.20859920978546143
- **R1** `/geom_target/transform4` (`xform`): hand-typed transform: tx=-9.78434693813324, tz=-1.5547356605529785
- **R7** `/sim_lightning/attribwrangle1` (`attribwrangle`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/sim_lightning/attribwrangle2` (`attribwrangle`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/sim_lightning/attribwrangle3` (`attribwrangle`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R8** _[dead branch]_ `/chops/noise1` (`noise`): stored COP/CHOP data: noise1.chop
- **R8** _[dead branch]_ `/chops/NOISE_O1_out` (`null`): stored COP/CHOP data: NOISE_O1_out.chop
- **R8** _[dead branch]_ `/chops/math1` (`math`): stored COP/CHOP data: math1.chop

## INFO (2)

- **I1** `/sim_lightning/get_source` (`object_merge`): object merge from `../../geom_source/OUT`
- **I1** `/sim_lightning/get_targets` (`object_merge`): object merge from `../../geom_target/OUT`
