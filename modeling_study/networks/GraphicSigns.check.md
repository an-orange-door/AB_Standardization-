# GraphicSigns — no-hand-edits check

Source: `C:/abtmp/mx/GraphicSigns_2.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I1 | 6 |
| INFO | R1 | 1 |
| REVIEW | R1 | 1 |
| REVIEW | R9 | 2 |

## REVIEW (3)

- **R1** _[dead branch]_ `/transform5` (`xform`): hand-typed transform: scale=100
- **R9** _[dead branch]_ `/write_fbx/RFX_water_tank_` (`rop_fbx`): `execute` references asset parm `RFX_city_sign__execute` (via `../../RFX_city_sign__execute`) which is NOT on the interface - evaluates to 0
- **R9** _[dead branch]_ `/write_abc/RFX_water_tank_` (`rop_alembic`): `execute` references asset parm `RFX_city_sign__execute2` (via `../../RFX_city_sign__execute2`) which is NOT on the interface - evaluates to 0

## INFO (7)

- **R1** `/create_sign_base/transform1` (`xform`): orientation constant: ry=180
- **I1** `/create_graphics_base/object_merge1` (`object_merge`): object merge from `../../SIGN_BASE_OUT`
- **I1** `/assemble_sign/create_info_graphics/object_merge3` (`object_merge`): object merge from `../../../SIGN_GRAPHICS_BASE`
- **I1** `/assemble_sign/object_merge2` (`object_merge`): object merge from `../../SIGN_BASE_OUT`
- **I1** `/assemble_sign/create_street_light/object_merge3` (`object_merge`): object merge from `../../../SIGN_GRAPHICS_BASE`
- **I1** _[dead branch]_ `/create_streetlight_base/object_merge1` (`object_merge`): object merge from `../../SIGN_BASE_OUT`
- **I1** _[dead branch]_ `/object_merge2` (`object_merge`): object merge from `../OUT`
