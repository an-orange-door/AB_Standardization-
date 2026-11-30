# Study (short): AB::SpaceFillingCircuit::1.0 ("AB Space Filling Circuit") — motion graphics

Source `Sops/MotionGraphics/AB.SpaceFillingCircuit.1.0.hda` (24 nodes). Network `networks/SpaceFillingCircuit.md`;
check clean. Pass 2, group D. **Authorship:** listed by the lead as mostly another author's; the commented
solver-growth code style ("i@straight resets to zero any time a change of direction occurs…") reads like a
tutorial port (inference).

**What it does.** Grows circuit-like wires from a single point outward with a SOP Solver: `add1` (one point) →
`initial_conditions` (`v = normalize(P)`, `Cd` red, `i@straight = 0`) → `solver1` (`resimulate`, `startframe 1`;
the per-frame growth rule — step by `speed`, turn with `rotate_chance` after `steps_between_bends`, seeded by
`seed` — lives inside the solver, which is only partly visible in the extraction) → `group_ends` (points with
fewer than 2 neighbours) → `findshortestpath1` from `startpts` to `ends` → per-path `convert`/`refine` → `id` +
`WireColor` ramp → UVs → optional per-wire `sweep1` of a 0.1 `line1` (ribbon) inside `foreach_begin2`
(**template flag**, and `switch1 input = 0` typed, so the ribbon branch is unused) → `output0`.

**Procedural?** Time-dependent by design. Interface hazard: `startpts` default **`0-3`** is a literal point range
fed straight to `findshortestpath` (an H3-class literal living in the interface default, which the checker does not
scan). Ranges contradict defaults (`steps_between_bends` range 4–10, default 3; `seed` range 0.1234–1).

**Contract.** Consumes nothing. Emits polylines with `id`, `Cd`, `uv`; no `s@name`. Not nested.
