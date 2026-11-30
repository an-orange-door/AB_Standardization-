# Study (short): AB::RandomArcs::1.0 ("AB Random Arcs") — motion graphics

Source `Sops/MotionGraphics/AB.RandomArcs.1.0.hda` (3 nodes). Network `networks/RandomArcs.md`; check clean.
Pass 2, group D.

**What it does.** One Detail wrangle (`attribwrangle1`, fed by an unwired `null1`) that draws HUD-style broken rings:
`num_rings` rings from radius `rings_start`, each ring walked around 2π in random arc steps
(`fit(rand(seg*seed), 0, 1, 0.01, 0.1)` — typed min/max arc) with a `rand(...) > randomness` chance to draw each
step as a closed polygon band (`segment()`: 12-step inner arc + reversed outer arc, outer radius = inner × 1.1 typed).
Self-contained VEX with helper functions; seeded by `ring_seed`.

**Bug (read from the code).** `float rings_step = (rings_end - rings_start / (float)num_rings);` divides only
`rings_start` (operator precedence); intended `(rings_end - rings_start) / num_rings`. With the defaults
(0.193 → 0.165, 4 rings) the step is `0.165 - 0.048 = 0.117`, so rings grow outward to ≈0.54 instead of
shrinking to 0.165 (arithmetic from the code, not cooked). Also `seed` is declared `float` but read with `chi`.

**Interface.** `rings_start`, `rings_end`, `num_rings`, `ring_seed`, `randomness` — compact; arc length range,
band thickness ratio (1.1) and resolution (12) are typed.

**Contract.** Consumes nothing. Emits closed polygons (flat, XY plane); no attributes; no `s@name`. Not nested.
