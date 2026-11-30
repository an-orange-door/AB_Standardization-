# Study (short): AB::RadialScatterVex::1.0 ("AB Radial Scatter Vex")

Source `Sops/Scatters/AB.RadialScatterVex.1.0.hda` (3 nodes). Network `networks/RadialScatterVex.md`; check clean.
Pass 2, group D.

**What it does.** `pointgenerate1` (`npts`) → point wrangle: `@Cd = rand(@ptnum * seed)`; angle = `Cd.r * 2π`,
radius = `pow(Cd.b, exponent)`; `@P = vop_frompolar(0, radial, radius)` (`#include <voplib.h>`); `Cd.g = Cd.r`.
A disc of points whose radial density is shaped by `exponent` (small exponent → points pushed to the rim). Unit
radius, self-contained VEX.

**Procedural?** Clean. Fragility: `rand(@ptnum * seed)` — with `seed = 0` every point gets `rand(0)` and collapses
to one position (inferred from the expression); use `rand(@ptnum + seed*…)` or a vector seed. `vop_frompolar` takes
(radius-is-1st?) arguments in VOP order — orientation of the disc not verified offline.

**Interface.** `npts`, `exponent`, `seed`, and the wrangle's stock `vex_precision` promoted (unusual to expose).

**Contract.** Consumes nothing. Emits points with `Cd` (random channels reused as parameters); no `s@name`.
Compare RadialScatter (density-scatter on a triangulated disc) — two tools for the same job.
