# Study (short): AB::VexBrancher::1.0 ("AB Vex Brancher")

Source `Sops/Modeling/AB.VexBrancher.1.0.hda` (30 nodes). Network `networks/VexBrancher.md`; check 1 FAIL live, 1
REVIEW. Pass 2, group D.

**What it does.** A growth/branching effect on a point cloud: 10 000 points scattered on a 10 m grid (or a pig head,
`switch1 input = 0` typed), three seed points made `@active = 1`, a curl-noise vector field per point
(`attribvop1`, `freq 0.4`, optional "vis noise" `condition` toggle), then a **SOP Solver** (`solver1`, `substep 2`)
grows the active set frame by frame (inferred: nearest-neighbour infection writing `age`); after the solver `age` is
normalised by its detail max (`attribpromote1` → `maxage`) and coloured `Cd = chramp('ramp', 1-age)` → `clean1`
→ `BRANCH_OUT` (display flag; no `output0`). The solver's inner network is **not present in the extraction** (only
the root and `attribvop1` are described), so the growth rule could not be read — reported as not determinable.

**Procedural?** **H3 `/attribwrangle1 group "200 7900 4000"` — real**: the growth seeds are three hard-coded point
numbers of a seed-0 scatter; any change to the source or count moves them. R3 `grid1 size[0] = 10` (second
component `ch("sizex")`) — minor. Time-dependent by design (solver), so the shape depends on the current frame.

**Interface.** **No promoted parameters.** To be a tool it needs: input geometry, seed selection (group or count +
seed), point count, noise frequency/strength, growth speed/frame, colour ramp.

**Contract.** Consumes nothing (internal sources). Emits points with `active`, `age` (0–1), `Cd`, noise vector; no
`s@name`. Not nested.
