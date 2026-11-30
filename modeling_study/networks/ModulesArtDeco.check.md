# ModulesArtDeco — no-hand-edits check

Source: `C:/abtmp/mx/ModulesArtDeco_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 24 |
| FAIL | H2 | 5 |
| FAIL | H3 | 62 |
| INFO | I1 | 24 |
| INFO | R1 | 5 |
| REVIEW | R1 | 30 |
| REVIEW | R11 | 6 |
| REVIEW | R14 | 4 |
| REVIEW | R2 | 2 |
| REVIEW | R6 | 4 |
| REVIEW | R7 | 9 |

## FAIL (91)

- **H2** `/ArtDeco/AD_BD_001/base_construct/curve1` (`curve`): saved data files: curve1.data
- **H1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit2` (`edit`): hand-edit node type
- **H1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit2` (`edit`): literal component list in `group` = `0 3-4 7-8 11-12 15-16 19-20 23-24 27-28 31`
- **H1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit3` (`edit`): hand-edit node type
- **H1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit3` (`edit`): literal component list in `group` = `0 2 6 10 14 18 26-27 30`
- **H1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit4` (`edit`): hand-edit node type
- **H1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit4` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/blast2` (`blast`): literal component list in `group` = `0-16`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/blast4` (`blast`): literal component list in `group` = `1-5 7-9`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude4` (`polyextrude::2.0`): literal component list in `group` = `p6-7`
- **H1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit5` (`edit`): hand-edit node type
- **H1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit5` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit5` (`edit`): literal component list in `group` = `p61-60-68-69-59`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude5` (`polyextrude::2.0`): literal component list in `group` = `p61-60-68-69-59`
- **H1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit6` (`edit`): hand-edit node type
- **H1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit6` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit6` (`edit`): literal component list in `group` = `p58-61 p44-47 p30-33 p16-19 p2-5 p7-70`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude6` (`polyextrude::2.0`): literal component list in `group` = `p58-61 p44-47 p30-33 p16-19 p2-5 p7-70`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude7` (`polyextrude::2.0`): literal component list in `group` = `40e2 41e2 42e2 43e2 44e2 45e2`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude8` (`polyextrude::2.0`): literal component list in `group` = `46e2 47e2 48e2 49e2 50e2 51e2`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude9` (`polyextrude::2.0`): literal component list in `group` = `52e2 53e2 54e2 55e2 56e2 57e2`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polybridge1` (`polybridge`): literal component list in `srcgroup` = `p75-74`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polybridge1` (`polybridge`): literal component list in `dstgroup` = `p77-61`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude10` (`polyextrude::2.0`): literal component list in `group` = `p77-74-73 p89-77`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude11` (`polyextrude::2.0`): literal component list in `group` = `65e2 66e2 67e2 p113-101`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude12` (`polyextrude::2.0`): literal component list in `group` = `68e2 69e2 70e2 71e2`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude13` (`polyextrude::2.0`): literal component list in `group` = `72e2 73e2 74e2 75e2`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polybridge2` (`polybridge`): literal component list in `srcgroup` = `p11-1`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polybridge2` (`polybridge`): literal component list in `dstgroup` = `p70-88`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude14` (`polyextrude::2.0`): literal component list in `group` = `p10-11-88-100`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude15` (`polyextrude::2.0`): literal component list in `group` = `81e2 82e2 83e2 p112-124`
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude16` (`polyextrude::2.0`): literal component list in `group` = `84e2 85e2 86e2 87e2`
- **H1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/edit2` (`edit`): hand-edit node type
- **H1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/edit2` (`edit`): literal component list in `group` = `113-124 134 140 146 155 161`
- **H3** _[dead branch]_ `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `0-1`
- **H3** `/ArtDeco/AD_BD_001/base_construct/blast6` (`blast`): literal component list in `group` = `1262-2066`
- **H3** `/ArtDeco/AD_BD_001/base_construct/blast1` (`blast`): literal component list in `group` = `0-25`
- **H3** `/ArtDeco/AD_BD_001/base_construct/blast2` (`blast`): literal component list in `group` = `0-25`
- **H1** `/ArtDeco/AD_BD_001/base_construct/subnet1/edit1` (`edit`): hand-edit node type
- **H1** `/ArtDeco/AD_BD_001/base_construct/subnet1/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet1/edit1` (`edit`): literal component list in `group` = `p8-1 p3-10 p5-12`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet1/blast3` (`blast`): literal component list in `group` = `0-12`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet1/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `p28-15`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet1/polyextrude4` (`polyextrude::2.0`): literal component list in `group` = `30e2`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet1/blast4` (`blast`): literal component list in `group` = `0-5`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet1/blast7` (`blast`): literal component list in `group` = `0-5`
- **H1** `/ArtDeco/AD_BD_001/base_construct/subnet1/edit2` (`edit`): hand-edit node type
- **H1** `/ArtDeco/AD_BD_001/base_construct/subnet1/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet1/edit2` (`edit`): literal component list in `group` = `0-125`
- **H2** `/ArtDeco/AD_BD_001/base_construct/subnet3/file3` (`file`): saved data files: file3.data
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude2` (`polyextrude::2.0`): literal component list in `group` = `0-1 7 9-20`
- **H1** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polysplit1` (`polysplit::2.0`): hand-edit node type
- **H1** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/edit1` (`edit`): hand-edit node type
- **H1** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/edit1` (`edit`): literal component list in `group` = `39 115-116 118-119 122-123 140 142 144`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `39 115-116 118-119 122-123 140 142 144`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude4` (`polyextrude::2.0`): literal component list in `group` = `157-158 162`
- **H1** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polysplit2` (`polysplit::2.0`): hand-edit node type
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/blast4` (`blast`): literal component list in `group` = `12-16 176 178 181 183 185 187 189 191 193 195 197 199`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude5` (`polyextrude::2.0`): literal component list in `group` = `149-151 164`
- **H1** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/edit2` (`edit`): hand-edit node type
- **H1** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/edit2` (`edit`): literal component list in `group` = `p212-213-214-215-216-217 p209-208-218-219-220-221`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude7` (`polyextrude::2.0`): literal component list in `group` = `p212-213-214-215-216-217 p209-208-218-219-220-221`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude8` (`polyextrude::2.0`): literal component list in `group` = `199e2 200e2 201e2 202e2 203e2 204e2 205e2 206e2 207e2 208e2 p264-265 p268-270`
- **H1** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/edit3` (`edit`): hand-edit node type
- **H1** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/edit3` (`edit`): literal component list in `group` = `278-279`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/blast3` (`blast`): literal component list in `group` = `219-220`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/blast4` (`blast`): literal component list in `group` = `181-183 193`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/polybridge1` (`polybridge`): literal component list in `srcgroup` = `p263-272`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/polybridge1` (`polybridge`): literal component list in `dstgroup` = `p290-278`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/polybridge2` (`polybridge`): literal component list in `srcgroup` = `p273-266`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/polybridge2` (`polybridge`): literal component list in `dstgroup` = `p289-301`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p255-12 p298-286-217-2-1-0 p256-27 p297-285-218-26-25-24`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/dissolve2` (`dissolve::2.0`): literal component list in `group` = `p205-2-1-0 p279-269-205 p11-247 p20-248 p22-23 p22-21-206-270-280`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/blast7` (`blast`): literal component list in `group` = `111 118 127`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/blast9` (`blast`): literal component list in `group` = `10-23 109-112 123-124 130-132 142`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/blast10` (`blast`): literal component list in `group` = `88-92`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/dissolve3` (`dissolve::2.0`): literal component list in `group` = `p202-7 p235-227-170-4-2-1`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/dissolve4` (`dissolve::2.0`): literal component list in `group` = `p3-198 p225-218-164-2-1-0`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/dissolve5` (`dissolve::2.0`): literal component list in `group` = `p151-1 p151-148-172-169-181-178-165-162-140-139-6 p14-15-16-17-18-19`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/blast11` (`blast`): literal component list in `group` = `116-120`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/polybridge3` (`polybridge`): literal component list in `srcgroup` = `p131-2-162 p189-183-137-1-0`
- **H3** `/ArtDeco/AD_BD_001/base_construct/subnet4/polybridge3` (`polybridge`): literal component list in `dstgroup` = `p3-122 p163-3 p182-188 p136-182 p4-136 p5-4`
- **H2** _[dead branch]_ `/ArtDeco/AD_BD_002/base_construct/subnet1/file3` (`file`): saved data files: file3.data
- **H2** _[dead branch]_ `/ArtDeco/AD_BD_003/base_construct/subnet1/file3` (`file`): saved data files: file3.data
- **H2** _[dead branch]_ `/ArtDeco/AD_BD_004/base_construct/subnet1/file3` (`file`): saved data files: file3.data

## REVIEW (55)

- **R1** _[dead branch]_ `/ArtDeco/AD_BD_001/base_construct/transform1` (`xform`): hand-typed transform: tx=-10
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_001/base_construct/transform3` (`xform`): hand-typed transform: tx=-10.5, tz=-10.5
- **R2** `/ArtDeco/AD_BD_001/base_construct/curve1` (`curve`): hand-drawn Curve SOP coords `7.25,0,0 7.25,0,0.2 7.3,0,0.2 7.3,0,0.3 7.35,0,0.3 7.35,0,0.4 7.4,0,0.4 7.4,0,0.5 7.45,0,0.5 7.45,0,0.525 7.475,0,0.55 7`
- **R1** `/ArtDeco/AD_BD_001/base_construct/transform5` (`xform`): hand-typed transform: tz=-0.60000002384185791
- **R1** `/ArtDeco/AD_BD_001/base_construct/transform6` (`xform`): hand-typed transform: ty=6.5
- **R7** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude2` (`polyextrude::2.0`): small literal index selection `group` = `3` (holds only while upstream topology is fixed)
- **R7** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/blast1` (`blast`): small literal index selection `group` = `20` (holds only while upstream topology is fixed)
- **R7** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/edit4` (`edit`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/polyextrude3` (`polyextrude::2.0`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/transform6` (`xform`): hand-typed transform: px=6.3499999046325684, pz=-0.50261390209197998
- **R7** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/blast5` (`blast`): small literal index selection `group` = `6` (holds only while upstream topology is fixed)
- **R1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/copy1` (`copyxform`): hand-typed transform: ty=0.20000000000000001
- **R1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/subnet1/transform7` (`xform`): hand-typed transform: ty=0.05000000074505806
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/copy1` (`copyxform`): hand-typed transform: tx=2.25
- **R7** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/delete1` (`delete`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R1** `/ArtDeco/AD_BD_001/base_construct/transform7` (`xform`): hand-typed transform: ty=10.5
- **R1** `/ArtDeco/AD_BD_001/base_construct/copy1` (`copyxform`): hand-typed transform: ty=4
- **R2** `/ArtDeco/AD_BD_001/base_construct/curve2` (`curve`): hand-drawn Curve SOP coords `7.25,20.25,-0.6 7.25,20.25,-0.4 7.3,20.25,-0.4 7.3,20.25,-0.3 7.35,20.25,-0.3 7.35,20.25,-0.2 7.4,20.25,-0.2 7.4,20.25,-`
- **R1** `/ArtDeco/AD_BD_001/base_construct/transform8` (`xform`): hand-typed transform: ty=9.75, px=7.25, py=10.5, pz=-0.60000002384185791
- **R1** `/ArtDeco/AD_BD_001/base_construct/transform9` (`xform`): hand-typed transform: tz=-0.25000001490116119, px=5.5, py=10.5, pz=-0.20000000298023224
- **R1** `/ArtDeco/AD_BD_001/base_construct/transform10` (`xform`): hand-typed transform: tx=-5
- **R1** `/ArtDeco/AD_BD_001/base_construct/transform11` (`xform`): hand-typed transform: tx=-5
- **R1** `/ArtDeco/AD_BD_001/base_construct/transform12` (`xform`): hand-typed transform: tx=-5
- **R1** `/ArtDeco/AD_BD_001/base_construct/subnet1/transform13` (`xform`): hand-typed transform: tx=-0.099999904632568359
- **R14** `/ArtDeco/AD_BD_001/base_construct/subnet3/file3` (`file`): $JOB path in `file`: `$JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc`
- **R6** `/ArtDeco/AD_BD_001/base_construct/subnet3/file3` (`file`): time-dependent expression in `index`: `$FF-1`
- **R7** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/blast3` (`blast`): small literal index selection `group` = `180` (holds only while upstream topology is fixed)
- **R7** `/ArtDeco/AD_BD_001/base_construct/subnet4/subnet2/polyextrude6` (`polyextrude::2.0`): small literal index selection `group` = `180 182` (holds only while upstream topology is fixed)
- **R7** `/ArtDeco/AD_BD_001/base_construct/subnet4/blast8` (`blast`): small literal index selection `group` = `123` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_001/building_construct/copy1` (`copyxform`): hand-typed transform: ty=4
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_001/building_construct/copy3` (`copyxform`): hand-typed transform: tx=10
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_002/base_construct/transform1` (`xform`): hand-typed transform: tx=-10
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_002/base_construct/transform3` (`xform`): hand-typed transform: tx=-10.5, tz=-10.5
- **R14** _[dead branch]_ `/ArtDeco/AD_BD_002/base_construct/subnet1/file3` (`file`): $JOB path in `file`: `$JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc`
- **R6** _[dead branch]_ `/ArtDeco/AD_BD_002/base_construct/subnet1/file3` (`file`): time-dependent expression in `index`: `$FF-1`
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_002/building_construct/copy1` (`copyxform`): hand-typed transform: ty=4
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_002/building_construct/copy3` (`copyxform`): hand-typed transform: tx=10
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_003/base_construct/transform1` (`xform`): hand-typed transform: tx=-10
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_003/base_construct/transform3` (`xform`): hand-typed transform: tx=-10.5, tz=-10.5
- **R14** _[dead branch]_ `/ArtDeco/AD_BD_003/base_construct/subnet1/file3` (`file`): $JOB path in `file`: `$JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc`
- **R6** _[dead branch]_ `/ArtDeco/AD_BD_003/base_construct/subnet1/file3` (`file`): time-dependent expression in `index`: `$FF-1`
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_003/building_construct/copy1` (`copyxform`): hand-typed transform: ty=4
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_003/building_construct/copy3` (`copyxform`): hand-typed transform: tx=10
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_004/base_construct/transform1` (`xform`): hand-typed transform: tx=-10
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_004/base_construct/transform3` (`xform`): hand-typed transform: tx=-10.5, tz=-10.5
- **R14** _[dead branch]_ `/ArtDeco/AD_BD_004/base_construct/subnet1/file3` (`file`): $JOB path in `file`: `$JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc`
- **R6** _[dead branch]_ `/ArtDeco/AD_BD_004/base_construct/subnet1/file3` (`file`): time-dependent expression in `index`: `$FF-1`
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_004/building_construct/copy1` (`copyxform`): hand-typed transform: ty=4
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_004/building_construct/copy3` (`copyxform`): hand-typed transform: tx=10
- **R11** `/ArtDeco/AD_BD_001` (`subnet`): no Output node and the display flag is on `base_construct`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** _[dead branch]_ `/ArtDeco/AD_BD_002` (`subnet`): no Output node and the display flag is on `building_construct`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** _[dead branch]_ `/ArtDeco/AD_BD_002/base_construct` (`subnet`): no Output node and the display flag is on `subnet1`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** _[dead branch]_ `/ArtDeco/AD_BD_003` (`subnet`): no Output node and the display flag is on `building_construct`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** _[dead branch]_ `/ArtDeco/AD_BD_003/base_construct` (`subnet`): no Output node and the display flag is on `subnet1`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** _[dead branch]_ `/ArtDeco/AD_BD_004` (`subnet`): no Output node and the display flag is on `building_construct`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (29)

- **I1** _[dead branch]_ `/ArtDeco/AD_BD_001/base_construct/object_merge1` (`object_merge`): object merge from `../WALL_MOD_OUT`
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_001/base_construct/transform2` (`xform`): orientation / collapse constant: ry=-90
- **I1** `/ArtDeco/AD_BD_001/base_construct/mf_window_bay_create/object_merge1` (`object_merge`): object merge from `../AD_PO_002_MR_OUT`
- **I1** `/ArtDeco/AD_BD_001/base_construct/object_merge2` (`object_merge`): object merge from `../WINDOW_COLUM_OUT`
- **R1** `/ArtDeco/AD_BD_001/base_construct/transform8` (`xform`): orientation / collapse constant: rx=-90
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_001/base_construct/object_merge3` (`object_merge`): object merge from `../WALL_MOD_OUT1`
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_001/base_construct/object_merge4` (`object_merge`): object merge from `../WALL_MOD_OUT`
- **I1** `/ArtDeco/AD_BD_001/base_construct/subnet3/file3` (`file`): File SOP reads `$JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc`
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_001/building_construct/object_merge1` (`object_merge`): object merge from `../../BASE_OUT`
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_001/building_construct/object_merge2` (`object_merge`): object merge from `../../BASE_OUT`
- **I1** `/ArtDeco/object_merge1` (`object_merge`): object merge from `../AD_BD_001_OUT`
- **I1** _[dead branch]_ `/ArtDeco/object_merge2` (`object_merge`): object merge from `../AD_BD_002_OUT`
- **I1** _[dead branch]_ `/ArtDeco/object_merge3` (`object_merge`): object merge from `../AD_BD_003_OUT`
- **I1** _[dead branch]_ `/ArtDeco/object_merge4` (`object_merge`): object merge from `../AD_BD_004_OUT`
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_002/base_construct/object_merge1` (`object_merge`): object merge from `../WALL_MOD_OUT`
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_002/base_construct/transform2` (`xform`): orientation / collapse constant: ry=-90
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_002/base_construct/subnet1/file3` (`file`): File SOP reads `$JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc`
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_002/building_construct/object_merge1` (`object_merge`): object merge from `../../BASE_OUT`
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_002/building_construct/object_merge2` (`object_merge`): object merge from `../../BASE_OUT`
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_003/base_construct/object_merge1` (`object_merge`): object merge from `../WALL_MOD_OUT`
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_003/base_construct/transform2` (`xform`): orientation / collapse constant: ry=-90
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_003/base_construct/subnet1/file3` (`file`): File SOP reads `$JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc`
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_003/building_construct/object_merge1` (`object_merge`): object merge from `../../BASE_OUT`
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_003/building_construct/object_merge2` (`object_merge`): object merge from `../../BASE_OUT`
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_004/base_construct/object_merge1` (`object_merge`): object merge from `../WALL_MOD_OUT`
- **R1** _[dead branch]_ `/ArtDeco/AD_BD_004/base_construct/transform2` (`xform`): orientation / collapse constant: ry=-90
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_004/base_construct/subnet1/file3` (`file`): File SOP reads `$JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc`
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_004/building_construct/object_merge1` (`object_merge`): object merge from `../../BASE_OUT`
- **I1** _[dead branch]_ `/ArtDeco/AD_BD_004/building_construct/object_merge2` (`object_merge`): object merge from `../../BASE_OUT`
