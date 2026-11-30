# BarbwireGenerator — no-hand-edits check

Source: `C:/abtmp/mx/BarbwireGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 4 |
| FAIL | H3 | 1 |
| FAIL | H5 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 3 |
| REVIEW | R2 | 1 |
| REVIEW | R7 | 3 |

## FAIL (6)

- **H1** `/edit1` (`edit`): hand-edit node type
- **H1** `/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/edit2` (`edit`): hand-edit node type
- **H1** `/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/edit2` (`edit`): literal component list in `group` = `240-249`
- **H5** `/spiral2` (`labs::spiral::1.1`): non-AB namespaced type (labs)

## REVIEW (7)

- **R1** `/xform3` (`xform`): hand-typed transform: scale=0.0299999993
- **R2** `/curve1` (`curve`): hand-drawn Curve SOP coords `-0.115738,-0.0274909,0 -0.0822287,0.00227735,0 -0.0519724,0.0234242,0 -0.036519,0.0313949,0 -0.00658805,0.0333469,0 0.03`
- **R1** `/xform4` (`xform`): hand-typed transform: scale=0.019999999599999999
- **R7** `/edit1` (`edit`): small literal index selection `group` = `10` (holds only while upstream topology is fixed)
- **R1** `/xform8` (`xform`): hand-typed transform: scale=1.7899999600000001
- **R7** `/transform1` (`xform`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** `/transform2` (`xform`): small literal index selection `group` = `4` (holds only while upstream topology is fixed)

## INFO (1)

- **R1** `/transform4` (`xform`): orientation / collapse constant: rx=90
