# ElectronicComponentGenerator — no-hand-edits check

Source: `C:/abtmp/mx/ElectronicComponentGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 5 |
| FAIL | H2 | 1 |
| FAIL | H3 | 3 |
| INFO | I1 | 1 |
| INFO | I2 | 1 |
| INFO | R1 | 3 |
| REVIEW | R1 | 42 |
| REVIEW | R2 | 1 |
| REVIEW | R3 | 4 |
| REVIEW | R7 | 7 |

## FAIL (9)

- **H3** `/CreateKnobs/CreateKnob_01/Seam1` (`groupcreate`): literal component list in `basegroup` = `p78-77-76-75-74-73-72-71-70-69-68-67-66-65-64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-47-46-45-44-87-86-85-84-83-82-81-80-79-78 p76-32-780-1483-1420-717-692-1395-1332-629-604-1307-1244-541-516`
- **H1** `/CreateKnobs/CreateKnob_03/curve1` (`curve::2.0`): hand-drawn Curve SOP: point positions are stored in the node (savedstashgeo)
- **H2** `/CreateKnobs/CreateKnob_03/curve1` (`curve::2.0`): saved data files: curve1.data
- **H3** `/CreateKnobs/CreateKnob_04/polybevel23` (`polybevel::3.0`): literal component list in `group` = `p44-45-46-47-48-49-50-51-52-53-54-55-56-57-58-59-60-61-62-63-64-65-66-67-68-69-70-71-72-73-74-75-76-77-78-79-80-81-82-83-84-85-86-87-44`
- **H3** `/CreateKnobs/CreateKnob_06/polybevel20` (`polybevel::3.0`): literal component list in `group` = `p2-3`
- **H1** `/CreateDials/Dial_01/edit1` (`edit`): hand-edit node type
- **H1** `/CreateDials/Dial_01/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/CreateDials/Dial_01/curve1` (`curve::2.0`): hand-drawn Curve SOP: point positions are stored in the node (savedstashgeo)
- **H1** `/CreateToggles/Toggle_01/curve2` (`curve::2.0`): hand-drawn Curve SOP: point positions are stored in the node (savedstashgeo)

## REVIEW (54)

- **R3** `/CreateKnobs/CreateKnob_01/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R1** `/CreateKnobs/CreateKnob_02/transform1` (`xform`): hand-typed transform: tz=0.04999999701976776
- **R1** `/CreateKnobs/CreateKnob_02/transform2` (`xform`): hand-typed transform: tz=0.04999999701976776, scale=0.49
- **R1** `/CreateKnobs/CreateKnob_02/transform3` (`xform`): hand-typed transform: tz=0.06932009756565094, scale=0.49
- **R1** `/CreateKnobs/CreateKnob_02/transform4` (`xform`): hand-typed transform: tx=-0.4
- **R1** `/CreateKnobs/CreateKnob_02/transform5` (`xform`): hand-typed transform: tz=0.04999999701976776, scale=0.3
- **R1** `/CreateKnobs/CreateKnob_02/transform6` (`xform`): hand-typed transform: tz=0.04033994674682617
- **R1** `/CreateKnobs/CreateKnob_02/transform7` (`xform`): hand-typed transform: tz=0.346516951918602
- **R1** `/CreateKnobs/CreateKnob_02/transform9` (`xform`): hand-typed transform: scale=1.29
- **R1** `/CreateKnobs/CreateKnob_02/transform10` (`xform`): hand-typed transform: tz=0.2
- **R1** `/CreateKnobs/CreateKnob_02/transform11` (`xform`): hand-typed transform: scale=0.9
- **R1** `/CreateKnobs/CreateKnob_02/transform12` (`xform`): hand-typed transform: tz=0.08014631271362305, scale=0.9
- **R1** `/CreateKnobs/CreateKnob_02/transform13` (`xform`): hand-typed transform: tz=0.0276108980178833
- **R7** `/CreateKnobs/CreateKnob_02/delete1` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateKnobs/CreateKnob_02/delete2` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R3** `/CreateKnobs/CreateKnob_02/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R3** `/CreateKnobs/CreateKnob_02/divide2` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R3** `/CreateKnobs/CreateKnob_02/divide3` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R1** `/CreateKnobs/CreateKnob_02/transform14` (`xform`): hand-typed transform: scale=0.1
- **R7** `/CreateKnobs/CreateKnob_03/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R1** `/CreateKnobs/CreateKnob_03/transform2` (`xform`): hand-typed transform: ty=0.08474832028150558
- **R1** `/CreateKnobs/CreateKnob_03/transform3` (`xform`): hand-typed transform: scale=0.2
- **R1** `/CreateKnobs/CreateKnob_04/transform51` (`xform`): hand-typed transform: tz=0.14969484508037567
- **R1** `/CreateKnobs/CreateKnob_04/transform52` (`xform`): hand-typed transform: tz=-0.015, scale=0.72
- **R1** `/CreateKnobs/CreateKnob_04/transform53` (`xform`): hand-typed transform: tz=-0.015
- **R7** `/CreateKnobs/CreateKnob_04/polyfill3` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateKnobs/CreateKnob_05/polyfill3` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateKnobs/CreateKnob_06/polyfill3` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R2** `/CreateSmallMetalHandle/add1` (`add`): family `pt` part-expression, part-literal: pt0[0]=0.05, pt1[2]=0.05
- **R7** `/CreateDials/Dial_01/edit1` (`edit`): small literal index selection `group` = `34` (holds only while upstream topology is fixed)
- **R1** `/CreateDials/Dial_01/transform1` (`xform`): hand-typed transform: scale=0.96
- **R1** `/CreateDials/Dial_01/transform2` (`xform`): hand-typed transform: tz=0.04
- **R1** `/CreateDials/Dial_01/transform3` (`xform`): hand-typed transform: scale=1.04
- **R1** `/CreateDials/Dial_01/transform4` (`xform`): hand-typed transform: tz=-0.00037653952836990377, scale=0.98
- **R1** `/CreateDials/Dial_01/transform5` (`xform`): hand-typed transform: tz=-0.025932440757751467, scale=0.98
- **R1** `/CreateDials/Dial_01/transform6` (`xform`): hand-typed transform: tz=-0.03999999538064003, scale=1.02
- **R1** `/CreateDials/Dial_01/transform8` (`xform`): hand-typed transform: scale=1.2
- **R1** `/CreateDials/Dial_01/transform9` (`xform`): hand-typed transform: tz=0.05, scale=1.01
- **R1** `/CreateDials/Dial_01/transform10` (`xform`): hand-typed transform: tz=-0.05, scale=1.02
- **R1** `/CreateDials/Dial_01/transform11` (`xform`): hand-typed transform: tz=0.008
- **R1** `/CreateDials/Dial_01/transform12` (`xform`): hand-typed transform: tz=-0.03, scale=0.98
- **R1** `/CreateDials/Dial_01/transform13` (`xform`): hand-typed transform: tz=-0.03999999910593033, scale=0.98
- **R1** `/CreateDials/Dial_01/transform14` (`xform`): hand-typed transform: tz=-0.10799999441951513
- **R1** `/CreateDials/Dial_01/transform15` (`xform`): hand-typed transform: rz=30
- **R1** `/CreateDials/Dial_01/transform18` (`xform`): hand-typed transform: scale=0.3
- **R1** `/CreateDials/Dial_01/transform20` (`xform`): hand-typed transform: py=-0.26
- **R1** `/CreateInputs/transform17` (`xform`): hand-typed transform: tz=0.03506512544117868
- **R1** `/CreateInputs/transform18` (`xform`): hand-typed transform: scale=1.186
- **R1** `/CreateInputs/transform19` (`xform`): hand-typed transform: tz=-0.0008569695055484772
- **R1** `/CreateInputs/transform20` (`xform`): hand-typed transform: tz=-0.001, scale=1.4
- **R1** `/CreateInputs/transform21` (`xform`): hand-typed transform: tz=-0.0009037330746650696
- **R1** `/CreateInputs/transform22` (`xform`): hand-typed transform: tz=-0.001179758459329605
- **R1** `/CreateInputs/transform24` (`xform`): hand-typed transform: scale=1.51
- **R1** `/CreatePowerLights/transform1` (`xform`): hand-typed transform: scale=0.1

## INFO (5)

- **R1** `/CreateKnobs/CreateKnob_02/transform13` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/CreateKnobs/CreateKnob_04/transform53` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/CreateToggles/Toggle_01/transform4` (`xform`): orientation / collapse constant: rx=90
- **I1** `/CreateInputs/object_merge1` (`object_merge`): object merge from `../MasterCurveOut`
- **I2** `(interface)` (`DialogScript`): 2 interface parm(s) no node references: DialStyle, SwitchToggleChoice
