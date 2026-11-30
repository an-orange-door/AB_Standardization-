# Study: AB::PipeCreator::2.0 ("AB Pipe Generator")

Source `Sops/Modeling/AB.PipeCreator.2.0.hda` (139 nodes). Description `networks/PipeCreator.md`; check
`networks/PipeCreator.check.md` (0 FAIL, 1 REVIEW). Pass 2, group D.

## 1. What it makes
Pipe runs from input polylines: a round tube swept along each curve with filleted corners, **flanges** at every
straight/bend junction, and **bolts** (nested HardwareMaker) around each flange. Defaults: radius 0.05 m,
corner bevel 0.1 m, flange thickness 0.01 m, flange lip `PipeRadius + .02` (typed). Stages: curve in → pipes →
flange positions → flanges → bolts → colour/IDs → UV/pack/material.

## 2. Construction
- **Input-or-demo switch:** `switch_check_input input = fit01(npoints("../IN"),0,1)` — with nothing wired, the
  built-in demo `curve1` (a 6-point stair-step) is used. Candidate pattern **"demo geometry when the input is
  empty"** (not in v001).
- **Pipes (A1, per piece):** `foreach_begin2` (piece) → `polybevel1` on curve points (`offset = CornerBevel`,
  `round`, `divisions`) (D2: fillet the skeleton, not the tube) → `sweep1` (`sweep::2.0`, profile `circle1`
  `scale = PipeRadius`, `divs 44` typed, `endcaptype single`) → `divide1` endcaps → `normal2` (cusp 60) →
  `attribcreate2` **name `Pipe`** → `attribwrangle3` writes `i@id` from the loop `iteration`.
- **Flange positions** `ProcessCurveForFlange`: chamfer-bevel the curve with the same `CornerBevel`
  (`polybevel2`, 1 division, `useptfilletedges`), `carve1` at all breakpoints, keep every other segment
  (`grouprange3` `DeleteEdges` `selecttotal1 2`), `polyframe3` for N/tangent → `CURVE_FOR_FLANGE`. The flange
  points therefore sit exactly where the pipe fillet starts and ends (derived, B1).
- **Flange** `CreateFlange`: two NURBS circles (`PipeRadius`, `PipeRadius+.02`) offset ±`FlangeThickness*0.5`,
  three `skin`s (A2 section stacking) → `fuse1` → `EdgeBev` (edge angle 88–91°, D1, C4) → `polybevel4`
  (0.001, round, 4) → `uvunwrap2`. Two **attach rings** (`carve1`/`carve2` at v 0.5 of the side skins, `@N` set
  to ±Z by wrangle, group `CopyCurves`) are emitted with it — B4 attach points as data.
- **Flange + bolts:** `copytopoints1` FLANGE_OUT onto each flange point; `CopyCurves` split off: the rings lose
  every other point and are `resample`d to 10 segments → `copytopoints3` of `HardwareMaker2` (`FinalScale 0.1`)
  → bolts. Bolt count 10 is typed.
- **Colour:** `rand(@id * Seed_RampColor)` into a ramp per part (`Pipe_Color`, `Flange_Color` promoted;
  `Hardware_Color` typed on the wrangle).
- **Tail (E contract):** `attribpromote Cd`, optional `pack1` by name (`PackGeo`), optional `uvlayout1`
  (`UVLayoutON`), `switch4` by `MaterialStyle`: `material1` → internal `../mats/Metal_GalvanizedRusty_01`
  (texture `$AB_TEX/Metal_Rusty_02_Basecolor.tga`) / `unreal_material` / `unity_material` placeholder strings.

## 3. Placement, proportions, randomness
All placement is derived from the input curve (fillet boundaries, polyframe normals, ring attach points). Sizes
are parms except `+.02` lip, `0.001` flange bevel, `44` profile divs, `10` bolts — absolutes, not ratios of
`PipeRadius` (B7 inconsistency: a 0.5 m pipe gets the same 2 cm lip). Colour randomness is seeded
(`Seed_RampColor` spare on the wrangles, value 1, not promoted) and keyed on loop iteration — stable as long as
the input piece order is stable.

## 4. Procedural? (checker judged)
- R2 `/curve1` typed coords — **acceptable**: it is the demo fallback, only live when no input is wired.
- `switch2 input = 1`, `switch_AddFlangeBevels input = 1` — constant switches (C3 left on); harmless but the
  toggles are not exposed.
- No hand edits. Fragility: flange placement assumes every input curve alternates straight/bend after the chamfer
  (the every-other-segment rule); a curve with collinear points would misplace flanges (inferred).

## 5. Interface
10 parms, flat: `MaterialStyle` (Principled/Unreal/Unity), `UVLayoutON`, `PackGeo`, `PipeRadius`, `CornerBevel`,
`divisions`, `FlangeThickness`, `FlangeHeight` (**dead — referenced nowhere**), `Flange_Color`, `Pipe_Color`
ramps. Missing: profile divisions, bolt count, lip size, seed, flange on/off.

## 6. Cross-tool contract
- **Consumes:** input 0 polylines (any number of pieces; corners are filleted per point). No attributes required.
- **Nested:** `AB::HardwareMaker::2.0` (`FinalScale 0.1`, default style).
- **Emits:** prim `s@name` `Pipe` (`attribcreate2`) and `Flange` (`attribcreate1`); hardware keeps whatever
  HardwareMaker stamps (locked, not visible here). Vertex `Cd` (promoted), `uv` (sweep + uvunwrap), vertex `N`.
  `id`, `class`, `tangentu` deleted; all groups deleted on the pipes (`groupdelete3 *`). With `PackGeo`, packed
  prims by `name` with `path` (`createpath on`). Material: `shop_materialpath` to an internal VOP material, or
  `unreal_material` / `unity_material` placeholder strings — not the `s@name` zone vocabulary.

## 7. Lessons for building a new tool in Jordan's style
1. Fillet the skeleton (`polybevel` on curve points) before sweeping; derive secondary parts (flanges) from the
   same fillet so they land on its boundaries.
2. Publish attach rings with `@N` alongside a part and copy hardware onto them (B4).
3. Fall back to a demo curve when the input is empty so the HDA shows something on drop.
4. Make lips, bevels and counts ratios of the main size parm (`PipeRadius`) rather than absolutes.
