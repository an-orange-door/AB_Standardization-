# LadderGenerator — no-hand-edits check

Source: `C:/abtmp/mx/LadderGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 1 |
| INFO | R1 | 2 |
| REVIEW | R3 | 2 |
| REVIEW | R7 | 1 |

## REVIEW (3)

- **R7** `/Ladder_01/polybevel1` (`polybevel::2.0`): small literal index selection `group` = `1 2` (holds only while upstream topology is fixed)
- **R3** `/Ladder_02/box1` (`box`): family `size` part-expression, part-literal: size[1]=0.20000000000000001, size[2]=0.10000000000000001
- **R3** `/Ladder_02/box2` (`box`): family `size` part-expression, part-literal: size[0]=0.10000000000000001, size[2]=0.20000000000000001

## INFO (3)

- **R1** `/Ladder_02/transform1` (`xform`): orientation / collapse constant: ry=90
- **I1** `/Ladder_02/object_merge1` (`object_merge`): object merge from `../LadderOut`
- **R1** `/Ladder_02/transform9` (`xform`): orientation / collapse constant: ry=180
