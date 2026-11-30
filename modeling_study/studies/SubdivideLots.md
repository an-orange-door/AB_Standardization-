# Study: AB::SubdivideLots::2.0

Source `Sops/CityGen/AB.SubdivideLots.2.0.hda`, 87 nodes (69 at root + `BRUTE_FORCE_REMOVE_SHARED_EDGES`
17). Description `networks/SubdivideLots.md`; check `networks/SubdivideLots.check.md`: FAIL 3 (live 1 by the
checker — but see §5), REVIEW 1. Pass 2, group C.

## 1. What it makes
Splits a 2D block polygon (input 0, labelled "2D Polygon") into lots, coloured per lot. Two methods
(`MethodChoice`): **Method 01** recursive plane cuts (longest-edge or world-XZ aligned), optional k-means
clustering of lots; **Method 02** recursive quad subdivision by flow noise. Lineage: the asset carries
`OnCreated` calling `labutils.send_on_create_analytics`, a `lotsubdivision.mp4` section, and SideFX-style
snake_case node names (`aim_normal_to_other_point`, `BRUTE_FORCE_REMOVE_SHARED_EDGES`, `DO_NOT_DELETE`)
— inference: Method 01 is the SideFX Labs Lot Subdivision network adopted under AB::, Method 02 is
Jordan's addition.

## 2. Interface
`MethodChoice` (Method 01 / 02) → `switch5`. Method 01 folder: `alignment` (Longest Edge / Bounding Box XZ),
`min_lot_size` 5, `iterations` 10, `shape_seed`, `irregularity` 0.3, `vertical_bias`, `vertical_packing`,
`cluster_lots` + `number_of_clusters` 50 + `seed` (disablewhen-gated), all with help text. Method 02:
`iterations2` 3, `iterations3` 1, `Ramp_Color`. Global `AreaDelete` 100 ("Small Area Size"). Not wired:
Method 02's noise `time`/`seed` are **spare parms on the wrangles** (`primitivewrangle1 time 0.463
seed 0.355`, `primitivewrangle2 time 0.463 seed 0.488`) and `attribwrangle3 Seed_RampColor 4` — typed, not
promoted. `transform1` (pivot `ch("../AreaDelete")`) is unwired — a parked parm holder (inference).

## 3. Order of construction
Method 01: `IN` → `null1` → feedback loop `foreach_begin2/end2` (`iterations`) around a per-piece loop
`foreach_begin1/end1`: `IN_PIECE` → `remove_inline` → `unroll` → `edge_to_primitives` (carve all
breakpoints) → `perimeter_measure` → keep the longest edge (`get_max_perimeter` →
`remove_non_max_perimeter` blast by `@perimeter==detail(max)`) → `aim_normal_to_other_point` (N along edge)
→ `extra_middle_point` (carve at `0.5 ± irregularity` random by seed+iteration) or, for `alignment 1`,
`add1` (centroid ± random offset) with N = X or Z chosen by aspect × `vertical_bias` (`switch2`) →
`CUT_POINT` null → `clip1` (both sides, plane origin/dir read by `point("../CUT_POINT", ...)`) →
`switch1` stops cutting when `measure2` area < `min_lot_size × max(1, detail Cd)`.
Vertical packing: `divide1` → `labs::color_gradient` → `labs::color_adjustment` (`gamma =
vertical_packing`) → `BETTER_ATTR_TRANSFER` (xyzdist/primuv Cd) → `switch4` → `promote_cd_to_detail` →
`DO_NOT_DELETE` — a **per-region min-size multiplier read by expression**.
Clusters: `cluster_points` (k-means, `number_of_clusters`, `seed`) → `promote_to_primitive` → per cluster
`BRUTE_FORCE_REMOVE_SHARED_EDGES` (expand inset −0.0001 → extrude 0.1 → boolean union with itself → clip
at 0 → cap → keep cap → contract back) → `on_cluster_lots` switch → `add_random_color` → `color2`.
Method 02: `compile_begin1` → feedback loop (`iterations2`) of `primitivewrangle1` (splits each quad into 4
at flow-noise fractions) → per-piece feedback (`iterations3`) of `primitivewrangle2` → `attribwrangle2`
`i@id = iteration` → `compile_end1` → `attribwrangle3` (Cd from `Ramp_Color` by `rand(@id*Seed)`).
Both → `switch5` → `attribdelete1` (`id`) → `attribpromote1` (Cd → prim) → `measure1` (area) →
`groupexpression1` **`AreaGroup`** (`@area < AreaDelete`) → `color3` black → `output1`.

## 4. Technique
Layout, not hard surface. **Recursive bisection** with a seeded cut fraction is the core idiom (candidate
grammar pattern "L1 recursive split by longest edge"). Method 02's quad split is a lerp-grid wrangle.

## 5. How it stays procedural / findings
Fully seed-driven; no hand edits. Checker:
- **H5 `labs::delete_small_parts`** (live) — real release blocker (Labs dependency).
- **H5 `labs::color_gradient`, `labs::color_adjustment`** marked **dead — a checker false negative**: they are
  not wired to the output, but `switch1` reads them through `detail("../promote_cd_to_detail", "Cd", 0)`
  whenever `vertical_packing != 1`. The checker's reachability ignores node references in expressions
  (`detail()`, `point()`, `prim()`); `CUT_POINT` and `measure2` are live the same way. Proposed checker
  fix: treat `"../Node"` strings in expressions as edges.
- R7 `cap_it groups 0` — the single cap patch of a polyfill; fixed by construction, acceptable.
- Method 02 noise seed/time typed on the nodes — real interface gap.

## 6. Output contract
Lot polygons with prim `Cd` (random per lot, black for small lots), prim `area`, prim `perimeter`,
`rand_color` (Method 01), `cluster` (clustered), group **`AreaGroup`** (lots under `AreaDelete`). No `s@name`;
no lot id attribute in Method 01 (Method 02's `id` is deleted by `attribdelete1`).

## 7. Idioms
**Feedback for-each around per-piece for-each = recursive subdivision** · **seed + iteration metadata in
`rand()`** · **cut plane carried as a point with `N` in a named null (`CUT_POINT`) and read by expression** ·
**mark-don't-delete (`AreaGroup` + black) for small results** · **boolean-union-with-self to dissolve
shared edges**.

## 8. Weak spots
Labs dependency (3 nodes); `AreaGroup` lots are only coloured, not removed — consumers must act on the
group; output has no stable lot id; Method 02 seeds not exposed.

## 9. Cross-tool contract
(a) Nested: `labs::delete_small_parts` x1, `labs::color_gradient` x1, `labs::color_adjustment` x1; no AB
types. (b) Consumes only input 0 polygons (no names). (c) Emits prim `Cd`, `area`, `perimeter`,
`rand_color`, `cluster`, group `AreaGroup`. **Nested by CityGridGenerator** (`ProcessPlanes/SubdivideLots1`,
**unlocked**, all eight Method-01 parms passed through, `Ramp_Color` keys set to red/green/blue/yellow/cyan);
the pure lot colours it emits (black + the `color2` constant ramp) are the class ids CityGenerator's
`PreProcessBlocks` partitions on — colour is the de-facto API of this tool (see CityGenerator §9).
CityGenerator and SingleBlockGenerator do not nest it.

## 10. Lessons for a new tool in Jordan's style
- Recursive split = feedback loop + per-piece loop + seed×iteration; publish the cut as a point with `N`.
- Emit a stable `i@lot_id` and leave deletion decisions to a downstream group/flag (as `AreaGroup` does).
- Promote every random control (seed, time) to the HDA; replace Labs helpers with stock SOPs before release.
