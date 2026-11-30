# Study (short): AB::Flocking::1.0 ("AB Flocking") — scatter / simulation

Source `Sops/Scatters/AB.Flocking.1.0.hda` (38 nodes). Network `networks/Flocking.md`; check 1 FAIL live, 2 REVIEW.
Pass 2, group D.

**What it does.** A boids flock: `pointgenerate1` (`npts`, 10 000) → `initial_state` wrangle (random positions in a
box `{-4,-3,-3}..{3,3,3}`, velocity `{-9,1,0}` + random, `accel`, `mass`, `id`, `N`, `up`, random `start_frame`
0–8 for wing-flap instancing) → `attribvop1` noise (`amp 15`) → `boid_solver` (SOP Solver, `substep 2`; cohesion /
alignment / separation / integration rules driven by the promoted `min/max_dist`, `max_accel`, `align_weight`,
`max_neighbors`, `min/max_dist2`, speed/accel limits — the solver's inner network is not in the extraction) →
`FLOCK_OUT`; `create_boid` builds a small bird (tube + extrude) → `copytopoints1` onto the flock → `BOID_COPY`;
`switch2` by `outputType` (Points / Boid) → `output0` → `OUT`. The display flag sits on `attribvop1`, not on the
output (viewport shows the pre-sim points — inferred authoring leftover).

**Procedural?** **H3 `/create_boid/group1 basegroup "0-48"` — real but local**: point range on a fixed-resolution
tube to pick the head/tail ring; stable while `tube1` is untouched. R7 `polyextrude1 group 1`, R1 `transform2
scale 0.3` — the bird's shape is a small hand-tuned model (acceptable as a stamp). `create_boid/attribwrangle2`
writes `v@orient = {0,0,1}` as a **3-vector** (orient must be a vector4 quaternion; inferred to be ignored or
mis-read by copy). Initial box, velocity and noise amplitude are typed. Comments in the VEX ("not worrying about
units here", "ptnum can change, but id should be unique") follow the widely circulated boids tutorial (inference).

**Interface.** `outputType`, `npts`, four labelled blocks (Cohesion, Alignment, "Seperation", Integration). Ranges
mostly 0–1 while defaults exceed them (`max_dist 100`, `max_speed_limit 12`). No seed.

**Contract.** Consumes nothing. Emits points with `v`, `accel`, `mass`, `id`, `N`, `up`, `start_frame` (Points
mode) or copied boid geometry (Boid mode); animated; no `s@name`.
