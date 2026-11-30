# Study: AB::ChainGenerator::3.0

Source `Sops/Modeling/AB.ChainGenerator.3.0.hda` (43 nodes). Description `networks/ChainGenerator.md`; check
`networks/ChainGenerator.check.md` (1 FAIL — false positive; 2 REVIEW). Pass 2, group D.

## 1. What it makes
A chain of interlocking oval links along an input curve (`Curve Input`), or along a built-in 200-division unit
circle when nothing is wired. Stages: curve → resample to `link_segs` → tangent + parallel-transport frame →
copy one packed link per point → colour → output.

## 2. Construction
- **Input-or-demo:** `switch4 input = npoints("../INPUT_1/") == 0` → `circle1` (same idiom as PipeCreator).
- **Frame (VEX, self-contained):** `compute_tangent` (point wrangle) walks the half-edge to the next point,
  writes `f@pscale = length(edge)` and `v@tangent`; `compute_parallel_frame` (Detail wrangle) builds `p@orient`
  by parallel transport from point 0 and adds a **90° twist per link** (`quaternion(PI/2, nextTan)`) so
  neighbours interlock. The comments ("expection", "include math.h is only for using PI") read like a copied
  tutorial snippet (inference).
- **Link** `link_01`: `torus1` (rad 1/0.5, 6×6) split by two `knife`s at x=0, halves pushed apart
  (`transform2 tx 1.1`, `transform1 = -ch("../transform2/tx")`), each converted to NURBS and `carve`d, then
  `skin1` closes the gap → an elongated link; `texture rowcol` UVs normalised `1/$SIZEX`, then
  `transform3 scale = 1/max(bbox X,Y,Z)` (unit-normalise, A3) → `normal1` (promoted type/cusp/method) →
  `polysoup1` → `pack1` (`packedfragments on`) → `LINK_OUT`.
- **Assembly:** `transform4 scale 1.58` → `copytopoints1` (legacy `copytopoints`) inside a piece for-each, so
  each link takes `orient` and `pscale` (= segment length) from its point; `i@id` from iteration; `Link_Color`
  ramp via `rand(@id*seed_Link_Color)`; optional `uvlayout1` (`uvlayout_on`); `attribdelete orient pscale tangent`.

## 3. Placement, proportions, randomness
Fully derived: link size = point spacing × 1.58 (a **ratio**, B7 done right — the unit-normalised link times a
constant overlap factor), link count = `link_segs`. Colour seed `seed_Link_Color = 1` is a spare on the wrangle,
not promoted.

## 4. Procedural? (checker judged)
- **H1 `/link_01/uvtransform1` `.gdelta` — false positive** (4-byte empty `[]` delta; the transform is all
  expressions).
- R1 `scale 1.58`, `tx 1.1` — **acceptable**: proportional constants on unit-normalised geometry.
- **Fragility (inferred):** the transport loop starts at point 0 and follows half-edges until it returns to 0 or
  hits an end, so with **several input curves only the first gets `orient`**; the others copy with a zero
  quaternion. The for-each over pieces runs after the frame, so it does not fix this. Open curves end on a link
  whose tangent is zero (`edgeVector = 0` at the end point → `pscale 0`).

## 5. Interface
7 parms, flat, snake/camel: `link_segs`, `divu`/`divv` (NURBS→poly density of the link), normal `type`/
`cuspangle`/`method`, `uvlayout_on`. Missing: link aspect (the 1.1), thickness (torus 0.5), overlap (1.58),
seed, colour ramp (typed on the wrangle).

## 6. Cross-tool contract
- **Consumes:** input 0 polyline(s); no attributes required.
- **Emits:** packed fragment prims (one per link) with point `Cd`, `id`, prim intrinsic path (`createpath on`);
  uv inside. **No `s@name`, no material, no groups.** Not nested by any extracted tool.

## 7. Lessons for building a new tool in Jordan's style
1. Normalise a repeated part to unit size, then let the copy point's `pscale` (measured spacing) size it — the
   cleanest B1/B7 combination in this group.
2. Pack the part once and copy packed prims for repeats (instancing-friendly).
3. Iterate frames per curve (for-each around the frame wrangle) if multiple inputs are allowed.
4. Promote seeds and ramps; a spare parm on a wrangle is invisible to the user.
