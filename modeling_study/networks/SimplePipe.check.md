# SimplePipe — no-hand-edits check

Source: `C:/abtmp/mx/SimplePipe_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H4 | 5 |
| INFO | R1 | 3 |
| REVIEW | R1 | 1 |

## FAIL (5)

- **H4** `/delete1` (`delete`): Delete by Pattern with literal numbers `1`
- **H4** `/delete2` (`delete`): Delete by Pattern with literal numbers `1`
- **H4** _[dead branch]_ `/delete5` (`delete`): Delete by Pattern with literal numbers `1`
- **H4** `/delete6` (`delete`): Delete by Pattern with literal numbers `1`
- **H4** `/delete7` (`delete`): Delete by Pattern with literal numbers `1`

## REVIEW (1)

- **R1** `/transform1` (`xform`): hand-typed transform: rz=45

## INFO (3)

- **R1** `/xform2` (`xform`): orientation / collapse constant: rx=-90, rz=-90
- **R1** `/xform5` (`xform`): orientation / collapse constant: ry=-90
- **R1** `/xform6` (`xform`): orientation / collapse constant: ry=180
