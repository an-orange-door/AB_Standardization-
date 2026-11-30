# Study (short): AB::MultiAxisPointScatter::1.0 ("AB Multi Axis Point Scatter") — scatter / motion graphics

Source `Sops/Scatters/AB.MultiAxisPointScatter.1.0.hda` (25 nodes). Network `networks/MultiAxisPointScatter.md`;
check clean. Pass 2, group D.

**What it does.** An animated "exploding clusters" point effect: a sphere (`rows 100`) → fog VDB (0.05) → dense
points (`pointsfromvolume1`, sep 0.02) with a flow-noise VOP that removes points (`removepoint` by a noise threshold)
→ coarse cluster centres (`pointsfromvolume2`, sep 0.16; `i@cluster = ptnum`, `v@Pcenter = P`) →
`attribtransfer1` assigns each dense point its cluster → `color1` by `cluster` → `attribwrangle2`: per cluster a
random time offset (`random(cluster) * randomness`), `time = (@Time * speed + offset) % 1`, points lerp toward
`P + Pcenter * separate` by `timeramp(time)` and scale away from the centre by `scale * scaletimeramp(time)` →
`attribwrangle3` removes `ratio` of the points at random. Self-contained VEX; looping animation (`% 1`).

**Procedural?** Clean; time-dependent by design (`@Time`). Typed: sphere resolution, voxel sizes and separations.
Defaults are unusual magic values (`scale 5.65`, `separate 3.27`, `randomness 4.82`, `ratio 0.281`) — dragged
values saved as defaults (inference).

**Interface.** `scale`, `separate`, `randomness`, `speed`, `timeramp`, `scaletimeramp`, `ratio` (label lower-case
"ratio"). No input — the source shape is an internal sphere; no seed.

**Contract.** Consumes nothing. Emits animated points with `cluster`, `Pcenter`, `Cd`; no `s@name`.
