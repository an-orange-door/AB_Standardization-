# BusStopGenerator — no-hand-edits check

Source: `C:/abtmp/mx/BusStopGenerator_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 1 |
| REVIEW | R1 | 3 |
| REVIEW | R3 | 2 |
| REVIEW | R7 | 5 |

## REVIEW (10)

- **R7** `/CreateBusStop/copytopoints1` (`copytopoints::2.0`): small literal index selection `targetgroup` = `0 1` (holds only while upstream topology is fixed)
- **R3** `/CreateBusStop/box1` (`box`): family `size` part-expression, part-literal: size[0]=0.2, size[1]=0.2
- **R7** `/CreateBusStop/copytopoints2` (`copytopoints::2.0`): small literal index selection `targetgroup` = `2 3` (holds only while upstream topology is fixed)
- **R3** `/CreateBusStop/box2` (`box`): family `size` part-expression, part-literal: size[0]=0.2, size[1]=0.1
- **R7** `/CreateBusStop/create_details/create_bench/delete9` (`delete`): small literal index selection `group` = `2` (holds only while upstream topology is fixed)
- **R7** `/CreateBusStop/create_details/create_bench/transform1` (`xform`): small literal index selection `group` = `4` (holds only while upstream topology is fixed)
- **R7** `/CreateBusStop/create_details/create_bench/create_top/delete1` (`delete`): small literal index selection `group` = `3` (holds only while upstream topology is fixed)
- **R1** `/CreateBusStop/create_details/create_bench/create_top/transform2` (`xform`): hand-typed transform: ty=0.1, sz=0.1
- **R1** `/CreateBusStop/create_details/sign_attatch_pt/transform1` (`xform`): hand-typed transform: scale=0
- **R1** `/CreateBusStop/transform4` (`xform`): hand-typed transform: ty=0.5948495864868164

## INFO (1)

- **I1** `/CreateBusStop/object_merge1` (`object_merge`): object merge from `chsop("../../objpath1")`
