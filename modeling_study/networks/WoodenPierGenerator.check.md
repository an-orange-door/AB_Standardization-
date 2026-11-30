# WoodenPierGenerator — no-hand-edits check

Source: `C:/abtmp/mx/WoodenPierGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 2 |
| REVIEW | R1 | 5 |
| REVIEW | R7 | 2 |

## FAIL (2)

- **H1** `/edit1` (`edit`): hand-edit node type
- **H1** `/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (7)

- **R7** `/blast2` (`blast`): small literal index selection `group` = `65` (holds only while upstream topology is fixed)
- **R7** `/edit1` (`edit`): small literal index selection `group` = `64` (holds only while upstream topology is fixed)
- **R1** `/transform7` (`xform`): hand-typed transform: ty=-2.1000000000000001
- **R1** `/copy1` (`copyxform`): hand-typed transform: tx=14.281000000000001
- **R1** `/copy2` (`copyxform`): hand-typed transform: tz=-6.0999999999999996
- **R1** `/transform10` (`xform`): hand-typed transform: tx=3.5499577522277828, ty=-0.19751602411270142, tz=9.8886489868164062, ry=89.891152779274776, px=0.084148536794383944, py=0.1999999582767486, pz=-1.0000000171591026
- **R1** `/transform1` (`xform`): hand-typed transform: tx=-0.61817902326583862, tz=72.986961364746094
