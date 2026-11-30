# CrystalGenerator — no-hand-edits check

Source: `C:/abtmp/mx/CrystalGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 22 |
| FAIL | H3 | 5 |
| FAIL | H5 | 2 |
| INFO | I1 | 2 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 4 |
| REVIEW | R3 | 2 |
| REVIEW | R7 | 10 |

## FAIL (29)

- **H3** _[dead branch]_ `/subnet11/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `p0-1-2-3-4-5-0`
- **H1** _[dead branch]_ `/subnet11/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/subnet11/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** _[dead branch]_ `/subnet11/edit2` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/subnet11/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/subnet11/edit2` (`edit`): literal component list in `group` = `9 16-17`
- **H1** _[dead branch]_ `/subnet11/edit3` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/subnet11/edit3` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** _[dead branch]_ `/subnet11/polysplit1` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/subnet11/edit4` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/subnet11/edit4` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** _[dead branch]_ `/subnet11/polyextrude2` (`polyextrude::2.0`): literal component list in `group` = `p5-4`
- **H1** _[dead branch]_ `/subnet11/edit5` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/subnet11/edit5` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** _[dead branch]_ `/subnet11/polysplit2` (`polysplit::2.0`): hand-edit node type
- **H1** _[dead branch]_ `/subnet11/edit6` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/subnet11/edit6` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** _[dead branch]_ `/subnet11/polysplit3` (`polysplit::2.0`): hand-edit node type
- **H3** _[dead branch]_ `/subnet11/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `p25-4`
- **H1** _[dead branch]_ `/subnet11/edit7` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/subnet11/edit7` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** _[dead branch]_ `/subnet11/polysplit4` (`polysplit::2.0`): hand-edit node type
- **H3** _[dead branch]_ `/subnet11/polyextrude4` (`polyextrude::2.0`): literal component list in `group` = `p28-27`
- **H1** _[dead branch]_ `/subnet11/edit8` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/subnet11/edit8` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** _[dead branch]_ `/edit1` (`edit`): hand-edit node type
- **H1** _[dead branch]_ `/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H5** _[dead branch]_ `/sop_calculate_occlusion1` (`labs::calculate_occlusion::2.0`): non-AB namespaced type (labs)
- **H5** _[dead branch]_ `/measure_curvature1` (`labs::measure_curvature::3.0`): non-AB namespaced type (labs)

## REVIEW (16)

- **R3** _[dead branch]_ `/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R1** _[dead branch]_ `/transform4` (`xform`): hand-typed transform: scale=100
- **R7** _[dead branch]_ `/subnet11/polybevel1` (`polybevel::3.0`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/subnet11/edit1` (`edit`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/subnet11/polybevel2` (`polybevel::3.0`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/subnet11/edit3` (`edit`): small literal index selection `group` = `4` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/subnet11/edit4` (`edit`): small literal index selection `group` = `21 24` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/subnet11/edit5` (`edit`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/subnet11/edit6` (`edit`): small literal index selection `group` = `5` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/subnet11/edit7` (`edit`): small literal index selection `group` = `6 25` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/subnet11/edit8` (`edit`): small literal index selection `group` = `6 25` (holds only while upstream topology is fixed)
- **R7** _[dead branch]_ `/edit1` (`edit`): small literal index selection `group` = `605` (holds only while upstream topology is fixed)
- **R1** _[dead branch]_ `/transform1` (`xform`): hand-typed transform: ty=1.0609533786773682, scale=0.67
- **R1** `/transform5` (`xform`): hand-typed transform: sx=3, sz=1.4
- **R3** _[dead branch]_ `/divide7` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R1** `/transform10` (`xform`): hand-typed transform: scale=100

## INFO (4)

- **I1** _[dead branch]_ `/object_merge1` (`object_merge`): object merge from `../OUT_TO_BOOL`
- **I1** _[dead branch]_ `/object_merge2` (`object_merge`): object merge from `../ScatterPointsOut`
- **R1** _[dead branch]_ `/transform9` (`xform`): orientation / collapse constant: rx=90
- **I2** `(interface)` (`DialogScript`): 12 interface parm(s) no node references: NumofCrystals, freq, offset, amp, rough, maxoctave, flow, flowrate, advect, scale_min, scale_max, filePath
