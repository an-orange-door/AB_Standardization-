# MailBoxGenerator — no-hand-edits check

Source: `C:/abtmp/mx/MailBoxGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 3 |
| INFO | I2 | 1 |
| INFO | R1 | 3 |
| REVIEW | R1 | 6 |
| REVIEW | R10 | 1 |
| REVIEW | R7 | 4 |

## REVIEW (11)

- **R7** `/mail_box/transform3` (`xform`): small literal index selection `group` = `7 6` (holds only while upstream topology is fixed)
- **R1** `/mail_box/transform3` (`xform`): hand-typed transform: ty=0.3
- **R7** `/mail_box/polyextrude1` (`polyextrude::2.0`): small literal index selection `group` = `20` (holds only while upstream topology is fixed)
- **R7** `/mail_box/create_graphics/polybevel1` (`polybevel::3.0`): small literal index selection `group` = `2 3` (holds only while upstream topology is fixed)
- **R10** `/mail_box/create_graphics/polybevel1` (`polybevel::3.0`): fused literal in `offset`: `ch("../grid1/sizex")0000000000000003`
- **R1** `/mail_box/create_graphics/transform4` (`xform`): hand-typed transform: rz=45
- **R1** `/mail_box/create_graphics/transform5` (`xform`): hand-typed transform: tx=0.45759744942188263
- **R1** `/mail_box/create_graphics/transform6` (`xform`): hand-typed transform: scale=0.5
- **R7** `/mail_box/create_legs/delete2` (`delete`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R1** `/mail_box/create_legs/transform4` (`xform`): hand-typed transform: sx=1.5
- **R1** `/mail_box/create_legs/transform5` (`xform`): hand-typed transform: sx=1.5

## INFO (7)

- **R1** `/mail_box/subnet2/transform4` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/mail_box/subnet2/transform5` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **R1** `/mail_box/subnet2/transform6` (`xform`): orientation / collapse constant: scale=0 (collapse/flatten)
- **I1** `/mail_box/subnet2/object_merge1` (`object_merge`): object merge from `../../MBOX_BASE_OUT`
- **I1** `/mail_box/create_legs/object_merge1` (`object_merge`): object merge from `../../MBOX_BASE_OUT`
- **I1** `/mail_box/object_merge1` (`object_merge`): object merge from `../MBOX_BASE_OUT`
- **I2** `(interface)` (`DialogScript`): 1 interface parm(s) no node references: tool_mode_on
