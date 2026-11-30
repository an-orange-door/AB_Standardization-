# WindowGenerator — no-hand-edits check

Source: `C:/abtmp/mx/WindowGenerator_3.1` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 18 |
| FAIL | H3 | 11 |
| INFO | I1 | 74 |
| INFO | I2 | 1 |
| INFO | R1 | 3 |
| REVIEW | R1 | 22 |
| REVIEW | R10 | 1 |
| REVIEW | R7 | 17 |

## FAIL (29)

- **H3** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/polyextrude16` (`polyextrude::2.0`): literal component list in `group` = `p11-10-9-7-5-3-0-1-2-4-6-8-11`
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/edit1` (`edit`): literal component list in `group` = `123-166`
- **H3** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/group1` (`groupcreate`): literal component list in `basegroup` = `p75-78-77-76-75 p74-73-72-71-74 p67-70-69-68-67 p66-65-64-63-66 p59-62-61-60-59 p58-57-56-55-58 p51-52-53-54-51 p48-47-50-49-48`
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit1` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit2` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit3` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit4` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit2` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit3` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polyextrude19` (`polyextrude::2.0`): literal component list in `group` = `11 26-27`
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit4` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit4` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit4` (`edit`): literal component list in `group` = `p32-35 p37-32 p37-38`
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit5` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit6` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit7` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polysplit8` (`polysplit::2.0`): hand-edit node type
- **H3** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polyextrude20` (`polyextrude::2.0`): literal component list in `group` = `35 37 39`
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit5` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit5` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/group3` (`groupcreate`): literal component list in `basegroup` = `p27-28 p12-8-27 p38-37-48 p56-32-35 p38-23-16-17 p18-19-20-21-22-39-38 p54-66-64-62 p61-65-67-53 p28-23 p44-28 p54-44 p53-54 p29-40 p53-40 p35-34 p35-15-11-7-4-10-14-0-3-34-33-57 p49-36-39 p0-1-59 p51`
- **H3** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/BottomAdjustPoints` (`groupcreate`): literal component list in `basegroup` = `4-7`
- **H3** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/BottomAdjustPoints` (`groupcreate`): literal component list in `basegroup` = `4-7`
- **H3** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/BottomAdjustPoints` (`groupcreate`): literal component list in `basegroup` = `4-7`
- **H3** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/BottomAdjustPoints` (`groupcreate`): literal component list in `basegroup` = `4-7`

## REVIEW (40)

- **R1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/transform1` (`xform`): hand-typed transform: sz=10
- **R1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/transform2` (`xform`): hand-typed transform: sz=10
- **R1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/transform2` (`xform`): hand-typed transform: sy=1.05
- **R1** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/transform3` (`xform`): hand-typed transform: sz=-1
- **R7** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polyextrude17` (`polyextrude::2.0`): small literal index selection `group` = `2 7` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/polyextrude18` (`polyextrude::2.0`): small literal index selection `group` = `23` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit2` (`edit`): small literal index selection `group` = `19` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/blast1` (`blast`): small literal index selection `group` = `19` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/blast2` (`blast`): small literal index selection `group` = `28` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit3` (`edit`): small literal index selection `group` = `35` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/blast3` (`blast`): small literal index selection `group` = `59` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/blast4` (`blast`): small literal index selection `group` = `45` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/subnet2/edit5` (`edit`): small literal index selection `group` = `53` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/blast1` (`blast`): small literal index selection `group` = `67` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateRectangularWindows/CreateRectWindows/subnet3/blast2` (`blast`): small literal index selection `group` = `63` (holds only while upstream topology is fixed)
- **R1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/transform1` (`xform`): hand-typed transform: sx=1.1, sz=1.4
- **R1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/transform5` (`xform`): hand-typed transform: sy=0.8
- **R1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/transform7` (`xform`): hand-typed transform: sx=1.1, sz=1.4
- **R1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/transform1` (`xform`): hand-typed transform: sx=1.1, sz=1.4
- **R1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/transform5` (`xform`): hand-typed transform: sy=0.8
- **R1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/transform7` (`xform`): hand-typed transform: sx=1.1, sz=1.4
- **R7** `/CreateRoundTopWindows/CreateRoundTopWindows/group3` (`groupcreate`): small literal index selection `basegroup` = `1 3` (holds only while upstream topology is fixed)
- **R7** `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/delete4` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/delete5` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateRoundTopWindows/CreateRoundTopWindows/subnet1/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/transform1` (`xform`): hand-typed transform: sx=1.1, sz=1.4
- **R1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/transform5` (`xform`): hand-typed transform: sy=0.8
- **R1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/transform7` (`xform`): hand-typed transform: sx=1.1, sz=1.4
- **R1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/transform1` (`xform`): hand-typed transform: sx=1.1, sz=1.4
- **R1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/transform5` (`xform`): hand-typed transform: sy=0.8
- **R1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/transform7` (`xform`): hand-typed transform: sx=1.1, sz=1.4
- **R1** `/CreateBayWindows/transform2` (`xform`): hand-typed transform: scale=1.04
- **R10** `/CreateBayWindows/transform3` (`xform`): fused literal in `t`: `ch("../CONTROL/UpperTrimHeight")0000000000000001`
- **R1** `/CreateBayWindows/transform4` (`xform`): hand-typed transform: scale=0.9
- **R1** `/CreateBayWindows/transform6` (`xform`): hand-typed transform: scale=0.2
- **R1** `/CreateBayWindows/transform7` (`xform`): hand-typed transform: scale=1.04
- **R1** `/CreateBayWindows/transform9` (`xform`): hand-typed transform: scale=0.9
- **R1** `/CreateBayWindows/transform11` (`xform`): hand-typed transform: scale=0.1

## INFO (78)

- **I1** `/CreateCasement/object_merge1` (`object_merge`): object merge from `../../WindowBaseOut`
- **I1** `/CreateWinPane/object_merge1` (`object_merge`): object merge from `../../WindowBaseOut`
- **I1** `/CreateRectangularWindows/object_merge2` (`object_merge`): object merge from `../../WindowCasingOut`
- **I1** `/CreateRectangularWindows/object_merge3` (`object_merge`): object merge from `../WindowOut`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/object_merge1` (`object_merge`): object merge from `../../../../WindowPlaneOut`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge1` (`object_merge`): object merge from `../../WindowGlass`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge2` (`object_merge`): object merge from `../HorizMullionOut`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge3` (`object_merge`): object merge from `../VertMullionOut`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge4` (`object_merge`): object merge from `../HorizMullionOut`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge5` (`object_merge`): object merge from `../VertMullionOut`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge6` (`object_merge`): object merge from `../HorizMullOut_01`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge7` (`object_merge`): object merge from `../HorizMullOut_02`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/HorizMullionIn` (`object_merge`): object merge from `../HorizMullOutToBool`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/HorizMullionIn1` (`object_merge`): object merge from `../VertMullOutToBool`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge8` (`object_merge`): object merge from `../VertMullOut_01`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreateMullions/object_merge9` (`object_merge`): object merge from `../VertMullOut_02`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Casement/object_merge2` (`object_merge`): object merge from `../../WindowGlass`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/CreatWindowFrame/object_merge2` (`object_merge`): object merge from `../../WindowFrame`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Awning/object_merge2` (`object_merge`): object merge from `../../WindowGlass`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SingleWindow/Jalousie/object_merge2` (`object_merge`): object merge from `../../WindowGlass`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SplitVertWindow/object_merge1` (`object_merge`): object merge from `../../../../WindowPlaneOut`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SpliHorizWindow/object_merge1` (`object_merge`): object merge from `../../../../WindowPlaneOut`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SpitVertTwoRight/object_merge1` (`object_merge`): object merge from `../../../../WindowPlaneOut`
- **I1** `/CreateRectangularWindows/CreateRectWindows/SplitVertTwoLeft/object_merge1` (`object_merge`): object merge from `../../../../WindowPlaneOut`
- **I1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimSidesIn1` (`object_merge`): object merge from `../TrimSidesOut`
- **I1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimSidesIn2` (`object_merge`): object merge from `../TrimSidesOut`
- **I1** _[dead branch]_ `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimSidesIn3` (`object_merge`): object merge from `../TrimSidesOut`
- **I1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimTopIn1` (`object_merge`): object merge from `../TrimTopOut`
- **I1** _[dead branch]_ `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimTopIn2` (`object_merge`): object merge from `../TrimTopOut`
- **I1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimTopIn3` (`object_merge`): object merge from `../TrimTopOut`
- **I1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_02/TrimDetails1In1` (`object_merge`): object merge from `../TrimDetails1Out`
- **I1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimSidesIn1` (`object_merge`): object merge from `../TrimSidesOut`
- **I1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimSidesIn2` (`object_merge`): object merge from `../TrimSidesOut`
- **I1** _[dead branch]_ `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimSidesIn3` (`object_merge`): object merge from `../TrimSidesOut`
- **I1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimTopIn1` (`object_merge`): object merge from `../TrimTopOut`
- **I1** _[dead branch]_ `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimTopIn2` (`object_merge`): object merge from `../TrimTopOut`
- **I1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimTopIn3` (`object_merge`): object merge from `../TrimTopOut`
- **I1** `/CreateRectangularWindows/CreateWindowTrim/TrimStyle_01/TrimDetails1In1` (`object_merge`): object merge from `../TrimDetails1Out`
- **I1** `/CreateRectangularWindows/WindowTrimIn` (`object_merge`): object merge from `../WindowTrim`
- **I1** `/CreateRoundTopWindows/object_merge2` (`object_merge`): object merge from `../../WindowCasingOut`
- **I1** `/CreateRoundTopWindows/object_merge3` (`object_merge`): object merge from `../WindowOut`
- **I1** `/CreateRoundTopWindows/CreateRoundTopWindows/SingleWindow/object_merge1` (`object_merge`): object merge from `../../../../WindowPlaneOut`
- **I1** `/CreateRoundTopWindows/CreateRoundTopWindows/SplitVertWindow/object_merge1` (`object_merge`): object merge from `../../../../WindowPlaneOut`
- **I1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimSidesIn1` (`object_merge`): object merge from `../TrimSidesOut`
- **I1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimSidesIn2` (`object_merge`): object merge from `../TrimSidesOut`
- **I1** _[dead branch]_ `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimSidesIn3` (`object_merge`): object merge from `../TrimSidesOut`
- **I1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimTopIn1` (`object_merge`): object merge from `../TrimTopOut`
- **I1** _[dead branch]_ `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimTopIn2` (`object_merge`): object merge from `../TrimTopOut`
- **I1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimTopIn3` (`object_merge`): object merge from `../TrimTopOut`
- **I1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_02/TrimDetails1In1` (`object_merge`): object merge from `../TrimDetails1Out`
- **I1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimSidesIn1` (`object_merge`): object merge from `../TrimSidesOut`
- **I1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimSidesIn2` (`object_merge`): object merge from `../TrimSidesOut`
- **I1** _[dead branch]_ `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimSidesIn3` (`object_merge`): object merge from `../TrimSidesOut`
- **I1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimTopIn1` (`object_merge`): object merge from `../TrimTopOut`
- **I1** _[dead branch]_ `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimTopIn2` (`object_merge`): object merge from `../TrimTopOut`
- **I1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimTopIn3` (`object_merge`): object merge from `../TrimTopOut`
- **I1** `/CreateRoundTopWindows/CreateWindowTrim/TrimStyle_01/TrimDetails1In1` (`object_merge`): object merge from `../TrimDetails1Out`
- **I1** `/CreateRoundTopWindows/WindowTrimIn` (`object_merge`): object merge from `../WindowTrim`
- **I1** `/CreateBayWindows/object_merge1` (`object_merge`): object merge from `../WindowBaseOut`
- **R1** `/CreateBayWindows/transform13` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/CreateBayWindows/object_merge2` (`object_merge`): object merge from `../LowerTrimDetailedOut`
- **I1** `/CreateBayWindows/object_merge3` (`object_merge`): object merge from `../LowerDetailOut`
- **I1** `/CreateBayWindows/MainCircleIn1` (`object_merge`): object merge from `../MainCircleOut`
- **I1** `/CreateBayWindows/MainCircleIn2` (`object_merge`): object merge from `../MainCircleOut`
- **I1** `/CreateBayWindows/LastCurveIn1` (`object_merge`): object merge from `../LastCurveOut1`
- **I1** `/CreateBayWindows/LastCurveIn2` (`object_merge`): object merge from `../LastCurveOut2`
- **I1** `/CreateBayWindows/LastCurveIn3` (`object_merge`): object merge from `../LastCurveOut3`
- **I1** `/CreateBayWindows/object_merge4` (`object_merge`): object merge from `../WindowWallOut`
- **I1** `/CreateBayWindows/object_merge7` (`object_merge`): object merge from `../LowerTrimOut1`
- **R1** `/CreateBayWindows/transform17` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/CreateBayWindows/object_merge8` (`object_merge`): object merge from `../UpperTrimDetailedOut`
- **I1** `/CreateBayWindows/object_merge9` (`object_merge`): object merge from `../UpperDetailOut1`
- **I1** `/CreateBayWindows/object_merge5` (`object_merge`): object merge from `../LowerTrimOut`
- **I1** `/CreateBayWindows/object_merge10` (`object_merge`): object merge from `../UpperTrimOut1`
- **I1** `/CreateBayWindows/object_merge11` (`object_merge`): object merge from `../UpperTrimOut`
- **R1** `/CreateBayWindows/transform21` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/CreateBayWindows/object_merge12` (`object_merge`): object merge from `../UpperDetailOut2`
- **I2** `(interface)` (`DialogScript`): 6 interface parm(s) no node references: WIN_MaterialStyle, UV_layout, lightmaps_on, vis_uv, AwningTopOpen, AwningBottomOpen
