# PipesAndEnds — no-hand-edits check

Source: `C:/abtmp/mx/PipesAndEnds_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 1 |
| FAIL | H3 | 4 |
| INFO | I1 | 14 |
| REVIEW | R1 | 26 |
| REVIEW | R7 | 1 |

## FAIL (5)

- **H1** `/Assembly/uvtransform1` (`uvtransform`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/CreateEndGeo/CreateEnd_03/dissolve1` (`dissolve::2.0`): literal component list in `group` = `p1436-1437-1438-1439-1380-1381-1382-1383-1384-1385-1386-1387-1388-1389-1390-1391-1392-1393-1394-1395-1396-1397-1398-1399-1400-1401-1402-1403-1404-1405-1406-1407-1408-1409-1410-1411-1412-1413-1414-1415`
- **H3** `/CreateEndGeo/CreateEnd_03/polybevel1` (`polybevel::2.0`): literal component list in `group` = `p605-606-607-608-609-610-611-612-613-614-615-616-617-618-619-620-621-622-623-624-625-626-627-628-629-630-631-632-633-634-635-636-637-638-639-640-641-642-643-644-645-646-647-648-649-650-651-652-653-654`
- **H3** `/CreateEndGeo/CreateEnd_03/polybevel2` (`polybevel::2.0`): literal component list in `group` = `p303-302-301-300-359-358-357-356-355-354-353-352-351-350-349-348-347-346-345-344-343-342-341-340-339-338-337-336-335-334-333-332-331-330-329-328-327-326-325-324-323-322-321-320-319-318-317-316-315-314`
- **H3** `/CreateEndGeo/CreateEnd_03/group1` (`groupcreate`): literal component list in `basegroup` = `p705-760-920-921-645-1003-1002-801-585-525-465-405-1123-1286-1287-345-1357-1356-1158-285-225-165-105-45 p690-745-890-891-630-1033-1032-816-570-510-450-390-1108-1256-1257-330-1387-1386-1173-270-210-150`

## REVIEW (27)

- **R1** `/CreateEndGeo/CreateEnd_01/transform2` (`xform`): hand-typed transform: scale=1.3200000000000001
- **R1** `/CreateEndGeo/CreateEnd_01/transform3` (`xform`): hand-typed transform: tz=0.10000000000000001
- **R1** `/CreateEndGeo/CreateEnd_01/transform4` (`xform`): hand-typed transform: scale=1.1899999999999999
- **R1** `/CreateEndGeo/CreateEnd_01/transform5` (`xform`): hand-typed transform: tz=1
- **R1** `/CreateEndGeo/CreateEnd_02/transform6` (`xform`): hand-typed transform: scale=1.3200000000000001
- **R1** `/CreateEndGeo/CreateEnd_02/transform7` (`xform`): hand-typed transform: tz=0.10000000000000001
- **R1** `/CreateEndGeo/CreateEnd_02/transform8` (`xform`): hand-typed transform: scale=1.1899999999999999
- **R1** `/CreateEndGeo/CreateEnd_02/transform9` (`xform`): hand-typed transform: tz=0.10000000000000001
- **R1** `/CreateEndGeo/CreateEnd_02/transform1` (`xform`): hand-typed transform: tz=2
- **R1** `/CreateEndGeo/CreateEnd_02/transform10` (`xform`): hand-typed transform: scale=0.56000000000000005
- **R1** `/CreateEndGeo/CreateEnd_02/transform11` (`xform`): hand-typed transform: scale=1.21
- **R1** `/CreateEndGeo/CreateEnd_02/transform12` (`xform`): hand-typed transform: scale=1.3
- **R1** _[dead branch]_ `/CreateEndGeo/CreateEnd_02/transform13` (`xform`): hand-typed transform: scale=0.29999999999999999
- **R1** _[dead branch]_ `/CreateEndGeo/CreateEnd_02/transform2` (`xform`): hand-typed transform: sx=10
- **R1** _[dead branch]_ `/CreateEndGeo/transform1` (`xform`): hand-typed transform: tz=0.06369781494140625
- **R1** _[dead branch]_ `/CreateEndGeo/transform2` (`xform`): hand-typed transform: tz=0.012380979955196381, scale=0.94999999999999996
- **R1** _[dead branch]_ `/CreateEndGeo/transform3` (`xform`): hand-typed transform: scale=0.89000000000000001
- **R1** _[dead branch]_ `/CreateEndGeo/transform4` (`xform`): hand-typed transform: scale=0.90000000000000002
- **R1** _[dead branch]_ `/CreateEndGeo/transform5` (`xform`): hand-typed transform: tz=-0.039914466440677643, scale=0.90000000000000002
- **R1** `/CreateEndGeo/CreateEnd_03/bev_ctr_line` (`xform`): hand-typed transform: tz=0.0077411483973264666, scale=1.0900000000000001
- **R1** `/CreateEndGeo/CreateEnd_03/end_bev` (`xform`): hand-typed transform: tz=-0.010436341166496277, scale=1.0600000000000001
- **R1** `/CreateEndGeo/CreateEnd_03/transform10` (`xform`): hand-typed transform: tz=-0.12468705512583256
- **R1** `/CreateEndGeo/CreateEnd_03/transform11` (`xform`): hand-typed transform: tz=-0.016373284161090851, scale=1.1000000000000001
- **R1** `/CreateEndGeo/CreateEnd_03/transform12` (`xform`): hand-typed transform: tz=0.020060604870319354, scale=1.1000000000000001
- **R1** `/CreateEndGeo/CreateEnd_03/transform13` (`xform`): hand-typed transform: scale=1.3400000000000001
- **R7** `/CreateEndGeo/CreateEnd_03/delete1` (`delete`): small literal index selection `group` = `1` (holds only while upstream topology is fixed)
- **R1** `/CreateEndGeo/CreateEnd_03/transform2` (`xform`): hand-typed transform: scale=0.96499999999999997

## INFO (14)

- **I1** _[dead branch]_ `/Assembly/object_merge_curve_in` (`object_merge`): object merge from `../../../../curve1`
- **I1** `/Assembly/object_merge1` (`object_merge`): object merge from `../../CreateEndGeo/CIRCLE_MAIN`
- **I1** `/Assembly/EndGeoIn` (`object_merge`): object merge from `../../CreateEndGeo/END_OUT_MAIN`
- **I1** `/Assembly/object_merge3` (`object_merge`): object merge from `../../CURVE_IN`
- **I1** `/CreateEndGeo/object_merge3` (`object_merge`): object merge from `../END_01`
- **I1** `/CreateEndGeo/object_merge5` (`object_merge`): object merge from `../END_02`
- **I1** `/CreateEndGeo/CreateEnd_01/CIRCLE_IN1` (`object_merge`): object merge from `../../CIRCLE_MAIN`
- **I1** `/CreateEndGeo/CreateEnd_02/object_merge1` (`object_merge`): object merge from `../st_01`
- **I1** `/CreateEndGeo/CreateEnd_02/object_merge4` (`object_merge`): object merge from `../../CIRCLE_MAIN`
- **I1** `/CreateEndGeo/CreateEnd_02/CIRCLE_IN` (`object_merge`): object merge from `../../CIRCLE_MAIN`
- **I1** _[dead branch]_ `/CreateEndGeo/CreateEnd_02/object_merge5` (`object_merge`): object merge from `../st_01`
- **I1** `/CreateEndGeo/CreateEnd_03/circle_in` (`object_merge`): object merge from `../../CIRCLE_MAIN`
- **I1** `/CreateEndGeo/CreateEnd_03/object_merge1` (`object_merge`): object merge from `../BOLT_CURVE_OUT`
- **I1** `/CreateEndGeo/object_merge6` (`object_merge`): object merge from `../END_03`
