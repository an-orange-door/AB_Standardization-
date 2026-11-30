# LowWalls — no-hand-edits check

Source: `C:/abtmp/mx/LowWalls_1.1` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 2 |
| FAIL | H3 | 3 |
| INFO | I1 | 8 |
| INFO | R1 | 5 |
| REVIEW | R1 | 4 |
| REVIEW | R15 | 1 |
| REVIEW | R2 | 1 |
| REVIEW | R3 | 1 |
| REVIEW | R7 | 9 |

## FAIL (5)

- **H3** _[dead branch]_ `/CreatePosts/CreatePost_002/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `27-28`
- **H3** _[dead branch]_ `/CreatePosts/CreatePost_002/polyextrude2` (`polyextrude::2.0`): literal component list in `group` = `66 68-82 85-98 101-102`
- **H1** `/CreateWall_001/edit1` (`edit`): hand-edit node type
- **H1** `/CreateWall_001/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateWall_002/blast1` (`blast`): literal component list in `group` = `15-17`

## REVIEW (16)

- **R1** _[dead branch]_ `/CreatePosts/CreatePost_002/transform1` (`xform`): hand-typed transform: sx=0.30930339170179316
- **R1** _[dead branch]_ `/CreateGate/transform2` (`xform`): hand-typed transform: ty=3
- **R1** _[dead branch]_ `/CreateGate/transform3` (`xform`): hand-typed transform: ty=0.2
- **R3** `/CreateWall_001/box2` (`box`): family `size` part-expression, part-literal: size[1]=2, size[2]=0.4
- **R7** `/CreateWall_001/sideExt` (`groupcreate`): small literal index selection `basegroup` = `9 7` (holds only while upstream topology is fixed)
- **R7** `/CreateWall_001/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateWall_002/copytopoints1` (`copytopoints::2.0`): small literal index selection `targetgroup` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateWall_002/transform1` (`xform`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateWall_002/copytopoints2` (`copytopoints::2.0`): small literal index selection `targetgroup` = `2` (holds only while upstream topology is fixed)
- **R1** `/CreateWall_002/transform3` (`xform`): hand-typed transform: ty=2
- **R2** `/CreateWall_002/curve1` (`curve`): hand-drawn Curve SOP coords `0,1.09728,0 -0.1524,1.09728,0 -0.18288,1.0668,0 -0.27432,1.0668,0 -0.27432,1.03632,0 -0.33528,1.03632,0 -0.33528,1.00584`
- **R15** `/CreateWall_002/mid_point` (`groupcreate`): group by bounding box with typed size/centre: 0.060394078493118286 1 1 -0.00028295814990997314 0 0
- **R7** `/CreateWall_002/delete5` (`delete`): small literal index selection `group` = `0 1` (holds only while upstream topology is fixed)
- **R7** `/CreateWall_002/delete6` (`delete`): small literal index selection `group` = `0` (holds only while upstream topology is fixed)
- **R7** `/CreateWall_002/delete7` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R7** `/CreateWall_002/polyfill2` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)

## INFO (13)

- **I1** `/CreatePosts/CreatePost_001/object_merge1` (`object_merge`): object merge from `../../PostBaseOut`
- **I1** _[dead branch]_ `/CreatePosts/CreatePost_002/object_merge1` (`object_merge`): object merge from `../../PostBaseOut`
- **I1** `/CreatePosts/PostIn_001` (`object_merge`): object merge from `../PostOut_001`
- **I1** _[dead branch]_ `/CreatePosts/PostIn_002` (`object_merge`): object merge from `../PostOut_002`
- **R1** _[dead branch]_ `/CreateGate/transform4` (`xform`): orientation / collapse constant: ry=180
- **R1** _[dead branch]_ `/CreateGate/transform7` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **I1** `/object_merge1` (`object_merge`): object merge from `../CreateWall_001/OUT_WALL`
- **I1** `/object_merge3` (`object_merge`): object merge from `../CreatePosts/PostBaseOut`
- **I1** `/object_merge4` (`object_merge`): object merge from `../PostsOut`
- **R1** `/CreateWall_002/transform5` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** `/CreateWall_002/transform6` (`xform`): orientation / collapse constant: sy=0 (collapse/flatten)
- **R1** `/CreateWall_002/transform7` (`xform`): orientation / collapse constant: ry=-90
- **I1** `/object_merge5` (`object_merge`): object merge from `../CreateWall_002/OUT_WALL`
