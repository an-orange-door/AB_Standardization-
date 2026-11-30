# ModulesModernist — no-hand-edits check

Source: `C:/abtmp/mx/ModulesModernist_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 23 |
| FAIL | H2 | 2 |
| FAIL | H3 | 51 |
| INFO | I1 | 10 |
| INFO | R1 | 3 |
| REVIEW | R1 | 8 |
| REVIEW | R11 | 3 |
| REVIEW | R15 | 4 |
| REVIEW | R2 | 1 |
| REVIEW | R7 | 11 |

## FAIL (76)

- **H2** _[dead branch]_ `/MODERNISM_01/10_METER_BASE` (`subnet`): saved data files: 10_METER_BASE.data
- **H1** _[dead branch]_ `/MODERNISM_01/MO_BD_001/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/MODERNISM_01/MO_BD_001/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/edit1` (`edit`): literal component list in `group` = `12-15`
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `2 8 14`
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/polyextrude2` (`polyextrude::2.0`): literal component list in `group` = `0-3 5-8 10-11`
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/blast1` (`blast`): literal component list in `group` = `27-33 39-40`
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `5 9 13 27-31`
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/blast2` (`blast`): literal component list in `group` = `6-9 34-35 41-42`
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/blast3` (`blast`): literal component list in `group` = `30-34`
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/blast4` (`blast`): literal component list in `group` = `11 13 15 17 19`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polyextrude6` (`polyextrude::2.0`): literal component list in `group` = `2-3 7-8 12-13 15-16 22-23`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polyextrude7` (`polyextrude::2.0`): literal component list in `group` = `16 18 21 24`
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/edit3` (`edit`): hand-edit node type
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polybridge1` (`polybridge`): literal component list in `srcgroup` = `p5-50`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polybridge1` (`polybridge`): literal component list in `dstgroup` = `p39-7`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polyextrude8` (`polyextrude::2.0`): literal component list in `group` = `p51-9`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polyextrude9` (`polyextrude::2.0`): literal component list in `group` = `p11-38`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/polyextrude10` (`polyextrude::2.0`): literal component list in `group` = `p51-77 p50-51 p39-50 p38-39 p78-38`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/polyextrude5` (`polyextrude::2.0`): literal component list in `group` = `p15-31`
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/edit2` (`edit`): hand-edit node type
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/edit2` (`edit`): literal component list in `group` = `0-15`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/polyextrude6` (`polyextrude::2.0`): literal component list in `group` = `p23-22-21-20-19-18-17-16 p0-1-2-3-4-5-6-7`
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/edit3` (`edit`): hand-edit node type
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/edit3` (`edit`): literal component list in `group` = `16e2 17e2 18e2 19e2 20e2 21e2 22e2 23e2 24e2 25e2 26e2 27e2 28e2 29e2`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/polyextrude7` (`polyextrude::2.0`): literal component list in `group` = `p30-29 p31-30 p29-28-27-26-25-24-23 p14-15 p13-14 p12-13 p11-12 p10-11 p9-10 p8-9 p7-8`
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/edit4` (`edit`): hand-edit node type
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/edit4` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/edit4` (`edit`): literal component list in `group` = `p50-23 p7-67`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/polyextrude8` (`polyextrude::2.0`): literal component list in `group` = `p50-23 p7-67`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/polyextrude9` (`polyextrude::2.0`): literal component list in `group` = `p49-0-16-34`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/blast5` (`blast`): literal component list in `group` = `23-29 47-48`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/blast6` (`blast`): literal component list in `group` = `31-38`
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/edit2` (`edit`): hand-edit node type
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/edit2` (`edit`): literal component list in `group` = `34-41 51-52 55`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/blast7` (`blast`): literal component list in `group` = `68-69`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p53-34-35-36-37-38-39-40-41-50`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/polyextrude5` (`polyextrude::2.0`): literal component list in `group` = `p88-76-84-83-82-81-80-79-78-77-34`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/polybridge1` (`polybridge`): literal component list in `srcgroup` = `p88-87`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/polybridge1` (`polybridge`): literal component list in `dstgroup` = `p177-178`
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/polysplit3` (`polysplit::2.0`): hand-edit node type
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/polyextrude5` (`polyextrude::2.0`): literal component list in `group` = `p177-87`
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/edit2` (`edit`): hand-edit node type
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/edit2` (`edit`): literal component list in `group` = `116-124 130`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/blast5` (`blast`): literal component list in `group` = `116-124 130`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/blast5` (`blast`): literal component list in `group` = `120 135-205`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_01/blast6` (`blast`): literal component list in `group` = `120 135-205`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/blast5` (`blast`): literal component list in `group` = `58-115 119-121 123 128-131`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/blast6` (`blast`): literal component list in `group` = `58-115 119-121 123 128-131`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/polyextrude5` (`polyextrude::2.0`): literal component list in `group` = `p11-1 p10-11 p25-24 p22-25 p19-22 p17-16 p81-17 p80-81`
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/polybridge1` (`polybridge`): literal component list in `srcgroup` = `p88-87`
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/polybridge1` (`polybridge`): literal component list in `dstgroup` = `p90-89`
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/polybridge2` (`polybridge`): literal component list in `srcgroup` = `p92-91`
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/polybridge2` (`polybridge`): literal component list in `dstgroup` = `p94-93`
- **H3** _[dead branch]_ `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/polyextrude4` (`polyextrude::2.0`): literal component list in `group` = `p84-67 p85-84 p86-85 p87-86 p88-87`
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/blast10` (`blast`): literal component list in `group` = `58-115 119-121 123 128-131`
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/edit2` (`edit`): hand-edit node type
- **H1** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/edit2` (`edit`): literal component list in `group` = `4 7 13 20 28 40 43-44 47 49 58 61-62 65 69 75 82`
- **H1** `/MODERNISM_01/MO_BD_001/subnet1/edit2` (`edit`): hand-edit node type
- **H1** `/MODERNISM_01/MO_BD_001/subnet1/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/MODERNISM_01/MO_BD_001/subnet1/edit2` (`edit`): literal component list in `group` = `p31-22 p13-31 p22-12 p15-32-28-14 p11-33-27-10 p9-39-25-8 p16-26-34-17 p18-29-35-19`
- **H3** `/MODERNISM_01/MO_BD_001/subnet1/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p31-22 p13-31 p22-12 p15-32-28-14 p11-33-27-10 p9-39-25-8 p16-26-34-17 p18-29-35-19`
- **H3** `/MODERNISM_01/MO_BD_001/subnet1/polyextrude6` (`polyextrude::2.0`): literal component list in `group` = `0-5`
- **H2** `/MODERNISM_01/MO_BD_001/subnet1/create_window/curve1` (`curve`): saved data files: curve1.data
- **H1** `/MODERNISM_01/MO_BD_001/subnet1/create_window/edit3` (`edit`): hand-edit node type
- **H1** `/MODERNISM_01/MO_BD_001/subnet1/create_window/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/MODERNISM_01/MO_BD_001/subnet1/create_window/edit4` (`edit`): hand-edit node type
- **H1** `/MODERNISM_01/MO_BD_001/subnet1/create_window/edit4` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/MODERNISM_01/MO_BD_001/subnet1/create_window/edit4` (`edit`): literal component list in `group` = `192-209 217 225`
- **H3** `/MODERNISM_01/MO_BD_001/subnet1/blast5` (`blast`): literal component list in `group` = `13 17-25`

## REVIEW (27)

- **R7** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/edit3` (`edit`): small literal index selection `group` = `22 34` (holds only while upstream topology is fixed)
- **R7** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet1/blast7` (`blast`): small literal index selection `group` = `22 34` (holds only while upstream topology is fixed)
- **R15** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/group1` (`groupcreate`): group by bounding box with typed size/centre: 1 2.0015349388122559 2.8652839660644531 0.30000001192092896 4.9483096599578857 0
- **R15** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/subnet1/group2` (`groupcreate`): group by bounding box with typed size/centre: 1 3.7147808074951172 1.322203516960144 0.30000001192092896 5.8049325942993164 1.
- **R7** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/subnet2/polyextrude4` (`polyextrude::2.0`): small literal index selection `group` = `49` (holds only while upstream topology is fixed)
- **R7** `/MODERNISM_01/MO_BD_001/MO_GF_01/subnet4/subnet3/polyextrude4` (`polyextrude::2.0`): small literal index selection `group` = `126 134` (holds only while upstream topology is fixed)
- **R7** `/MODERNISM_01/MO_BD_001/MO_GF_01/blast7` (`blast`): small literal index selection `group` = `116 133` (holds only while upstream topology is fixed)
- **R7** `/MODERNISM_01/MO_BD_001/MO_GF_01/blast8` (`blast`): small literal index selection `group` = `116 133` (holds only while upstream topology is fixed)
- **R1** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/transform1` (`xform`): hand-typed transform: tx=-10.00000000000002, px=10, pz=-10
- **R1** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/transform2` (`xform`): hand-typed transform: tz=10, px=10, pz=-10
- **R1** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/transform3` (`xform`): hand-typed transform: tz=-10
- **R7** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/blast7` (`blast`): small literal index selection `group` = `66` (holds only while upstream topology is fixed)
- **R7** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/blast8` (`blast`): small literal index selection `group` = `6 9` (holds only while upstream topology is fixed)
- **R7** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/blast9` (`blast`): small literal index selection `group` = `20 22` (holds only while upstream topology is fixed)
- **R1** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/transform4` (`xform`): hand-typed transform: tz=10
- **R1** `/MODERNISM_01/MO_BD_001/subnet1/transform2` (`xform`): hand-typed transform: tx=1.7000000476837158, ty=12, tz=-0.20000000298023224
- **R1** `/MODERNISM_01/MO_BD_001/subnet1/copy1` (`copyxform`): hand-typed transform: tx=2.2000000000000002
- **R7** `/MODERNISM_01/MO_BD_001/subnet1/polyextrude5` (`polyextrude::2.0`): small literal index selection `group` = `6` (holds only while upstream topology is fixed)
- **R2** `/MODERNISM_01/MO_BD_001/subnet1/create_window/curve1` (`curve`): hand-drawn Curve SOP coords `0,-1.5,0 -0.3,-1.5,0 -0.6,-1.5,0 -0.9,-1.2,0 -0.9,-0.9,0 -0.9,0,0 -0.9,0.9,0 -0.9,1.2,0 -0.6,1.5,0 -0.3,1.5,0 0,1.5,0 0.`
- **R15** `/MODERNISM_01/MO_BD_001/subnet1/create_window/group1` (`groupcreate`): group by bounding box with typed size/centre: 2.1000000238418579 1.6000000238418579 1 -0.050000011920928955 0 0
- **R15** `/MODERNISM_01/MO_BD_001/subnet1/create_window/group2` (`groupcreate`): group by bounding box with typed size/centre: 0.60000002384185791 3.6880602836608887 1 0 -0.079781770706176758 0
- **R7** `/MODERNISM_01/MO_BD_001/subnet1/create_window/edit3` (`edit`): small literal index selection `group` = `14` (holds only while upstream topology is fixed)
- **R1** `/MODERNISM_01/MO_BD_001/transform1` (`xform`): hand-typed transform: tx=10
- **R1** `/MODERNISM_01/MO_BD_001/copy1` (`copyxform`): hand-typed transform: ty=4
- **R11** `/MODERNISM_01` (`subnet`): no Output node and the display flag is on `MO_BD_001`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** _[dead branch]_ `/MODERNISM_01/10_METER_BASE` (`subnet`): no Output node and the display flag is on `object_merge1`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/MODERNISM_01/MO_BD_001` (`subnet`): no Output node and the display flag is on `merge4`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (13)

- **I1** _[dead branch]_ `/MODERNISM_01/10_METER_BASE/object_merge1` (`object_merge`): object merge from `../../../TOP_FLOOR_OUT`
- **I1** _[dead branch]_ `/MODERNISM_01/10_METER_BASE/object_merge2` (`object_merge`): object merge from `../../../MID_FLOOR_OUT`
- **I1** _[dead branch]_ `/MODERNISM_01/10_METER_BASE/object_merge3` (`object_merge`): object merge from `../../../GroundFloorModuleOut`
- **I1** _[dead branch]_ `/MODERNISM_01/MO_BD_001/object_merge3` (`object_merge`): object merge from `../../../GroundFloorModuleOut`
- **I1** _[dead branch]_ `/MODERNISM_01/MO_BD_001/object_merge1` (`object_merge`): object merge from `../../MO_BD_002/MD_MID_OUT_01`
- **I1** `/MODERNISM_01/MO_BD_001/object_merge4` (`object_merge`): object merge from `../MO_GF_CORNER_01`
- **R1** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/transform1` (`xform`): orientation / collapse constant: ry=-90
- **R1** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/subnet2/transform3` (`xform`): orientation / collapse constant: ry=90
- **I1** `/MODERNISM_01/MO_BD_001/MO_GF_corner_create/object_merge4` (`object_merge`): object merge from `../../MO_GF_01_OUT`
- **I1** `/MODERNISM_01/MO_BD_001/subnet1/object_merge2` (`object_merge`): object merge from `../../../../MID_FLOOR_OUT`
- **R1** `/MODERNISM_01/MO_BD_001/subnet1/create_window/transform4` (`xform`): orientation / collapse constant: sz=0 (collapse/flatten)
- **I1** `/MODERNISM_01/MO_BD_001/object_merge5` (`object_merge`): object merge from `../MO_GF_01_OUT`
- **I1** `/MODERNISM_01/MO_BD_001/object_merge6` (`object_merge`): object merge from `../MO_GF_01_OUT1`
