# Study: AB::ModulesModernist::1.0 — one Modernist tower corner, built on the GF/MF/TF sketch template

Source `Sops/Modules/AB.ModulesModernist.1.0.hda`, label "AB Modules Modernist", 201 nodes (16 subnets).
Description `networks/ModulesModernist.md`; check `networks/ModulesModernist.check.md`: FAIL 76 (H1 23,
H2 2, H3 51), REVIEW 21 (R7 11, R1 9, R2 1), INFO 12; 22 marked dead. Pass 3, group F.

## 1. What it is — the catalogue
No parameters, one output. Root: the shared sketch template (`GroundFloorModule` 10 × 6, `MidFloorModule`
10 × 4, `TopFloorModule` 10 × 10 — same grids and knives as ArtDeco/Brutalist/Classical) and
`MODERNISM_01`, which holds:

| item | path | content | build |
|---|---|---|---|
| `10_METER_BASE` | `MODERNISM_01/10_METER_BASE` (locked, `10_METER_BASE.data`, unwired) | merge of the three template tiers (`../../../TOP_FLOOR_OUT`, `MID_FLOOR_OUT`, `GroundFloorModuleOut`) — the name states the library's unit: **a 10 m base** | baked copy of the sketch, dead |
| ground-floor bay | `MO_BD_001/MO_GF_01` | hand-modelled `subnet4` (circle-based columns `subnet3/subnet2/subnet1/circle1`, mirrored ×2) split by literal prim lists into **`main_supports`**, **`window_wall`**, **`ceiling`** (C4 groups) | hand + mirror |
| GF corner | `MO_BD_001/MO_GF_corner_create` (has `output0`) | `../../MO_GF_01_OUT` re-cut into a corner (`polybridge`, literal lists), `ceiling` group | hand |
| mid floor | `MO_BD_001/subnet1` (has `output0`) | `../../../../MID_FLOOR_OUT` → `edit2`/`dissolve1` on literal edges → `polyextrude5 dist 1`, `polyextrude6 -0.5`; window `create_window` = hand NURBS `curve1` (locked `curve1.data`, rounded rectangle ±0.9 × ±1.5) → `convert` → mirrored; `transform2 t 1.7 12 -0.2`, `copy1` × 4 at 2.2 m | hand curve + typed copies |
| dead chain | `MO_BD_001/object_merge3 → edit1 … blast4` | an earlier GF attempt on the template; `blast4` feeds nothing | dead |

## 2. Construction
`MO_BD_001`: `copy1` (`ncy 20`, `t 0 4 0`) stacks the mid floor **20 times at a typed 4 m pitch** →
`MO_GF_01_OUT1`; `merge2` = ground floor + stack; `transform1 t 10 0 0` duplicates it one bay over;
`merge3` → `merge4` + corner (`object_merge4 ../MO_GF_CORNER_01`). So the product is **two 10 m bays × 21
floors + a ground-floor corner** — a tower corner, not a module. Window spacing (2.2 m × 4), window size
(1.8 × 3 m from the curve) and floor pitch are typed (R1/B7).

## 3. Selection and delivery
`MODERNISM_01` and `MO_BD_001` have **no Output node** (T2): `MODERNISM_01` returns `MO_BD_001` (display
flag), which returns `merge4` (display + template flags). `MO_BD_001_OUT` null exists but is not what is
delivered (same geometry, unused). Root `output0 ← MODERNISM_01`. Not normalised (world position from the
sketch: GF at y 0–6, mid floors from y ≈ 12), not centred, not packed.

## 4. Fragility
- **T3: `MO_BD_001/object_merge1 objpath = ../../MO_BD_002/MD_MID_OUT_01`** — `MO_BD_002` does not exist
  (a second building was removed). The node feeds nothing, so it is inert; it is evidence that the library
  once held more than one building.
- H1/H3 (74): hand modelling, literal groups (T14). H2: `10_METER_BASE.data` (dead), `create_window/
  curve1.data` (live, T9 hand curve).
- Checker false-dead: it marks `MO_GF_corner_create` dead although `object_merge4` brings it into the live
  `merge4` (reachability ignores object-merge paths).
- No absolute paths, no `$JOB`, no nested HDAs.

## 5. Interface
None. To be addressable: floor count (the typed `ncy 20`), floor height (typed 4), bay count, corner on/off,
window count per bay (typed `copy1 ncy 4`), and separate outputs for GF bay, MF bay, corner.

## 6. Output contract
No `s@name`, no `Cd`, no UV. Groups survive to the output: `main_supports`, `window_wall`, `ceiling`
(and the `create_window` groups `group1..4`). They are role groups (shading-zone candidates), not piece
ids. Vertex normals only where `normal` nodes run.

## 7. Release view
Split into pieces (GF bay, GF corner, MF bay, window) normalised to the 10 m base the asset itself names;
convert `main_supports` / `window_wall` / `ceiling` to `s@name` zones; drop the dead chain and the
`MO_BD_002` reference; replace the hand window curve with a parametric rounded rectangle (A3: profile →
fillet corners) sized from the bay.

## 8. Lessons
- `10_METER_BASE` confirms the cross-library convention: **10 m bay, 6 m GF, 4 m MF, 10 m TF**.
- Stacking by typed pitch (`t 0 4 0`) is the anti-pattern Classical already avoids with `bbox D_YSIZE`.
- A rounded-rectangle window is a profile, not a hand curve.

## 9. Cross-tool contract
(a) No nested HDAs. (b) Consumes nothing. (c) Emits one tower corner with groups `main_supports`,
`window_wall`, `ceiling`. (d) **Not nested by any building generator** (Grep of all `networks/*.md`).

## 10. Lessons for the fix
Make the building generator own floor count and pitch; the library should provide only the GF bay, MF bay,
corner and window pieces at 10 m.
