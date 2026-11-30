# Study: AB::TrashCanGenerator::2.0

Source `Sops/CityProps/AB.TrashCanGenerator.2.0.hda`, 87 nodes, no nested HDAs, not nested by other tools.
Description `networks/TrashCanGenerator.md`; check `networks/TrashCanGenerator.check.md`: FAIL 0, REVIEW 2,
INFO 3. Shares the "city-prop template" with BusStop, ElectricBox, MailBox and Planter (same root chain,
same toggles, same `SP_*` group + `mats` matnet idiom). Root `ZoneNames` is a **2026-11-30 release-prep
addition** (assistant, following Jordan's conventions), not Jordan's own.

## 1. What it makes
A square street litter bin, 0.6 m wide x 0.65 m body (`trsh_box_width`, `trsh_box_height`; depth tied to
width by `box1.size z = ch("sizex")`), with a raised hooded top and a circular graphic (ring + split
disc) on each of the four sides. Parts as subnets inside `CreateTrashCan_01`:
`create_trash_can_base` → `TRASH_BASE_OUT`; `trash_can_cu` (shell thickness, reads `TRASH_BASE_OUT`);
`create_graphic` (reads `TRASH_BASE_OUT`); `create_light_map`; `mats` matnet. Root null `TRASH_CAN_OUT`.

## 2. Interface
Template block `work_mode` (Processing/Output), `UVLayoutOn`, `lightmaps_on`, `vis_uv`, `use_color`,
`tool_mode_on`; then size, graphic offset/scale, and three colour parms. **Dead:** `work_mode` and
`tool_mode_on` appear only in the DialogScript (no `ch()` reference anywhere) - both menu entries of
`work_mode` do nothing. Naming mixed: `UVLayoutOn` (Pascal) beside `lightmaps_on`, `vis_uv` (snake);
siblings spell it `uv_layout_on` ("UV Layouy").

## 3. Order of construction
`create_trash_can_base`: `box1` → `transform1` (`ty = -$YMIN`) → six face groups by normal direction
named after their node (`x1 x2 z1 z2 y1 y2`, C4) → top `y1` extruded/inset three times (`polyextrude1`
0.084, `polyextrude2` inset 0.08, `polyextrude3` dist 0.3 inset 0.195 → the hood) → hood sides split off
and inset (`polyextrude4` 0.084) → `polyextrude5` (-0.010988812313631855) thickness → body and top
coloured separately (`color2/3`). `trash_can_cu` re-reads the base, keeps the `x1 x2 z1 z2 y2` faces,
gives them `-0.020690858364105225` thickness (`polyextrude7`) and merges back. `create_graphic`: NURBS
`circle1` (`scale = trsh_box_width*.25`) → ring by two scaled copies (`transform2` 1.35, `transform3` 1.2)
skinned → knifed + mirrored → extruded 0.02 → `transform5` (`graphic_adjust_y`, `graphic_scale`). The
**attach points are the box's side faces collapsed to their centres**: `delete7` keeps `x1 x2 z1 z2` →
`facet` unique → `normal` (point) → `primitive1` (`s 0 0 0` about `$CE*`, upvector `@N`) → `fuse1` →
`copytopoints1` places one graphic per side. Then `merge6` → `uvunwrap1` → optional `uvlayout1`
(`UVLayoutOn`) → optional `create_light_map` → `groupdelete *` → `SP_trashcan` (all prims) → `normal1`
(cusp 22) → `material1` (`../mats/SP_trashcan`).

## 4. Hard-surface technique
Box + face-group extrusions (inset/extrude cascade on `extrudeFront` groups, no literal indices); shell
thickness by negative extrude + `reverse`; graphic ring by A2 (scaled copies skinned); no bevels.

## 5. How it stays procedural
No hand edits; selections are all **named groups** (normal-direction groups and extrude output groups).
- R1 `create_graphic/transform2/3` scale 1.35/1.2: **acceptable** - B7 ratios on a width-driven circle.
- Not flagged but real (B7 violation): the hood and wall dimensions are absolute (`0.084`, `0.08`,
  `0.3`, `0.195`) and two are handle-drag values (`-0.010988812313631855`, `-0.020690858364105225`). The
  hood does not scale with `trsh_box_width`; at the 0.3 m minimum width the 0.195 inset approaches the
  half-width (inference).
- `create_graphic/color1 group = elbox_main` - a group name from ElectricBoxGenerator that does not exist
  here (copy lineage; the graphic colour likely never applies - inferred, not cooked).
- `create_light_map/attribcopy1` copies `uv` into `uv1` after laying out `uv1` - appears to overwrite the
  lightmap layout with the main UVs (inferred bug; same subnet in BusStop/ElectricBox/MailBox).

## 6. Output contract
One zone: `ZoneNames` maps group `SP_trashcan` → `s@name = "TrashCanBody"`. Because `groupdelete1` deletes
every group and `SP_trashcan` is then created on all prims, top, body and graphic all carry the same
zone. `shop_materialpath = ../mats/SP_trashcan` (path relative to the HDA internals). Vertex `Cd` kept
unless `use_color` off; `uv`, optional `uv1`; vertex N (cusp 22). Group `SP_trashcan` survives to the
output. No packing, no MaterialStyle switch.

## 7. Idioms
**City-prop template**: `Create*_01` subnet → `ZoneNames` → `*_OUT` null → `switch_VIS_UVS` →
`switch_COLOR_OFF` → output · **faces grouped by normal direction, groups named after node** (C4) ·
**candidate B4 variant "face-centre attach points"**: keep faces → `facet` → `normal` → `primitive`
scale 0 about centroid with `upvector @N` → `fuse` → copy-to-points · **`SP_*` group = material slot =
principled shader of the same name in a local `mats` matnet** (candidate new E pattern, all five
template tools) · **depth tied to width** (`ch("sizex")`).

## 8. Weak spots
- Absolute and dragged extrude values; hood not proportional.
- One zone for the whole can (no lid/body/graphic split) despite three colour parms.
- Dead `work_mode` / `tool_mode_on`; stray `elbox_main` group; suspicious lightmap attribcopy.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes internally: groups `x1 x2 z1 z2 y1 y2`, `extrudeFront`,
`extrudeFront1`, `extrudeSide`, `SP_trashcan`; `elbox_main` (missing). (c) Emits `s@name "TrashCanBody"`
(stamped at root `ZoneNames`), group `SP_trashcan`, `shop_materialpath`.

## 10. Lessons for a new tool in Jordan's style
- Group faces by normal and name the group after the node - then every later selection is a name.
- Derive per-face attach points by collapsing faces to their centroids (Primitive SOP scale 0, upvector N).
- Make extrude/inset depths ratios of the box size; never leave handle-dragged decimals.
- One `SP_*` group per real material zone, so `ZoneNames` can emit more than one `s@name`.
