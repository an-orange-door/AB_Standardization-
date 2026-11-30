# FlowerDesigner — no-hand-edits check

Source: `C:/abtmp/mx/FlowerDesigner_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 1 |
| FAIL | H3 | 2 |
| INFO | I1 | 8 |
| INFO | R1 | 1 |
| REVIEW | R1 | 2 |
| REVIEW | R6 | 1 |
| REVIEW | R7 | 1 |

## FAIL (3)

- **H3** `/copytopoints1` (`copytopoints::2.0`): literal component list in `targetgroup` = `4-13`
- **H3** `/copytopoints2` (`copytopoints::2.0`): literal component list in `targetgroup` = `4-13`
- **H1** _[dead branch]_ `/curve1` (`curve::2.0`): hand-drawn Curve SOP: point positions are stored in the node (savedstashgeo)

## REVIEW (4)

- **R1** _[dead branch]_ `/transform1` (`xform`): hand-typed transform: ty=0.051
- **R7** `/petal_root` (`groupcreate`): small literal index selection `basegroup` = `0` (holds only while upstream topology is fixed)
- **R1** `/copyPetals` (`copyxform`): hand-typed transform: ty=-0.001, ry=137.5
- **R6** `/timeshift1` (`timeshift`): time-dependent expression in `time`: `$T`

## INFO (9)

- **I1** `/object_merge1` (`object_merge`): object merge from `../CreateSkeletonBase`
- **I1** `/PetalIn` (`object_merge`): object merge from `../PetalGeo`
- **I1** `/FlowerPetalsToVellumIn` (`object_merge`): object merge from `../FlowerPetalsToVellumOut`
- **I1** `/PetalGeoIn` (`object_merge`): object merge from `../PetalGeo`
- **I1** `/FlowerPreVeluumIn` (`object_merge`): object merge from `../FlowerPetalsToVellumOut`
- **I1** `/FlowerPreVeluumIn1` (`object_merge`): object merge from `../FlowerVellumOut`
- **I1** _[dead branch]_ `/object_merge2` (`object_merge`): object merge from `../PetalGeo`
- **R1** _[dead branch]_ `/transform3` (`xform`): orientation / collapse constant: rx=-90
- **I1** _[dead branch]_ `/object_merge3` (`object_merge`): object merge from `../PetalGeo1`
