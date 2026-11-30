# Study: AB::HudMaker::2.0 ("AB Hud Maker") — motion graphics

Source `Sops/MotionGraphics/AB.HudMaker.2.0.hda` (436 nodes). Description `networks/HudMaker.md`; check
`networks/HudMaker.check.md` (2 FAIL live; 74 REVIEW — 41 R8 CHOP payloads, 15 R9). Pass 2, group D.

## 1. What it makes
Sci-fi HUD / interface line graphics (curves and thin ribbons with ramp colour), five styles by `geo_typ`:
0 2D Grid, 1 Carved Circles, 2 Hex Patterns, 3 Orbit, 4 3D Grid (box grid with gnomons, cross, small divisions).
Several styles **animate** (carves driven by CHOP triggers, `$F` rotations) — by design for motion graphics, unlike
the modeling tools.

## 2. Construction
- Root: five part subnets (`GridOut`, `CarvedCircles`, `HexPattern_01`, `Orbit`, `CreateBoxGrid`) wired straight
  into `switch2` by `geo_typ` → `output0` (C2; no `*Out` nulls/object merges at root). A `CONTROL` null carries
  spares `simple_view`, `carve_offset`, `grid_options` (C6); inside `CreateBoxGrid` a second `CONTROL` holds
  `grid_length/height/depth` and `gnomons_color*` read by `ch("../CONTROL/...")`.
- **Carved Circles:** `line2` (`points`) → `carve4` → `primitive4` (scale 0.8 per segment = gaps) → `delete2 "0-2"` →
  `revolve1` (concentric arcs) → unit-normalise (`1/max(bbox)`) → `-$XMIN/-$YMIN` → `carve5` → UV → `vopsop6`
  colour by `ramp`; `copy_rebuild` (legacy copy-stamp) rebuilds each arc with `carve` stamped from
  `chop("../../chops/TRIGGER_OUT/chan$CY")` — per-arc animated reveal; `sort1` by `primsort`.
- **Hex Patterns:** 5-division open `circle3` (`rz 18`) → unit-normalise → `xform11` (`ty 0.04`, `scale 0.9`) →
  `carve3`/`resample1` → `copy_hex_01` (20 copies, `t = -1/$NCY`, scale 0.9 — nested shrinking rings, ratio-based)
  → ramp colour; `skin2` bands → `group1 select 1 11` → `primitive3` 0.76 → merge with `box_grid_out`.
- **Orbit:** rings with `xform15 r = stamp(copy_rotate, rand_rot) + $F*1` / `$F*.05`, `xform2 ry = $F*.5`,
  `foreach1/sort2 pointoffset = $F` (crawling dashes).
- **3D Grid** `CreateBoxGrid` (153 nodes): `line_length/height/depth` with point wrangles, groups like
  `height_DELETE`, `depth_DELETE1`, 4 constant `delete` picks (`group 0/1`), coloured by the five colour parms.
- `chops` (41 CHOP nodes: trigger/pulse/sequence/shift/noise/filter) produce `TRIGGER_OUT*`, `PULSE_01_OUT`,
  `ROT_01_OUT` channels read by the SOPs above.

## 3. Placement, proportions, randomness
Mostly unit-normalised curves scaled by ratios (0.8, 0.9, 0.76, `-1/$NCY`) — B7 used well. Typed absolutes:
`ty 0.04`, `rz 18` (pentagon alignment — inferred), `transform2` pivot `0.5004…/0.5009…` (viewport precision).
Randomness: stamped `rand_rot`; `Seed_RampColor` spare on wrangles.

## 4. Procedural? (checker judged)
- **H3 `/CarvedCircles/delete2 "0-2"` and `/Orbit/delete2 "0-2"` — acceptable-to-real**: deletes the first three
  carved segments of a `points`-controlled line; stable for any `points ≥ 3` but should be a parm ("gap at start").
- **R8 ×41 `/chops/*` stored CHOP data — checker false-dead, real dependency.** The checker marks the chopnet dead,
  but SOPs read it through `chop("../../chops/TRIGGER_OUT/chan$CY")` and `TRIGGER_OUT2`; reachability should
  follow `chop()` references. The stored `.chop` payloads are cooked caches of procedural CHOPs (inferred), not
  hand-keyed data — acceptable for a motion-graphics tool.
- **R9 ×15 `/Orbit/vopsop6` `ramp2_1pos` … — false positive** (Houdini names ramp instances of `ramp2` as
  `ramp2_1pos`; same rule as ButtonPanels).
- R1 ×13 typed transforms — mixed; R7 `CreateBoxGrid/delete1/5/8/9` — fixed topology, acceptable.
- Time dependence (`$F`, CHOP) is intended here; it must not leak into modeling tools (contrast PanelGenerator).

## 5. Interface
`geo_typ` then folders per style — **2D Grid Options and Hex Pattern Options are empty** (no controls); Carved
Circles: `points`, `divs`, `ramp`, `primsort`, `primreverse` (stock Sort parms promoted); Orbit: `points2`, `ramp2`;
3D Grid: `grid_length/height/depth` (ints), five colours (`ColorBounds`, `GnomonsColor`, `SmallDivColor`,
`ColorCenterCross`, `GridColor`). No speed/timing, seed or line-width parms; animation timing lives only in CHOPs.

## 6. Cross-tool contract
- **Consumes:** nothing.
- **Emits:** curves/ribbons with point `Cd`, `uv`, `id`, polywire `width` (`attribcreate` `width 0.005` in Orbit);
  no `s@name`, no material. Animated over frames. Not nested by any extracted tool.

## 7. Lessons for building a new tool in Jordan's style
1. Unit-normalise a motif (`1/max(bbox)`, `-$XMIN/-$YMIN`) and build everything else as ratios of 1 — the cleanest
   habit in this tool and the same as ChainGenerator's link.
2. Copies with `scale 0.9` and `t = -1/$NCY` make nested series without any typed distance.
3. Keep animation (CHOP/`$F`) inside motion-graphics tools only, and expose its timing as parms.
