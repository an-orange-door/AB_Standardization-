# RoofTopSignGenerator — no-hand-edits check

Source: `C:/abtmp/mx/RoofTopSignGenerator_4.8` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 4 |
| INFO | I1 | 8 |
| INFO | R1 | 9 |
| REVIEW | R1 | 16 |
| REVIEW | R2 | 4 |
| REVIEW | R3 | 1 |
| REVIEW | R7 | 10 |
| REVIEW | R8 | 1 |
| REVIEW | R9 | 2 |

## FAIL (4)

- **H1** `/CreateFonts/uvtransform1` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/CreateFonts/uvtransform2` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/CreateFonts/uvtransform3` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/RoofSign/CreateHorizontalSupports/uvtransform1` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (34)

- **R2** _[dead branch]_ `/CurveTypes/add1` (`add`): family `pt` part-expression, part-literal: pt5[1]=1, pt6[0]=1, pt6[1]=1, pt7[0]=1, pt10[0]=1
- **R2** _[dead branch]_ `/CurveTypes/add3` (`add`): family `pt` part-expression, part-literal: pt1[1]=1, pt2[0]=1, pt6[0]=1, pt7[0]=1
- **R2** _[dead branch]_ `/CurveTypes/add5` (`add`): family `pt` part-expression, part-literal: pt1[1]=1, pt2[0]=1
- **R2** _[dead branch]_ `/CurveTypes/add7` (`add`): family `pt` part-expression, part-literal: pt2[1]=1, pt3[1]=1, pt4[0]=1, pt5[0]=1
- **R1** _[dead branch]_ `/Parts/LightSign_001/CreateTopDetails/transform1` (`xform`): hand-typed transform: ty=0.02
- **R7** _[dead branch]_ `/SignShapes/CreateArrows/polybevel1` (`polybevel::3.0`): small literal index selection `group` = `3` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/SignShapes/CreateArrows/polybevel2` (`polybevel::3.0`): small literal index selection `group` = `6` (holds only while upstream topology is fixed)
- **R3** `/SignShapes/Shape_001/circle2` (`circle`): family `rad` part-expression, part-literal: rad[0]=1
- **R7** `/SignShapes/Shape_001/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/SignShapes/Shape_001/transform5` (`xform`): hand-typed transform: ty=0.1, scale=0.66
- **R1** `/SignShapes/Shape_001/transform6` (`xform`): hand-typed transform: ty=0.2
- **R1** `/SignShapes/Shape_001/transform7` (`xform`): hand-typed transform: ty=0.2
- **R1** `/SignShapes/Shape_001/transform8` (`xform`): hand-typed transform: scale=1.1
- **R1** `/SignShapes/Shape_001/transform9` (`xform`): hand-typed transform: ty=0.1
- **R7** _[dead branch]_ `/SignShapes/InsetTopBottom/transform3` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/SignShapes/InsetTopBottom/transform3` (`xform`): hand-typed transform: ty=0.2
- **R7** _[dead branch]_ `/SignShapes/InsetTopBottom/transform4` (`xform`): small literal index selection `group` = `4` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/SignShapes/InsetTopBottom/transform4` (`xform`): hand-typed transform: ty=-0.2
- **R7** _[dead branch]_ `/SignShapes/InsetTopBottom/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R8** _[dead branch]_ `/ImageProcessing/SignMaker__4_8_Metal_RuggedIron_2k_s_tga` (`file`): stored COP/CHOP data: SignMaker__4_8_Metal_RuggedIron_2k_s_tga.cop2
- **R1** `/CreateFonts/xform1` (`xform`): hand-typed transform: tz=0.25
- **R1** `/CreateFonts/xform2` (`xform`): hand-typed transform: tz=0.25
- **R1** `/CreateFonts/xform3` (`xform`): hand-typed transform: tz=0.25
- **R1** `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/xform31` (`xform`): hand-typed transform: scale=0.95
- **R1** `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/transform5` (`xform`): hand-typed transform: scale=0.95
- **R7** `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/RoofSign/CreateVerticalPosts/CreateFooters/transform3` (`xform`): hand-typed transform: scale=2.86
- **R7** _[dead branch]_ `/RoofSign/CreateVerticalPosts/CreateFooters/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/RoofSign/CreateVerticalPosts/CreateFooters/delete3` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/RoofSign/CreateVerticalPosts/CreateFooters/transform1` (`xform`): hand-typed transform: scale=0.8
- **R1** `/RoofSign/InjestSignShapes/transform2` (`xform`): hand-typed transform: scale=1.2
- **R9** `/RoofSign/CreateHorizontalSupports/MetalExtrusionMaker1` (`AB::MetalExtrusionMaker::2.0`): `ext_type` references `../../../../RoofTopSigns2/HorizSupportsType`, which climbs above the asset root
- **R9** `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/MetalExtrusionMaker1` (`AB::MetalExtrusionMaker::2.0`): `ext_type` references `../../../../../RoofTopSigns2/PostType`, which climbs above the asset root

## INFO (17)

- **R1** _[dead branch]_ `/CurveTypes/xform3` (`xform`): orientation constant: rx=-90
- **R1** _[dead branch]_ `/CurveTypes/xform5` (`xform`): orientation constant: rx=-90
- **R1** _[dead branch]_ `/CurveTypes/xform6` (`xform`): orientation constant: rx=-90
- **R1** _[dead branch]_ `/CurveTypes/xform7` (`xform`): orientation constant: rx=-90
- **R1** _[dead branch]_ `/Parts/LightSign_001/transform1` (`xform`): orientation constant: ry=90
- **R1** _[dead branch]_ `/SignShapes/CreateArrows/transform4` (`xform`): orientation constant: ry=-90
- **R1** `/SignShapes/Shape_001/transform11` (`xform`): orientation constant: rx=90
- **I1** `/SignShapes/Shape_001/object_merge1` (`object_merge`): object merge from `../LightBulbOut_01`
- **I1** `/RoofSign/CreateVerticalPosts/object_merge1` (`object_merge`): object merge from `../VerticalPostOut`
- **I1** `/RoofSign/CreateVerticalPosts/object_merge3` (`object_merge`): object merge from `../SignFootersOut`
- **R1** `/RoofSign/CreateVerticalPosts/CreateVerticalPosts/xform31` (`xform`): orientation constant: rx=90
- **I1** _[dead branch]_ `/RoofSign/CreateVerticalPosts/CreateFooters/object_merge2` (`object_merge`): object merge from `../../CreateVerticalPosts/VerticalPostsOutToFooter`
- **R1** `/RoofSign/transform1` (`xform`): orientation constant: ry=180
- **I1** `/RoofSign/object_merge1` (`object_merge`): object merge from `../HorizontalSupportsOut`
- **I1** `/RoofSign/object_merge2` (`object_merge`): object merge from `../VerticalSupportsOut`
- **I1** `/RoofSign/object_merge4` (`object_merge`): object merge from `../SignShapesOut`
- **I1** `/RoofSign/InjestSignShapes/object_merge3` (`object_merge`): object merge from `../../../SignShapes/OUT`
