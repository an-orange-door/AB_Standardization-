# Study: AB::MetalExtrusionMaker::2.0 (latest; only version on disk)

Source `Sops/Curves/AB.MetalExtrusionMaker.2.0.hda` (41 nodes, working tree with the 2026-08-15 VEX
install, uncommitted per memory). Description `networks/MetalExtrusionMaker.md`; check
`networks/MetalExtrusionMaker.check.md` (0 FAIL, 2 REVIEW, both in dead nodes). Nested by 11 tools
(memory, ab-metalextrusion-rewrite); in this study set Highway ×3 and Billboard ×2.

## 1. What it makes
A closed 2D steel section profile (curve, not a solid) for other tools to sweep: menu `ext_type`
0 I Beam · 1 C Channel · 2 T Bar · 3 Angle · 4 Square Tube · 5 Round Tube · 6 Round Bar · 7 Flat Bar ·
8 Hat Channel · 9 Z Purlin (0–4 original, 5–9 appended — append-only rule). Units metres; `width`/`height`
default 1, `thick` 0.1, plus `web_thick`/`flange_thick` (default expression `ch("thick")`) and
`legacy_ibeam_web`.

## 2. Interface
Flat, no folders: shape, `axis` (XY/XZ/YZ), `pivot` (Centered / X Min / X Max / Z Min / Z Max), dimensions,
bevel block (`add_bevels`, `bev_size`, `ptfilletshape`, `divisions`). lowercase_with_underscores names —
**differs from the PascalCase used by the sign tools**.

## 3. Construction
Live chain: `ProfileVEX` (Detail wrangle, the whole catalogue as maths) → `polybevel1` (points, offset
`bev_size`) → `switchAddBevels` → subnet `SwitchAxis` (three xforms: identity, rx −90, ry 90, each followed
by a `-$CEX`/`-$CEZ` recentre, selected by `axis`) → subnet `SwitchPlacement` (four xforms using
`-$XMIN`, `-$XMAX`, `$ZMAX`, `-$CEX/-$CEZ`, selected by `pivot`) → `output0`.
The six original `add` SOPs (`add1/3/4/5/6/9` → `*_CURVE_OUT` nulls → `object_merge1..5` →
`switchExtrusionType`) are **still in the asset but unwired** — the checker's reachability marks them dead.
The 2.0 design was: one Add SOP per profile with each point's x/y an hscript expression of
`width`/`height`/`thick`, chained point-to-point (`pt3y = ch("pt2y")-ch("../thick")`).

## 4. Hard-surface technique
Profile by explicit point list (Add SOP, now VEX), closed, clockwise, start vertex at origin up the left
edge (the sweep seam — measured in the rewrite). Bevel is an optional point bevel on the 2D profile, so
every downstream sweep inherits the edge treatment.

## 5. Procedural?
Live network: yes. The dead `add5`/`add6` are the Square Tube orphaned-literal bug (`pt1y=1`, `pt2x=1` beside
expressions) — **the checker's R2 rule finds exactly these two and nothing else**, which is the validation
of that rule.

## 6. Output contract
A closed polygon curve, no `s@name`, no materials; prim attribs `profile_area`, `profile_loop` from the VEX.
Consumers sweep it and name the result themselves.

## 7. Idioms
**Placement switch subnet** (`SwitchPlacement`: pivot menu → one xform per anchor using `$XMIN/$XMAX/$CEX`)
and **axis switch subnet** — a reusable "orient + anchor" block. **Point chains** (`ch("pt2y")` sibling
references) in the old Add SOPs.

## 8. Weak spots
- Dead `add*`/`object_merge*`/`switchExtrusionType` still ship (≈18 nodes); delete or archive.
- `pivot` menu tokens are `0 1 2 2 3` — X Max and Z Min share token `2` (ordinal menu, so the index still
  works; a token-based reader would collide).
- Consumers expose only the old 5-item menu (Billboard `ext_type`, `ext_type2`), so the 5 new profiles are
  unreachable from them.
- `CONTROL` null carries spare parms (`metal_ext_thickness`, `chamfer_size = 0.12`); the only reader seen is
  the dead `add3` (`pt4x = ch("../CONTROL/metal_ext_thickness")`). The same `CONTROL` null with the same two
  spare parms sits at the root of HighwaySignGenerator 5.0 — a copy-paste fingerprint.
