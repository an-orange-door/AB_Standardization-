# HandrailGenerator — no-hand-edits check

Source: `C:/abtmp/mx/HandrailGenerator_3.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 4 |
| FAIL | H4 | 3 |
| INFO | I1 | 5 |
| INFO | R1 | 2 |
| REVIEW | R1 | 1 |
| REVIEW | R7 | 2 |

## FAIL (7)

- **H4** `/delete4` (`delete`): Delete by Pattern with literal numbers `0`
- **H4** `/delete5` (`delete`): Delete by Pattern with literal numbers `0`
- **H4** `/delete1` (`delete`): Delete by Pattern with literal numbers `0`
- **H1** `/uvtransform2` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/uvtransform3` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/uvtransform4` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/uvtransform5` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (3)

- **R1** `/xform8` (`xform`): hand-typed transform: scale=0.70999999999999996
- **R7** `/delete8` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)

## INFO (7)

- **R1** `/xform15` (`xform`): orientation constant: rz=180
- **I1** `/object_line_02` (`object_merge`): object merge from `../HEIGHT_LINE_OUT`
- **I1** `/object_merge2` (`object_merge`): object merge from `../HEIGHT_LINE_OUT`
- **I1** `/object_circle_main1` (`object_merge`): object merge from `../MAIN_RAD_OUT`
- **I1** `/object_merge7` (`object_merge`): object merge from `../MAIN_LINE_OUT`
- **R1** `/xform1` (`xform`): orientation constant: rx=90, rz=90
- **I1** `/object_merge8` (`object_merge`): object merge from `../MAIN_LINE_OUT`
