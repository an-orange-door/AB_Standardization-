# Study: AB::ElectricalPropGenerator::2.0

Source `Sops/BuildingProps/AB.ElectricalPropGenerator.2.0.hda`, label "Electrical Props". 513 nodes, no
nested HDAs. Description `networks/ElectricalPropGenerator.md`; check
`networks/ElectricalPropGenerator.check.md`: FAIL 0, REVIEW 33 (live 30), INFO 68.

## 1. What it makes
A wall-mounted electrical conduit run: a vertical pipe (`pipe_lngth_2` 0.5 m) and a horizontal pipe
(`pipe_lngth_1` 2 m), radius `main_pipe_rad` 0.05 m, joined by a 90° elbow (`elbow_rad` 0.25 m), with flanged
connectors at each pipe end, wall straps (`num_h_straps` 3, `num_v_straps` 1; `strap_width` 0.05,
`strap_thickness` 0.01, `strap_length` 0.1), an electric meter on the vertical end and, at the horizontal end,
a choice of meter / elbow / wall inlet (`h_attach_1`). ~21 part subnets at root (C1), each ending in an
upper-case or `*Out` null (`PIPE_CONN_ST_OUT`, `HORIZ_PIPE_OUT`, `MAIN_ELBOW_ATTACH_Y`, `VERT_ATTACH_OUT`…).

## 2. Interface
Flat: `MaterialStyle` (Principled/Unreal/Unity/MaterialX), `add_uv_layout`, `add_lightmaps_uv`,
`name_pack_on`, `lightmap_style`, `h_attach_1`, pipe dims, strap block. snake_case (old style, F).
A `CTRL` null relays `main_pipe_rad`, `pipe_lngth_1/2` as spare parms (C6) and parts read
`../../CTRL/main_pipe_rad`.
Dead / misleading: `name_pack_on` (root `switch1 input = 0` constant — pack never applied); `MaterialStyle`
"MaterialX" (token 3; `switch4` has 3 inputs → Unity); Principled branch `material1` has an empty path.
`v_attach/switch1 = 1` and `v_attach_1/switch1 = 0` are constant: the vertical-end attachment is not exposed.

## 3. Order of construction
1. `create_h_length` / `create_v_length`: connector = 6-sided `circle1` (r = pipe+0.03) → extrude 0.05 →
   chamfer `polybevel2` 0.005 → collapse its front face to a point (`transform1 scale 0` → `fuse1` →
   `@N={0,0,-1}`) → copy a 12-div `circle2` (r = pipe+0.01) → extrude 0.0446 → angle-group bevel
   (`flange_edge_bev_1` 89–91°, D1) → `PIPE_CONN_ST_OUT`/`PIPE_CONN_END_OUT`; pipe body and
   `LENGTH_LINE_OUT` (the centre line later resampled for straps) → `HORIZ_PIPE_OUT`.
2. `elbow_create`: quarter NURBS arc `circle4` (r `elbow_rad`, 180–270°) → `polyframe1` → copy pipe circle
   to framed points → `skin2` (A1 as framed-copies + skin) → plus a connector copied on the arc's end point →
   name `MetalElbow`, group `MeterMetal` → `MetalElbowOut`.
3. **`main_elbow_attach_pts`: the attach-point bus (B4).** For the elbow, the vertical pipe and the horizontal
   attachment it keeps `extrudeBack`, drops `bevelprims`, groups faces by normal (`group1 dir 0 1 0`), collapses
   each to its centroid (`scale 0` → `fuse`) and stamps `@N` → `MAIN_ELBOW_ATTACH_Y`, `MAIN_ELBOW_ATTACH_Z`,
   `VERT_ATTACH_Y`, `HORZ_ATTACH_Z`, `VERT_ATTACH_Y1`.
4. `v_pipe_place`/`h_pipe_place`: `copytopoints` the length pieces onto those points (ry 180 flips).
5. Straps `h_straps_01`/`v_straps_02`: `resample1 segs = num_*_straps+1` on `LENGTH_LINE_OUT`, ends removed by
   `grouprange` invert (B5 variant: N+1 segments, drop ends) → `copytopoints` the clasp (`create_clasp_01`).
6. Attachments: `h_attach/switch1` by `h_attach_1` (meter rz 180 / elbow / `parts/pipe_end_01`) copied onto
   `HORZ_ATTACH_Z`; `v_attach` meter onto `VERT_ATTACH_Y`; `v_attach_1` pipe end onto `VERT_ATTACH_Y1`.
7. Root: merge 8 `*In` merges → `groupdelete1` (named list) → **zones assigned from groups**: delete/keep by
   `PipeConnectorMetal`, `glass`, `"MeterMetal metal"`, `metal_ring`, `"pipe pipe_connect_01 @name=MetalElbow"`
   → `groupdelete *` → `attribcreate name` (**candidate pattern "parts carry groups, the assembly converts
   groups to `s@name` at the end"**) → UV layout / lightmap copies → colours → MaterialStyle → `OUT_bsae`.

## 4. Hard-surface technique
Flanged connectors as extrude + chamfer + angle-group bevel; pipes as framed copies skinned; meter (`parts/
electrical_meter`) as box/extrude chains with a dial built in `top/create_class_dial` (stacked scale 0.9/0.8
and a `scale 0` collapse). `texture rowcol` UVs on skins, per-part `uvunwrap`, global `uvlayout` (res4,
padding 3), lightmap `uv1`→`uv2` copy with its own `uvlayout2`.

## 5. How it stays procedural
No FAIL — every placement is a copy onto a derived attach point; counts come from `resample segs`.
Live REVIEW, judged:
- R1 `scale = 0` ×11 (`create_h_length/transform1/2`, `main_elbow_attach_pts/transform1..5`,
  `create_v_length/transform1/2`, `create_class_dial/transform10`) — **checker false positive**: the
  collapse-to-centroid attach-point idiom (B4), not a placement value. **Recommend R1 skip `scale=0` with a
  `$CE*` pivot.**
- R7 `delete8 "0"`, `create_*_length/delete1 "0"`, `create_clasp_01/delete13/14 "0"`, `copytopoints7/8
  targetgroup 1`, `polyfill1 groups 0` — acceptable: first point of an arc / a fused single point.
- R7 `electrical_meter/polyextrude9 group 5`, `bottom/delete2 group 4` — **fragile**: box face indices.
- R1 meter `transform1 1.02`, `top_lid/transform2 1.01`, dial `0.9/0.8` — acceptable ratios; dial `tz
  0.0944` dragged float — real but tiny. R3 `box4 size 0.5/0.05/expr` — mild.
Typed absolutes in the recipe: connector `+0.03`/`+0.01` radius, 0.05 / 0.0446 extrudes, bevels 0.005 / 0.004.

## 6. Output contract
`s@name` (root, from groups): **`PipeConnectorMetal`, `MeterGlass`, `MeterMetal`, `MetalRing`, `Pipes`**. Part
names stamped earlier (`MetalElbow`, `VerticalPipe`, `HorizontalPipe`, `Straps`) are **overwritten** by the
root `attribcreate` passes (inferred: e.g. `MetalElbow` prims are routed into `Pipes`). `unreal_material` per
zone (`/Game/AutomotiveMaterials/.../MI_Glass_Tinted`, `/Game/Materials/Metals/Metal_Galvanized_02`,
`MI_Metal_Frosted`); `uv`, optional `uv1`/`uv2`; groups deleted; `Cd` per zone. No pack in practice.

## 7. Idioms
**Attach-point bus subnet** (faces by normal → scale 0 → fuse → `@N`) · **copy parts onto derived points** ·
**resample N+1, drop ends → strap positions** · **CTRL null relays parms** · **zones assigned from groups at
assembly** · **lightmap uv copy + second layout**.

## 8. Weak spots
Dead `create_v_length1`/`v_pipe_place1` duplicate chain; constant switches hide a real option; pack never
on; MaterialX/Principled branches empty; mixed null naming (`OUT_bsae` typo, `HORIZ_PIPE_OUT` used for
vertical); zone `MeterMetal` doubles as a group name inside `elbow_create`.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes its own groups by name: `extrudeBack`, `bevelprims`, `extrudeFront`,
`PipeConnectorMetal`, `glass`, `MeterMetal`, `metal`, `metal_ring`, `pipe`, `pipe_connect_01`, `@name=MetalElbow`,
and in `groupdelete1` `"bevelprims elbow extrude* EdgeBev1 abseams EdgePoints1 EdgePoints2 patch"`; Color/unreal
groups `@name=MetalRing|MeterGlass|MeterMetal|PipeConnectorMetal|Pipes`. (c) Emits the five zones above,
`unreal_material`, `uv1`/`uv2`, `Cd`. No attach point is exported to the outside (all internal); the asset's
wall plane is inferred from the `-$ZMIN` centring in `elbow_create/transform7`.

## 10. Lessons for a new tool in Jordan's style
- Build an internal attach-point bus once and copy every part onto it; nothing is typed into a transform.
- Strap counts from `resample segs = N+1` with the ends removed — evenly spaced, length-driven.
- Let parts carry semantic groups and convert them to `s@name` in one place at the end — but then don't stamp
  conflicting names earlier.
- Expose or delete constant switches; every MaterialStyle entry needs a branch.
