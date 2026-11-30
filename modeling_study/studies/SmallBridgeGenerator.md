# Study: AB::SmallBridgeGenerator (file 0.5, internal type ::1.0)

Source `Sops/SetDressing/AB.SmallBridgeGenerator.0.5.hda`; the operator inside is
`AB::SmallBridgeGenerator::1.0` (filename/internal version mismatch, cf. the version-staleness memory).
48 nodes, all at root. Description `networks/SmallBridgeGenerator.md`; check
`networks/SmallBridgeGenerator.check.md`: FAIL 0, REVIEW 3 (live 3). Pass 2, group C.

## 1. What it makes
A small arched plank footbridge: a row of `segs` (22) planks along a `dist` (1 m default) span, arched by
`arc_height`, each plank `plank_length` (0.5 m, across the span) by `plank_height` (0.01 m) thick, a
stringer ribbon under them, and thin round posts (handrail uprights) mirrored on both sides. No rails between
posts were found in the network (the `line2` that could have been one is unwired).

## 2. Interface
Ten parms, snake_case (older style): `dist`, `arc_height` (-1..1), `segs`, `plank_length`, `plank_height`,
then a "Bevel Options" label block: `add_bev`, `offsetmode` (menu Fixed Distance / Fixed Width, passed
straight to `polybevel1.offsetmode`), `bev_amt`. **`bev_amt` is unwired** — `polybevel1 offset` is the
literal `0.001` (dead parm). No material, UV, pack or `MaterialStyle` block.

## 3. Order of construction
Deck skeleton: `line1` (3 pts, `dist = ch("../dist")`) → `trans_pts` (point group = point `1`, the middle)
→ `transform1` lifts it by `arc_height` → `convert1` to NURBS (3 CVs = a smooth arch) → `uvtexture1` →
`resample1` (`segs = ch("../segs")`) → `fuse1` → `carve1` with `allubreakpoints on` (cuts the curve into one
primitive per segment) → `primitive1` scales each segment **0.57 about its own centroid** (`p = $CEX $CEY
$CEZ`) → gaps between planks → `polyextrude1` (translate `plank_length` in X: segment → plank face) →
`polyextrude2` (`dist = plank_height`, front group `top`, seam groups) → optional `polybevel1` on
`extrudeBackSeam extrudeFrontSeam` via `switch1` (`add_bev`, C3) → `transform2` (`tx = -$CEX`, B6).
Stringer: `null1` (the resampled curve) → `polyextrude3` (translate 0.1 X) → `polyextrude4` (`dist -0.042`).
Posts: plank `top` faces kept (`delete1`) → `group1` **bounding-box point group** → `add1` polylines by group →
`connectivity1`/`partition1` → per-piece `resample2` (2 segs) → `ctr_pts` (point `1` = midpoint) → ... →
`copytopoints1` of `tube1` (radscale 0.01, height 1, grounded by `-$YMIN`) → `mirror1` (X, keep original).
Finish: `merge1` → `uvunwrap1` → `normal1` (cusp 33) → `merge4` with posts → `OUT` null (no `output0`).

## 4. Hard-surface technique
- **Candidate new pattern "segment-and-shrink"**: resample a skeleton, carve at all breakpoints so each
  segment is its own prim, scale each about its centroid by a ratio (0.57) to open gaps, extrude to boards.
  Plank count and gap stay proportional to the span (B3/B7 spirit).
- **Curve → ribbon by translated extrude** (`polyextrude1` `xformfront` + `translate`), then thickness by a
  second extrude — the same two-extrude board recipe as WoodenPierGenerator (see that study).
- Arch from a 3-point line with the middle point lifted and converted to NURBS: an arch with one parm.

## 5. How it stays procedural
Checker findings: R7 `trans_pts basegroup 1` and `ctr_pts basegroup 1` pick the middle point of a 3-point
line / 2-segment resample that the tool built itself — fixed topology by construction, **acceptable**.
R1 `transform1 pz 0.5` is a pivot on a translate-only transform — **false positive** (pivot has no effect).
**Missed by the checker, real problem:** `group1` is a bounding-box group with typed
`size 0.5008 1.4514 5.2987` / `t 1.1697 0.2257 2.1438` — values with 16-digit tails are the signature of a
handle dragged in the viewport. It selects post positions in absolute space, so it will not follow `dist`,
`plank_length` or `arc_height` (inference: posts drop out when the span changes). Proposed checker rule:
groupcreate `groupbounding on` with literal `size`/`t` = H-class hand placement.
The extracted `transform1 ty` reads `ch("../arc_height")0000000000000002` — looks malformed (a
concatenated literal); not verifiable offline.

## 6. Output contract
Ends in `OUT` null (display flag, no `output0`). No `s@name`, no material, no groups cleaned (`top`,
`extrudeFrontSeam`, `ctr_pts` ... survive — inference: no `groupdelete` on the path). `uvlayout1` exists but
is bypassed (`normal1` reads `uvunwrap1`). Vertex normals cusp 33.

## 7. Idioms
**Segment-and-shrink planks** · **3-point arch** · **two-extrude board from a curve** · **copy posts then
mirror (A6 via `mirror` SOP rather than transform+join)** · **`opname(".")` point groups** (C4).

## 8. Weak spots
- Hand-dragged bounding-box group decides post placement (above).
- Dead `bev_amt`; dead `uvlayout1`; dead `line2`; default span 1 m with 22 planks reads as a model, not a
  bridge (inference: default left from testing).
- No zones / materials: cannot join the `s@name` standard as is.

## 9. Cross-tool contract
(a) No nested HDAs. (b) No inputs consumed. (c) Emits unnamed geometry from `OUT`; leftover groups `top`,
`group1`-derived and extrude seam groups. Not nested by any group-C tool.

## 10. Lessons for a new tool in Jordan's style
- Derive post positions from the plank curve (every Nth segment, carve fraction) — never a bbox group.
- Keep the segment-and-shrink plank recipe; expose the 0.57 gap ratio.
- Wire every exposed parm or remove it (`bev_amt`).
- End in `OUT_*` null + `output0` with `s@name` (`BridgePlank`, `BridgePost`, `BridgeStringer`).
