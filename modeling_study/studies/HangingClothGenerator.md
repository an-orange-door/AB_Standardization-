# Study: AB::HangingClothGenerator::1.5

Source `Sops/SetDressing/AB.HangingClothGenerator.1.5.hda`, 103 nodes: root has three stage subnets
(`prep_geometry` 13, `sim_geo` 30, `process_final_geo` 22) plus `SIM_OUT` null. Description
`networks/HangingClothGenerator.md`; check `networks/HangingClothGenerator.check.md`: FAIL 0, REVIEW 2
(live 2), INFO 4. Pass 2, group C.

## 1. What it makes
Cloth panels (flags/laundry/bunting) hanging from a sagging rope: a rope of `dist` 10 m with `points` 12,
`segs` 4 cloth pieces of `CL_clothLength` 4 m, draped by two Vellum sims (hair for the rope, cloth for the
panels) and sampled at `frame` (default `$F`). The only simulation-based modeling tool in group C.

## 2. Interface
Folders "Cloth Options" (geometry + edge noise `freq`/`amp`/`rough`, `cuspangle`, `frame`) and "Sim Options"
(rope/cloth drag, stretch, bend, substeps, constraint and collision iterations, `gravity`,
`static_threshold`), plus top-level `resimulate` button, `objpath1` (an object path, read by
`sim_geo/object_merge3` via `chsop`) and **`newparameter` "Label"** — a leftover default-named vector parm
with no reader found (dead). Naming mixed: `CL_clothLength` prefixed, the rest bare Vellum names, and paired
parms disambiguated by a `2` suffix (`dragnormal2`, `niter2`).

## 3. Order of construction (stage subnets, C1)
`prep_geometry`: `line1` (NURBS, `dist`/`points` from parms) → `uvtexture1` → two branches.
Rope: `resample1` (100 segs) → `pinPts1` (grouprange first/last, inverted every-other = the two ends,
inference) → `OUT_TO_VELLUM`. Cloth tops: `carve1` (0.05–0.95, B3) → `resample2` (`segs`) →
`noisePts1` → `carve2` (all breakpoints) → `primitive1` (scale 0.79 about `$CE*`) → `groupraPge1`
(grouprange of prims) → `OUT_TO_CLOTH` — the **segment-and-shrink** pattern again, here making the top
edge of each panel.
`sim_geo`: `object_merge1` (`../../prep_geometry/OUT_TO_VELLUM`) → `vellumhair1` (pin `pinPts1`) →
`vellumsolver1` → `polywire1` (r 0.03) → `rope` group. Panels: `object_merge2` (`OUT_TO_CLOTH`) → per piece
`resample3` (6) → `convert1` → `transform1` (`tz = CL_clothLength*0.5`) and `transform2` (`tz =
-ch("../transform1/tz")`) with edge-noise VOPs `attribvop3/4` (noise only in z: `mulconst 0` on x and y)
→ `merge1` (3 curves) → `skin1` → `convert2` → `uvflatten2` (SCP) → `transform3` (`ty 0.1705`) →
`vellumcloth1` (input 2 ← `switch1`) → `vellumsolver2` → `cloth` group → `merge2` with `switch2`
(**constant `input 1` = empty `null2`, so the rope is dropped from the output**) → `output0`.
`process_final_geo`: `object_merge2` (`../../SIM_OUT`) → `attribdelete1` (all but P) → rope/cloth split
(`delete1/2` on `rope`) → cloth `remesh1` (adaptive, target 0.2) → `connectivity`/`partition`
(`cloth$CLASS`) → `uvflatten1`; rope `uvunwrap1` → `merge3` → **`timeshift1` (`frame`)** → `uvlayout1` →
`normal1` (`cuspangle` parm) → `material1` → `attribcopy1` (`uv`→`uv1`) → `name1` → `pack1` (by name).

## 4. Hard-surface technique
Not hard surface: **simulation as a modeling operator** (candidate new pattern "sim-to-rest": build a
procedural rest state, pin by derived groups, run Vellum, freeze a frame by `timeshift`). Panels are
A2-style skins of three offset curves (top edge, mid, bottom) — section stacking applied to cloth.

## 5. How it stays procedural
Pins and pieces are derived (grouprange patterns, carve fractions, segment-and-shrink) — no hand edits.
- R6 `vellumsolver2 windz` keyframed (2 segments): real for a modeling tool — the result depends on the
  timeline, and with `frame = $F` the output changes on every frame. Acceptable only if the tool is meant
  to be cached at a chosen frame (inference: that is the intent of the `frame` parm).
- R1 `transform3 ty 0.1705` (16-digit value: a dragged handle) lifts panels before attaching — real but
  minor; should be derived from rope sag/polywire radius.
- `switch2 input 1` hard-set — a dead alternate (rope output) kept in the network.

## 6. Output contract
Packed by name (`pack1 packbyname on`, `transfer_groups *`). `name1` `namefromgroupmask *` → inference:
`s@name` = partition group names **`cloth0`, `cloth1`, ...** (one per piece) and `rope` when present.
Materials `../mats/CL_cloth` (group `cloth*`) and `../mats/CL_rope` (group `rope`) — Principled only.
`uv`, `uv1` (copy). No `MaterialStyle`.

## 7. Idioms
**Stage subnets joined by `OUT_TO_*` nulls and relative object merges** · **segment-and-shrink** (third tool)
· **paired transforms by negated `ch()`** · **noise on one axis via `mulconst 0`** · **timeshift to freeze a
sim frame** · **pack by name**.

## 8. Weak spots
Time-dependent output; dead `newparameter`; rope silently dropped by a hard-set switch; `objpath1` is an
absolute-or-relative object path chosen by the user — the only way to give the cloth something to hang on
(inference), so it bypasses SOP inputs.

## 9. Cross-tool contract
(a) No nested HDAs. (b) Consumes geometry named by `objpath1` (any SOP path) as Vellum collision/attach
geometry — not a wired input. (c) Emits packed prims named `cloth<N>` (inferred), groups transferred,
`shop_materialpath` to its internal mats.

## 10. Lessons for a new tool in Jordan's style
- Sim-based modeling fits the rule if pins are derived and the frame is a parm — keep both, and make the
  default frame a fixed number, not `$F`.
- Take the hanging line as SOP input 0 (from a pole/building tool's attach points) instead of `objpath1`.
- Remove keyframes from inside modeling tools; expose wind as a parm.
- Use standard zones (`Cloth`, `Rope`) rather than per-piece names; carry the piece index as an int attrib.
