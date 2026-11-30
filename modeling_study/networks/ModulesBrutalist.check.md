# ModulesBrutalist — no-hand-edits check

Source: `C:/abtmp/mx/ModulesBrutalist_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 30 |
| FAIL | H3 | 65 |
| INFO | I1 | 18 |
| INFO | R1 | 1 |
| REVIEW | R1 | 21 |
| REVIEW | R2 | 1 |
| REVIEW | R7 | 13 |

## FAIL (95)

- **H1** `/BRUTALIST/ground_floor/edit1` (`edit`): hand-edit node type
- **H1** `/BRUTALIST/ground_floor/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/BRUTALIST/ground_floor/edit1` (`edit`): literal component list in `group` = `6-7 10 14 18 22`
- **H3** `/BRUTALIST/ground_floor/subnet1/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `3-4 9-10 12-13`
- **H3** `/BRUTALIST/ground_floor/subnet1/blast1` (`blast`): literal component list in `group` = `22-24`
- **H1** `/BRUTALIST/ground_floor/subnet1/edit2` (`edit`): hand-edit node type
- **H1** `/BRUTALIST/ground_floor/subnet1/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/BRUTALIST/ground_floor/subnet1/edit2` (`edit`): literal component list in `group` = `9-11 13-14`
- **H3** `/BRUTALIST/ground_floor/subnet1/polyextrude2` (`polyextrude::2.0`): literal component list in `group` = `9-11 13-14`
- **H3** `/BRUTALIST/ground_floor/subnet1/blast3` (`blast`): literal component list in `group` = `29-30`
- **H3** `/BRUTALIST/ground_floor/subnet1/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `16-17`
- **H3** `/BRUTALIST/ground_floor/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `3-4 6-7 9-10 12-13`
- **H3** `/BRUTALIST/ground_floor/blast1` (`blast`): literal component list in `group` = `21-26`
- **H3** `/BRUTALIST/ground_floor/polyextrude2` (`polyextrude::2.0`): literal component list in `group` = `0-1 3-4 6-7 9-10 12-13`
- **H3** `/BRUTALIST/ground_floor/blast2` (`blast`): literal component list in `group` = `15-16 22-28`
- **H3** `/BRUTALIST/ground_floor/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `0-1 3-4 9-10 12-13`
- **H3** `/BRUTALIST/ground_floor/blast3` (`blast`): literal component list in `group` = `15-16 23-26`
- **H1** `/BRUTALIST/ground_floor/edit3` (`edit`): hand-edit node type
- **H1** `/BRUTALIST/ground_floor/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/BRUTALIST/ground_floor/edit3` (`edit`): literal component list in `group` = `18-19 23 30-31 33 44-45 47 50-51`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/dissolve4` (`dissolve::2.0`): literal component list in `group` = `p13-26-21-12 p14-23-27-15`
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/edit7` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/edit7` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/edit7` (`edit`): literal component list in `group` = `1-2 7-9 11-13`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `4-5 7-8 13-14`
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polysplit1` (`polysplit::2.0`): hand-edit node type
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polyextrude2` (`polyextrude::2.0`): literal component list in `group` = `8-9 13 22-24 32-34 42-44`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `43-54`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polyextrude4` (`polyextrude::2.0`): literal component list in `group` = `82 90-92 98-100 106-108 114-116`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/polyextrude5` (`polyextrude::2.0`): literal component list in `group` = `40-42`
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/edit2` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/edit2` (`edit`): literal component list in `group` = `p12-21-26-13 p14-23-27-15`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/dissolve2` (`dissolve::2.0`): literal component list in `group` = `p12-21-26-13 p14-23-27-15`
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/edit4` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/edit4` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `33-34 37-39 42`
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polysplit1` (`polysplit::2.0`): hand-edit node type
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude6` (`polyextrude::2.0`): literal component list in `group` = `39-40 45 51 56`
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polybridge1` (`polybridge`): literal component list in `srcgroup` = `p86-126-127-95`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polybridge1` (`polybridge`): literal component list in `dstgroup` = `p101-56 p102-101 p94-102`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude7` (`polyextrude::2.0`): literal component list in `group` = `37 42 51-52`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polybridge2` (`polybridge`): literal component list in `srcgroup` = `p52-113 p66-52`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polybridge2` (`polybridge`): literal component list in `dstgroup` = `p112-75-76`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude8` (`polyextrude::2.0`): literal component list in `group` = `36 39 90-93`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/blast4` (`blast`): literal component list in `group` = `4-6 9 32 40 45`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/blast5` (`blast`): literal component list in `group` = `0-27 34-35 38-39`
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polysplit2` (`polysplit::2.0`): hand-edit node type
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude11` (`polyextrude::2.0`): literal component list in `group` = `p11-8-41-9-6-35-7 p11-10`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/blast4` (`blast`): literal component list in `group` = `5 7 10-11 16-19 24`
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/edit2` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/edit2` (`edit`): literal component list in `group` = `p7-10 p6-7 p15-6`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polybridge2` (`polybridge`): literal component list in `srcgroup` = `p7-10 p6-7 p15-6`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polybridge2` (`polybridge`): literal component list in `dstgroup` = `p11-18-19-14`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polyextrude4` (`polyextrude::2.0`): literal component list in `group` = `p38-39 p78-38 p80-78 p91-80 p56-91`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polyextrude6` (`polyextrude::2.0`): literal component list in `group` = `1-2 7-9 11-13`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/blast1` (`blast`): literal component list in `group` = `17-19`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/blast3` (`blast`): literal component list in `group` = `22 37 40`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polyextrude2` (`polyextrude::2.0`): literal component list in `group` = `41-42`
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/edit1` (`edit`): literal component list in `group` = `48-58 65-70`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polybridge1` (`polybridge`): literal component list in `srcgroup` = `p40-4 p32-40`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polybridge1` (`polybridge`): literal component list in `dstgroup` = `p39-21 p1-39`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `p16-58-95 p84-81 p95-84 p81-11-1`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/blast5` (`blast`): literal component list in `group` = `21 31 42-43 50-51`
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polysplit1` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/edit3` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/edit3` (`edit`): literal component list in `group` = `15 38 60 62 72`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/blast6` (`blast`): literal component list in `group` = `15 38 60 62 72`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/blast1` (`blast`): literal component list in `group` = `47-48`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `p46-59-64 p116-115 p114-115 p114-113-112-111`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polybridge1` (`polybridge`): literal component list in `srcgroup` = `p21-18`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polybridge1` (`polybridge`): literal component list in `dstgroup` = `p111-39`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polyextrude5` (`polyextrude::2.0`): literal component list in `group` = `p22-32 p25-22 p35-25 p18-35`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/polyextrude6` (`polyextrude::2.0`): literal component list in `group` = `94e2 95e2 96e2 97e2`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `8-9 13`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/polyextrude2` (`polyextrude::2.0`): literal component list in `group` = `12-14`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `20-22`
- **H3** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_BASE/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p12-22-31-13 p14-28-32-15`
- **H1** `/BRUTALIST/top_floors/edit5` (`edit`): hand-edit node type
- **H1** `/BRUTALIST/top_floors/edit5` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/BRUTALIST/top_floors/edit5` (`edit`): literal component list in `group` = `p12-22-31-13 p14-28-32-15 p17-34-26-16 p18-29-35-19`
- **H3** `/BRUTALIST/top_floors/dissolve3` (`dissolve::2.0`): literal component list in `group` = `p12-22-31-13 p14-28-32-15 p17-34-26-16 p18-29-35-19`
- **H1** `/BRUTALIST/top_floors/edit6` (`edit`): hand-edit node type
- **H1** `/BRUTALIST/top_floors/edit6` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/BRUTALIST/top_floors/edit6` (`edit`): literal component list in `group` = `18-23`
- **H1** `/BRUTALIST/top_floors/edit1` (`edit`): hand-edit node type
- **H1** `/BRUTALIST/top_floors/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/BRUTALIST/top_floors/edit1` (`edit`): literal component list in `group` = `8-9 16 23`
- **H3** _[dead branch]_ `/BRUTALIST/BR_parts/BR_walkway_001/bev_pts` (`groupcreate`): literal component list in `basegroup` = `3-6 2 1`

## REVIEW (35)

- **R7** `/BRUTALIST/ground_floor/subnet1/blast2` (`blast`): small literal index selection `group` = `29` (holds only while upstream topology is fixed)
- **R7** `/BRUTALIST/ground_floor/subnet1/polybevel1` (`polybevel::2.0`): small literal index selection `group` = `24` (holds only while upstream topology is fixed)
- **R7** `/BRUTALIST/ground_floor/subnet1/blast4` (`blast`): small literal index selection `group` = `35` (holds only while upstream topology is fixed)
- **R7** `/BRUTALIST/ground_floor/subnet1/polyextrude4` (`polyextrude::2.0`): small literal index selection `group` = `29` (holds only while upstream topology is fixed)
- **R1** `/BRUTALIST/ground_floor/transform1` (`xform`): hand-typed transform: tx=10
- **R1** `/BRUTALIST/ground_floor/transform2` (`xform`): hand-typed transform: tx=20
- **R1** `/BRUTALIST/ground_floor/transform3` (`xform`): hand-typed transform: tx=30
- **R1** `/BRUTALIST/ground_floor/transform4` (`xform`): hand-typed transform: tx=40
- **R1** `/BRUTALIST/ground_floor/transform5` (`xform`): hand-typed transform: tx=50
- **R1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/transform6` (`xform`): hand-typed transform: tx=10
- **R1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet1/transform8` (`xform`): hand-typed transform: tx=20
- **R7** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude4` (`polyextrude::2.0`): small literal index selection `group` = `18` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/polyextrude5` (`polyextrude::2.0`): small literal index selection `group` = `28 32` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/blast1` (`blast`): small literal index selection `group` = `41 72` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/blast2` (`blast`): small literal index selection `group` = `37 94` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/edit1` (`edit`): small literal index selection `group` = `106` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/blast3` (`blast`): small literal index selection `group` = `106` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/transform1` (`xform`): hand-typed transform: tx=-5
- **R1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/transform2` (`xform`): hand-typed transform: ty=-5
- **R1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet2/transform3` (`xform`): hand-typed transform: ty=-5
- **R1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/copy1` (`copyxform`): hand-typed transform: tx=1
- **R7** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/blast2` (`blast`): small literal index selection `group` = `16` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet3/subnet1/polyextrude1` (`polyextrude::2.0`): small literal index selection `group` = `25 32` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet4/transform7` (`xform`): hand-typed transform: tx=10
- **R1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet5/transform9` (`xform`): hand-typed transform: tx=30
- **R1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/transform10` (`xform`): hand-typed transform: tx=40
- **R1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/transform2` (`xform`): hand-typed transform: tz=-10
- **R1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/copy1` (`copyxform`): hand-typed transform: ty=10
- **R1** `/BRUTALIST/top_floors/transform1` (`xform`): hand-typed transform: tx=10
- **R1** `/BRUTALIST/top_floors/transform2` (`xform`): hand-typed transform: tx=10
- **R1** `/BRUTALIST/top_floors/transform3` (`xform`): hand-typed transform: tx=20
- **R1** `/BRUTALIST/top_floors/transform4` (`xform`): hand-typed transform: tx=30
- **R1** `/BRUTALIST/top_floors/transform5` (`xform`): hand-typed transform: tx=40
- **R2** _[dead branch]_ `/BRUTALIST/BR_parts/BR_walkway_001/curve1` (`curve`): hand-drawn Curve SOP coords `0,0,0 -3,0,0 -3,0.5,0 -2.85,0.5,0 -2.85,1,0 -3,1,0 -3,1.5,0 -2.75,1.5,0 -2.75,0.5,0 0,0.5,0 `
- **R7** _[dead branch]_ `/BRUTALIST/BR_parts/BR_walkway_001/polybevel1` (`polybevel::2.0`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)

## INFO (19)

- **I1** `/BRUTALIST/ground_floor/object_merge3` (`object_merge`): object merge from `../../../GroundFloorModuleOut`
- **R1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/subnet6/transform2` (`xform`): orientation constant: ry=90
- **I1** `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge1` (`object_merge`): object merge from `../BR_MF_0`opdigits(".")`
- **I1** `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge2` (`object_merge`): object merge from `../BR_MF_0`opdigits(".")`
- **I1** `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge3` (`object_merge`): object merge from `../BR_MF_0`opdigits(".")`
- **I1** `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge4` (`object_merge`): object merge from `../BR_MF_0`opdigits(".")`
- **I1** `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge5` (`object_merge`): object merge from `../BR_MF_0`opdigits(".")`
- **I1** `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge6` (`object_merge`): object merge from `../BR_MF_0`opdigits(".")`
- **I1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge_BASE_IN_1` (`object_merge`): object merge from `../../brut_build_BASE/BASE_IN`
- **I1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_TILES/object_merge_BASE_IN_2` (`object_merge`): object merge from `../../brut_build_BASE/BASE_IN`
- **I1** _[dead branch]_ `/BRUTALIST/mid_floors_tiles/brut_build_BASE/object_merge_mid_floor_in` (`object_merge`): object merge from `../../../../MID_FLOOR_OUT`
- **I1** `/BRUTALIST/top_floors/object_merge1` (`object_merge`): object merge from `../../../TOP_FLOOR_OUT`
- **I1** _[dead branch]_ `/BRUTALIST/top_floors/object_merge2` (`object_merge`): object merge from `../../mid_floors_tiles`
- **I1** `/BRUTALIST/top_floors/object_merge3` (`object_merge`): object merge from `../BR_TP_FL_01`
- **I1** `/BRUTALIST/top_floors/object_merge4` (`object_merge`): object merge from `../BR_TP_FL_02`
- **I1** `/BRUTALIST/top_floors/object_merge5` (`object_merge`): object merge from `../BR_TP_FL_03`
- **I1** `/BRUTALIST/top_floors/object_merge6` (`object_merge`): object merge from `../BR_TP_FL_04`
- **I1** `/BRUTALIST/top_floors/object_merge7` (`object_merge`): object merge from `../BR_TP_FL_05`
- **I1** `/BRUTALIST/top_floors/object_merge8` (`object_merge`): object merge from `../BR_TP_FL_06`
