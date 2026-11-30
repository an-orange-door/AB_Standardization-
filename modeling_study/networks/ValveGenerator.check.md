# ValveGenerator — no-hand-edits check

Source: `C:/abtmp/mx/ValveGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 6 |
| FAIL | H3 | 10 |
| INFO | I1 | 1 |
| REVIEW | R1 | 2 |
| REVIEW | R7 | 1 |

## FAIL (16)

- **H1** `/CreateWallValves/WallValve_001/subnet1/edit1` (`edit`): hand-edit node type
- **H1** `/CreateWallValves/WallValve_001/subnet1/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateWallValves/WallValve_001/subnet1/blast1` (`blast`): literal component list in `group` = `146-150 248-251`
- **H1** `/CreateWallValves/WallValve_001/subnet1/edit2` (`edit`): hand-edit node type
- **H1** `/CreateWallValves/WallValve_001/subnet1/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateWallValves/WallValve_001/subnet1/edit2` (`edit`): literal component list in `group` = `p192-191 p193-192 p194-193 p195-194 p196-195 p197-196 p198-197 p199-198 p200-199 p201-200 p202-201 p203-202 p204-203 p205-204 p206-205 p207-206 p208-207 p209-208 p210-209 p211-210 p212-211 p213-212 p1`
- **H3** `/CreateWallValves/WallValve_001/subnet1/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `p192-191 p193-192 p194-193 p195-194 p196-195 p197-196 p198-197 p199-198 p200-199 p201-200 p202-201 p203-202 p204-203 p205-204 p206-205 p207-206 p208-207 p209-208 p210-209 p211-210 p212-211 p213-212 p1`
- **H3** `/CreateWallValves/WallValve_001/subnet1/polyextrude4` (`polyextrude::2.0`): literal component list in `group` = `243e2 244e2 245e2 246e2 247e2 248e2 249e2 250e2 251e2 252e2 253e2 254e2 255e2 256e2 257e2 258e2 259e2 260e2 261e2 262e2 263e2 264e2 265e2 266e2`
- **H3** `/CreateWallValves/WallValve_001/subnet1/polyextrude5` (`polyextrude::2.0`): literal component list in `group` = `267e2 268e2 269e2 270e2 271e2 272e2 273e2 274e2 275e2 276e2 277e2 278e2 279e2 280e2 281e2 282e2 283e2 284e2 285e2 286e2 287e2 288e2 289e2 290e2`
- **H1** `/CreateWallValves/WallValve_001/subnet1/edit3` (`edit`): hand-edit node type
- **H1** `/CreateWallValves/WallValve_001/subnet1/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateWallValves/WallValve_001/subnet1/edit3` (`edit`): literal component list in `group` = `p338-339-340-341-342-343-344-345-346-347-348-349-350-351-352-353-354-355-356-357-334-335-336-337-338`
- **H3** `/CreateWallValves/WallValve_001/subnet1/polyextrude6` (`polyextrude::2.0`): literal component list in `group` = `p338-339-340-341-342-343-344-345-346-347-348-349-350-351-352-353-354-355-356-357-334-335-336-337-338`
- **H3** `/CreateWallValves/WallValve_001/subnet1/polyextrude7` (`polyextrude::2.0`): literal component list in `group` = `0 73 170`
- **H3** `/CreateWallValves/WallValve_001/subnet1/polyextrude8` (`polyextrude::2.0`): literal component list in `group` = `336-338`
- **H3** `/CreateWallValves/WallValve_001/subnet1/polybevel1` (`polybevel::2.0`): literal component list in `group` = `p290-291-292-293-294-295-296-297-298-299-300-301-302-303-304-305-306-307-308-309-286-287-288-289-290`

## REVIEW (3)

- **R7** `/CreateWallValves/WallValve_001/subnet1/polyextrude1` (`polyextrude::2.0`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/CreateWallValves/WallValve_001/subnet1/transform2` (`xform`): hand-typed transform: ry=60, pz=-0.15
- **R1** `/CreateWallValves/WallValve_001/subnet1/transform3` (`xform`): hand-typed transform: ry=-60, pz=-0.15

## INFO (1)

- **I1** `/object_merge1` (`object_merge`): object merge from `../WallValves`
