# Study: AB::PlanterGenerator::2.0

Source `Sops/CityProps/AB.PlanterGenerator.2.0.hda`, 68 nodes, nests `AB::GroupWalls::2.0` (a 7-node
`Sops/BuildingHelpers` utility), not nested by other tools. Description `networks/PlanterGenerator.md`;
check `networks/PlanterGenerator.check.md`: FAIL 8 (all live), REVIEW 6 (all live). GroupWalls has no
network description in `networks/`; its contents were read from `C:/abtmp/mx/GroupWalls_2.0/.../hdaroot`
(six groupcreate nodes `x1 x2 y1 y2 z1 z2`, normal-direction groups, `y1 = dir 0 1 0`, `y2 = 0 -1 0`).

## 1. What it makes
One fixed concrete planter filled with dirt: a three-lobed body made by intersecting three cylinders,
sliced by a box, with a plinth at the base and a noisy soil surface. One variant subnet
`UP_ConcretePlanter_001` → `UP_ConcretePlanterOut_001` null → template root tail. There are **no size
parms**; scale comes from literals (`circle1` radius 1, copies scaled 1.4 at `t 2 0 1` and `t 0 0 2`,
extrude 6, cutter box 8 x 4.5 x 8) - real-world size not determinable offline.

## 2. Interface
Only the template toggles: `uv_layout_on` (dead - no reference), `lightmaps_on` (dead), `vis_uv`,
`use_color`, `tool_mode_on` (dead). The asset has no modelling parameters at all.

## 3. Order of construction
`circle1` (poly, 44 div, zx) + two scaled, offset copies (`transform1/2`, R1) → `polyextrude1` 6 →
`boolean1` intersect (three cylinders → lobed prism) → `GroupWalls1` → `delete1` drops `y*` (caps) →
`polyfill1` → `polyextrude2` on **prim `91`** (the new fill face) inset 0.2 → `polyextrude3`
`-3.2691300000000001` (soil well) → `boolean2` subtract `edit1` (a box whose points `0 5` were dragged
`ty -3.4444208145141602` - the slanted cut) → split by `extrudeFront`:
- Soil (`delete3`): centred with `transform3` (`addattrib on`) → `divide1` brick 0.2 → random colour by
  `attribtransfer`/`attribblur` → `uvunwrap1` → `attribvop1` (P += abs(aanoise(P))) → `attribdelete1` →
  `transformbyattrib1` (puts it back where `transform3` took it from) → `edit2` (point `115` nudged) →
  `attribcreate2 path = /UP_ConcretePlanter_001/Dirt`.
- Concrete (`delete2`): `Seam1` (literal edge list) → `uvflatten1` → bottom faces (`group1`) inset 0.2 and
  extruded 0.202 (plinth) → `Seam2`/`uvflatten2`; body `EdgeBev1` (literal edge list) → `polybevel1` 0.03
  round; `fuse1` → `EdgeBev2` (literal list) → `polybevel2` → `attribcreate1 path =
  /UP_ConcretePlanter_001/Concrete`.
`merge4` → `normal1` (22) → `uvlayout1` → `attribdelete3` → `transform6` (`-$CEX -$YMIN -$CEZ`).

## 4. Hard-surface technique
CSG: **boolean intersect of extruded primitives** to make a lobed plan shape, boolean subtract for the
cut - a different construction family from the profile/sweep tools. Bevels and seams by hand-picked edge
lists (not D1's angle groups). Soil by brick-divide + VOP noise displacement.

## 5. How it stays procedural
It does not; it is a single hand-finished asset.
- **H1 `edit1`, `edit2` (gdelta) - real.** `edit1` shapes the cutter box; `edit2` moves one soil point.
- **H3 `Seam1`, `Seam2`, `EdgeBev1`, `EdgeBev2` literal edge lists - real**; they bind to the boolean
  output topology and would break if `circle1.divs` (44) changed.
- **R7 `polyextrude2` group `91`, `polyfill1` `0`** - real (`91` is the post-boolean fill face).
- **R1 `transform1/2`** - real placement literals defining the lobes.
- `color3 group = @name=PlanterConcrete`, `color4 group = @name=PlanterDirt` filter on `s@name`
  values that **no node creates** (the tool writes `s@path`); these colours never apply (inferred).

## 6. Output contract
**No `s@name`.** Emits `s@path` = `/UP_ConcretePlanter_001/Concrete` and `/UP_ConcretePlanter_001/Dirt`
(prim string attribute via `attribcreate`), `uv` (flattened + laid out), vertex N; groups and Cd removed;
centred and grounded. No material. The 2026-11-30 release prep did not add `ZoneNames` here, so the
planter is outside the zone standard.

## 7. Idioms
**Boolean intersect of extruded circles** for a plan shape (candidate new A-pattern, "CSG plan form") ·
**centre → local op → `transformbyattrib` restore** (`transform3 addattrib` + `transformbyattrib1`) -
candidate new pattern for noise that must be origin-relative · **path attribute as part identity**
(`s@path`, not `s@name` - inconsistent with E) · **GroupWalls nested for normal-direction groups**
(the trash-can `x1..y2` idiom packaged as an HDA).

## 8. Weak spots
- No parameters; hand-picked edges and gdelta edits; zone standard absent; colour-by-`@name` dead.
- A building helper (`GroupWalls`) nested in a city prop - same cross-category dependency as Highway.

## 9. Cross-tool contract
(a) Nested `AB::GroupWalls::2.0` (no parms driven; locked). (b) Consumes from it the group glob `y*`
(`delete1`); internally `extrudeFront`, `extrudeFront1`, `group1`, `Seam*`, `EdgeBev1/2`; expects
`s@name` values `PlanterConcrete`, `PlanterDirt` that are never written. (c) Emits `s@path` (two values
above), `uv`, `N`; no zones, groups or attach points.

## 10. Lessons for a new tool in Jordan's style
- CSG plan shapes are fine, but select the resulting faces by normal/angle (GroupWalls, D1), never by index.
- Expose the lobe radius, height and soil depth as parms; make the plinth/insets ratios.
- Emit `s@name` (e.g. `PlanterConcrete`, `PlanterDirt` - the names the colour nodes already expect).
- Keep the centre-then-restore trick for local noise; it is clean and procedural.
