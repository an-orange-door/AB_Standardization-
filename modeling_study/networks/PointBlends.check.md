# PointBlends — no-hand-edits check

Source: `C:/abtmp/mx/PointBlends_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| REVIEW | R9 | 8 |

## REVIEW (8)

- **R9** `/vopsop_rotate_y` (`vopsop`): `parm` references `../../rotsy`, which climbs above the asset root
- **R9** `/vopsop_rotate_x` (`vopsop`): `parm` references `../../rotsx`, which climbs above the asset root
- **R9** `/vopsop_rotate_z` (`vopsop`): `parm` references `../../rotsz`, which climbs above the asset root
- **R9** `/scatter1` (`scatter`): `npts` references `../../num_points`, which climbs above the asset root
- **R9** `/attribcreate_blend` (`attribcreate::2.0`): `value1v` references `../../blend`, which climbs above the asset root
- **R9** `/attribcreate_noise` (`attribcreate::2.0`): `value1v` references `../../noise_mult`, which climbs above the asset root
- **R9** `/object_merge1` (`object_merge`): `numobj` references `../../object_merge1_numobj`, which climbs above the asset root
- **R9** `/object_merge2` (`object_merge`): `numobj` references `../../object_merge2_numobj`, which climbs above the asset root
