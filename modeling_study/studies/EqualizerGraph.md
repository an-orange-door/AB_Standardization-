# Study (short): AB::EqualizerGraph::1.0 ("AB Equalizer Graph") — motion graphics

Source `Sops/MotionGraphics/AB.EqualizerGraph.1.0.hda` (26 nodes). Network `networks/EqualizerGraph.md`; check
clean. Pass 2, group D.

**What it does.** An animated audio-equalizer bar graph as line segments: `line7` (`dist`) resampled into
`num_lines` segments, a copy lifted by `max_height` (`xform13`) and displaced by noise (`vopsop4`: aanoise with
promoted `freq` (4-vector), `amp`, `rough`, `maxoctave`, and **`offset z = $F * 0.01`** — the bars animate over
time), `skin2` between base and top → `carve3` breakpoints → one vertical line per segment → UVs → `vopsop6`
colour from the `colors` ramp along `uv` → `attribcreate7` `width` (for curve rendering) → `output0`.

**Procedural?** Clean; all sizes/counts promoted, heights derived from `max_height` × noise. Time dependence is the
purpose (MotionGraphics category); the animation speed (0.01 per frame) is typed and should be a parm.

**Interface.** 11 parms flat with a label/separator noise block; snake_case. Good minimal UI.

**Contract.** Consumes nothing. Emits open polylines with point `Cd`, `uv`, `width`; no `s@name`. Not nested.

**Idiom.** "Skin two copies of a resampled line, then carve at breakpoints" = N vertical bars with one noise — the
same skin-and-carve rail trick as WiresWithRings and CreateCircuitCurves.
