# Study (short): AB::RadialScatter::1.5 ("AB Radial Scatter")

Source `Sops/Utilities/AB.RadialScatter.1.5.hda` (20 nodes). Network `networks/RadialScatter.md`; check clean.
Pass 2, group D. **Authorship:** the lead notes parts are another author's; the promoted block is the stock Scatter
and Triangulate 2D parm sets verbatim (`emergencylimit`, `relaxiterations`, `scaleradiiby`, `maxradius`,
`minedgelength`, `minangle`, `maxnewpts`, `randseed`), which is consistent with that.

**What it does.** A radially graded point scatter on a disc: `circle1` (`scale`, `divs`) → `triangulate2d1`
(`triangulate2d::3.0`, refinement by `minedgelength`/`minangle`/`maxnewpts`) → `attribvop1` writes `density` =
`gradient` ramp of the normalised distance from the centre (`length` → `fit` → ramp) plus `aanoise` (amp −0.3 typed)
→ `scatter2` (`usedensityattrib`, `npts`, `seed`, relax parms) → `OUT` (display flag; no `output0`).

**Procedural?** Clean. Defaults out of range (`minangle 89` with range 0–30; `divs 100` with 1–50); noise amplitude
typed.

**Interface.** 13 parms, mostly stock names/labels ("Global Seed" float, "Force Total Count"); `gradient` ramp is the
designed control.

**Contract.** Consumes nothing (no input; the disc is internal). Emits scattered points (with `density`, inferred
carried by scatter); no `s@name`. Not nested in the extracted set.

**Idiom.** "Density attribute from a ramp of normalised radius, then density-scatter" — the radial version of
RockClumps' curvature-driven density.
