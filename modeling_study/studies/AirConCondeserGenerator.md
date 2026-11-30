# Study: AB::AirConCondeserGenerator::3.0 (file 1.0)

Source `Sops/BuildingProps/AB.AirConCondeserGenerator.1.0.hda` — operator `AB::AirConCondeserGenerator::3.0`,
label "AB Air-Con Condeser" (filename 1.0 ≠ internal 3.0; name misspelt "Condeser"). 90 nodes, no nested HDAs.
Description `networks/AirConCondeserGenerator.md`; check `networks/AirConCondeserGenerator.check.md`: FAIL 0,
REVIEW 5 (all live), INFO 4.

## 1. What it makes
A single rooftop/wall air-conditioner condenser box with circular fan openings on its front face and recessed
fan discs. Fixed size: `AC_create_base/box1` size `2.35 × ch("sizex")*2 × 1` — the Y size reads the box's
**own** `sizex`, so the unit is 2.35 × 4.70 × 1 m (inferred from the expression; not cooked). No size parm
is exposed. A second part `create_ac_duct` (a 1 m `box1` → empty `material1`) exists but `AC_DUCT_OUT` has no
consumer — **dead**.

## 2. Interface
Seven parms, almost none wired: `MaterialStyle` (Principled/Unreal/**Unity**), `PropTypeToolMode` (hidewhen
`ToolModeOn != 1`), `ToolModeOn`, `uv_layout_on`, `light_map_uvs`, `vis_uvs`, `use_color`. Only `vis_uvs`
(`/vis_uv` switch) and `use_color` (`/switch3`) are referenced. `MaterialStyle`, `PropTypeToolMode`,
`ToolModeOn`, `uv_layout_on`, `light_map_uvs` are **dead parms**: no node reads them (grep of the network).
snake_case names (older style, F). No dimension, fan-count or fan-size parms at all.

## 3. Order of construction
Root: `create_ac_condensers` → `AC_COND_OUT` → `vis_uv` (uvquickshade) → `attribdelete1` (Cd) / `switch3`
(`use_color`) → `output0`. Inside `create_ac_condensers` (C1 part-subnet → `*_OUT` null → relative merge):
1. `AC_create_base`: `box1` → `transform1` (`ty = -$YMIN`, B6) → four `groupcreate` by normal direction
   `x1` (+X), `x2` (−X), `z1` (+Z), `z2` (−Z), each named `` `opname(".") `` (C4) → `AC_BASE_OUT`.
2. `create_cutters`: `object_merge1 ../../AC_BASE_OUT` → `delete1` keep `z2` (front face) → `facet1` unique →
   `primitive1` scale `0.65` (uniform via `ch("sx")`) → `delete2` keep prim `0` → `polyextrude1` dist
   0.2715 → used only as a **template**: `tube1` (24 cols) is fitted to it by expression (`tube1` has an
   input, so bbox-fit is inferred) → `transform2` (`-$CEX -$CEY -$ZMIN`). Points to copy onto come from
   `normal1` → `primitive2` (**scale 0** about centroid, collapses each face to a point) → `fuse1` →
   `copytopoints1` (tube onto points) → `transform3` `tz 0.13496` → `CUTTERS_OUT`.
3. `boolean1` subtract (B − A: base minus cutters) = the shell with holes; `boolean2` **intersect** of the
   same pair = the disc faces inside the holes → `z3` (faces −Z) → `delete3` keep → `create_fans`.
4. `create_fans`: `foreach_begin1` (by piece) → `polyextrude2` inset 0.029 → split front/back by
   `extrudeFront` → nested inset/extrude chains (`polyextrude3` dist −0.0926, `polyextrude4` inset 0.335,
   `grouprange1` every other prim → `delete6`, `polyextrude5` inset 0.04, `transform6/8` scale 0.7 about
   `$CE*`, `transform5/7` tz = `-(ch("../polyextrude3/dist")*0.5|0.25)`) → `reverse` → `merge1` →
   `foreach_end1`. Fan grille/hub/blade-ring built purely by inset-extrude of the cut disc.
5. `merge3` (shell + fans) → `transform5 ry 180` → `material1` (empty path) → `output0`.

## 4. Hard-surface technique
Box + boolean cut by tubes; the cut-out caps reused as the fan parts (**candidate new pattern
"boolean intersect harvests the cut faces as the next part"** — not in v001). Fans are inset/extrude
rings per piece inside a for-each (**candidate "for-each-piece inset/extrude detailing"**). Collapse-to-point
by `primitive2 s 0` about centroid = the B4 attach-point idiom, here used to place cutters on faces. No
bevels, no UVs (no uvunwrap/uvflatten anywhere), one `normal1` only on the point source.

## 5. How it stays procedural
No FAIL. Live REVIEW, judged:
- R1 `create_fans/transform6`, `transform8` scale 0.7 — **acceptable** (B7 ratio about centroid).
- R1 `create_cutters/transform3` tz 0.13496 — **real**: a dragged-handle float pushing cutters forward; should
  be derived from `polyextrude1/dist` (it is ~half of 0.2715 — inferred intent `dist*0.5`).
- R3 `AC_create_base/box1` size 2.35/expr/1 — **real but mild**: the absolute size is the whole asset's size and
  is not exposed; self-reference `ch("sizex")*2` is a proportion.
- R7 `create_cutters/delete2 group 0` — **acceptable/fragile**: keeps the first faceted prim; with `delete1`
  leaving a single −Z face it is deterministic, but it would silently pick one if `divrate` changed.
Unflagged absolutes: `polyextrude1 dist 0.2715…`, `polyextrude3 dist −0.0926…` (handle-dragged values),
insets 0.029/0.335/0.04 — absolute metres on a fixed-size box; fine until a size parm exists.

## 6. Output contract
**No `s@name`**, no groups cleaned (`x1/x2/z1/z2/z3/extrudeFront*` and `group1` all leak), `material1` path
empty, `Cd` only from uvquickshade preview. No pack, no normals at output.

## 7. Idioms
**Group faces by axis normal, named by opname** · **collapse face to point (scale 0) → copy cutters** ·
**boolean subtract + intersect from the same pair** · **for-each piece inset/extrude** · `ty=-$YMIN` ground.

## 8. Weak spots
- Fixed size; 5 of 7 parms dead; MaterialStyle menu offers Unity but nothing is wired.
- Dead `create_ac_duct` part and two `mats` matnets of empty `principledshadercore` (`RP_1..6`) ×2.
- Leaked groups, no zones, no UVs — does not meet the E output contract.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes: only its own groups `z2`, `z3`, `extrudeFront`, `extrudeFront1`,
`group1`. (c) Emits: nothing named — no `s@name`, no attach points. Groups `x1 x2 z1 z2 z3` leak to output
(inferred from absence of `groupdelete`). Downstream (RooftopMechanicals?) cannot zone it by name.

## 10. Lessons for a new tool in Jordan's style
- Derive cutter depth from the extrude it cuts (`ch("../polyextrude1/dist")*0.5`), never a dragged float.
- Reuse boolean intersect output as the inset part — one cut gives both hole and plug.
- Expose the box size and fan count; drive fan points from a grid/line, not from faceted faces.
- Stamp `s@name` (e.g. Housing/FanGrille) and `groupdelete` before output; delete dead parms or wire them.
