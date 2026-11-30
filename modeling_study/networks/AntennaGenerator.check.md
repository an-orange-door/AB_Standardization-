# AntennaGenerator — no-hand-edits check

Source: `C:/abtmp/mx/AntennaGenerator_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H3 | 6 |
| INFO | I2 | 1 |
| REVIEW | R7 | 1 |

## FAIL (6)

- **H3** `/RoofAntenna_01/polyextrude1` (`polyextrude::2.0`): literal component list in `group` = `p11-0-1-2-3-4-5-6-7-8-9-10-11`
- **H3** `/RoofAntenna_01/polyextrude2` (`polyextrude::2.0`): literal component list in `group` = `p25-24 p26-25 p27-26 p28-27 p29-28 p30-29 p31-30 p32-31 p33-32 p34-33 p35-34 p24-35`
- **H3** `/RoofAntenna_01/polyextrude3` (`polyextrude::2.0`): literal component list in `group` = `p37-36 p38-37 p39-38 p40-39 p41-40 p42-41 p43-42 p44-43 p45-44 p46-45 p47-46 p36-47`
- **H3** `/RoofAntenna_01/polyextrude4` (`polyextrude::2.0`): literal component list in `group` = `p49-48 p50-49 p51-50 p52-51 p53-52 p54-53 p55-54 p56-55 p57-56 p58-57 p59-58 p48-59`
- **H3** `/RoofAntenna_01/polyextrude5` (`polyextrude::2.0`): literal component list in `group` = `p61-60 p62-61 p63-62 p64-63 p65-64 p66-65 p67-66 p68-67 p69-68 p70-69 p71-70 p60-71`
- **H3** `/RoofAntenna_01/polyfill1` (`polyfill`): literal component list in `group` = `p75-74-73-72-83-82-81-80-79-78-77-76-75`

## REVIEW (1)

- **R7** `/RoofAntenna_01/polyfill1` (`polyfill`): small literal index selection `groups` = `0` (holds only while upstream topology is fixed)

## INFO (1)

- **I2** `(interface)` (`DialogScript`): 4 interface parm(s) no node references: MaterialStyle, PropTypeToolMode, uv_layout_on, light_map_uvs
