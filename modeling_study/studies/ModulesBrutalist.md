# Study: AB::ModulesBrutalist::1.0 — a hand-edited Brutalist elevation built on the GF/MF/TF sketch template

Source `Sops/Modules/AB.ModulesBrutalist.1.0.hda`, label "AB Modules Brutalist", 252 nodes (19 subnets).
Description `networks/ModulesBrutalist.md`; check `networks/ModulesBrutalist.check.md`: FAIL 95 (H1 30,
H3 65), REVIEW 35 (R1 21, R7 13, R2 1), INFO 19; 92 findings marked dead. Pass 3, group F.

## 1. What it is — the catalogue
No parameters, one output. Root: the shared sketch template `GroundFloorModule` (`grid1` 10 × 6 @ `t 5 3 0`,
6 knives), `MidFloorModule` (`grid2` 10 × 4 @ `t 5 12 0`, 12 knives), `TopFloorModule` (`grid3` 10 × 10 @
`t 5 25 0`, 12 knives) — identical knife coordinates to ArtDeco, Classical, Modernist — and `BRUTALIST`,
which **uses** that template (unlike ArtDeco/Classical, where it is unwired):

| part | path | content | build |
|---|---|---|---|
| ground floor | `BRUTALIST/ground_floor` | `../../../GroundFloorModuleOut` → `edit1` (lift points `t 0 1 0`) → six 10 m bays at `t` 0/10/20/30/40/50, each with different literal-prim extrudes (`polyextrude1 dist -3`, 2/3 linked by `ch("../polyextrude1/dist")`) and `subnet1` recesses (−0.5, −1, chamfer `polybevel1 offset 0.5`) | knife sketch + hand edits |
| mid-floor tiles | `BRUTALIST/mid_floors_tiles/brut_build_TILES` | `brut_build_BASE/BASE_IN` (← `../../../../MID_FLOOR_OUT`, `dissolve1` literal edges) → six variants `subnet1..6` → nulls `BR_MF_01..06` → `object_merge1..6 objpath = ../BR_MF_0`opdigits(".")`` (C10) → `merge2` | hand edits |
| top floors | `BRUTALIST/top_floors` | `../../../TOP_FLOOR_OUT` → `edit5/6` (typed pivots `p 5 25 0`, `5 27 0`) → six copies `BR_TP_FL_01..06` at `t` 10…40 → `merge1` → `reverse2` | hand edits |
| walkway (unwired) | `BRUTALIST/BR_parts/BR_walkway_001` | typed section `curve1` (`0,0,0 -3,0,0 -3,0.5,0 …`) → `polybevel1/2` chamfers → `mirror1` → `polypath` → `resample 0.01` → swept by `AB::ExtendedSweep::2.0` along `circle1` (radius `scale 10.7`, 90° arc) or `line1` (100 m) by constant `switch1 input 0` | procedural (A1/D2), dead |

Module unit: a **10 m bay**, ground floor 6 m, mid floor 4 m, top floor 10 m (template grid sizes); six bays
per row (inferred from the `t` steps 0–50).

## 2. Construction
Interactive modelling on the sketch: `edit` (13), `knife` (50), `polyextrude` (32) on literal prim lists
(`"3-4 6-7 9-10 12-13"`), `blast` by number. Every bay variant is a copy with different hand picks — no bay
is a function of a parm. Two good fragments: extrude depths of bays 2–3 tied to bay 1 by `ch()`; the
walkway is a profile-and-sweep part (bevel the 2D section, then sweep — D2 + A1) with the path chosen by a
switch (arc or straight).

## 3. Selection and delivery
`BRUTALIST/merge1` = `mid_floors_tiles` + `ground_floor` + `top_floors` → `OUT` → `output0` → root
`output0`. **T2 decides the floor count**: `brut_build_TILES` has no Output node and its display flag is on
`merge2`, so `copy1` (`ncy 8`, `t 0 10 0` — eight stacked mid-floor rows) is **not delivered**; one row of
six mid-floor tiles is (inferred from flags). `ground_floor` (display `merge2`) and `top_floors` (display
`reverse2`) also deliver by display flag. Output = one elevation strip ~60 m wide at the template's world
heights (GF y 0–6+, MF row around y 10–14, TF around y 20–30 — inferred from the sketch grids), not
normalised, not centred, not packed. No way to request a single bay.

## 4. Fragility
- H1 30 / H3 65: hand modelling on sketch topology (content as history, T14). The checker marks 92
  findings dead — it does not follow `object_merge` paths (known false-dead), so live parts are under-counted.
- T2 ×3 (above); `top_floors/object_merge2 ../../mid_floors_tiles` is template-flagged and unused.
- R1 21: typed pivots/offsets (`p 5 25 0`, `t 10 0 0` …) — real, because positions only hold at the
  template's 10 m bay.
- No absolute paths, no baked files, no missing types (ExtendedSweep is AB, locked, resolved; dead).

## 5. Interface
Nothing promoted. A parent can only take the whole strip. Needed: bay/variant index (1–6 per tier), tier
selector, floor count (the dead `copy1 ncy 8` is the natural parm), and module width driving the knives.

## 6. Output contract
No `s@name`, no `Cd`, no UVs, no material. Groups: only `bev_pts` inside the (dead) walkway. Nothing marks
which bay or tier a polygon belongs to — a consumer cannot select by zone or piece.

## 7. Release view
Either freeze the six GF/MF/TF bay variants as stashed pieces (normalised 10 m bay, back on z = 0,
`s@name` per piece + shading zones) or rebuild them as one parametric bay with variant switches; deliver
per-bay outputs; fix the display-flag delivery; keep the walkway as a separate parametric part.

## 8. Lessons
- Brutalist massing (deep recesses, chamfers, walkways) is exactly what profile/extrude parts do well — the
  walkway shows the right method; the bays do not use it.
- `opdigits(".")` merge paths (C10) let six identical merge nodes pick six variants — good scaffold for a
  variant table.
- A library whose output is a whole elevation cannot feed a building generator; it needs per-piece access.

## 9. Cross-tool contract
(a) Nested `AB::ExtendedSweep::2.0` ×1 (`BR_parts/BR_walkway_001/extended_sweep2`, locked, resolved,
`normalize off`; dead). (b) Consumes nothing. (c) Emits one ungrouped, unnamed elevation.
(d) **Not nested by any building generator** (Grep of all `networks/*.md`).

## 10. Lessons for the fix
Turn `BR_MF_0N` / `BR_TP_FL_0N` into the variant menu of one bay generator; let the building tool own count
and stacking.
