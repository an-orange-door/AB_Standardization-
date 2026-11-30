# FancyCurves — no-hand-edits check

Source: `C:/abtmp/mx/FancyCurves_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 2 |
| FAIL | H3 | 2 |
| INFO | I1 | 12 |
| INFO | I2 | 1 |
| INFO | R1 | 15 |
| REVIEW | R1 | 5 |
| REVIEW | R10 | 1 |
| REVIEW | R11 | 2 |
| REVIEW | R15 | 5 |
| REVIEW | R2 | 7 |
| REVIEW | R7 | 7 |

## FAIL (4)

- **H3** `/cornice/cornice_01_create/BevPts1` (`groupcreate`): literal component list in `basegroup` = `2 3 4 5 6`
- **H3** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p17-18 p35-36 p53-54`
- **H1** `/crown/crown_create_01/edit1` (`edit`): hand-edit node type
- **H1** `/crown/crown_create_01/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (27)

- **R7** `/cornice/cornice_01_create/transform11` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/cornice/cornice_01_create/transform12` (`xform`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R10** `/cornice/cornice_01_create/transform12` (`xform`): fused literal in `t`: `ch("../../../MainCurveAjust2")0000000000000001`
- **R7** `/cornice/cornice_01_create/BevPts2` (`groupcreate`): small literal index selection `basegroup` = `1 2` (holds only while upstream topology is fixed)
- **R7** `/CreateDoorTrim/MoldingStyle_01/copytopoints1` (`copytopoints::2.0`): small literal index selection `targetgroup` = `2` (holds only while upstream topology is fixed)
- **R1** `/CreateDoorTrim/MoldingStyle_01/transform13` (`xform`): hand-typed transform: ry=-38.070389235469364
- **R2** `/CreateDoorTrim/MoldingStyle_01/add2` (`add`): family `pt` part-expression, part-literal: pt2[0]=-0.1
- **R1** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves/transform2` (`xform`): hand-typed transform: tx=-0.125
- **R15** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves/group1` (`groupcreate`): group by bounding box with typed size/centre: 0.22005073726177216 0.2 0.2216835767030716 3.3352524042129517e-5 0 0.00254752114
- **R15** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/group2` (`groupcreate`): group by bounding box with typed size/centre: 0.137 0.137 0.137 0.125 0 0
- **R15** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/group3` (`groupcreate`): group by bounding box with typed size/centre: 0.137 0.137 0.137 -0.125 0 0
- **R15** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/group4` (`groupcreate`): group by bounding box with typed size/centre: 0.137 0.137 0.137 0 0 -0.125
- **R15** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_01/InsideCurves/group5` (`groupcreate`): group by bounding box with typed size/centre: 0.137 0.137 0.137 0 0 0.125
- **R1** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_02/transform5` (`xform`): hand-typed transform: rz=22, scale=0.925
- **R1** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_02/transform6` (`xform`): hand-typed transform: scale=4.68
- **R2** `/base/base_molding_create_1/add1` (`add`): family `pt` part-expression, part-literal: pt0[2]=0.2, pt1[1]=0.5
- **R7** `/base/base_molding_create_1/copytopoints1` (`copytopoints::2.0`): small literal index selection `targetgroup` = `5` (holds only while upstream topology is fixed)
- **R2** `/base/base_molding_create_1/add2` (`add`): family `pt` part-expression, part-literal: pt1[1]=0.05, pt2[0]=0.05, pt2[2]=-0.15
- **R2** `/base/base_molding_create_2/curve1` (`curve`): hand-drawn Curve SOP coords `0,0,0 0,1,0 0.1,1,0 0.1,0.6,0 0.2,0.5,0 0.2,0.2,0 0.3,0.2,0 0.3,0,0 `
- **R7** `/base/base_molding_create_2/bevPt1` (`groupcreate`): small literal index selection `basegroup` = `2 6` (holds only while upstream topology is fixed)
- **R1** `/base/base_molding_create_2/transform1` (`xform`): hand-typed transform: scale=0.4
- **R2** `/crown/crown_create_01/curve1` (`curve`): hand-drawn Curve SOP coords `0,0,0 0,0.075,0 0.4,0.35,0 0.5,0.35,0 0.5,0.3,0 0.45,0.3,0 0.45,0.25,0 0.425,0.25,0 `
- **R2** `/crown/crown_create_01/curve2` (`curve`): hand-drawn Curve SOP coords `0.425,0.25,0 0.35,0.225,0 0.25,0.15,0 0.251357,0.104072,0 `
- **R2** `/crown/crown_create_01/curve3` (`curve`): hand-drawn Curve SOP coords `0.25,0.1,0 0.225,0.1,0 0.225,0.075,0 0.175,0.075,0 0.175,0.025,0 0.075,0.025,0 0.075,0,0 0,0,0 `
- **R7** `/crown/crown_create_01/edit1` (`edit`): small literal index selection `group` = `3` (holds only while upstream topology is fixed)
- **R11** `/cornice` (`subnet`): no Output node and the display flag is on `cornice_01_create`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/CreateColumnCurves` (`subnet`): no Output node and the display flag is on `CreateColumnCurve_03`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (28)

- **R1** `/CreateDoorTrim/MoldingStyle_01/transform4` (`xform`): orientation / collapse constant: rx=-90
- **R1** `/CreateDoorTrim/MoldingStyle_02/transform1` (`xform`): orientation / collapse constant: ry=-90
- **R1** `/CreateDoorTrim/MoldingStyle_02/transform15` (`xform`): orientation / collapse constant: rx=180
- **R1** `/CreateDoorTrim/MoldingStyle_02/transform16` (`xform`): orientation / collapse constant: rx=90
- **I1** `/CreateDoorTrim/object_merge1` (`object_merge`): object merge from `../MoldingStyleOut_01`
- **I1** `/CreateDoorTrim/object_merge2` (`object_merge`): object merge from `../MoldingStyleOut_02`
- **R1** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_01/OutsideCurves/copy2` (`copyxform`): orientation / collapse constant: ry=90
- **R1** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_01/transform1` (`xform`): orientation / collapse constant: rx=-90
- **R1** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_02/transform1` (`xform`): orientation / collapse constant: ry=180
- **R1** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_02/copy1` (`copyxform`): orientation / collapse constant: rz=90
- **R1** _[dead branch]_ `/CreateColumnCurves/CreateColumnCurve_02/copy2` (`copyxform`): orientation / collapse constant: rz=90
- **R1** `/CreateColumnCurves/CreateColumnCurve_03/transform1` (`xform`): orientation / collapse constant: ry=180
- **R1** `/CreateColumnCurves/CreateColumnCurve_03/copy1` (`copyxform`): orientation / collapse constant: rz=90
- **I1** `/MoldingIn` (`object_merge`): object merge from `../DoorTrimOut`
- **I1** `/object_merge5` (`object_merge`): object merge from `../ColumnsOut`
- **I1** `/object_merge6` (`object_merge`): object merge from `../CrownMoldingOut`
- **I1** `/base/base_molding_create_1/object_merge1` (`object_merge`): object merge from `../LOWER_BASE_OUT`
- **I1** `/base/base_molding_create_1/object_merge2` (`object_merge`): object merge from `../LOWER_BASE_OUT`
- **I1** `/base/base_molding_create_1/object_merge4` (`object_merge`): object merge from `../ARC_OUT2`
- **I1** `/base/base_molding_create_1/object_merge5` (`object_merge`): object merge from `../ARC_OUT2`
- **R1** `/base/base_molding_create_1/transform4` (`xform`): orientation / collapse constant: sx=0 (collapse/flatten)
- **R1** `/base/base_molding_create_1/transform5` (`xform`): orientation / collapse constant: ry=90
- **I1** `/object_merge7` (`object_merge`): object merge from `../CorniceMoldingOut`
- **I1** `/object_merge8` (`object_merge`): object merge from `../BaseMoldingOut`
- **R1** `/transform1` (`xform`): orientation / collapse constant: rx=-90
- **R1** `/transform2` (`xform`): orientation / collapse constant: ry=90
- **I1** `/object_merge9` (`object_merge`): object merge from `../MidFloorTrimOut`
- **I2** `(interface)` (`DialogScript`): 3 interface parm(s) no node references: divs5, length, divs4
