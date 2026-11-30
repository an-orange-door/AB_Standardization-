# Study: AB::CycGenerator::1.0 ("AB Cyc Generator")

Source `Sops/Modeling/AB.CycGenerator.1.0.hda` (22 nodes). Description `networks/CycGenerator.md`; check
`networks/CycGenerator.check.md` (1 FAIL — false positive; 1 REVIEW). Pass 2, group D.

## 1. What it makes
A photo/film studio **cyclorama** (infinity cove): floor and wall joined by a curved cove. Two forms
(`cyc_type`): Straight (an extruded L-section, default 10 m floor × 4 m wall × 10 m wide, 1 m cove radius) or
Revolved (the section spun around the wall's vertical axis, default 180°, for a curved cyc).

## 2. Construction
- **Section (A4, fully parm-driven):** `add1` 3 points — origin, `(0,0,length)`, `(0,height,length)` — an L.
  `polybevel1` on point `1` (the corner) with `offset = cove_radius`, `divisions = cove_div` → the cove is a
  fillet of the section (D2) → `CYC_CURVE_OUT`.
- **Straight:** `polyextrude1` (dist 0, `xformfront`, translate `extrude` in X, front/back off — a ruled
  surface) → `xform3` (`-$CEX -$YMIN -$ZMAX`, B6) → `texture1` rowcol UV → `uvtransform1` normalises UVs
  (`-$XMIN`…) → `normal1` → `xform_trans` ("Center World YMIN" gallery preset) → `transform2 ry 180`.
- **Revolved:** `transform1 ry -90` → `revolve1` (`angle`, `divs`, `cap`) → poly → `uvunwrap1` → legacy
  `uvlayout1` → `normal2`.
- `switch1` by `cyc_type` (C2) → group `cyc` (C4, `opname(".")`) → `CYC_OUT` (display flag, no `output0`).

## 3. Placement, proportions, randomness
Everything derives from five parms; grounding and centring by bbox (B6). No randomness, no typed sizes. The
Revolved form uses the section's local origin as the axis (the far end of the floor), so the floor radius
equals `length` (inferred from `transform1 ry -90` + `revolve1 origin 0 0 0`).

## 4. Procedural? (checker judged)
- **H1 `/uvtransform1` — false positive** (4-byte empty delta; all-expression transform).
- **R7 `/polybevel1 group 1` — acceptable**: the corner of a fixed 3-point Add SOP.
- `reverse2` is unwired leftover. No hand edits.

## 5. Interface
11 parms, snake_case (pre-PascalCase): `cyc_type`, `length`, `height`, `cove_radius`, `cove_div`, `extrude`
(gated to Straight), Revolve block (`angle`, `divs`, `cap`) gated by `hidewhen` — F conventions applied
correctly. Missing: floor/wall thickness, UV scale in metres.

## 6. Cross-tool contract
- **Consumes:** nothing.
- **Emits:** open polygon surface (no thickness), vertex `uv`, vertex `N` (cusp 60), primitive group `cyc`.
  **No `s@name`, no material.** Not nested by any extracted tool.

## 7. Lessons for building a new tool in Jordan's style
1. The cleanest A4 + D2 example in the group: a three-point parm-driven section, one point fillet for the
   cove, then extrude or revolve — two products from one profile.
2. Hide/disable whole parm blocks per mode with `hidewhen` on a menu (F).
3. Finish with the E tail (an `s@name` such as `Cyc`, not just a group) so downstream material tools see it.
