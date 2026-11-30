# Study (short): AB::CreateRGBNoise::1.0 ("AB Create RGB Noise") — component

Source `Sops/Utilities/AB.CreateRGBNoise.1.0.hda` (35 nodes). Network `networks/CreateRGBNoise.md`; check clean.
Pass 2, group D. **Nested by RockMaker ×4** (`/CreateAgate/CreateRGBNoise3/4`, `/LargeRock_02/CreateRGBNoise3/4`;
the second of each pair channel-references every parm of the first).

**What it does.** Writes an RGB **material-blend mask** into point `Cd` on input 0: `AddDTopMoss` groups upward
faces' points (`groupnormal`, `dir 0 1 0`, `angle 58.5` — "top moss"), `color1` black + `color2` colour on that
group → `attribvop1` mixes two flow noises (red/green/blue constant colours `1 0 0`, `0 1 0`, `0 0 1`; first noise
`freq1/offset1/amp/maxoctave/flow/flowrate/advect`, "Blue Noise" `freq/offset/amp2/rough/maxoctave2/flow2/...`, a
`fit` with typed src max 0.036) with the moss mask (input 1 = `color2`) → `attribblur1` (stock Attribute Blur parms
promoted: `method`, `iterations`, `mode`, `stepsize`, `pinborder`, `influencetype`) → `OUT`.

**Procedural?** Clean. Typed: moss angle 58.5°, fit range 0.036. Seeds are the noise offsets.

**Interface.** 25 parms flat with label/separator sections (Blue Noise Options, Blur Options); names are the stock
VOP/SOP names with numeric suffixes (`freq1`, `amp2`, `flow2`), so the nesting tool's channel references are long
(`ch("../CreateRGBNoise3/freq11")`). An `AddDTopMoss` angle parm is missing.

**Contract (for nesting tools).** Consumes any mesh on input 0 (needs point normals or computes from face normals
for `groupnormal`). Emits point `v@Cd` as an R/G/B channel mask (which channel carries which layer is not readable from the
extract; inferred: two noise layers plus the moss/top mask) — a texture-blend mask, not a display colour (inferred
from the pure R/G/B constants and the "moss" name). No groups kept beyond `AddDTopMoss`
(not deleted — leaks downstream); no `s@name`.
