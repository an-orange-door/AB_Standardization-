# Study: AB::FlowerGenerator::1.0 ("AB Flower Generator")

Source `Sops/Natural/AB.FlowerGenerator.1.0.hda` (323 nodes). Description `networks/FlowerGenerator.md`; check
`networks/FlowerGenerator.check.md` (17 FAIL, **all dead**; 35 REVIEW, 60 findings tagged dead). Pass 2,
group D. **Authorship:** listed by the lead as mostly another author's work; the L-system grammar and
`lsys`-prefixed groups support that (see 7).

## 1. What it makes
An L-system flowering plant: stem (polywire), leaves and flower heads placed by L-system turtle symbols. On the
live path the **flower heads are whatever geometry is wired into input 0** (scaled ×2) and the leaf is an
internal hand-drawn leaf; the four internal flower designs (`flower_01..04`, one nesting CrystalGenerator) and
two alternative plants are not reachable.

## 2. Construction (live path)
- Root: input `(0)` → `transform1 scale 2` → `FlowerIn`. `switch1 input = 0` (constant) → `object_merge4` →
  `PL_01` ← `plant_create_01` → `name1` (name from groups) → `pack1` (by name, packed fragments) → `FLOWER_OUT`
  (display flag; there is no `output0`).
- `plant_create_01/lsystem1` (`type skel`, inputs J/K/M = `FlowerIn`, `FlowerIn`, `LF_01`):
  premise `X`; rules `X=!F/(137.5)[&A]X` (golden-angle phyllotaxis), `A: t<5=!"FT(-10)F[&M]T(-20)F[^M]T(-12)F/(90)[+A][C][-A]`,
  `C:g=1 ="FJ(0.051)"`, `J(h):g>1 ="FK(h)"`; `generations`, `stepscale`, `angleinit` promoted; `thickinit 0.1`,
  `thickscale 0.716`, `stepinit 0.1` typed. Outputs split by L-system groups: skeleton (minus `lsysK lsysM lsysJ`)
  → NURBS → `resample1` 0.05 → `polywire1` 0.01 → dark green `Cd` → group `flower_stem`; `lsysK lsysJ` →
  `flower_petals`; `lsysM` → `flower_leaves`; UV promote, `uv`→`uv2` copy + layout, `normal1`.
- Leaf `leaf_01`: hand-drawn NURBS `curve1` (5 points) → flatten Z (`point1 constant()`) → mirror → `skin1`
  → `delete3 "0 1"` → ground → rowcol UV → `twist1` bend 32.5 → `xform1 s 0.6 0.9` → orient → convert
  (`divu 2`, `divv 3`) → colour VOP (`leaf_color` inferred) → `transform1 rx 90`.

## 3. Placement, proportions, randomness
Placement entirely by the L-system grammar (turtle angles, golden-angle `/(137.5)`, tropism-free here);
`lsystem randseed 0`, `randscale 0` — no randomness. Stem thickness, step and leaf proportions typed.

## 4. Procedural? (checker judged)
- All 17 FAIL are dead: `flower_02/edit2`, `flower_03/04 subnet1/edit1` (Edit SOPs, 261-byte gdeltas — real
  hand edits in parked designs), and a copy of FlowerDesigner's KineFX petal rig in `/subnet1` (`kinefx::` H5 —
  false positive, stock SideFX; `copytopoints targetgroup 4-13` H3 — same as FlowerDesigner).
- Live: **R2 `/leaf_01/curve1`** — real (hand-drawn leaf outline, the only leaf shape); **R1 `/leaf_01/xform1
  s 0.6 0.9`** and **R1 `/transform1 scale 2`** — typed; R7 `/leaf_01/delete3 "0 1"` — fixed topology, acceptable.
- **Dead parms:** the flower controls (`PetalRes`, `divv`, `flower_bud_ramp`, `rampColor`, `bend`, `length`,
  `bend2`, `length2`) drive `flower_01..04`, which nothing live references (`plant_create_01` reads only
  `FlowerIn` and `LF_01`); `lsys_tropism` is read nowhere. Only `generations`, `stepscale`, `angleinit` and
  (inferred) `leaf_color` act.
- No `output0`: output is the root display flag.

## 5. Interface
Top-level flower block (8 parms, two duplicate labels "Bend"/"Capture Length"), folders Flower Options (empty),
Leaf Options (`leaf_color`), L-System (`generations`, `stepscale`, `angleinit`, `lsys_tropism`). No input label
explains that input 0 is the flower head.

## 6. Cross-tool contract
- **Consumes:** input 0 = **flower-head geometry** (any; used as L-system J and K stamps, scaled ×2). Inferred
  pairing: FlowerDesigner or CrystalGenerator output.
- **Nested:** `AB::CrystalGenerator::1.0` at `/flower_01/create_petals/CrystalGenerator1` (overrides
  `color_ramp1c/2c`, which are dead inside CrystalGenerator; and `flower_01` itself is dead here).
- **Emits:** packed fragments named from groups — `s@name` = `flower_stem`, `flower_petals`, `flower_leaves`
  (inferred from `name1 namefromgroupmask *`; lowercase snake_case, outside the zone vocabulary); vertex `Cd`,
  `uv`, `uv2`, `N`; `path` intrinsic (`createpath on`).

## 7. Style notes (other author) and lessons
Other-author markers: L-system rule strings, `lsys` group prefixes, `name` SOP from groups, packed fragments
output, no `output0`, ×2 input scale. Not Jordan's grammar. Lessons that transfer: the golden-angle constant
(137.5°) appears here and in FlowerDesigner — phyllotaxis as a proportional constant; and "take the repeated
element as an input" is a clean separation (the head designer is a different tool) — but then label the input and
delete the parked internal designs.
