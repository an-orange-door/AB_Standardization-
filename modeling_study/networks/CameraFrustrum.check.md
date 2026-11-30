# CameraFrustrum — no-hand-edits check

Source: `C:/abtmp/mx/CameraFrustrum_1.0` · checker: `tools/check_procedural.py` (rule ids in its docstring).

Findings in nodes the output does not depend on (unwired, or behind a Switch whose input is a typed constant that does not select them) are marked _[dead branch]_.

| severity | rule | count |
|---|---|---|
| INFO | I2 | 1 |
| REVIEW | R11 | 5 |

## REVIEW (5)

- **R11** `/` (`AB::CameraFrustrum::1.0`): no Output node and the display flag is on `color1`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/camera_frustrum/frustrum_calcs/xform_to_camera` (`subnet`): no Output node and the display flag is on `extractxform1`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/camera_frustrum/frustrum_calcs/xform_to_camera/camera_xform` (`subnet`): no Output node and the display flag is on `translate1`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/camera_frustrum/frustrum_calcs/calc_x` (`subnet`): no Output node and the display flag is on `negate1`, which feeds other nodes - the network returns it and bypasses what follows
- **R11** `/camera_frustrum/frustrum_calcs/calc_y` (`subnet`): no Output node and the display flag is on `negate1`, which feeds other nodes - the network returns it and bypasses what follows

## INFO (1)

- **I2** `(interface)` (`DialogScript`): 60 interface parm(s) no node references: keeppos, pre_xform, xOrd, rOrd, t, r, s, p, scale, lookatpath, lookup, pathobjpath, roll, pos, uparmtype, pathorient, up, bank, shop_materialpath, shop_materialopts, tdisplay, display, vm_phantom, vm_renderable, categories, reflectmask, refractmask, lightmask, vm_volumefilter, vm_volumefilterwidth, vm_matte, vm_rayshade, geo_velocityblur, vm_shadingquality, vm_flatness, vm_raypredice, vm_curvesurface, vm_rmbackface, shop_geometrypath, vm_forcegeometry ...
