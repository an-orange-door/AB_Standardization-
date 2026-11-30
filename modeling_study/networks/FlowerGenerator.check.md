# FlowerGenerator — no-hand-edits check

Source: `C:/abtmp/mx/FlowerGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 6 |
| FAIL | H3 | 2 |
| FAIL | H5 | 9 |
| INFO | I1 | 11 |
| INFO | R1 | 6 |
| REVIEW | R1 | 12 |
| REVIEW | R2 | 5 |
| REVIEW | R4 | 8 |
| REVIEW | R7 | 10 |

## FAIL (17)

- **H1** _[dead branch]_ `/flower_02/edit2` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/flower_02/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** _[dead branch]_ `/flower_04/subnet1/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/flower_04/subnet1/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** _[dead branch]_ `/flower_03/subnet1/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/flower_03/subnet1/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H5** _[dead branch]_ `/subnet1/rigattribwrangle3` (`kinefx::rigattribwrangle`): non-AB namespaced type (kinefx)
- **H5** _[dead branch]_ `/subnet1/rigattribwrangle4` (`kinefx::rigattribwrangle`): non-AB namespaced type (kinefx)
- **H5** _[dead branch]_ `/subnet1/rigattribwrangle5` (`kinefx::rigattribwrangle`): non-AB namespaced type (kinefx)
- **H5** _[dead branch]_ `/subnet1/rigattribwrangle6` (`kinefx::rigattribwrangle`): non-AB namespaced type (kinefx)
- **H5** _[dead branch]_ `/subnet1/fullbodyik1` (`kinefx::fullbodyik`): non-AB namespaced type (kinefx)
- **H5** _[dead branch]_ `/subnet1/rigdoctor2` (`kinefx::rigdoctor`): non-AB namespaced type (kinefx)
- **H3** _[dead branch]_ `/subnet1/copytopoints1` (`copytopoints::2.0`): literal component list in `targetgroup` = `4-13`
- **H3** _[dead branch]_ `/subnet1/copytopoints2` (`copytopoints::2.0`): literal component list in `targetgroup` = `4-13`
- **H5** _[dead branch]_ `/subnet1/characterpack2` (`kinefx::characterpack`): non-AB namespaced type (kinefx)
- **H5** _[dead branch]_ `/subnet1/characterunpack2` (`kinefx::characterunpack`): non-AB namespaced type (kinefx)
- **H5** _[dead branch]_ `/subnet1/rigpose1` (`kinefx::rigpose`): non-AB namespaced type (kinefx)

## REVIEW (35)

- **R1** _[dead branch]_ `/flower_01/create_petals/xform2` (`xform`): hand-typed transform: scale=2
- **R7** _[dead branch]_ `/flower_01/create_petals/delete4` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/flower_01/create_petals/xform6` (`xform`): hand-typed transform: sx=0.6, sy=0.9
- **R1** _[dead branch]_ `/flower_01/create_petals/transform1` (`xform`): hand-typed transform: ty=0.193514
- **R1** _[dead branch]_ `/flower_01/transform2` (`xform`): hand-typed transform: scale=0.5
- **R7** `/leaf_01/delete3` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R2** `/leaf_01/curve1` (`curve`): hand-drawn Curve SOP coords `-0.0953905,1.2881,-0.0770805 0.2789,1.10166,-0.053129 0.595777,0.198917,-0.0549502 0.546337,-0.274974,0.0225203 -0.04729`
- **R1** `/leaf_01/xform1` (`xform`): hand-typed transform: sx=0.6, sy=0.9
- **R7** _[dead branch]_ `/flower_02/edit2` (`edit`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/flower_02/xform8` (`xform`): hand-typed transform: sx=0.25, sy=0.25, sz=0.25
- **R7** _[dead branch]_ `/flower_04/delete1` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R2** _[dead branch]_ `/flower_04/curve1` (`curve`): hand-drawn Curve SOP coords `-0.0953905,1.2881,-0.0770805 0.383133,1.29788,-0.0823004 0.68323,1.07519,-0.0209072 1.10239,0.852972,-0.0897884 1.36758,`
- **R1** _[dead branch]_ `/flower_04/xform1` (`xform`): hand-typed transform: sx=0.6, sy=0.9
- **R4** _[dead branch]_ `/flower_04/xform2` (`xform`): absolute node path in `t`: `/obj/flower_models/flower_02/mirror1/originx`
- **R4** _[dead branch]_ `/flower_04/xform2` (`xform`): absolute node path in `p`: `/obj/flower_models/flower_02/mirror1/originx`
- **R7** _[dead branch]_ `/flower_04/subnet1/edit1` (`edit`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/flower_03/delete1` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R2** _[dead branch]_ `/flower_03/curve1` (`curve`): hand-drawn Curve SOP coords `-0.115325,3.17784,-0.0770807 0.553223,2.52247,0.504429 1.13606,0.504816,-0.0897884 0.11233,-0.543914,0 -0.0472969,-1.028`
- **R1** _[dead branch]_ `/flower_03/xform1` (`xform`): hand-typed transform: sx=0.6, sy=0.9
- **R4** _[dead branch]_ `/flower_03/xform2` (`xform`): absolute node path in `t`: `/obj/flower_models/flower_03/mirror1/originx`
- **R4** _[dead branch]_ `/flower_03/xform2` (`xform`): absolute node path in `p`: `/obj/flower_models/flower_03/mirror1/originx`
- **R7** _[dead branch]_ `/flower_03/subnet1/edit1` (`edit`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/leaf_02/delete1` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R2** _[dead branch]_ `/leaf_02/curve1` (`curve`): hand-drawn Curve SOP coords `-0.0953905,1.2881,-0.0770805 0.2789,1.10166,-0.053129 0.595777,0.198917,-0.0549502 0.546337,-0.274974,0.0225203 -0.04729`
- **R1** _[dead branch]_ `/leaf_02/xform1` (`xform`): hand-typed transform: sx=0.6, sy=0.9
- **R4** _[dead branch]_ `/leaf_02/xform2` (`xform`): absolute node path in `t`: `/obj/flower_models/leaf1/mirror1/originx`
- **R4** _[dead branch]_ `/leaf_02/xform2` (`xform`): absolute node path in `p`: `/obj/flower_models/leaf1/mirror1/originx`
- **R7** _[dead branch]_ `/leaf_03/delete1` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R2** _[dead branch]_ `/leaf_03/curve1` (`curve`): hand-drawn Curve SOP coords `-0.0953905,1.2881,-0.0770805 0.673623,1.09598,-0.053129 1.01081,-0.000696182,-0.0549502 0.546337,-0.274974,0.0225203 -0.`
- **R1** _[dead branch]_ `/leaf_03/xform1` (`xform`): hand-typed transform: sx=0.6, sy=0.9
- **R4** _[dead branch]_ `/leaf_03/xform2` (`xform`): absolute node path in `t`: `/obj/flower_models/leaf2/mirror1/originx`
- **R4** _[dead branch]_ `/leaf_03/xform2` (`xform`): absolute node path in `p`: `/obj/flower_models/leaf2/mirror1/originx`
- **R7** _[dead branch]_ `/subnet1/petal_root` (`groupcreate`): small literal index selection `basegroup` = `0` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/subnet1/copyPetals` (`copyxform`): hand-typed transform: ty=-0.001, ry=137.5
- **R1** `/transform1` (`xform`): hand-typed transform: scale=2

## INFO (17)

- **R1** _[dead branch]_ `/flower_01/create_petals/xform2` (`xform`): orientation constant: rx=90
- **R1** `/leaf_01/xform5` (`xform`): orientation constant: rx=-90
- **R1** `/leaf_01/transform1` (`xform`): orientation constant: rx=90
- **I1** `/object_merge4` (`object_merge`): object merge from `../PL_01`
- **I1** `/plant_create_01/object_merge1` (`object_merge`): object merge from `../../FlowerIn`
- **I1** `/plant_create_01/object_merge2` (`object_merge`): object merge from `../../LF_01`
- **I1** `/plant_create_01/object_merge3` (`object_merge`): object merge from `../../FlowerIn`
- **I1** _[dead branch]_ `/plant_create_02/object_merge5` (`object_merge`): object merge from `../../FL_02`
- **I1** _[dead branch]_ `/plant_create_02/object_merge6` (`object_merge`): object merge from `../../FL_01`
- **I1** _[dead branch]_ `/object_merge5` (`object_merge`): object merge from `../PL_02`
- **R1** _[dead branch]_ `/flower_04/xform3` (`xform`): orientation constant: rx=-90
- **R1** _[dead branch]_ `/flower_03/xform3` (`xform`): orientation constant: rx=-90
- **R1** _[dead branch]_ `/leaf_02/xform3` (`xform`): orientation constant: rx=-90
- **I1** _[dead branch]_ `/plant_create_03/object_merge1` (`object_merge`): object merge from `../../FL_01`
- **I1** _[dead branch]_ `/plant_create_03/object_merge2` (`object_merge`): object merge from `../../LF_01`
- **I1** _[dead branch]_ `/plant_create_03/object_merge3` (`object_merge`): object merge from `../../FL_01`
- **I1** _[dead branch]_ `/subnet1/object_merge1` (`object_merge`): object merge from `../CreateSkeletonBase`
