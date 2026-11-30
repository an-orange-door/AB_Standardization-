# Study: AB::ValveGenerator::2.0

Source `Sops/Parts/AB.ValveGenerator.2.0.hda`, 40 nodes, no nested HDAs, not nested by other tools.
Description `networks/ValveGenerator.md`; check `networks/ValveGenerator.check.md`: FAIL 16 (all live),
REVIEW 3, INFO 1.

## 1. What it makes
A single wall-mounted valve (a round tube body with a handle/spout grown out of it), normalised to 1 m
wide (`CreateWallValves/WallValve_001/transform1 s = 1/$SIZEX`, uniform). One variant only. Structure is the
library's subnet-per-variant layout: `CreateWallValves/WallValve_001` → `WallValveOut_001` →
`WallValves` null at root → `object_merge1` (`../WallValves`) → `switch_ValveType` → `output0`.

## 2. Interface
One parm: `ValveType` menu with a single entry (0 "Wall Mounted"). The switch has one input, so the menu
is a placeholder for future variants. No size, no material style, no UV toggles. Size is "1 m wide";
the consumer must scale it (inferred intent from the `1/$SIZEX` normalise).

## 3. Order of construction
`tube1` (poly, rad 0.1, height 0.1, 24 cols, capped, along Z) → `subnet1`: a **hand-modelling session
recorded as nodes** - `polyextrude1` on prim `1` (inset 0.01), `polyextrude2` dist 0.08205167204141617,
`edit1` (stored `.gdelta`), two copies rotated ±60° about `p 0 0 -0.15` and knifed (`transform2/3`,
`knife1/2`) → `merge1` → `boolean1` (intersect, self) → `blast1` group `146-150 248-251` → `fuse1` →
`normal1` → `edit2` (gdelta, edge list `p192-191 ...`) → `polyextrude3..8` on literal edge/prim lists
(`243e2 244e2 ...`, `0 73 170`, `336-338`) with dragged values (`translate 0 -0.011980197314335033
0.016977687921818797`, `scale 1.1198019854124976`) → `edit3` → `polybevel1` on a literal edge loop
(offset 0.007, chamfer, 5 div) → `divide1`. Back in `WallValve_001`: `normal1` (cusp 33) → `uvunwrap2`
→ `uvlayout2` → `attribdelete1` (`coverage numnonpacked xform`) → `transform1` (centre X/Y, ground at
`-$ZMIN`, scale `1/$SIZEX`).

## 4. Hard-surface technique
Box/poly modelling by extrude-inset on picked faces and edges, a mirror-by-rotation (±60°) plus knife
and boolean intersect to make a symmetric body, a chamfer bevel on one picked loop. Finish chain is the
standard one (normal 33 → uvunwrap → uvlayout → clean detail attribs) - D3/D4.

## 5. How it stays procedural
It does not. The live branch is hand-modelled: **all 16 FAILs are real**.
- H1 `edit1/2/3` with `.gdelta` payloads - interactive point moves baked in.
- H3 literal component lists on `blast1`, `polyextrude3..8`, `polybevel1`, `edit2/3` - every selection is a
  hand pick valid only for this exact upstream topology; changing `tube1.cols` (24) would scramble them.
- R7 `polyextrude1 group 1` (the cap): acceptable on a capped tube of fixed construction.
- R1 `transform2/3 ry ±60, pz -0.15`: typed pivot; part of the hand session.
- The many-decimal literals (`0.08205167204141617`, `1.410421256489345`, `-0.03812754154205322`) are
  handle-drag fingerprints - not flagged by any current rule (proposal: an R-rule for >8 significant
  digits in transform/extrude parms).
Counter-example to C5: here the hand prototype *is* the live branch; no procedural rebuild exists.

## 6. Output contract
Polygons with `uv` (unwrapped + laid out) and vertex `N`; `coverage`/`numnonpacked`/`xform` detail attribs
removed; grounded on Z-min (wall-mount: back face at z=0, inference from `-$ZMIN` and the Z-axis tube). No
`s@name`, no material, no groups.

## 7. Idioms
**Variant subnet → `*Out_###` null → root null → relative object_merge → type switch** (C1 + C2, with an
extra root-level null) · **normalise to unit width at the end** (`s = 1/$SIZEX`, `sy = sz = ch("sx")`, a
consumer-scaled part; A3's "normalise" step applied to a whole asset) · **ground on `$ZMIN` for
wall-mounted parts** (B6 on the mounting axis) · standard finish chain.

## 8. Weak spots
- Hand-modelled live branch (gdelta edits + literal component lists): the tool cannot vary.
- Single-entry menu; no size/material/name interface.
- Normalised size means real-world scale is lost; a valve has standard sizes (DN/NPS) that could drive it.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes: nothing. (c) Emits: no `s@name`, no groups, no attach points.
Not nested by any tool.

## 10. Lessons for a new tool in Jordan's style
- The finish chain and subnet-per-variant layout are worth copying; the interior is not.
- Rebuild a hand-modelled part from parms before it enters an HDA (profile + revolve for the body,
  A1 sweep for the spout) - this is the gap the core rule describes.
- A normalised part must state its scale convention and still carry `s@name` zones.
