# Study: RockMaker 2.0 (`AB:RockMaker::2.0` — sic, single colon)

Source `Sops/Natural/AB.RockMaker.2.0.hda` (150 nodes). Description `networks/RockMaker.md`; check
`networks/RockMaker.check.md` (0 FAIL, 0 REVIEW, 4 INFO). Pass 2, group D. The operator name in the
DialogScript is `AB:RockMaker::2.0` with **one colon after AB** — a namespace typo (inventory/type parsing that
splits on `::` will not see an `AB` namespace).

## 1. What it makes
A single rock, about 1 m (unit sphere radius 0.5 base), in two styles (`RockStyle`): **Boulder** (layered,
stepped, flattened-bottom rock) and **Agate** (a lumpy stone with carved channel/vein grooves). Two outputs:
`output0` High Res (VDB mesh as-is) and `output1` Low Res (adaptive `remesh`), each also selectable by
`RockRes` on output 0.

## 2. Construction
- **Boulder** `LargeRock_02`: `sphere1` → `subdivide1` (5 iterations) → `remesh1` uniform 0.01 → `LargeNoise`
  (VOP: Worley F1 multifractal `unifiednoise`, `BaseNoiseFreq`, amplitude `input2`, `displacenml` along N) →
  `transform1 ty=-$YMIN` (ground, B6) → `attribwrangle1` **flatten**: `relpointbbox` Y drives a ramp lerp of
  `P.y` toward `clamp_point` (flat base) → `vdbfrompolygons1` (0.01) → `convertvdb1` (clean manifold) →
  `subdivide2` → `LargeStepping` (Worley fBm through a 13-key **Stepping** ramp, `efit` to
  `destmin/destmax` — strata terraces) → `SmallNoise` (`aaflownoise` with flow/advect, `fit` to
  `destmin2/destmax2`, amp `input3`) → `vdbfrompolygons2` (0.005) → `convertvdb2` → optional
  `AB::CreateRGBNoise` (`RGBColorsOn`) → HR: `uvunwrap2`/`uvlayout2`/`normal4`; LR: `remesh2` adaptive with
  promoted `minsize`/`maxsize`/`density`/`gradation` → RGB noise again (`CreateRGBNoise4` channel-linked to
  `CreateRGBNoise3`) → UV → normals.
- **Agate** `CreateAgate`: `sphere1` (freq 6) → `NoiseDeform` (two `aanoise`, the second fitted to
  `Noise2destmin/max` and used as amplitude of the first; `VectorAdditionOne/Two` offset the noise lookup —
  domain shift as seed) → flatten wrangle (`flatteningAgate`) → VDB (0.005) → `vdbsmooth1` → mesh →
  **vein carving (candidate pattern "surface paths as cutters")**: `scatter1`/`scatter2` (`StartPoints`/
  `EndPoints` with their seeds) grouped by node name → `findshortestpath1` over the mesh (any-to-each) →
  `SetPscale` noise-fitted to `AgatePscaleMin/Max` → `vdbfromparticles1` → `vdbcombine` SDF difference →
  `vdbreshapesdf` dilate/`vdbsmooth`/erode (close-open smoothing) → mesh → same RGB/UV/normal/remesh tail.
- Root: `switch1` by `RockStyle` over `switch2`/`switch3` by `RockRes` (C2); `switch4` feeds the LR-only
  `output1`. Parts via `*Out` nulls and relative `object_merge` (C1).

## 3. Placement, proportions, randomness
One rock at the origin, grounded. All variation is noise; seeds are the noise **offsets** (`offset`,
`offset5`, `Noise1offset`, `VectorAddition*`) plus explicit scatter seeds for Agate. Voxel sizes (0.01, 0.005)
and remesh target sizes are absolute, so scaling the rock changes resolution (inferred: fine for ~1 m rocks,
heavy for larger).

## 4. Procedural? (checker judged)
Clean — no FAIL/REVIEW. Not flagged: the Agate `remesh2` has **typed** `maxsize 0.02, minsize 0.5, density 2,
gradation 0.25` (the same numbers as the promoted defaults but not linked), so `minsize`/`maxsize`/`density`/
`gradation` only affect Boulder LR. Note `minsize` default 0.5 > `maxsize` 0.02 (labels look swapped).
`clamp_point` is a spare on both flatten wrangles left at 0 (not promoted) — the flatten target is world Y=0.

## 5. Interface
~60 parms, flat with label/separator sections gated by `hidewhen RockStyle` (F). Many stock or anonymous
names (`input2`, `input3`, `amp`, `freq5`, `destmin2`, two parms both labelled "Minimum Value In Destination
Range"); typo `ShortestPathOptons`; `ramp` labelled "Stepping". `BaseNoiseOptions`/`SmallNoise` labels. No
size, seed or material parms.

## 6. Cross-tool contract
- **Consumes:** nothing.
- **Nested:** `AB::CreateRGBNoise::1.0` ×4 (two per style; the second channel-references the first).
- **Emits:** two outputs (HR, LR) of polygon mesh; vertex `N`, `uv`; point `Cd` when `RGBColorsOn` (from
  CreateRGBNoise — RGB channel masks for material blending, inferred from the name). **No `s@name`, no
  material**. Not nested by any extracted tool; RockClumps / RocksArched build their own rocks (see those studies).

## 7. Lessons for building a new tool in Jordan's style
1. Natural forms are noise stacks on a mesh with a **VDB round-trip between stages** to clean topology — and a
   relpointbbox ramp to flatten the base. That is his natural-modelling recipe (also in Agate).
2. Ship HR and LR as two outputs of one HDA (`output0`/`output1`) — a good game-asset convention.
3. Link every duplicated stage (the second CreateRGBNoise is channel-linked to the first) — but do it for the
   remesh parms too.
4. Name noise parms by role (`BaseAmp`, `StrataAmp`) and promote seeds explicitly.
