# Study: AB::Object/LightningMaker::1.5 (Obj-level VFX tool)

Source `Obj/VFX/AB.LightningMaker.1.5.hda` (126 nodes). Description `networks/LightningMaker.md`; check
`networks/LightningMaker.check.md` (1 FAIL live; 10 REVIEW). Pass 2, group D. An **object-level** HDA: a subnet
of `geo` objects (`geom_source`, `geom_target`, `ground`, `sim_lightning`) plus a CHOP net — a scene rig more
than a SOP generator.

## 1. What it makes
Animated, branching lightning bolts from a source sphere (bobbing by CHOP noise) to four target spheres, as
polywire tubes with width/colour ramps and surface noise, cached over 240 frames. Stages: source/targets → ray
directions → POP particles travel source→targets → trails become lines → probabilistic branching loop → noise →
polywire → colour → cache.

## 2. Construction
- **Rig objects:** `geom_source` (0.5 sphere; object `ty = chop("../chops/NOISE_O1_out/chan1")` — animated),
  `geom_target` (four unit spheres at hand-placed positions, `assemble1`), `ground` (100 m grid, unused by the
  sim — inferred), `chops` (sparse `noise1` → `math1` → `NOISE_O1_out`).
- `sim_lightning`: `get_source`/`get_targets` object merges → `ray1` + `calc_dir` (`@N = hit − P`) → `ray2`
  project → keep non-source points → `v = N` → `SOURCES` → `popnet` (DOP) → `ray3`/`ray4` snap particles to
  targets/source → `add1` builds lines by `id` → `LIGHTNING_LINES` → `polyframe1` → `resample1 length`.
- **Branching (feedback loop):** `initial_parms` writes `prob`, `width`, `pscale`, `blend` from four ramps over
  `curveu` (each `fit` to min/max parms) → `repeat_begin1` (feedback, `iterations`) → `calc_prob`
  `group_root = rand(ptnum + id*overall_seed*iteration) < prob` → `rand_n` (cone `coneangle`, `powerbias`),
  `rand_pscale`, `rand_width` (ramps + fit parms) → `copytopoints1` of a 2-point `line1` (width 1) on the roots →
  `resample2` → merge → loop. A non-loop variant (`copy1` 18 copies → `rand_*1` → `copytopoints2` → `ray5`) also
  exists.
- **Finish:** `create_line_noise` (line noise parms) → `polywire1` (radius from `width`) → `create_surf_noise` /
  `attribvop1` → `color1` (`color_ramp`) → `cache1` (`maxframes 240`, `index $F`) → `OUT`; `SEED` null.

## 3. Placement, proportions, randomness
Bolt paths derive from the source/target geometry and the particle sim; branch density, width and size follow
ramps over `curveu` (proportional along the bolt). Seeds: `overall_seed` on `calc_prob` (spare), CHOP noise
`seed 1`. Target positions are typed (see 4).

## 4. Procedural? (checker judged)
- **H5 `/sim_lightning/popnet/popsolver` (`popsolver::2.0`) — real**: a type version not shipped with Houdini
  22.0.368; the POP sim will not load as authored (needs re-creation with the current POP solver).
- **R1 ×4 `geom_target/transform1..4` — acceptable for a rig**: hand-placed target spheres are scene layout, not
  model geometry — but they should be an input or object-merge parm so users strike their own targets.
- R7 `attribwrangle1/2/3 group 0` — first point of a 2-point line, acceptable.
- **R8 ×3 `/chops/*` marked dead — checker false-dead**: `geom_source` reads the chopnet via
  `chop("../chops/NOISE_O1_out/chan1")` at object level; reachability ignores object-level `chop()` references.
- Animated by design (CHOP, POP sim, `cache1 $F`) — VFX category, outside the modeling rule set.

## 5. Interface
Stock object Transform and Subnet folders (inherited from an object subnet), then Initial Parameters (`length`,
four ramp+min/max groups `prob/width/pscale/blend`, `color_ramp`), Randomness (`iterations` "Branch Interations",
`coneangle`, `powerbias`, `rand_pscale_ramp`, fits), Noise (Line Noise `line_*` with a doubled
`line_line_advect`, Surface Noise). No source/target inputs, no seed on the interface (`overall_seed` hidden).

## 6. Cross-tool contract
- **Consumes:** nothing external (targets and source are internal objects).
- **Emits:** `sim_lightning` geometry: polywire tubes with point `Cd`, `width`, `pscale`, `blend`, `prob`
  (inferred kept — `attribdelete1` contents not shown here), animated over frames; no `s@name`.

## 7. Lessons for building a new tool in Jordan's style
1. Branching as a feedback loop with a probability ramp over `curveu` — compact and fully parametric.
2. Every per-branch quantity as `fit(chramp(..., curveu), 0, 1, min, max)` — ramp × range is his standard
   "shape over length" control (also in RockMaker, FloatingIslands).
3. Expose user-supplied source/targets (object paths or SOP inputs) instead of hand-placed internal spheres.
