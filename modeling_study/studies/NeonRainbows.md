# Study (short): AB::NeonRainbows::1.0 ("AB Neon Rainbows") — motion graphics

Source `Sops/MotionGraphics/AB.NeonRainbows.1.0.hda` (42 nodes). Network `networks/NeonRainbows.md`; check clean
(I1 only). Pass 2, group D.

**What it does.** Concentric "rainbow" neon arcs along an input curve (fallback: a unit circle when the input is
empty — demo-fallback idiom): a ribbon profile `line5` (`dist` "Ribbon Width", centred `-$CE*`) is swept along the
NURBS-converted path (`sweep1`, legacy) and carved into `divsv` rails (`carve3`) — the same sweep-and-carve rail
trick as WiresWithRings — each rail UV-normalised (`uvtransform2 1/$SIZEX`), coloured from `color_ramp`, then per
rail (for-each): `carve1` between `domainu1`/`domainu2` (B3 fractions as parms) → either a flat strip
(`line1` width `= line5/dist / carve3/divsu + width_adj` — derived, then `sweep2`, `polyextrude1 0.064`,
`polybevel1` on extrude seams 0.005) or `polywire1` (`radius`, `div`, `segs`) by `ext_type` → `transform9`
stacks rails by `iteration * xform_y_adj` → `timeshift1 frame = $F - iteration * time_offset` (staggered
animation per arc) → `normal1` → optional prim colour (`prim_color_on`) → `OUT` → `output0`.

**Procedural?** Clean. Typed: `polyextrude1 dist 0.064`, `polybevel1 0.005` (absolute, not ratios of `dist`). Time
dependence intended (stagger by `time_offset`).

**Interface.** 15 parms flat, snake_case, several stock names (`domainu1/2`, `divsv`, `segs2`, `div`, `segs`).

**Contract.** Consumes input 0 curve (optional). Emits ribbons or tubes with point/prim `Cd`, `uv`, `N`; no
`s@name`. Not nested.

**Idiom.** Per-element time offset via `timeshift` keyed on the for-each `iteration` — a clean way to stagger
animation without keyframes.
