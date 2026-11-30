# Study: AB::RoofVentGenerator::3.0

Source `Sops/BuildingProps/AB.RoofVentGenerator.3.0.hda`, label "AB Roof Vents". 90 nodes, no nested HDAs.
Description `networks/RoofVentGenerator.md`; check `networks/RoofVentGenerator.check.md`: FAIL 1 (live),
REVIEW 4, INFO 3.

## 1. What it makes
Three rooftop vent types, `CreateVents/switch1` by `vent_style` (C2): `VentStyle_01` a gooseneck/box exhaust
(`core_size` 0.5 m footprint, height = 2 × size by `box1 size = core_size, ch("sizex")*2, ch("sizex")`) with a
louvred grill of `vent_grill_num` (5) bars; `VentStyle_02` a round capped vent (tube `radscale`, `height` 1 m,
`cols2` 24) with bevelled top and inset stripe; `VentStyle_03` a striped cylinder stack (`dist2`, `dist3`).
Subnets → `VENT_OUT_0n` nulls; root `CreateVents` → `VentsOut` → `vis_uv`/`use_color` switches → `output0`.

## 2. Interface
Boilerplate block (`MaterialStyle` P/U/Unity, `PropTypeToolMode`, `ToolModeOn`, `uv_layout_on`, `light_map_uvs`,
`vis_uvs`, `use_color` — same as AirCon/Antenna/SolarPanel family), then per-style blocks gated by `hidewhen
{ vent_style != n }` — a good example of one HDA, three parm pages in one list. Names are generic and numbered
(`dist`, `dist2`, `dist3`, `cuspangle`, `cuspangle2`, `cuspangle3`, `newparameter` = "Add Top Bevel") — the
parms were **promoted from internal nodes with their default names** (inferred).
Dead: `MaterialStyle`, `PropTypeToolMode`, `ToolModeOn`, `uv_layout_on`, `light_map_uvs` (no reader; UV layout
is always on inside each style). Colour parms half-wired: `VentStyle_02/color3 = (ch(colorr), 0.1, 0.1)`,
`color4 = (ch(color2), 0.5, 0.5)`, `color5 = (ch(color3r), 0.5, 0.5)` — only the red channel follows the parm.
`filletshape2`'s `disablewhen` tests `filletshape` (wrong parm).

## 3. Order of construction
- **Style 01:** `box1` → ground → `polyextrude1 group 1` (one face, `extension_ext`) → `chamferEdge` (edges
  `p2-3 p11-10`) → inset `opening_thickness` → recess `-dist` → split: `create_grill` (the recessed face →
  NURBS → `convert divu = vent_grill_num*2` → `grouprange` every other strip deleted → extrude 0.00764 →
  `VentGrill`) and `create_body` (`polybevel2` on `chamferEdge` 0.2 round, angle bevel `edgeBev` 88–91° 0.004 →
  `VentBody`) → merge → **`bound1` padded (min y −0.1) → `xform_pts` point group by bounding object → `transform2
  ty = height_adj`** (stretch everything above the base by moving a bbox-selected point group; same idea as
  BalconyGenerator `BottomPts` — candidate pattern) → UVs → normal (`cuspangle3`).
- **Style 02:** `tube1` → `polybevel1 group 0` (cap prim, parm-driven fillet with `convexity`) → inset
  `top_inset_amount` (front `top`, side `top_stripe`) → extrude `-top_inset_septh` → lift `top` → divide → UVs.
- **Style 03:** `tube1` → extrude cap `dist2` (side group `stripe`) → `dist3` with `outputfrontseamgrp` →
  optional bevel on `extrudeFrontSeam` (C3 `switch1` by `newparameter`).
- Root of `CreateVents`: `attribdelete1 dtldel *` → `groupdelete1` (named list) → **`name1` (Name SOP,
  `namefromgroupmask *`, `VentBody → VentBody`)** — zones taken from the surviving group names (candidate
  pattern "groups → `s@name` with one Name SOP") → `groupdelete2 *` → `material1` (empty path).

## 4. Hard-surface technique
Box/tube primitives with inset-extrude, stripes from extrude side groups, grill louvres by converting a face to
NURBS and re-dividing it into `2N` strips (**candidate pattern "slats by re-dividing a face, keep every other"**),
parm-driven bevels behind toggles.

## 5. How it stays procedural
- **H3 `VentStyle_01/chamferEdge "p2-3 p11-10"` — real**: two hand-picked edges of the extruded box; tied
  to `divrate 2 3 2` and to `polyextrude1 group 1`.
- R7 `VentStyle_01/polyextrude1 group 1`, `VentStyle_02/polybevel1 group 0`, `polyextrude1 group 0`,
  `VentStyle_03/polyextrude1 group 0` — **acceptable but opaque**: face indices of Box/Tube primitives are
  stable for fixed `divrate`/`cap`; a normal group would state intent.
- Unflagged literals: grill thickness 0.00764 (dragged), bevels 0.2/0.004, bound pad 0.1.
- **Colour group case mismatch:** `VentStyle_01/color1 group ventBody`, `color2 group ventGrill` vs the groups
  `VentBody`/`VentGrill` — Houdini groups are case-sensitive, so these colours apply to nothing (inferred).

## 6. Output contract
`s@name` via `name1`: **`VentBody`** explicitly; other prims get names from their surviving groups (inferred:
`VentGrill`, `top`, `top_stripe`, `stripe`, `extrudeSide`…) — lower-case names leak into the zone vocabulary.
Groups then deleted; `material1` empty; `Cd` preview; `uv` laid out per style.

## 7. Idioms
**Per-style parm blocks with hidewhen** · **stretch by bounding-box point group** · **slats by re-dividing a
face** · **Name SOP from group mask** · **inset → side group = stripe zone**.

## 8. Weak spots
Promoted parms with default names; dead boilerplate; half-wired colours; case-mismatched groups; one edge
selection by number.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes groups `extrudeFront`, `extrudeFront1/2`, `chamferEdge`, `grill`, `xform_pts`,
`top`, `top_stripe`, `stripe`, `extrudeFrontSeam`, `ventBody`/`ventGrill` (mismatched), and deletes `"extrudeFront
extrudeFront1 extrudeFront2 xform_pts chamferEdge edgeBev"`. (c) Emits `s@name` `VentBody` (+ group-derived
names), `uv`, `Cd`. RooftopMechanicals has its own vent; no evidence it nests this tool (see that study).

## 10. Lessons for a new tool in Jordan's style
- Rename promoted parms (`dist2` → `StripeThickness`) and wire all three colour channels.
- Choose faces/edges by normal or by the extrude's own output groups, never `p2-3`.
- The bbox-point-group stretch is a clean way to add a height parm to an already-built part.
