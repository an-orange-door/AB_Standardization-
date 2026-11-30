# Study (short): AB::RadialSmoothNoise::1.0 ("AB Radial Smooth Noise")

Source `Sops/Utilities/AB.RadialSmoothNoise.1.0.hda` (32 nodes). Network `networks/RadialSmoothNoise.md`; check 1
REVIEW (R3 `/grid1 size[0] = 1` beside `ch("sizex")` — minor, a square grid by expression). Pass 2, group D.

**What it does.** The same network as **CircularNoise** with an internal source instead of input 0: `grid1`
(1 × 1, 100 rows, `zx`) → `if_block_noise` (flow noise, `freq_fp 10` here vs 4.3 in CircularNoise, applied only
where `length(P) <= 0.369`, amp constant 0.1) → feedback `foreach` → `smooth1` (hand-built VOP neighbour average of
`Cd`) → `foreach_end1` (display flag; no `output0`).

**Procedural? / interface.** No hand edits; **no promoted parameters** (radius 0.369, noise, iterations all
internal). **Duplicate tool:** CircularNoise and RadialSmoothNoise share `if_block_noise`/`smooth1` node-for-node;
one should be removed or they should become one HDA with an optional input (demo-fallback idiom).

**Contract.** Consumes nothing. Emits a 1 m grid with a noised/smoothed attribute inside a 0.369 radius disc
(attribute inferred `Cd`); no `s@name`.
