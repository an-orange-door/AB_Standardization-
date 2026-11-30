# Study: AB::GrassGenerator::1.0

Source `Sops/WorldBuilding/AB.GrassGenerator.1.0.hda`, 46 nodes (23 at root, two 11-node attribute VOPs).
Description `networks/GrassGenerator.md`; check `networks/GrassGenerator.check.md`: FAIL 1 (live 1),
REVIEW 3 (live 3). Pass 2, group C.

## 1. What it makes
A 10 x 10 m patch of grass blades, packed as one primitive. Not a production tool in its current state: the
**parameter interface is empty** (DialogScript has no parms), it has no inputs wired (four subnet input labels
are declared but nothing reads them), and the final `transform2 scale = 50` (inference: a test/preview
scale-up) makes the patch 500 x 500 m with 0.5 m-wide blades.

## 2. Interface
None. Every value is typed inside the network (`grid1 size 10 10`, `scatter1 npts 10000`,
`attribrandomize2 pscale 1..2`, seeds 0 and 8464). The two attribute VOPs expose `freq`/`rough`/`flow`/
`ramp`/`input2` as spare parms on the VOP nodes only — not promoted to the HDA.

## 3. Order of construction
Blade: `line1` (NURBS, dir Z, `dist 0.1`, 9 pts) → `uvtexture1` (suniform along Y → `uv` along blade) =
the skeleton of one blade. Cross-section: `line2` (poly, dir Y, `dist 0.01`, 3 pts) → `transform1` moves
points `0 2` by `tx 0.005` (a V/chevron section).
Distribution: `grid1` (zx, 10 x 10, 45 x 45) → `attribpaint1` (painted float `mask`) → `scatter1`
(`npts 10000`, `usedensityattrib on`, `densityattrib mask`, relax 10) → `attribwrangle1 @N = {0,1,0}` →
`attribrandomize1` (seed 8464) → `attribrandomize2` (`pscale` 1..2, seed 8464) → `attribvop2`
(anti-aliased flow noise added to an output — writes output port 4, inference: N, i.e. lean/bend direction).
`copytopoints1` (blade onto points, `idattrib variant`) → `attribvop1` (flow noise added to `P`, scaled by a
ramp over `uv` so the tip moves more than the root) → `foreach` per piece: `convert1` → `sweep1`
(`surfaceshape input` = the V section, 8 cols, scale ramp tapering to 0 at the tip, `computeuvs on`) →
`uvlayout1` → `attribdelete1` (`mask`, `coverage numnonpacked`) → `normal2` (cusp 60) → `transform2`
(`scale 50`) → `pack1` → `output0`.

## 4. Hard-surface technique
A1 (skeleton curve → sweep a profile) applied to an organic part: the blade is a NURBS line swept with a
tiny V cross-section and a taper ramp. Bend comes from noise on `P` weighted by a ramp over the blade's `uv`
(candidate new pattern **"deform skeletons before sweep, weighted by a ramp over curve u"**). Sweep per
blade inside a for-each (one sweep per piece — slow at 10,000 blades; sweep handles multiple curves
natively, inference).

## 5. How it stays procedural
It does not, in one decisive place: **H1 live `/attribpaint1`** — the scatter density `mask` is painted by
hand (98 kB `strokegeo` stroke payload stored on the node). Where grass grows is a hand edit; a
noise/curve/terrain-mask driven density would satisfy the rule. Other findings:
- R7 `transform1 group "0 2"` — real index pick, but on a 3-point line made two nodes earlier, so topology
  is fixed by construction: acceptable.
- R1 `transform1 tx 0.005` — half-width of the blade section, absolute; R1 `transform2 scale 50` — real
  problem (a debug scale left on the output path).
Seeds are typed (0, 8464, 8464 — the two randomizers share a seed, so their streams correlate; inference).

## 6. Output contract
One packed primitive (`pack1`, `packedfragments on`, no name packing). No `s@name`, no material, no
groups. Point `uv` from the sweep, vertex normals. `mask` deleted. Nothing for downstream to key on — fails
the `s@name` zone standard (no `Grass`/`Foliage` zone).

## 7. Idioms
**Scatter by density attribute** (`usedensityattrib`) · **randomised `pscale` + `N` before copytopoints** ·
**noise on P weighted by a ramp over curve u** (tip-weighted bend) · **sweep with a taper scale ramp**.

## 8. Weak spots
- Painted mask (H1) is the only way to control coverage; no input surface is accepted.
- No interface, no zone name, debug `scale 50` on the live chain: an unfinished prototype.
- Per-blade for-each sweep for 10k blades — cost grows linearly with blade count.

## 9. Cross-tool contract
(a) Nests no AB/AOD HDAs. (b) Consumes nothing by name (no inputs read). (c) Emits one packed prim, attribute
`uv`, no `s@name`, no groups. Not nested by any group-C tool found in this pass.

## 10. Lessons for a new tool in Jordan's style
- Take the ground as **input 0** and derive density from data (slope, curve distance, noise), never paint.
- Expose blade length/width/count/seed; keep the A1 blade recipe — it is sound.
- Stamp `s@name` (e.g. `Grass`) and pack by name so it joins the zone vocabulary.
- Remove debug transforms from the output chain or put them behind a C3 toggle.
