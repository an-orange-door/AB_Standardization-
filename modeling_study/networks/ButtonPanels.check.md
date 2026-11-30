# ButtonPanels — no-hand-edits check

Source: `C:/abtmp/mx/ButtonPanels_1.1` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| FAIL | H1 | 2 |
| REVIEW | R7 | 1 |
| REVIEW | R9 | 10 |

## FAIL (2)

- **H1** `/edit1` (`edit`): hand-edit node type
- **H1** `/edit1` (`edit`): stored geometry delta (.gdelta) - an interactive edit is baked into this node

## REVIEW (11)

- **R7** `/edit1` (`edit`): small literal index selection `group` = `116` (holds only while upstream topology is fixed)
- **R9** `/attribwrangle3` (`attribwrangle`): `Ramp_Color1pos` references asset parm `ButtonRampColor1_1pos` (via `../ButtonRampColor1_1pos`) which is NOT on the interface - evaluates to 0
- **R9** `/attribwrangle3` (`attribwrangle`): `Ramp_Color1c` references asset parm `ButtonRampColor1_1cr` (via `../ButtonRampColor1_1cr`) which is NOT on the interface - evaluates to 0
- **R9** `/attribwrangle3` (`attribwrangle`): `Ramp_Color1c` references asset parm `ButtonRampColor1_1cg` (via `../ButtonRampColor1_1cg`) which is NOT on the interface - evaluates to 0
- **R9** `/attribwrangle3` (`attribwrangle`): `Ramp_Color1c` references asset parm `ButtonRampColor1_1cb` (via `../ButtonRampColor1_1cb`) which is NOT on the interface - evaluates to 0
- **R9** `/attribwrangle3` (`attribwrangle`): `Ramp_Color1interp` references asset parm `ButtonRampColor1_1interp` (via `../ButtonRampColor1_1interp`) which is NOT on the interface - evaluates to 0
- **R9** `/attribwrangle3` (`attribwrangle`): `Ramp_Color2pos` references asset parm `ButtonRampColor1_2pos` (via `../ButtonRampColor1_2pos`) which is NOT on the interface - evaluates to 0
- **R9** `/attribwrangle3` (`attribwrangle`): `Ramp_Color2c` references asset parm `ButtonRampColor1_2cr` (via `../ButtonRampColor1_2cr`) which is NOT on the interface - evaluates to 0
- **R9** `/attribwrangle3` (`attribwrangle`): `Ramp_Color2c` references asset parm `ButtonRampColor1_2cg` (via `../ButtonRampColor1_2cg`) which is NOT on the interface - evaluates to 0
- **R9** `/attribwrangle3` (`attribwrangle`): `Ramp_Color2c` references asset parm `ButtonRampColor1_2cb` (via `../ButtonRampColor1_2cb`) which is NOT on the interface - evaluates to 0
- **R9** `/attribwrangle3` (`attribwrangle`): `Ramp_Color2interp` references asset parm `ButtonRampColor1_2interp` (via `../ButtonRampColor1_2interp`) which is NOT on the interface - evaluates to 0
