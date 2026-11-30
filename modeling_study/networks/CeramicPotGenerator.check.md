# CeramicPotGenerator — no-hand-edits check

Source: `C:/abtmp/mx/CeramicPotGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 6 |
| FAIL | H2 | 1 |
| FAIL | H3 | 12 |
| REVIEW | R1 | 3 |
| REVIEW | R2 | 1 |

## FAIL (19)

- **H2** `/curve1` (`curve`): saved data files: curve1.data
- **H3** `/group1` (`groupcreate`): literal component list in `basegroup` = `p566-526 p86-126-166-206-246-286-326-366-406-446-486-526 p566-606-646-686-726-766-806-846-886-926-966-1006-1046-1086-1126-1166-1206-1246-1286-1326-1366-1406-1446-1486-1526-1566-1606 p103-104-105-106-1`
- **H1** `/edit2` (`edit`): hand-edit node type
- **H1** `/edit2` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H1** `/edit4` (`edit`): hand-edit node type
- **H1** `/edit4` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/group2` (`groupcreate`): literal component list in `basegroup` = `p566-526 p86-126-166-206-246-286-326-366-406-446-486-526 p566-606-646-686-726-766-806-846-886-926-966-1006-1046-1086-1126-1166-1206-1246-1286-1326-1366-1406-1446-1486-1526-1566-1606 p103-104-105-106-1`
- **H3** `/group3` (`groupcreate`): literal component list in `basegroup` = `p566-526 p86-126-166-206-246-286-326-366-406-446-486-526 p566-606-646-686-726-766-806-846-886-926-966-1006-1046-1086-1126-1166-1206-1246-1286-1326-1366-1406-1446-1486-1526-1566-1606 p103-104-105-106-1`
- **H1** `/edit5` (`edit`): hand-edit node type
- **H1** `/edit5` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node
- **H3** `/group4` (`groupcreate`): literal component list in `basegroup` = `p566-526 p86-126-166-206-246-286-326-366-406-446-486-526 p566-606-646-686-726-766-806-846-886-926-966-1006-1046-1086-1126-1166-1206-1246-1286-1326-1366-1406-1446-1486-1526-1566-1606 p103-104-105-106-1`
- **H3** `/blast1` (`blast`): literal component list in `group` = `1680-2399`
- **H3** `/blast2` (`blast`): literal component list in `group` = `1680-2399`
- **H3** `/blast3` (`blast`): literal component list in `group` = `2000-2399`
- **H3** `/blast4` (`blast`): literal component list in `group` = `2000-2399`
- **H3** `/blast5` (`blast`): literal component list in `group` = `1677 2040-2399`
- **H3** `/blast6` (`blast`): literal component list in `group` = `1677 2040-2399`
- **H3** `/blast7` (`blast`): literal component list in `group` = `0-39 2000-2399`
- **H3** `/blast8` (`blast`): literal component list in `group` = `0-39 2000-2399`

## REVIEW (4)

- **R2** `/curve1` (`curve`): hand-drawn Curve SOP coords `0,0,0 -0.2286,0,0 -0.254,0,0 -0.2794,0,0 -0.2794,0.0254,0 -0.2794,0.0254,0 -0.3048,0.0254,0 -0.3302,0.0508,0 -0.381,0.20`
- **R1** `/transform1` (`xform`): hand-typed transform: tx=-1
- **R1** `/transform2` (`xform`): hand-typed transform: tx=-1, tz=1
- **R1** `/transform3` (`xform`): hand-typed transform: tz=1
