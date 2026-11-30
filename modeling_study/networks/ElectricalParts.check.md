# ElectricalParts — no-hand-edits check

Source: `C:/abtmp/mx/ElectricalParts_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 42 |
| FAIL | H3 | 51 |
| INFO | I1 | 3 |
| INFO | R1 | 14 |
| REVIEW | R1 | 33 |
| REVIEW | R10 | 1 |
| REVIEW | R11 | 4 |
| REVIEW | R15 | 14 |
| REVIEW | R2 | 8 |
| REVIEW | R3 | 1 |
| REVIEW | R7 | 45 |
| REVIEW | R9 | 3 |

## FAIL (93)

- **H3** _[dead branch]_ `/ut_pole_strap_001/polybevel1` (`polybevel::2.0`): literal component list in `group` = `p2-1 p3-0`
- **H1** `/Lights/Streetlight_001/edit1` (`edit`): hand-edit node type
- **H1** `/Lights/Streetlight_001/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/Lights/Streetlight_001/edit1` (`edit`): literal component list in `group` = `5-7`
- **H1** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit2` (`edit`): hand-edit node type
- **H1** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit3` (`edit`): hand-edit node type
- **H1** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit4` (`edit`): hand-edit node type
- **H1** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit4` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit4` (`edit`): literal component list in `group` = `20 41 44 47 268-289`
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/blast1` (`blast`): literal component list in `group` = `20 41 44 47 268-289`
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `p1-3-7-8-9-6-12-11-10-2-60-5-14-15-16-13-19-18-17-4-0-39-59-272-271-270-269-268-267-266-265-264-263-262-261-260-259-258-257-256-255-254-253-252-40-20-1`
- **H1** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit5` (`edit`): hand-edit node type
- **H1** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit5` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit5` (`edit`): literal component list in `group` = `0 18-19 37 238-260 277-303`
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polyextrude4` (`polyextrude::2.0`): literal component list in `group` = `0 18-19 37 238-260 277-303`
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/blast4` (`blast`): literal component list in `group` = `289-292`
- **H1** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit6` (`edit`): hand-edit node type
- **H1** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit6` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit6` (`edit`): literal component list in `group` = `288-289`
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/blast5` (`blast`): literal component list in `group` = `288-289`
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/blast6` (`blast`): literal component list in `group` = `278-297`
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polyextrude5` (`polyextrude::2.0`): literal component list in `group` = `p257-254-309-259-260-264-307-305-303-301-299-297-295-293-291-289-287-285-283-281-279-277-275-273-271-269-267-263-257`
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polyextrude6` (`polyextrude::2.0`): literal component list in `group` = `306e2 307e2 308e2 309e2 310e2 311e2 312e2 313e2 314e2 315e2 316e2 317e2 318e2 319e2 320e2 321e2 322e2 323e2 324e2 325e2 326e2 327e2 328e2 329e2 330e2 331e2 332e2 333e2`
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p257-258-262-305-303-301-299-297-295-293-291-289-287-285-283-281-279-277-275-273-271-269-267-265-261-256 p254-256`
- **H1** `/Lights/Streetlight_001/subnet1/subnet2/edit2` (`edit`): hand-edit node type
- **H1** `/Lights/Streetlight_001/subnet1/subnet2/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/Lights/Streetlight_001/subnet1/subnet2/edit2` (`edit`): literal component list in `group` = `278-331`
- **H1** `/Lights/Streetlight_001/subnet1/edit4` (`edit`): hand-edit node type
- **H1** `/Lights/Streetlight_001/subnet1/edit4` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/Lights/Streetlight_001/subnet1/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p253-12 p253-8`
- **H3** `/Lights/Streetlight_001/subnet1/dissolve2` (`dissolve::2.0`): literal component list in `group` = `p293-320`
- **H3** `/Lights/Streetlight_001/subnet1/dissolve3` (`dissolve::2.0`): literal component list in `group` = `p320-295`
- **H3** _[dead branch]_ `/Lights/Streetlight_001/polybevel4` (`polybevel::2.0`): literal component list in `group` = `p307-255-2-15-16-17-11-14-13 p2-246-1-18-36-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245-53-35-2 p255-280-253-254-257-259-260-261-262-263-264-265-266-267-268-269`
- **H3** _[dead branch]_ `/Lights/Streetlight_001/blast1` (`blast`): literal component list in `group` = `788-809 838-839`
- **H3** _[dead branch]_ `/Lights/Streetlight_001/subnet2/blast2` (`blast`): literal component list in `group` = `788-809 838-839`
- **H1** _[dead branch]_ `/Lights/Streetlight_001/subnet2/edit4` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/Lights/Streetlight_001/subnet2/edit4` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** _[dead branch]_ `/Lights/Streetlight_001/subnet2/edit5` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/Lights/Streetlight_001/subnet2/edit5` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/Lights/Streetlight_001/subnet2/polybridge1` (`polybridge`): literal component list in `srcgroup` = `p42-41-55`
- **H3** _[dead branch]_ `/Lights/Streetlight_001/subnet2/polybridge1` (`polybridge`): literal component list in `dstgroup` = `p40-39 p53-40`
- **H1** _[dead branch]_ `/Lights/Streetlight_001/subnet2/edit6` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/Lights/Streetlight_001/subnet2/edit6` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** _[dead branch]_ `/Lights/Streetlight_001/subnet2/edit7` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/Lights/Streetlight_001/subnet2/edit7` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/Lights/Streetlight_001/subnet3/edit3` (`edit`): hand-edit node type
- **H1** `/Lights/Streetlight_001/subnet3/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/Lights/Streetlight_001/subnet3/edit3` (`edit`): literal component list in `group` = `p7-4`
- **H3** `/Lights/Streetlight_001/subnet3/polybevel1` (`polybevel::2.0`): literal component list in `group` = `p7-4`
- **H3** _[dead branch]_ `/Lights/Streetlight_001/subnet3/polybevel2` (`polybevel::2.0`): literal component list in `group` = `p7-4`
- **H3** `/Lights/Streetlight_001/subnet3/polybevel3` (`polybevel::2.0`): literal component list in `group` = `p6-9-17-18-19-20-21-7-16-15-14-13-12-8-3-2-6 p10-5-1-0-11-27-28-29-30-31-4-26-25-24-23-22-10`
- **H3** `/Connectors/Connector_004/polyextrude9` (`polyextrude::2.0`): literal component list in `group` = `660-689 720-749 780-809`
- **H3** `/Connectors/Connector_004/blast1` (`blast`): literal component list in `group` = `0-29`
- **H3** `/Connectors/Connector_004/blast2` (`blast`): literal component list in `group` = `600-629`
- **H3** `/Connectors/Connector_004/polyextrude10` (`polyextrude::2.0`): literal component list in `group` = `p829-828-827-826-825-824-823-822-821-820-819-818-817-816-815-814-813-812-811-810-839-838-837-836-835-834-833-832-831-830-829`
- **H3** `/Connectors/Connector_004/polyextrude11` (`polyextrude::2.0`): literal component list in `group` = `p17-18-19-20-21-22-23-24-25-26-27-28-29-0-1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17`
- **H3** `/Connectors/Connector_004/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p607-608-609-610-611-612-613-614-615-616-617-618-619-620-621-622-623-624-625-626-627-628-629-600-601-602-603-604-605-606-607`
- **H3** `/Connectors/Connector_004/group1` (`groupcreate`): literal component list in `basegroup` = `p571-570-599-598-597-596-595-594-593-592-591-590-589-588-587-586-585-584-583-582-581-580-579-578-577-576-575-574-573-572-571 p421-420-449-448-447-446-445-444-443-442-441-440-439-438-437-436-435-434-43`
- **H3** `/Connectors/Connector_004/blast3` (`blast`): literal component list in `group` = `1292-1296 1307-1311`
- **H1** _[dead branch]_ `/Connectors/Connector_006/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/Connectors/Connector_006/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/Connectors/Connector_006/pt_bev` (`groupcreate`): literal component list in `basegroup` = `1-2`
- **H1** _[dead branch]_ `/Connectors/Connector_006/edit2` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/Connectors/Connector_006/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/Connectors/Connector_006/edit2` (`edit`): literal component list in `group` = `1-2 5-6`
- **H3** _[dead branch]_ `/Connectors/Connector_006/polybevel7` (`polybevel::2.0`): literal component list in `group` = `p0-4 p7-3`
- **H3** _[dead branch]_ `/Connectors/Connector_006/polybevel9` (`polybevel::2.0`): literal component list in `group` = `p41-40-39-38-37-36-35-34-33-32-31-30-29-28-27-26-25-24-47-46-45-44-43-42-41 p64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-71-70-69-68-67-66-65-64 p14-15-16-17-18-19-20-21-22-23-0-1-2-3-4-5-6-7-8`
- **H3** _[dead branch]_ `/Connectors/Connector_006/polybevel12` (`polybevel::2.0`): literal component list in `group` = `p111-110 p108-109`
- **H3** _[dead branch]_ `/Connectors/Connector_006/polybevel13` (`polybevel::2.0`): literal component list in `group` = `p1-0`
- **H1** `/Connectors/Connector_005/edit1` (`edit`): hand-edit node type
- **H1** `/Connectors/Connector_005/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/Brackets/Bracket_001/edit1` (`edit`): hand-edit node type
- **H1** `/Brackets/Bracket_001/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/Brackets/Bracket_002/edit1` (`edit`): hand-edit node type
- **H1** `/Brackets/Bracket_002/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/Brackets/Bracket_002/polysplit1` (`polysplit::2.0`): hand-edit node type
- **H1** `/Brackets/Bracket_002/polysplit2` (`polysplit::2.0`): hand-edit node type
- **H1** `/Brackets/Bracket_002/polysplit3` (`polysplit::2.0`): hand-edit node type
- **H1** `/Brackets/Bracket_002/polysplit4` (`polysplit::2.0`): hand-edit node type
- **H1** `/Brackets/Bracket_002/polysplit5` (`polysplit::2.0`): hand-edit node type
- **H1** `/Brackets/Bracket_002/polysplit6` (`polysplit::2.0`): hand-edit node type
- **H3** `/Brackets/Bracket_002/blast2` (`blast`): literal component list in `group` = `2 13 21`
- **H3** `/Brackets/Bracket_002/polybridge1` (`polybridge`): literal component list in `srcgroup` = `p8-16-23-12`
- **H3** `/Brackets/Bracket_002/polybridge1` (`polybridge`): literal component list in `dstgroup` = `p19-9 p20-19 p13-20`
- **H3** `/Brackets/Bracket_002/blast3` (`blast`): literal component list in `group` = `3 12 20`
- **H3** `/Brackets/Bracket_002/polybridge2` (`polybridge`): literal component list in `srcgroup` = `p16-8 p23-16 p12-23`
- **H3** `/Brackets/Bracket_002/polybridge2` (`polybridge`): literal component list in `dstgroup` = `p9-19-20-13`
- **H3** `/Brackets/Bracket_002/polybevel1` (`polybevel::2.0`): literal component list in `group` = `p2-9 p1-8`
- **H3** `/Brackets/Bracket_002/polybevel2` (`polybevel::2.0`): literal component list in `group` = `p32-14-21-20-0-1-25-24-12-29 p28-33-47-45-44-46-32 p29-39-37-36-38-28 p2-15-5-4-13-3-2 p16-30-41-40-42-43-31-34-49-48-50-51-35-18-22-23-10-8-26-27-24 p26-25 p21-22 p23-20 p17-6-7-19-15 p5-0 p10-11-9-1`
- **H3** `/Brackets/Bracket_002/polybevel3` (`polybevel::2.0`): literal component list in `group` = `p3-7 p4-0`
- **H3** `/Brackets/Bracket_002/polybevel4` (`polybevel::2.0`): literal component list in `group` = `p6-22-26-34-7-35-27-15-11-28-36-4-37-29-17-5-8-16-23-12-6 p2-21-25-33-3-32-24-14-10-31-39-0-38-30-18-1-9-19-20-13-2 p6-2 p13-12 p8-9 p1-5`

## REVIEW (109)

- **R3** _[dead branch]_ `/ut_pole_strap_001/box1` (`box`): family `size` part-expression, part-literal: size[0]=0.040000000000000001, size[2]=0.0050000000000000001
- **R1** _[dead branch]_ `/ut_pole_strap_001/transform3` (`xform`): hand-typed transform: scale=0.21299999999999999
- **R7** _[dead branch]_ `/ut_pole_strap_001/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/Transformers/Transformer_001/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/Transformers/Transformer_001/delete3` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/Transformers/Transformer_001/delete6` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Transformers/Transformer_001/delete7` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R1** `/Transformers/Transformer_001/transform2` (`xform`): hand-typed transform: tx=-0.022203445434570312
- **R2** `/Lights/Streetlight_001/curve1` (`curve`): hand-drawn Curve SOP coords `0.218055,7.60286,0 0.214235,7.90588,0 0.212962,8.09494,0 0.214872,8.16879,0 0.349828,8.21971,0 1.6,8.8,0 2.5,8.8,0 2.8,8`
- **R2** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/curve2` (`curve`): hand-drawn Curve SOP coords `0,1.4,-0.2 0,1.4,0.2 0,1.6,0.2 0,1.6,-0.2 `
- **R7** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polybevel1` (`polybevel::2.0`): small literal index selection `group` = `2 3` (holds only while upstream topology is fixed)
- **R1** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/transform3` (`xform`): hand-typed transform: tx=2.6000001430511475, ty=-0.10000000000000001
- **R7** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/edit2` (`edit`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/polyextrude2` (`polyextrude::2.0`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R2** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/curve3` (`curve`): hand-drawn Curve SOP coords `3.1483,1.5,0 3.1483,1.5,0.05 3.1483,1.49766,0.0851562 3.1483,1.49063,0.115625 3.1483,1.47891,0.141406 3.1483,1.4625,0.16`
- **R7** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/blast2` (`blast`): small literal index selection `group` = `0 40` (holds only while upstream topology is fixed)
- **R7** `/Lights/Streetlight_001/subnet1/subnet2/subnet1/blast3` (`blast`): small literal index selection `group` = `19 40` (holds only while upstream topology is fixed)
- **R7** `/Lights/Streetlight_001/subnet1/edit4` (`edit`): small literal index selection `group` = `321` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Lights/Streetlight_001/subnet2/edit4` (`edit`): small literal index selection `group` = `23` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Lights/Streetlight_001/subnet2/blast3` (`blast`): small literal index selection `group` = `36` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Lights/Streetlight_001/subnet2/blast4` (`blast`): small literal index selection `group` = `37` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Lights/Streetlight_001/subnet2/edit5` (`edit`): small literal index selection `group` = `23` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Lights/Streetlight_001/subnet2/blast5` (`blast`): small literal index selection `group` = `23` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Lights/Streetlight_001/subnet2/blast6` (`blast`): small literal index selection `group` = `10 22` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Lights/Streetlight_001/subnet2/blast7` (`blast`): small literal index selection `group` = `10` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Lights/Streetlight_001/subnet2/edit6` (`edit`): small literal index selection `group` = `21` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Lights/Streetlight_001/subnet2/edit7` (`edit`): small literal index selection `group` = `56` (holds only while upstream topology is fixed)
- **R1** `/Lights/Streetlight_001/subnet3/copy1` (`copyxform`): hand-typed transform: tz=-0.10000000000000001
- **R7** `/Lights/Streetlight_001/reverse2` (`reverse`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R15** `/Lights/Streetlight_001/group1` (`groupcreate`): group by bounding box with typed size/centre: 0.49584527313709259 0.37418854236602783 1 0.2520773634314537 0.20507246255874634
- **R15** `/Lights/Streetlight_001/extrude1` (`groupcreate`): group by bounding box with typed size/centre: 0.53046488761901855 0.13094604015350342 1 3.2275732755661011 1.2017168402671814 
- **R1** `/Lights/Streetlight_001/transform1` (`xform`): hand-typed transform: scale=0.92200000000000004
- **R15** `/Connectors/Connector_002/group3` (`groupcreate`): group by bounding box with typed size/centre: 1 0.022104173898696899 1 0 0.015318945050239563 0
- **R1** `/Connectors/Connector_002/transform7` (`xform`): hand-typed transform: ty=-0.0073744319379329681
- **R15** `/Connectors/Connector_002/top_ext_edges` (`groupcreate`): group by bounding box with typed size/centre: 0.14959932863712311 0.026783391833305359 1 0 0.12084654346108437 0
- **R15** `/Connectors/Connector_002/bot_ext_edges` (`groupcreate`): group by bounding box with typed size/centre: 0.14959932863712311 0.029905157163739204 1 0 -0.023439117707312107 0
- **R7** `/Connectors/Connector_002/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/Connectors/Connector_002/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/Connectors/Connector_003/attribwrangle1` (`attribwrangle`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/Connectors/Connector_003/attribwrangle2` (`attribwrangle`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R15** `/Connectors/Connector_003/group1` (`groupcreate`): group by bounding box with typed size/centre: 3.8471813201904297 1.3969413638114929 2.9949129819869995 0.00072920322418212891 
- **R15** `/Connectors/Connector_003/group2` (`groupcreate`): group by bounding box with typed size/centre: 3.8471813201904297 1.3969413638114929 2.9949129819869995 0.00072920322418212891 
- **R1** `/Connectors/Connector_003/transform2` (`xform`): hand-typed transform: ty=0.94228857755661011, scale=0.40000000000000002
- **R1** `/Connectors/Connector_003/transform3` (`xform`): hand-typed transform: ty=0.77500003576278687, sy=0.63545760596936007
- **R1** `/Connectors/Connector_003/transform4` (`xform`): hand-typed transform: rz=6.2000000000000002
- **R7** `/Connectors/Connector_003/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R10** `/Connectors/Connector_003/transform5` (`xform`): fused literal in `r`: `-ch("../transform4/rz")9`
- **R1** `/Connectors/Connector_003/transform6` (`xform`): hand-typed transform: scale=0.621
- **R1** `/Connectors/Connector_003/transform7` (`xform`): hand-typed transform: ty=-0.089999999999999997, scale=0.29999999999999999
- **R7** `/Connectors/Connector_003/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R15** `/Connectors/Connector_003/group3` (`groupcreate`): group by bounding box with typed size/centre: 0.41439110040664673 0.3460039496421814 1 -0.013716191053390503 0.326998025178909
- **R1** `/Connectors/Connector_003/transform11` (`xform`): hand-typed transform: sy=0.82999999999999996
- **R1** `/Connectors/Connector_003/transform12` (`xform`): hand-typed transform: scale=0.10000000000000001
- **R7** `/Connectors/Connector_003/pt_0` (`groupcreate`): small literal index selection `basegroup` = `0` (holds only while upstream topology is fixed)
- **R7** `/Connectors/Connector_003/pt_1` (`groupcreate`): small literal index selection `basegroup` = `1` (holds only while upstream topology is fixed)
- **R15** `/Connectors/Connector_001/group3` (`groupcreate`): group by bounding box with typed size/centre: 1 0.022104173898696899 1 0 0.015318945050239563 0
- **R1** `/Connectors/Connector_001/transform7` (`xform`): hand-typed transform: ty=-0.0073744319379329681
- **R15** `/Connectors/Connector_001/top_ext_edges` (`groupcreate`): group by bounding box with typed size/centre: 0.14959932863712311 0.026783391833305359 1 0 0.12084654346108437 0
- **R15** `/Connectors/Connector_001/bot_ext_edges` (`groupcreate`): group by bounding box with typed size/centre: 0.14959932863712311 0.029905157163739204 1 0 -0.023439117707312107 0
- **R7** `/Connectors/Connector_001/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/Connectors/Connector_001/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R15** `/Connectors/Connector_001/group1` (`groupcreate`): group by bounding box with typed size/centre: 1 0.014467198401689529 1 0 0.001214468851685524 0
- **R2** `/Connectors/Connector_004/curve4` (`curve`): hand-drawn Curve SOP coords `3,0,0 3,0.3,0 3,0.6,0 3.2,0.9,0 3.4,1.1,0 3.7,1.2,0 3.9,1.2,0 4,1.2,0 4,1.1,0 4,1.1,0 4,1.1,0 `
- **R2** `/Connectors/Connector_004/curve5` (`curve`): hand-drawn Curve SOP coords `4,1.1,0 4,0.9,0 4,0.7,0 4,0.5,0 4,0.3,0 4,0.1,0 4,0,0 `
- **R1** `/Connectors/Connector_004/transform13` (`xform`): hand-typed transform: tx=-0.27651667594909668
- **R7** _[dead branch]_ `/Connectors/Connector_006/delete1` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/Connectors/Connector_006/delete2` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform1` (`xform`): hand-typed transform: rx=1.0172706538146484e-05, ry=-67.420000000000002, rz=-1.033108929699345e-05
- **R1** _[dead branch]_ `/Connectors/Connector_006/subnet1/transform2` (`xform`): hand-typed transform: ty=0.044783599674701691
- **R2** _[dead branch]_ `/Connectors/Connector_006/curve1` (`curve`): hand-drawn Curve SOP coords `0,-0.4,0 0,-0.3,0 0,-0.2,0 0,-0.123632,0.0239173 0,-0.0731138,0.0434279 0,-0.027065,0.0444452 0,-0.0265343,0.0271101 0,-`
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform2` (`xform`): hand-typed transform: ty=0.41938010603189468
- **R7** _[dead branch]_ `/Connectors/Connector_006/edit1` (`edit`): small literal index selection `group` = `5 8` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform3` (`xform`): hand-typed transform: ty=0.002
- **R2** _[dead branch]_ `/Connectors/Connector_006/curve2` (`curve`): hand-drawn Curve SOP coords `1,0,0 1.7,0,0 2.1,0.3,0 3,0.3,0 `
- **R7** _[dead branch]_ `/Connectors/Connector_006/polybevel6` (`polybevel::2.0`): small literal index selection `group` = `0 23` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform4` (`xform`): hand-typed transform: ty=-0.01
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform5` (`xform`): hand-typed transform: tx=1.3000000715255737
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform7` (`xform`): hand-typed transform: tx=-0.59786826372146606
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform8` (`xform`): hand-typed transform: sy=0.41499999999999998
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform10` (`xform`): hand-typed transform: ty=-0.30000001192092896
- **R7** _[dead branch]_ `/Connectors/Connector_006/polyextrude5` (`polyextrude::2.0`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R15** _[dead branch]_ `/Connectors/Connector_006/group1` (`groupcreate`): group by bounding box with typed size/centre: 0.89521336555480957 2.8999048471450806 2.0507005453109741 3.0409661531448364 -0.
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform11` (`xform`): hand-typed transform: scale=1.2
- **R15** _[dead branch]_ `/Connectors/Connector_006/group2` (`groupcreate`): group by bounding box with typed size/centre: 0.56997895240783691 2.8999048471450806 2.0507005453109741 2.215010404586792 0 0.
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform12` (`xform`): hand-typed transform: scale=0.88
- **R1** `/Connectors/Connector_006/transform13` (`xform`): hand-typed transform: tx=2.7227387428283691
- **R7** _[dead branch]_ `/Connectors/Connector_006/polyextrude9` (`polyextrude::2.0`): small literal index selection `group` = `11` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform16` (`xform`): hand-typed transform: ty=-0.03521378431469202, scale=0.29999999999999999
- **R7** `/Connectors/Connector_005/delete1` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R7** `/Connectors/Connector_005/delete2` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R1** `/Connectors/Connector_005/transform1` (`xform`): hand-typed transform: rx=1.0172706538146484e-05, ry=-67.420000000000002, rz=-1.033108929699345e-05
- **R1** `/Connectors/Connector_005/subnet1/transform2` (`xform`): hand-typed transform: ty=0.044783599674701691
- **R2** `/Connectors/Connector_005/curve1` (`curve`): hand-drawn Curve SOP coords `0,-0.4,0 0,-0.3,0 0,-0.2,0 0,-0.123632,0.0239173 0,-0.0731138,0.0434279 0,-0.027065,0.0444452 0,-0.0265343,0.0271101 0,-`
- **R1** `/Connectors/Connector_005/transform2` (`xform`): hand-typed transform: ty=0.41938010603189468
- **R7** `/Connectors/Connector_005/edit1` (`edit`): small literal index selection `group` = `5 8` (holds only while upstream topology is fixed)
- **R1** `/Connectors/Connector_005/transform3` (`xform`): hand-typed transform: ty=0.002
- **R7** `/Brackets/Bracket_001/polyextrude1` (`polyextrude::2.0`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** `/Brackets/Bracket_001/polyextrude3` (`polyextrude::2.0`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R7** `/Brackets/Bracket_002/edit1` (`edit`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** `/Brackets/Bracket_002/blast1` (`blast`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** `/Brackets/Bracket_002/polyextrude3` (`polyextrude::2.0`): small literal index selection `group` = `11 20` (holds only while upstream topology is fixed)
- **R1** `/Brackets/Bracket_002/transform1` (`xform`): hand-typed transform: tx=-0.016090776771306992
- **R9** _[dead branch]_ `/ut_pole_strap_001/box1` (`box`): `size` references `../../../../strap_lngth`, which climbs above the asset root
- **R9** _[dead branch]_ `/ut_pole_strap_001/transform5` (`xform`): `t` references `../../../../strap_lngth`, which climbs above the asset root
- **R9** _[dead branch]_ `/Connectors/Connector_006/switch1` (`switch`): `input` references `../../../../uv_layout_on`, which climbs above the asset root
- **R11** `/Lights/Streetlight_001` (`subnet`): no Output node and the display flag is on `transform2`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/Connectors/Connector_004` (`subnet`): no Output node and the display flag is on `merge1`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/Connectors/Connector_006` (`subnet`): no Output node and the display flag is on `transform13`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/Brackets/Bracket_002` (`subnet`): no Output node and the display flag is on `transform2`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (17)

- **I1** `/Lights/Streetlight_001/object_merge1` (`object_merge`): object merge from `../OUT1`
- **I1** `/Lights/Streetlight_001/object_merge2` (`object_merge`): object merge from `../OUT2`
- **R1** `/Lights/Streetlight_001/transform2` (`xform`): orientation / collapse constant: ry=-90
- **R1** `/Connectors/Connector_002/transform1` (`xform`): orientation / collapse constant: rx=90
- **R1** `/Connectors/Connector_003/transform10` (`xform`): orientation / collapse constant: ry=90
- **R1** `/Connectors/Connector_003/transform12` (`xform`): orientation / collapse constant: rx=90, rz=-90
- **R1** `/Connectors/Connector_001/transform1` (`xform`): orientation / collapse constant: rx=90
- **R1** `/Connectors/Connector_004/transform2` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** _[dead branch]_ `/Connectors/Connector_006/subnet1/transform2` (`xform`): orientation / collapse constant: ry=90
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform2` (`xform`): orientation / collapse constant: ry=90, rz=180
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform6` (`xform`): orientation / collapse constant: ry=180
- **I1** `/Connectors/Connector_006/object_merge1` (`object_merge`): object merge from `../../Connectors/Connector_004/OUT`
- **R1** _[dead branch]_ `/Connectors/Connector_006/transform16` (`xform`): orientation / collapse constant: ry=-90
- **R1** `/Connectors/Connector_005/subnet1/transform2` (`xform`): orientation / collapse constant: ry=90
- **R1** `/Connectors/Connector_005/transform2` (`xform`): orientation / collapse constant: ry=90, rz=180
- **R1** `/Connectors/Connector_005/transform4` (`xform`): orientation / collapse constant: rx=90
- **R1** `/Brackets/Bracket_002/transform3` (`xform`): orientation / collapse constant: ry=-90
