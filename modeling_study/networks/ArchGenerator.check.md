# ArchGenerator — no-hand-edits check

Source: `C:/abtmp/mx/ArchGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 9 |
| INFO | I2 | 1 |
| INFO | R1 | 2 |
| REVIEW | R1 | 3 |
| REVIEW | R2 | 1 |
| REVIEW | R3 | 1 |
| REVIEW | R7 | 2 |

## REVIEW (7)

- **R1** `/transform1` (`xform`): hand-typed transform: scale=0.614
- **R2** `/add1` (`add`): family `pt` part-expression, part-literal: pt0[1]=4.4, pt2[0]=-2, pt2[1]=1, pt3[0]=-2
- **R7** `/attribcopy_A` (`attribcopy`): small literal index selection `srcgroup` = `0` (holds only while upstream topology is fixed)
- **R7** `/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R3** `/divide1` (`divide`): family `size` part-expression, part-literal: size[0]=1
- **R1** `/transform4` (`xform`): hand-typed transform: tx=-5
- **R1** `/transform5` (`xform`): hand-typed transform: ty=1

## INFO (12)

- **R1** `/transform1` (`xform`): orientation / collapse constant: ry=180
- **I1** `/object_merge1` (`object_merge`): object merge from `../SweepCurveOut`
- **R1** `/transform4` (`xform`): orientation / collapse constant: sx=0 (collapse/flatten)
- **I1** `/object_merge2` (`object_merge`): object merge from `../ARC_CURVE`
- **I1** _[dead branch]_ `/DoorPlaneIn1` (`object_merge`): object merge from `../DoorPlaneOut`
- **I1** `/DoorPlaneIn2` (`object_merge`): object merge from `../DoorPlaneOut`
- **I1** `/DoorIn1` (`object_merge`): object merge from `../DoorOut`
- **I1** `/WallIn1` (`object_merge`): object merge from `../WallOut`
- **I1** `/ArchIn1` (`object_merge`): object merge from `../ArchOut`
- **I1** `/SweepIn1` (`object_merge`): object merge from `../SweepOut`
- **I1** `/SweepIn2` (`object_merge`): object merge from `../SweepOut`
- **I2** `(interface)` (`DialogScript`): 2 interface parm(s) no node references: MaterialStyle, AddDetailedDoor
