# DomeGenerator — no-hand-edits check

Source: `C:/abtmp/mx/DomeGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 2 |
| FAIL | H3 | 2 |
| INFO | I1 | 33 |
| INFO | R1 | 16 |
| REVIEW | R1 | 38 |
| REVIEW | R10 | 2 |
| REVIEW | R11 | 1 |
| REVIEW | R12 | 1 |
| REVIEW | R15 | 5 |
| REVIEW | R2 | 7 |
| REVIEW | R5 | 1 |
| REVIEW | R7 | 7 |
| REVIEW | R9 | 1 |

## FAIL (4)

- **H3** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/BevPts1` (`groupcreate`): literal component list in `basegroup` = `2 3 4 5 6`
- **H3** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p17-18 p35-36 p53-54`
- **H1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01/edit1` (`edit`): hand-edit node type
- **H1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (63)

- **R1** `/Renaissance/CreateDomeWalls/transform2` (`xform`): hand-typed transform: ty=4
- **R1** `/Renaissance/CreateDomeWalls/transform3` (`xform`): hand-typed transform: ty=4
- **R1** `/Renaissance/CreateDomeWalls/transform4` (`xform`): hand-typed transform: ty=6, scale=0.94999999999999996
- **R1** `/Renaissance/CreateDomeWalls/transform6` (`xform`): hand-typed transform: ty=10, scale=0.20000000000000001
- **R10** `/Renaissance/CreateDomeWalls/primitive1` (`primitive`): fused literal in `s`: `ch("sx")0000000000000002`
- **R5** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2` (`AB::FancyCurves::2.0`): nested HDA instance is UNLOCKED (edited in place)
- **R7** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/transform11` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/transform12` (`xform`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R10** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/transform12` (`xform`): fused literal in `t`: `ch("../../../MainCurveAjust2")0000000000000001`
- **R7** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice/cornice_01_create/BevPts2` (`groupcreate`): small literal index selection `basegroup` = `1 2` (holds only while upstream topology is fixed)
- **R7** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/copytopoints1` (`copytopoints::2.0`): small literal index selection `targetgroup` = `2` (holds only while upstream topology is fixed)
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/transform13` (`xform`): hand-typed transform: ry=-38.070389235469364
- **R2** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/add2` (`add`): family `pt` part-expression, part-literal: pt2[0]=-0.10000000000000001
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet5/transform2` (`xform`): hand-typed transform: tx=-0.125
- **R15** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet5/group1` (`groupcreate`): group by bounding box with typed size/centre: 0.22005073726177216 0.20000000000000001 0.22168357670307159 3.3352524042129517e-
- **R15** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2/group2` (`groupcreate`): group by bounding box with typed size/centre: 0.13700000000000001 0.13700000000000001 0.13700000000000001 0.125 0 0
- **R15** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2/group3` (`groupcreate`): group by bounding box with typed size/centre: 0.13700000000000001 0.13700000000000001 0.13700000000000001 -0.125 0 0
- **R15** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2/group4` (`groupcreate`): group by bounding box with typed size/centre: 0.13700000000000001 0.13700000000000001 0.13700000000000001 0 0 -0.125
- **R15** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet2/group5` (`groupcreate`): group by bounding box with typed size/centre: 0.13700000000000001 0.13700000000000001 0.13700000000000001 0 0 0.125
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/transform5` (`xform`): hand-typed transform: rz=22, scale=0.92500000000000004
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/transform6` (`xform`): hand-typed transform: scale=4.6799999999999997
- **R2** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/add1` (`add`): family `pt` part-expression, part-literal: pt0[2]=0.20000000000000001, pt1[1]=0.5
- **R7** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/copytopoints1` (`copytopoints::2.0`): small literal index selection `targetgroup` = `5` (holds only while upstream topology is fixed)
- **R2** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/add2` (`add`): family `pt` part-expression, part-literal: pt1[1]=0.050000000000000003, pt2[0]=0.050000000000000003, pt2[2]=-0.14999999999999999
- **R2** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_2/curve1` (`curve`): hand-drawn Curve SOP coords `0,0,0 0,1,0 0.1,1,0 0.1,0.6,0 0.2,0.5,0 0.2,0.2,0 0.3,0.2,0 0.3,0,0 `
- **R7** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_2/bevPt1` (`groupcreate`): small literal index selection `basegroup` = `2 6` (holds only while upstream topology is fixed)
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_2/transform1` (`xform`): hand-typed transform: scale=0.40000000000000002
- **R2** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01/curve1` (`curve`): hand-drawn Curve SOP coords `0,0,0 0,0.075,0 0.4,0.35,0 0.5,0.35,0 0.5,0.3,0 0.45,0.3,0 0.45,0.25,0 0.425,0.25,0 `
- **R2** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01/curve2` (`curve`): hand-drawn Curve SOP coords `0.425,0.25,0 0.35,0.225,0 0.25,0.15,0 0.251357,0.104072,0 `
- **R2** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01/curve3` (`curve`): hand-drawn Curve SOP coords `0.25,0.1,0 0.225,0.1,0 0.225,0.075,0 0.175,0.075,0 0.175,0.025,0 0.075,0.025,0 0.075,0,0 0,0,0 `
- **R7** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/crown/crown_create_01/edit1` (`edit`): small literal index selection `group` = `3` (holds only while upstream topology is fixed)
- **R1** `/OnionDome/transform1` (`xform`): hand-typed transform: scale=0.84999999999999998
- **R1** `/OnionDome/transform2` (`xform`): hand-typed transform: ty=10, scale=1.49
- **R1** `/OnionDome/transform3` (`xform`): hand-typed transform: ty=20, scale=1.6000000000000001
- **R1** `/OnionDome/transform4` (`xform`): hand-typed transform: ty=21.866523742675781, scale=0.20000000000000001
- **R1** `/OnionDome/transform5` (`xform`): hand-typed transform: ty=26.542102813720703, scale=0.29999999999999999
- **R1** `/OnionDome/transform7` (`xform`): hand-typed transform: ty=2, scale=0.80000000000000004
- **R1** `/OnionDome/transform9` (`xform`): hand-typed transform: ty=6, scale=0.5
- **R1** `/OnionDome/transform10` (`xform`): hand-typed transform: ty=10, scale=0.67000000000000004
- **R1** `/OnionDome/transform11` (`xform`): hand-typed transform: ty=0.3200836181640625, scale=1.78
- **R1** `/OnionDome/transform12` (`xform`): hand-typed transform: ty=0.931793212890625, scale=1.3999999999999999
- **R1** `/OnionDome/transform13` (`xform`): hand-typed transform: ty=0.9197998046875, scale=0.75
- **R1** `/OnionDome/transform14` (`xform`): hand-typed transform: ty=0.4197998046875, scale=0.40000000000000002
- **R1** `/MiddleEastern/transform2` (`xform`): hand-typed transform: ty=10
- **R1** `/MiddleEastern/transform5` (`xform`): hand-typed transform: ty=10, scale=0.089999999999999997
- **R1** `/MiddleEastern/transform1` (`xform`): hand-typed transform: ty=0.202880859375
- **R1** `/MiddleEastern/transform7` (`xform`): hand-typed transform: ty=0.7526092529296875, scale=0.34000000000000002
- **R1** `/MiddleEastern/transform8` (`xform`): hand-typed transform: ty=0.7526092529296875
- **R1** `/MiddleEastern/transform10` (`xform`): hand-typed transform: ty=1.0777473449707031, scale=2.21
- **R1** `/MiddleEastern/transform11` (`xform`): hand-typed transform: ty=1.3378944396972656, scale=0.40000000000000002
- **R1** `/MiddleEastern/transform13` (`xform`): hand-typed transform: ty=0.22298049926757812, scale=1.29
- **R1** `/MiddleEastern/transform14` (`xform`): hand-typed transform: ty=0.22298049926757812, scale=0.79000000000000004
- **R1** `/MiddleEastern/transform16` (`xform`): hand-typed transform: ty=0.69999999999999996, scale=2.21
- **R1** `/MiddleEastern/transform17` (`xform`): hand-typed transform: ty=1, scale=0.40000000000000002
- **R1** `/MiddleEastern/transform19` (`xform`): hand-typed transform: ty=0.22298049926757812, scale=1.29
- **R1** `/MiddleEastern/transform20` (`xform`): hand-typed transform: ty=0.22298049926757812, scale=0.79000000000000004
- **R1** `/MiddleEastern/transform22` (`xform`): hand-typed transform: ty=0.69999999999999996, scale=2.21
- **R1** `/MiddleEastern/transform23` (`xform`): hand-typed transform: ty=1, scale=0.40000000000000002
- **R1** `/MiddleEastern/transform25` (`xform`): hand-typed transform: ty=0.22298049926757812, scale=1.29
- **R1** `/MiddleEastern/transform26` (`xform`): hand-typed transform: ty=0.22298049926757812, scale=0.79000000000000004
- **R9** _[dead branch]_ `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/fuse2` (`fuse::2.0`): `tol3d` references `tol3d` on `/Renaissance/CreateVerticalDomeTrim/FancyCurves2`, which has no such parm - evaluates to 0
- **R11** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/cornice` (`subnet`): no Output node and the display flag is on `cornice_01_create`, which feeds other nodes - the network returns it and bypasses what follows
- **R12** `/switch1` (`switch`): menu `DomeStyle` has 4 entries but this Switch has 3 inputs

## INFO (49)

- **I1** `/Renaissance/CreateDomeWalls/object_merge1` (`object_merge`): object merge from `../DomeLowerOut`
- **I1** `/Renaissance/CreateDomeWalls/DomeLowerIn` (`object_merge`): object merge from `../DomeLowerOut`
- **I1** `/Renaissance/CreateDomeWalls/DomeUpperIn` (`object_merge`): object merge from `../DomeUpperOut`
- **I1** `/Renaissance/CreateDomeWalls/DomeLowerTrimIn` (`object_merge`): object merge from `../DomeLowerTrimOut`
- **I1** `/Renaissance/CreateVerticalDomeTrim/DomeUpperIn1` (`object_merge`): object merge from `../../CreateDomeWalls/DomeNurbsUpperOut`
- **I1** `/Renaissance/CreateVerticalDomeTrim/DomeLowerIn1` (`object_merge`): object merge from `../../CreateDomeWalls/DomeLowerNurbsOut`
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_01/transform4` (`xform`): orientation / collapse constant: rx=-90
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/transform1` (`xform`): orientation / collapse constant: ry=-90
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/transform15` (`xform`): orientation / collapse constant: rx=180
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/MoldingStyle_02/transform16` (`xform`): orientation / collapse constant: rx=90
- **I1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/object_merge1` (`object_merge`): object merge from `../MoldingStyleOut_01`
- **I1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateDoorTrim/object_merge2` (`object_merge`): object merge from `../MoldingStyleOut_02`
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/subnet5/copy2` (`copyxform`): orientation / collapse constant: ry=90
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create1/transform1` (`xform`): orientation / collapse constant: rx=-90
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/transform1` (`xform`): orientation / collapse constant: ry=180
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/copy1` (`copyxform`): orientation / collapse constant: rz=90
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create2/copy2` (`copyxform`): orientation / collapse constant: rz=90
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/transform1` (`xform`): orientation / collapse constant: ry=180
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/CreateColumnCurves/col_curve_create3/copy1` (`copyxform`): orientation / collapse constant: rz=90
- **I1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/MoldingIn` (`object_merge`): object merge from `../DoorTrimOut`
- **I1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/object_merge5` (`object_merge`): object merge from `../ColumnsOut`
- **I1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/object_merge6` (`object_merge`): object merge from `../CrownMoldingOut`
- **I1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/object_merge1` (`object_merge`): object merge from `../LOWER_BASE_OUT`
- **I1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/object_merge2` (`object_merge`): object merge from `../LOWER_BASE_OUT`
- **I1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/object_merge4` (`object_merge`): object merge from `../ARC_OUT2`
- **I1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/object_merge5` (`object_merge`): object merge from `../ARC_OUT2`
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/transform4` (`xform`): orientation / collapse constant: sx=0 (collapse/flatten)
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/base/base_molding_create_1/transform5` (`xform`): orientation / collapse constant: ry=90
- **I1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/object_merge7` (`object_merge`): object merge from `../CorniceMoldingOut`
- **I1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/object_merge8` (`object_merge`): object merge from `../BaseMoldingOut`
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/transform1` (`xform`): orientation / collapse constant: rx=-90
- **R1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/transform2` (`xform`): orientation / collapse constant: ry=90
- **I1** `/Renaissance/CreateVerticalDomeTrim/FancyCurves2/object_merge9` (`object_merge`): object merge from `../MidFloorTrimOut`
- **R1** `/Renaissance/CreateDomeTopTrim/transform1` (`xform`): orientation / collapse constant: rz=180
- **I1** `/Renaissance/CreateDomeTopTrim/DomeUpperIn2` (`object_merge`): object merge from `../../CreateDomeWalls/DomeNurbsUpperOut`
- **I1** `/Renaissance/AssembleDome/object_merge1` (`object_merge`): object merge from `../../VerticalDomeTrimOut`
- **I1** `/Renaissance/AssembleDome/object_merge2` (`object_merge`): object merge from `../../DomeWallsOut`
- **I1** `/Renaissance/AssembleDome/object_merge3` (`object_merge`): object merge from `../../DomeTopTrimOut`
- **I1** `/Renaissance/AssembleDome/object_merge4` (`object_merge`): object merge from `../../DomeCapDetailOut`
- **I1** `/OnionDome/DomeIn1` (`object_merge`): object merge from `../DomeOut`
- **I1** `/OnionDome/DomeTopDetailIn` (`object_merge`): object merge from `../DomeTopDetail`
- **I1** `/MiddleEastern/DomeIn1` (`object_merge`): object merge from `../DomeOut`
- **I1** `/MiddleEastern/TopDetailBaseIn` (`object_merge`): object merge from `../TopDetailBaseOut`
- **I1** `/MiddleEastern/TopDetailOrbIn_01` (`object_merge`): object merge from `../TopDetailOrb_01`
- **I1** `/MiddleEastern/TopDetailOrbIn_02` (`object_merge`): object merge from `../TopDetailBand_01`
- **I1** `/MiddleEastern/TopDetailOrb_02_In` (`object_merge`): object merge from `../TopDetailOrb_02`
- **I1** `/MiddleEastern/TopDetailBand_02_In1` (`object_merge`): object merge from `../TopDetailBand_02`
- **I1** `/MiddleEastern/TopDetailOrb_03_In` (`object_merge`): object merge from `../TopDetailOrb_03`
- **I1** `/MiddleEastern/TopDetailBand_03_In` (`object_merge`): object merge from `../TopDetailBand_03`
