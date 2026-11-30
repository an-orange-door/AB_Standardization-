# Study: AB::ElectricBoxGenerator::2.0

Source `Sops/CityProps/AB.ElectricBoxGenerator.2.0.hda`, 86 nodes, no nested HDAs, not nested by other
tools. Description `networks/ElectricBoxGenerator.md`; check `networks/ElectricBoxGenerator.check.md`:
FAIL 0, REVIEW 3, INFO 0. City-prop template (see TrashCanGenerator). Root `ZoneNames` is a 2026-11-30
release-prep addition, not Jordan's.

## 1. What it makes
A pavement electrical/utility cabinet: box 0.75 W x 1.4 H x 0.6 D m (`elec_box_width/height/depth`) with an
inset raised top, a recessed front door (base at 0.35 m, top at 1.05 m, half-width 0.26 m), a vent patch
of louvre tiles and a round lock. Single subnet `CreateElectricBoxes` (all parts in one network, plus
helper `subnet1` for door details, `create_light_map`, `mats`); root null `ELEC_BOX_OUT`.

## 2. Interface
Template toggles (`uv_layout_on` "UV Layouy", `lightmaps_on`, `vis_uv`, `use_color`, `tool_mode_on`),
bevel block (`add_elec_box_bev`, `offset`, `filletshape` menu none/solid/crease/chamfer/round,
`divisions`), sizes, and colours with generic names (`color2`, `color4`, `color5`).
- **Dead:** `tool_mode_on` (no reference); `mbox_leg_height` "Leg Height" (no reference; the `mbox_`
  prefix is mailbox lineage).
- `elec_box_door_height2` is labelled "Door Width" - name/label mismatch.
- `filletshape` ordinal is passed by `ch()` into `polybevel1` (index order matches polybevel 3.0's menu).

## 3. Order of construction
`box1` → `transform1` (`ty = -$YMIN`) → **six `knife` cuts** place the door frame lines: x at
`±elec_box_door_height2` (`knife1.origin x = -ch("../knife2/originx")`, mirrored by reference), y at
`door_base_height` and `door_height`, z at ±0.15 (`knife6 = -knife5`) → `group1` top faces by normal →
top inset 0.08 and raised 0.1 (`polyextrude1/2`) → `bound1` + `transform2` (half the raise, by
`-ch("../polyextrude2/dist")*0.5`) used as a **bounding object to group points** (`group2`, `usebobject`)
→ raised again 0.124 (`polyextrude3`) = `elbox_ext_top`. Door: `delete7` keeps **prim `17`** (the door
face after the knives) → `polyextrude4` inset 0.042 with output groups `door_front`/`door_side` →
`subnet1`: door face converted to a NURBS surface and **`carve`d by (u,v) domain fractions** into a vent
patch (`carve1` u 0.25-0.75, v 0.104-0.29) and a lock patch (`carve2` u 0.4-0.6, v 0.788-0.877); vent
patch → `convert divu 2 divv 2` → `facet` → `primitive` scale 0.95 (gaps) → extrude 0.003 =
`door_vent_details`; lock patch → scale 0 about centroid → `fuse` → `@N = {0,0,1}` → `copytopoints`
a `circle1` (scale 0.1) → extrude 0.003 = `door_lock`. Then colours by group, `fuse1`, optional bevel
(`edgeBev1` 88-91° → `polybevel1`, door details excluded via `delete9/10`), `groupdelete`, UVs, optional
lightmap, `normal1` (22), `groupdelete2 *`, `SP_electricBox` (all prims), `material1`.

## 4. Hard-surface technique
Box + knife cuts as "edge loops" + extrude/inset on normal groups; door details by surface carving;
**D1** edge group by dihedral angle 88-91° → polybevel with exposed shape/size/divs (here the group is
`edgeBev1`, lowercase e, vs `EdgeBev1` in the sign tools).

## 5. How it stays procedural
No hand edits.
- **R7 `delete7`/`delete8` group `17` - real, bounded fragility.** The door face is picked by index after
  six knives; the index holds while every knife plane cuts the box. If `door_height` exceeds
  `elec_box_height` or `door_height2` exceeds half the width, a knife misses and prim 17 is a different
  face (inference). A `groupcreate` by bounding box of the knife values would be robust.
- **R1 `subnet1/transform3 scale 0`** - **false positive**: it is the documented collapse-to-point idiom
  (B4) for the lock attach point.
- Unflagged absolutes: knife z ±0.15, insets 0.08/0.042, raises 0.1/0.124, lock radius 0.1, detail
  depth 0.003 (B7 inconsistency); `knife2.origin y = -0.017619501799345016` is a drag value on an axis
  the knife ignores (harmless). `box1.consolidatepts = ch("../../elec_box_depth")` puts a size into a
  toggle (always on; slip).

## 6. Output contract
`ZoneNames`: group `SP_electricBox` → `s@name = "ElectricBoxBody"` (one zone; all prims, since
`groupdelete2 *` runs first). `shop_materialpath = ../mats/SP_electricBox`; vertex `Cd` per part from the
colour parms (door/vent/lock/top distinguishable only by colour); `uv`, optional `uv1`; vertex N cusp 22.

## 7. Idioms
**Knife cuts as parametric edge loops**, mirrored by referencing the sibling knife's origin ·
**candidate B3 refinement "carve a NURBS-converted face by (u,v) fractions"** to get proportional
sub-rectangles (vent, lock) · **bounding-object point group** from a measured `bound` · **attach point =
patch scaled 0 about centroid + fuse + `@N`** (B4) · **colour by group as the zone preview**
(`Cd` from colour parms, `use_color` switch).

## 8. Weak spots
- Index pick of the door face (R7); absolute detail sizes; dead parms; one zone for the whole box
  while five colour groups exist (`elbox_main`, `elbox_ext_top`, `door_side`, `door_lock`,
  `door_vent_details`) - the zone data is there and is thrown away by `groupdelete`.

## 9. Cross-tool contract
(a) Nested: none. (b) Consumes internally: `group1`, `group2`, `door_front`, `door_side`, `door_lock`,
`door_vent_details`, `elbox_ext_top`, `elbox_main`, `edgeBev1`, `SP_electricBox`. (c) Emits
`s@name "ElectricBoxBody"` (root `ZoneNames`), group `SP_electricBox`, `shop_materialpath`, `Cd`.
Lineage: `elbox_main` is referenced by TrashCanGenerator `create_graphic/color1` (copied node).

## 10. Lessons for a new tool in Jordan's style
- Use knives driven by parms as edge loops, and mirror them by referencing the twin's parm.
- Place panel details by carving a face's (u,v) domain - proportional by construction.
- Replace the `delete group 17` pick with a named group made from the knife parms.
- Keep the per-part groups to the end and map each to its own `s@name` instead of collapsing to one.
