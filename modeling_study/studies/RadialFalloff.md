# Study (short): AB::RadialFalloff::1.0 ("AB Radial Falloff") — component

Source `Sops/Utilities/AB.RadialFalloff.1.0.hda` (2 nodes). Network `networks/RadialFalloff.md`; check clean.
Pass 2, group D. **Nested by CityGridGenerator ×3** (`/CreatePattern_002/RadialFalloff2` and
`/CreatePattern_002_Copy/RadialFalloff2` with `min_dist 100`, `max_dist 4096`; `/CreateBaseGrid/RadialFalloff2`
with `min_dist 100`, `max_dist 600`).

**What it does.** One point wrangle `basic_falloff`: distance of each point from the **world origin** (`lookup_pt
= {0,0,0}` typed), clamped to `min_dist..max_dist` and normalised to 0–1, written to `Cd.r`; `Cd.g` and `Cd.b` are
set to 0. `lookup_dir` is computed and unused; the comment "Now we can do complement and falloff powers" has no
code after it (unfinished, inference).

**Procedural?** Clean. Fragility: the centre is fixed at the origin (no parm or second input) and the result
**overwrites `Cd`** (destroys any existing colour and uses colour as a data channel instead of a named float).

**Interface.** `min_dist` (1.91), `max_dist` (30) — defaults look dragged; consumers override them.

**Contract (for nesting tools).** Consumes point geometry (any; class point). Emits point `v@Cd = (falloff, 0, 0)`.
CityGridGenerator reads it downstream as a 0–1 mask (inferred from usage on `divide1` / `polyextrude1` outputs).
A named attribute (`f@falloff`) and a centre parm would make it a safer component.
