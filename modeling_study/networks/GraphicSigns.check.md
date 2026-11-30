# GraphicSigns — no-hand-edits check

Source: `C:/abtmp/mx/GraphicSigns_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 6 |
| INFO | I2 | 1 |
| INFO | R1 | 1 |
| REVIEW | R1 | 1 |
| REVIEW | R10 | 2 |
| REVIEW | R12 | 1 |
| REVIEW | R9 | 2 |

## REVIEW (6)

- **R10** `/create_graphics_base/knife6` (`knife`): fused literal in `origin`: `ch("../knife3/originy")9999999999999999`
- **R10** _[dead branch]_ `/create_streetlight_base/knife6` (`knife`): fused literal in `origin`: `ch("../knife3/originy")9999999999999999`
- **R1** _[dead branch]_ `/transform5` (`xform`): hand-typed transform: scale=100
- **R9** _[dead branch]_ `/write_fbx/RFX_water_tank_` (`rop_fbx`): `execute` references asset parm `RFX_city_sign__execute` (via `../../RFX_city_sign__execute`) which is NOT on the interface - evaluates to 0
- **R9** _[dead branch]_ `/write_abc/RFX_water_tank_` (`rop_alembic`): `execute` references asset parm `RFX_city_sign__execute2` (via `../../RFX_city_sign__execute2`) which is NOT on the interface - evaluates to 0
- **R12** `/assemble_sign/switch6` (`switch`): menu `sign_type` has 4 entries but this Switch has 2 inputs

## INFO (8)

- **R1** `/create_sign_base/transform1` (`xform`): orientation / collapse constant: ry=180
- **I1** `/create_graphics_base/object_merge1` (`object_merge`): object merge from `../../SIGN_BASE_OUT`
- **I1** `/assemble_sign/create_info_graphics/object_merge3` (`object_merge`): object merge from `../../../SIGN_GRAPHICS_BASE`
- **I1** `/assemble_sign/object_merge2` (`object_merge`): object merge from `../../SIGN_BASE_OUT`
- **I1** `/assemble_sign/create_street_light/object_merge3` (`object_merge`): object merge from `../../../SIGN_GRAPHICS_BASE`
- **I1** _[dead branch]_ `/create_streetlight_base/object_merge1` (`object_merge`): object merge from `../../SIGN_BASE_OUT`
- **I1** _[dead branch]_ `/object_merge2` (`object_merge`): object merge from `../OUT`
- **I2** `(interface)` (`DialogScript`): 3 interface parm(s) no node references: add_info_graphics, newparameter, newparameter2
