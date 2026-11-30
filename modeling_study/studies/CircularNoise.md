# Study (short): AB::CircularNoise::1.0 ("AB Circular Noise")

Source `Sops/Utilities/AB.CircularNoise.1.0.hda` (32 nodes). Network `networks/CircularNoise.md`; check clean.
Pass 2, group D.

**What it does.** A processor on input 0: `if_block_noise` (attribvop) adds flow noise (`aaflownoise`, `freq_fp 4.3`
typed, amplitude constant 0.1) only where `length(P) <= 0.369` (typed `compare`) — i.e. inside a circle of radius
0.369 around the origin — then a feedback `foreach` loop runs `smooth1` (a hand-built VOP neighbour-average of `Cd`
using `neighbours`/`neighbourcount` for-loops) for the loop's iteration count → `OUT`.

**Procedural? / interface.** No hand edits, but **no promoted parameters**: radius 0.369, noise frequency/amp and
the smoothing iteration count are all inside VOPs; the circle centre is the origin. To be a tool it needs `Radius`,
`Center`, `NoiseAmp`, `NoiseFreq`, `SmoothIterations`. The custom smoothing VOP duplicates the stock Attribute Blur
SOP (which CreateRGBNoise uses).

**Contract.** Consumes input 0 points/mesh (with or without `Cd`; noise is applied to the VOP's output binding —
inferred `Cd`/`P`, not determinable without the VOP outputs). Emits the input with modified attributes; no
`s@name`. Not nested.
