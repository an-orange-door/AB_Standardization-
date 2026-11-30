# CommercialSignGenerator — no-hand-edits check

Source: `C:/abtmp/mx/CommercialSignGenerator_4.8` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 20 |
| FAIL | H2 | 5 |
| FAIL | H3 | 24 |
| FAIL | H5 | 1 |
| INFO | I1 | 35 |
| INFO | I2 | 1 |
| INFO | R1 | 21 |
| REVIEW | R1 | 39 |
| REVIEW | R11 | 2 |
| REVIEW | R12 | 2 |
| REVIEW | R15 | 1 |
| REVIEW | R2 | 12 |
| REVIEW | R3 | 7 |
| REVIEW | R6 | 2 |
| REVIEW | R7 | 23 |
| REVIEW | R8 | 54 |
| REVIEW | R9 | 4 |

## FAIL (50)

- **H3** `/SignShapes/Rectangular/PointBev1` (`groupcreate`): literal component list in `basegroup` = `2 4 6`
- **H1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/edit3` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/edit3` (`edit`): literal component list in `group` = `0-1 8`
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/dissolve2` (`dissolve::2.0`): literal component list in `group` = `p22-23`
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/group4` (`groupcreate`): literal component list in `basegroup` = `42 41 40 39 38 37 6 5 4 3 2 1 23 22 21 20 24`
- **H1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/edit6` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/edit6` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/dissolve3` (`dissolve::2.0`): literal component list in `group` = `p0-26`
- **H1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/edit7` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/edit7` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/group2` (`groupcreate`): literal component list in `basegroup` = `p258-265 p258-781-697-212-211-692-391-6 p264-226 p381-382-383-373 p226-738-739-381 p387-373 p387-388-5 p77-74-490-430-4 p77-498-742-227 p263-227-228-229-746-547-110-83-516-426-35 p40-439-552-112-115-5`
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/clean_up_sides/group1` (`groupcreate`): literal component list in `basegroup` = `p513-500 p541-548 p692-709 p784-773 p699-710 p791-774 p708-693 p772-785 p698-711 p790-775 p697-712 p789-776 p696-713 p788-777 p695-714 p787-778 p694-715 p786-779 p503-514 p551-542 p502-515 p550-543 p3`
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/blast1` (`blast`): literal component list in `group` = `82-115 134-201 390-485 534-725`
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/blast2` (`blast`): literal component list in `group` = `82-115 134-201 390-485 534-725`
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/blast3` (`blast`): literal component list in `group` = `82-99 288-335`
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/clean_up_fronts/blast4` (`blast`): literal component list in `group` = `82-99 288-335`
- **H2** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet1/curve4` (`curve`): saved data files: curve4.data
- **H1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet1/edit4` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet1/edit4` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet1/edit4` (`edit`): literal component list in `group` = `1-6`
- **H2** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet2/curve3` (`curve`): saved data files: curve3.data
- **H1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet2/edit2` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet2/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet2/edit2` (`edit`): literal component list in `group` = `0 3-4`
- **H2** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet3/curve2` (`curve`): saved data files: curve2.data
- **H2** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet4/curve1` (`curve`): saved data files: curve1.data
- **H1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet4/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet4/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet4/edit1` (`edit`): literal component list in `group` = `0-2 7-9`
- **H2** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet5/curve5` (`curve`): saved data files: curve5.data
- **H5** `/CreateNeonText/straight_skeleton_2D1` (`labs::straight_skeleton_2D`): non-AB namespaced type (labs)
- **H1** _[dead branch]_ `/CreateSideMount/subnet2/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/CreateSideMount/subnet2/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** _[dead branch]_ `/CreateSideMount/subnet2/polysplit1` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/CreateSideMount/subnet2/polysplit2` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/CreateSideMount/subnet2/polysplit3` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/CreateSideMount/subnet2/polysplit4` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/CreateSideMount/subnet2/polysplit5` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/CreateSideMount/subnet2/polysplit6` (`polysplit::2.0`): hand-edit node type
- **H3** _[dead branch]_ `/CreateSideMount/subnet2/blast2` (`blast`): literal component list in `group` = `2 13 21`
- **H3** _[dead branch]_ `/CreateSideMount/subnet2/polybridge1` (`polybridge`): literal component list in `srcgroup` = `p8-16-23-12`
- **H3** _[dead branch]_ `/CreateSideMount/subnet2/polybridge1` (`polybridge`): literal component list in `dstgroup` = `p19-9 p20-19 p13-20`
- **H3** _[dead branch]_ `/CreateSideMount/subnet2/blast3` (`blast`): literal component list in `group` = `3 12 20`
- **H3** _[dead branch]_ `/CreateSideMount/subnet2/polybridge2` (`polybridge`): literal component list in `srcgroup` = `p16-8 p23-16 p12-23`
- **H3** _[dead branch]_ `/CreateSideMount/subnet2/polybridge2` (`polybridge`): literal component list in `dstgroup` = `p9-19-20-13`
- **H3** _[dead branch]_ `/CreateSideMount/subnet2/polybevel6` (`polybevel::2.0`): literal component list in `group` = `p2-9 p1-8`
- **H3** _[dead branch]_ `/CreateSideMount/subnet2/polybevel2` (`polybevel::2.0`): literal component list in `group` = `p32-14-21-20-0-1-25-24-12-29 p28-33-47-45-44-46-32 p29-39-37-36-38-28 p2-15-5-4-13-3-2 p16-30-41-40-42-43-31-34-49-48-50-51-35-18-22-23-10-8-26-27-24 p26-25 p21-22 p23-20 p17-6-7-19-15 p5-0 p10-11-9-1`
- **H3** _[dead branch]_ `/CreateSideMount/subnet2/polybevel3` (`polybevel::2.0`): literal component list in `group` = `p3-7 p4-0`
- **H3** _[dead branch]_ `/CreateSideMount/subnet2/polybevel4` (`polybevel::2.0`): literal component list in `group` = `p6-22-26-34-7-35-27-15-11-28-36-4-37-29-17-5-8-16-23-12-6 p2-21-25-33-3-32-24-14-10-31-39-0-38-30-18-1-9-19-20-13-2 p6-2 p13-12 p8-9 p1-5`

## REVIEW (146)

- **R2** _[dead branch]_ `/CurveTypes/add1` (`add`): family `pt` part-expression, part-literal: pt5[1]=1, pt6[0]=1, pt6[1]=1, pt7[0]=1, pt10[0]=1
- **R2** _[dead branch]_ `/CurveTypes/add3` (`add`): family `pt` part-expression, part-literal: pt1[1]=1, pt2[0]=1, pt6[0]=1, pt7[0]=1
- **R2** _[dead branch]_ `/CurveTypes/add5` (`add`): family `pt` part-expression, part-literal: pt1[1]=1, pt2[0]=1
- **R2** _[dead branch]_ `/CurveTypes/add7` (`add`): family `pt` part-expression, part-literal: pt2[1]=1, pt3[1]=1, pt4[0]=1, pt5[0]=1
- **R1** _[dead branch]_ `/Parts/LightSign_001/CreateTopDetails/transform1` (`xform`): hand-typed transform: ty=0.02
- **R7** `/SignShapes/CreateArrows/polybevel1` (`polybevel::3.0`): small literal index selection `group` = `3` (holds only while upstream topology is fixed)
- **R7** `/SignShapes/CreateArrows/polybevel2` (`polybevel::3.0`): small literal index selection `group` = `6` (holds only while upstream topology is fixed)
- **R1** `/SignShapes/CreateArrows/transform6` (`xform`): hand-typed transform: tx=-0.10000000000000001
- **R7** `/SignShapes/CreateArrows/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/SignShapes/CreateArrows/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/SignShapes/Shape_001/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/SignShapes/Shape_001/transform10` (`xform`): hand-typed transform: tz=0.001, scale=0.80000000000000004
- **R3** `/SignShapes/Shape_001/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R6** _[dead branch]_ `/SignShapes/Circular_01/RoundGraphics` (`cop2net`): time-dependent expression in `frame`: `$F`
- **R8** _[dead branch]_ `/SignShapes/Circular_01/RoundGraphics/shape1` (`shape`): stored COP/CHOP data: shape1.cop2
- **R8** _[dead branch]_ `/SignShapes/Circular_01/RoundGraphics/color1` (`color`): stored COP/CHOP data: color1.cop2
- **R8** _[dead branch]_ `/SignShapes/Circular_01/RoundGraphics/over1` (`over`): stored COP/CHOP data: over1.cop2
- **R8** _[dead branch]_ `/SignShapes/Circular_01/RoundGraphics/shape2` (`shape`): stored COP/CHOP data: shape2.cop2
- **R8** _[dead branch]_ `/SignShapes/Circular_01/RoundGraphics/multiply1` (`multiply`): stored COP/CHOP data: multiply1.cop2
- **R1** `/SignShapes/Circular_01/transform7` (`xform`): hand-typed transform: scale=0.94999999999999996
- **R1** `/SignShapes/Circular_01/transform8` (`xform`): hand-typed transform: scale=0.94999999999999996
- **R1** `/SignShapes/Circular_01/transform9` (`xform`): hand-typed transform: scale=0.94999999999999996
- **R1** `/SignShapes/Circular_01/transform10` (`xform`): hand-typed transform: scale=0.94999999999999996
- **R1** `/SignShapes/Circular_01/transform11` (`xform`): hand-typed transform: scale=0.94999999999999996
- **R7** `/SignShapes/InsetTopBottom/transform3` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/SignShapes/InsetTopBottom/transform4` (`xform`): small literal index selection `group` = `4` (holds only while upstream topology is fixed)
- **R7** `/SignShapes/InsetTopBottom/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R3** `/SignShapes/InsetTopBottom/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R1** `/SignShapes/InsetTopBottom/transform1` (`xform`): hand-typed transform: tz=0.001
- **R3** `/SignShapes/InsetTopBottom/divide2` (`divide`): family `size` part-expression, part-literal: size[0]=0.10000000000000001
- **R3** `/SignShapes/InsetTopBottom/divide3` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R2** `/SignShapes/Rectangular/add1` (`add`): family `pt` part-expression, part-literal: pt2[0]=0.10000000000000001
- **R3** `/SignShapes/Rectangular/grid3` (`grid`): family `size` part-expression, part-literal: size[1]=0.20000000000000001
- **R2** _[dead branch]_ `/CreatePoles/add1` (`add`): family `pt` part-expression, part-literal: pt0[0]=1
- **R1** _[dead branch]_ `/CreatePoles/transform5` (`xform`): hand-typed transform: scale=5
- **R1** _[dead branch]_ `/CreatePoles/transform6` (`xform`): hand-typed transform: ty=-0.10000000000000001
- **R1** _[dead branch]_ `/CreatePoles/transform7` (`xform`): hand-typed transform: scale=1.24
- **R1** _[dead branch]_ `/CreatePoles/transform8` (`xform`): hand-typed transform: ty=0.20000000000000001
- **R7** _[dead branch]_ `/CreatePoles/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreatePoles/CreateRoundPole/transform2` (`xform`): hand-typed transform: scale=1.2
- **R1** `/CreatePoles/CreateRoundPole/transform3` (`xform`): hand-typed transform: ty=0.20000000000000001
- **R3** _[dead branch]_ `/CreatePoles/CreateSquarePole/grid2` (`grid`): family `size` part-expression, part-literal: size[0]=0.10000000000000001
- **R1** _[dead branch]_ `/CreatePoles/CreateSquarePole/transform1` (`xform`): hand-typed transform: scale=0.80000000000000004
- **R1** _[dead branch]_ `/CreatePoles/CreateSquarePole/transform3` (`xform`): hand-typed transform: sy=0.94999999999999996
- **R3** _[dead branch]_ `/CreatePoles/CreateSquarePole/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R7** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/polybeve5l1` (`polybevel::2.0`): small literal index selection `group` = `6` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/polybevel2` (`polybevel::2.0`): small literal index selection `group` = `3` (holds only while upstream topology is fixed)
- **R2** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/curve6` (`curve`): hand-drawn Curve SOP coords `-0.0450696,-1.34101e-07,0 0.775,0.546713,0 0.775,0.275024,0 0.8,0.275024,0 0.829628,0.276312,0 0.856146,0.2801,0 0.87952`
- **R7** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/delete5` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/blast1` (`blast`): small literal index selection `group` = `25` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/edit6` (`edit`): small literal index selection `group` = `43` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/edit7` (`edit`): small literal index selection `group` = `0 26` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_neon/transform3` (`xform`): hand-typed transform: tz=0.066922383382916451
- **R1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform2` (`xform`): hand-typed transform: tx=-0.5, ty=1.8250000476837158
- **R1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform3` (`xform`): hand-typed transform: tx=-0.5, ty=0.75
- **R7** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_supports/polyextrude5` (`polyextrude::2.0`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_supports/polyextrude6` (`polyextrude::2.0`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_supports/polyextrude7` (`polyextrude::2.0`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_supports/polyextrude8` (`polyextrude::2.0`): small literal index selection `group` = `13` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform4` (`xform`): hand-typed transform: tz=-0.050000000000000003
- **R1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform5` (`xform`): hand-typed transform: tx=-0.34999999403953552, ty=1.8999999761581421, rz=34.831731577841175
- **R1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform6` (`xform`): hand-typed transform: tx=0.65000003576278687, ty=0.67500001192092896, rz=34.831731577841175
- **R1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform7` (`xform`): hand-typed transform: tx=-0.77500003576278687, ty=1, rz=133.74082062952425
- **R1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_supports/transform15` (`xform`): hand-typed transform: sy=1.1799999999999999, scale=0.67500000000000004
- **R1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/transform2` (`xform`): hand-typed transform: tz=-0.095895566046237946
- **R2** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet1/curve4` (`curve`): hand-drawn Curve SOP coords `0.75,1.75,0 0.25,1.75,0 0.25,1.5,0 0.375,1.5,0 0.375,1.25,0 0.5,1.25,0 0.5,1,0 0.75,1,0 `
- **R2** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet2/curve3` (`curve`): hand-drawn Curve SOP coords `-0.25,1.75,0 2.25,1.75,0 2.25,2.25,0 -0.25,2.25,0 -0.25,1.75,0 `
- **R2** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet3/curve2` (`curve`): hand-drawn Curve SOP coords `1.25,1,0 1.25,1.75,0 1.75,1.75,0 1.75,1.5,0 1.625,1.5,0 1.625,1.25,0 1.5,1.25,0 1.5,1,0 1.25,1,0 `
- **R2** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet4/curve1` (`curve`): hand-drawn Curve SOP coords `-1,0,0 -0.25,0.5,0 -0.25,0.25,0 0.75,0.25,0 0.75,1.75,0 1.25,1.75,0 1.27194,-0.252815,0 -0.25,-0.25,0 -0.25,-0.5,0 -1,0,`
- **R2** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/subnet5/curve5` (`curve`): hand-drawn Curve SOP coords `0.625,2.25,0 0.625,2.375,0 0.75,2.375,0 0.75,2.5,0 1.75,2.5,0 1.75,2.375,0 1.875,2.375,0 1.875,2.25,0 0.625,2.25,0 `
- **R15** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/XformHeight_01` (`groupcreate`): group by bounding box with typed size/centre: 3.3159275054931641 2.2957448959350586 1 1.157963752746582 1.8992998600006104 0
- **R1** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/transform4` (`xform`): hand-typed transform: ty=2.1000000000000001
- **R1** `/CommercialSigns/AssembleSidemountedSign/AddArrow/transform2` (`xform`): hand-typed transform: ty=-0.40000000000000002
- **R1** `/CommercialSigns/AssembleSidemountedSign/AddArrow/transform5` (`xform`): hand-typed transform: scale=0.40000000000000002
- **R1** `/CommercialSigns/AssembleSidemountedSign/transform5` (`xform`): hand-typed transform: ty=-0.25
- **R1** `/CommercialSigns/AssembleSidemountedSign/transform6` (`xform`): hand-typed transform: ty=-0.29999999999999999
- **R1** `/CommercialSigns/AssembleSidemountedSign/transform8` (`xform`): hand-typed transform: ty=0.20000000000000001
- **R1** `/CommercialSigns/AssemblePoleMountedSigns/transform2` (`xform`): hand-typed transform: scale=2
- **R6** _[dead branch]_ `/ImageProcessing` (`cop2net`): time-dependent expression in `frame`: `$F`
- **R8** _[dead branch]_ `/ImageProcessing/CommercialSignMaker__4_8_Metal_Galvanized_01_basecolor_png` (`file`): stored COP/CHOP data: CommercialSignMaker__4_8_Metal_Galvanized_01_basecolor_png.cop2
- **R8** _[dead branch]_ `/ImageProcessing/geometry1` (`geometry`): stored COP/CHOP data: geometry1.cop2
- **R8** _[dead branch]_ `/ImageProcessing/color1` (`color`): stored COP/CHOP data: color1.cop2
- **R8** _[dead branch]_ `/ImageProcessing/color2` (`color`): stored COP/CHOP data: color2.cop2
- **R8** _[dead branch]_ `/ImageProcessing/composite1` (`composite`): stored COP/CHOP data: composite1.cop2
- **R8** _[dead branch]_ `/ImageProcessing/blur1` (`blur`): stored COP/CHOP data: blur1.cop2
- **R8** _[dead branch]_ `/ImageProcessing/color3` (`color`): stored COP/CHOP data: color3.cop2
- **R8** _[dead branch]_ `/ImageProcessing/multiply1` (`multiply`): stored COP/CHOP data: multiply1.cop2
- **R8** _[dead branch]_ `/ImageProcessing/SignShape_001` (`null`): stored COP/CHOP data: SignShape_001.cop2
- **R8** _[dead branch]_ `/ImageProcessing/font1` (`font`): stored COP/CHOP data: font1.cop2
- **R8** _[dead branch]_ `/ImageProcessing/over1` (`over`): stored COP/CHOP data: over1.cop2
- **R8** _[dead branch]_ `/ImageProcessing/edge1` (`edge`): stored COP/CHOP data: edge1.cop2
- **R8** _[dead branch]_ `/ImageProcessing/dilateerode1` (`dilateerode`): stored COP/CHOP data: dilateerode1.cop2
- **R8** _[dead branch]_ `/ImageProcessing/SignMetalBaseColor` (`null`): stored COP/CHOP data: SignMetalBaseColor.cop2
- **R8** _[dead branch]_ `/ImageProcessing/CommercialSignMaker__4_8_Galvanized_Metal_roughness1_png` (`file`): stored COP/CHOP data: CommercialSignMaker__4_8_Galvanized_Metal_roughness1_png.cop2
- **R8** _[dead branch]_ `/ImageProcessing/SignMetalRoughness` (`null`): stored COP/CHOP data: SignMetalRoughness.cop2
- **R8** _[dead branch]_ `/ImageProcessing/SignMetalNormals` (`null`): stored COP/CHOP data: SignMetalNormals.cop2
- **R8** _[dead branch]_ `/ImageProcessing/CommercialSignMaker__4_8_Metal_Galvanized_01_normal_png` (`file`): stored COP/CHOP data: CommercialSignMaker__4_8_Metal_Galvanized_01_normal_png.cop2
- **R8** _[dead branch]_ `/ImageProcessing/geometry2` (`geometry`): stored COP/CHOP data: geometry2.cop2
- **R8** _[dead branch]_ `/ImageProcessing/color4` (`color`): stored COP/CHOP data: color4.cop2
- **R8** _[dead branch]_ `/ImageProcessing/composite2` (`composite`): stored COP/CHOP data: composite2.cop2
- **R8** _[dead branch]_ `/ImageProcessing/color5` (`color`): stored COP/CHOP data: color5.cop2
- **R8** _[dead branch]_ `/ImageProcessing/CONTROL` (`color`): stored COP/CHOP data: CONTROL.cop2
- **R8** _[dead branch]_ `/ImageProcessing/font2` (`font`): stored COP/CHOP data: font2.cop2
- **R8** _[dead branch]_ `/ImageProcessing/over2` (`over`): stored COP/CHOP data: over2.cop2
- **R8** _[dead branch]_ `/ImageProcessing/MainSignOut` (`null`): stored COP/CHOP data: MainSignOut.cop2
- **R8** _[dead branch]_ `/ImageProcessing/TopSignOut` (`null`): stored COP/CHOP data: TopSignOut.cop2
- **R8** _[dead branch]_ `/ImageProcessing/geometry3` (`geometry`): stored COP/CHOP data: geometry3.cop2
- **R8** _[dead branch]_ `/ImageProcessing/color6` (`color`): stored COP/CHOP data: color6.cop2
- **R8** _[dead branch]_ `/ImageProcessing/composite3` (`composite`): stored COP/CHOP data: composite3.cop2
- **R8** _[dead branch]_ `/ImageProcessing/color7` (`color`): stored COP/CHOP data: color7.cop2
- **R8** _[dead branch]_ `/ImageProcessing/font3` (`font`): stored COP/CHOP data: font3.cop2
- **R8** _[dead branch]_ `/ImageProcessing/over3` (`over`): stored COP/CHOP data: over3.cop2
- **R8** _[dead branch]_ `/ImageProcessing/composite4` (`composite`): stored COP/CHOP data: composite4.cop2
- **R8** _[dead branch]_ `/ImageProcessing/geometry4` (`geometry`): stored COP/CHOP data: geometry4.cop2
- **R8** _[dead branch]_ `/ImageProcessing/color8` (`color`): stored COP/CHOP data: color8.cop2
- **R8** _[dead branch]_ `/ImageProcessing/color9` (`color`): stored COP/CHOP data: color9.cop2
- **R8** _[dead branch]_ `/ImageProcessing/cornerramp1` (`cornerramp`): stored COP/CHOP data: cornerramp1.cop2
- **R8** _[dead branch]_ `/ImageProcessing/TopDetailFacesOut` (`null`): stored COP/CHOP data: TopDetailFacesOut.cop2
- **R8** _[dead branch]_ `/ImageProcessing/BottomSignOut` (`null`): stored COP/CHOP data: BottomSignOut.cop2
- **R8** _[dead branch]_ `/ImageProcessing/geometry5` (`geometry`): stored COP/CHOP data: geometry5.cop2
- **R8** _[dead branch]_ `/ImageProcessing/color10` (`color`): stored COP/CHOP data: color10.cop2
- **R8** _[dead branch]_ `/ImageProcessing/composite5` (`composite`): stored COP/CHOP data: composite5.cop2
- **R8** _[dead branch]_ `/ImageProcessing/color11` (`color`): stored COP/CHOP data: color11.cop2
- **R8** _[dead branch]_ `/ImageProcessing/font4` (`font`): stored COP/CHOP data: font4.cop2
- **R8** _[dead branch]_ `/ImageProcessing/over4` (`over`): stored COP/CHOP data: over4.cop2
- **R8** _[dead branch]_ `/ImageProcessing/color12` (`color`): stored COP/CHOP data: color12.cop2
- **R8** _[dead branch]_ `/ImageProcessing/over5` (`over`): stored COP/CHOP data: over5.cop2
- **R8** _[dead branch]_ `/ImageProcessing/xform1` (`xform`): stored COP/CHOP data: xform1.cop2
- **R1** _[dead branch]_ `/ImageProcessing/xform1` (`xform`): hand-typed transform: t=1000
- **R1** `/CreateSideMount/subnet1/transform2` (`xform`): hand-typed transform: tx=-0.10000000000000001, rz=26.551296798185732, sx=100, sz=0.90000000000000002
- **R7** `/CreateSideMount/subnet1/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreateSideMount/subnet1/transform3` (`xform`): hand-typed transform: sy=1.3999999999999999, sz=4
- **R1** `/CreateSideMount/subnet1/transform4` (`xform`): hand-typed transform: sy=0.84999999999999998
- **R1** `/CreateSideMount/subnet1/transform6` (`xform`): hand-typed transform: scale=2
- **R7** _[dead branch]_ `/CreateSideMount/subnet2/edit1` (`edit`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateSideMount/subnet2/blast1` (`blast`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/CreateSideMount/subnet2/polyextrude3` (`polyextrude::2.0`): small literal index selection `group` = `11 20` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/CreateSideMount/subnet2/transform8` (`xform`): hand-typed transform: tx=-0.016090776771306992
- **R9** _[dead branch]_ `/SignShapes/Circular_01/transform2` (`xform`): `t` references node `/SignShapes/Circular_01/Control`, which does not exist - evaluates to 0
- **R9** _[dead branch]_ `/SignShapes/InsetTopBottom/transform2` (`xform`): `t` references node `/SignShapes/InsetTopBottom/Control`, which does not exist - evaluates to 0
- **R9** _[dead branch]_ `/CreatePoles/transform1` (`xform`): `t` references node `/CreatePoles/Control`, which does not exist - evaluates to 0
- **R9** _[dead branch]_ `/CreatePoles/transform2` (`xform`): `scale` references node `/CreatePoles/Control`, which does not exist - evaluates to 0
- **R11** _[dead branch]_ `/Parts` (`subnet`): no Output node and the display flag is on `LightSign_001`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** _[dead branch]_ `/CommercialSigns/subnet1/SideMountedSigns/create_supports` (`subnet`): no Output node and the display flag is on `merge8`, which feeds other nodes - the network returns it and bypasses what follows
- **R12** `/CommercialSigns/AssembleSidemountedSign/switch3` (`switch`): menu `SignShapeStyle` has 4 entries but this Switch has 3 inputs
- **R12** _[dead branch]_ `/CommercialSigns/AssembleSidemountedSign/CreateUnrealMaterials/switch1` (`switch`): menu `SignShapeStyle` has 4 entries but this Switch has 3 inputs

## INFO (57)

- **R1** _[dead branch]_ `/CurveTypes/xform3` (`xform`): orientation / collapse constant: rx=-90
- **R1** _[dead branch]_ `/CurveTypes/xform5` (`xform`): orientation / collapse constant: rx=-90
- **R1** _[dead branch]_ `/CurveTypes/xform6` (`xform`): orientation / collapse constant: rx=-90
- **R1** _[dead branch]_ `/CurveTypes/xform7` (`xform`): orientation / collapse constant: rx=-90
- **R1** _[dead branch]_ `/Parts/LightSign_001/transform1` (`xform`): orientation / collapse constant: ry=90
- **R1** `/SignShapes/CreateArrows/transform4` (`xform`): orientation / collapse constant: ry=-90
- **I1** `/SignShapes/CreateArrows/object_merge1` (`object_merge`): object merge from `../ArrowOut_01`
- **I1** `/SignShapes/CreateArrows/object_merge2` (`object_merge`): object merge from `../ArrowOut_02`
- **R1** `/SignShapes/CreateArrows/transform9` (`xform`): orientation / collapse constant: rx=-90, ry=90
- **R1** `/SignShapes/Shape_001/transform11` (`xform`): orientation / collapse constant: ry=180
- **I1** `/SignShapes/Shape_001/SignFacesIn1` (`object_merge`): object merge from `../SignFacesOut`
- **I1** `/SignShapes/Shape_001/SignFacesIn2` (`object_merge`): object merge from `../CasingOut`
- **I1** `/SignShapes/Shape_001/SignFacesIn3` (`object_merge`): object merge from `../CasingNeonOut`
- **I1** `/SignShapes/Shape_001/SignFacesIn4` (`object_merge`): object merge from `../NeonTextMainOut`
- **I1** `/SignShapes/Shape_001/SignAssembledIn1` (`object_merge`): object merge from `../SignAssembledOut`
- **I1** `/SignShapes/Shape_001/AttatchPointsIn1` (`object_merge`): object merge from `../AttatchPointsOut`
- **I1** `/SignShapes/Shape_001/SignToCleanUpIn1` (`object_merge`): object merge from `../SignToCleanUp`
- **I1** `/SignShapes/Shape_001/SignToCleanUpIn2` (`object_merge`): object merge from `../SignToCleanUp`
- **I1** `/SignShapes/Shape_001/BaseSignIn1` (`object_merge`): object merge from `../BaseSignOut`
- **R1** `/SignShapes/Circular_01/transform13` (`xform`): orientation / collapse constant: ry=180
- **I1** `/SignShapes/InsetTopBottom/SignToCleanUpIn2` (`object_merge`): object merge from `../SignToCleanUp`
- **I1** `/SignShapes/InsetTopBottom/SignBaseIn1` (`object_merge`): object merge from `../SignBaseOut`
- **I1** `/SignShapes/InsetTopBottom/SignBaseIn2` (`object_merge`): object merge from `../SignBaseOut`
- **I1** `/SignShapes/InsetTopBottom/CasingNeonIn1` (`object_merge`): object merge from `../CasingNeonOut`
- **I1** `/SignShapes/InsetTopBottom/SignToCleanUpIn4` (`object_merge`): object merge from `../SignToCleanUp`
- **I1** `/SignShapes/InsetTopBottom/object_merge1` (`object_merge`): object merge from `../NeonTextMainOut`
- **I1** `/SignShapes/InsetTopBottom/object_merge2` (`object_merge`): object merge from `../SignOut`
- **R1** `/SignShapes/InsetTopBottom/transform14` (`xform`): orientation / collapse constant: ry=180
- **I1** `/SignShapes/Rectangular/AttatchPointsIn` (`object_merge`): object merge from `../AttatchPointsOut`
- **R1** _[dead branch]_ `/CreatePoles/transform9` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/CreatePoles/CreateRoundPole/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/CreatePoles/CreateRoundPole/transform5` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** _[dead branch]_ `/CreatePoles/CreateSquarePole/transform4` (`xform`): orientation / collapse constant: ry=90
- **I1** _[dead branch]_ `/CreatePoles/CreateSquarePole/SquarePoleIn` (`object_merge`): object merge from `../SquarePoleOut`
- **I1** _[dead branch]_ `/CreatePoles/CreateSquarePole/SquarePoleHollowIn` (`object_merge`): object merge from `../SquarePoleHollowOut`
- **I1** _[dead branch]_ `/CreatePoles/CreateSquarePole/SquarePoleHollowIn1` (`object_merge`): object merge from `../SquarePoleHollowHoles`
- **I1** `/CommercialSigns/AssembleSidemountedSign/MainShapeIn` (`object_merge`): object merge from `../../../SignShapes/ShapeOut_001`
- **I1** `/CommercialSigns/AssembleSidemountedSign/AddArrow/ArrowIn` (`object_merge`): object merge from `../../../../SignShapes/ArrowOut`
- **R1** `/CommercialSigns/AssembleSidemountedSign/AddArrow/transform3` (`xform`): orientation / collapse constant: rx=-90, ry=180, rz=-90
- **R1** `/CommercialSigns/AssembleSidemountedSign/AddArrow/transform5` (`xform`): orientation / collapse constant: ry=180
- **I1** `/CommercialSigns/AssembleSidemountedSign/MainShapeIn1` (`object_merge`): object merge from `../../../SignShapes/ShapeOut_002`
- **I1** `/CommercialSigns/AssembleSidemountedSign/MainShapeIn2` (`object_merge`): object merge from `../../../SignShapes/ShapeOut_003`
- **I1** `/CommercialSigns/AssembleSidemountedSign/object_merge1` (`object_merge`): object merge from `../../../SideMountOut`
- **I1** `/CommercialSigns/AssembleSidemountedSign/MainShapeIn3` (`object_merge`): object merge from `../../../SignShapes/ShapeOut_004`
- **I1** `/CommercialSigns/AssemblePoleMountedSigns/object_merge1` (`object_merge`): object merge from `../../../SignShapes/ShapeOut_001`
- **I1** `/CommercialSigns/AssemblePoleMountedSigns/object_merge2` (`object_merge`): object merge from `../../../SignShapes/ShapeOut_002`
- **I1** `/CommercialSigns/AssemblePoleMountedSigns/object_merge4` (`object_merge`): object merge from `../../../SignShapes/ShapeOut_003`
- **I1** `/CommercialSigns/AssemblePoleMountedSigns/object_merge6` (`object_merge`): object merge from `../../../PoleAttachPtOut`
- **I1** `/CommercialSigns/AssemblePoleMountedSigns/object_merge7` (`object_merge`): object merge from `../../../PoleOut`
- **R1** `/CommercialSigns/AssemblePoleMountedSigns/transform1` (`xform`): orientation / collapse constant: rx=90
- **I1** `/CommercialSigns/AssemblePoleMountedSigns/object_merge8` (`object_merge`): object merge from `../../../SignShapes/ShapeOut_004`
- **R1** `/CreateSideMount/subnet1/transform4` (`xform`): orientation / collapse constant: sz=0 (collapse/flatten)
- **R1** `/CreateSideMount/subnet1/transform7` (`xform`): orientation / collapse constant: ry=90
- **R1** _[dead branch]_ `/CreateSideMount/subnet2/transform10` (`xform`): orientation / collapse constant: ry=-90
- **I1** `/Arrows/object_merge1` (`object_merge`): object merge from `../../SignShapes/ArrowOut`
- **R1** `/Arrows/transform1` (`xform`): orientation / collapse constant: ry=90
- **I2** `(interface)` (`DialogScript`): 11 interface parm(s) no node references: MaterialStyle, AddUVLayoutSepBBFront, DCCEngine, VisUVs, AddNameAndPack, PrepUSD, DelMatPaths, ColorMaterialID, ToolModeOn, PoleShape, second_angle_translater
