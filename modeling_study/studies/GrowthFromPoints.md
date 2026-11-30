# Study (short): AB::GrowthFromPoints::1.0 ("AB Growth From Points") — motion graphics

Source `Sops/MotionGraphics/AB.GrowthFromPoints.1.0.hda` (69 nodes). Network `networks/GrowthFromPoints.md`; check
clean (I1 only). Pass 2, group D.

**What it does.** A space-colonisation style growth (inferred from the "seed"/"food" naming): "food" points are
scattered on the input surface (`GeoType` Surface: `scatter2` with a noise-driven density from `attribvop1`) or in its
volume (`ProcessVolume` → `scatter3`), with a 0.5-radius sphere as fallback when the input is empty
(`switch4 input = npoints("../INPUT_1/") == 0` — demo-fallback idiom); the first food point becomes the `seed`
(`grouprange1` → `delete1`); a **SOP Solver** (`solver1`, inputs `seed`, `food`) grows paths frame by frame toward
food within `thresholddist`/`blendwidth` (inferred; the solver's inner network is not in the extraction). Results:
`polypath1` → `OutPolyPath`; colour from `ColorRamp`; `smooth1/2`.

**Wiring.** `switch1 input = 0` (typed) → output is always the raw polyline paths (`object_merge3 ← OutPolyPath`);
the `polywire1` tube branch (radius from `width`) is never selected — a dead option with no parm.

**Procedural?** No hand edits. Seeds of all scatters typed 0 (no seed parm). Time-dependent by design.

**Interface.** `GeoType`, `npts`, noise block (`noisetype`, `freq`, `offset`, `amp`, `rough`), `thresholddist`,
`blendwidth`, `ColorRamp`. Missing: seed, growth speed/frames, tube on/off (the dead switch).

**Contract.** Consumes input 0 (any surface/volume-able mesh; optional). Emits polylines with point `Cd`
(and `width`, inferred); no `s@name`. Not nested.
