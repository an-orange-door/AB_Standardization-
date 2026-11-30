# Study (short): AB::ColorByVelocity::1.0 ("AB Color By Vel")

Source `Sops/Utilities/AB.ColorByVelocity.1.0.hda` (22 nodes). Network `networks/ColorByVelocity.md`; check clean.
Pass 2, group D.

**What it does.** One attribvop that colours simulation points/volumes-as-points by velocity: `v` (inferred bound
input) → `fit1` (`srcmin/srcmax` → `destmin/destmax`, vector) → `pow1` (`exp` "el Fit Power", sic) → three RGB ramps
(`ramp1..3`, one per component, summed) or, through `switch1`, `vorticity` (imported, `fit2` 0–20 typed) into
`VorticityRamp` → `Cd`. A VFX look-dev helper.

**Procedural?** Clean. The switch selecting velocity vs vorticity has no promoted control visible in the interface
(inferred constant inside the VOP); vorticity range 0–20 typed.

**Interface.** Ramps named `ramp1`, `ramp2`, `ramp3` with **empty/auto labels** ("ramp1"…), the stock long labels of
the fit VOP ("Minimum Value In Source Range"), and `exp` labelled "el Fit Power". Ordered ramp2, ramp1, ramp3.

**Contract.** Consumes points with `v` (and optional `vorticity`). Emits point `Cd`; nothing else changed; no
`s@name`. Not nested.
