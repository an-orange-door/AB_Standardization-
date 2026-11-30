# Study: AB::SateliteDishGenerator::3.0 (file 1.0)

Source `Sops/BuildingProps/AB.SateliteDishGenerator.1.0.hda` — operator `AB::SateliteDishGenerator::3.0`,
label "AB Satelite Dish " (filename 1.0 ≠ internal 3.0; "Satelite" misspelt). 65 nodes, no nested HDAs.
Description `networks/SateliteDishGenerator.md`; check `networks/SateliteDishGenerator.check.md`: FAIL 0,
REVIEW 9, INFO 0.

## 1. What it makes
One fixed-size rooftop satellite dish: a parabolic reflector ~1 m across (`line1 dist 1`), rim, a back cone,
a 0.5 m neck and an LNB feed arm. Single part subnet `CreateSateliteDish` (internal nulls `NeckOut`, `EndOut`)
→ root `null1` → `vis_uv` / `use_color` switches → `output0`.

## 2. Interface
Only the 7-parm boilerplate (`MaterialStyle`, `PropTypeToolMode`, `ToolModeOn`, `uv_layout_on`,
`light_map_uvs`, `vis_uvs`, `use_color`) — **five are dead** (only `vis_uvs`, `use_color` are read). No size,
depth or orientation parms.

## 3. Order of construction
1. Profile: `line1` (3 points, `origin y = -dist*0.5`, centred, B5-like) → `transform1` moves points `"0 2"`
   by `tz 0.4` → `convert1` **NURBS order 3** — a 3-CV quadratic curve is an exact parabola, so the dish
   section is a true paraboloid profile (**candidate pattern "quadratic NURBS from three points = parabola"**;
   inferred from order 3 + 3 points) → `resample1 0.01` → `knife1` (keep y>0) → `resample2 0.05` → NURBS
   → `-$ZMIN`.
2. `revolve1` (axis z, 60 divs) = reflector surface; `transform3 tz −0.02` = back skin offset (thickness by
   offset copy + `skin` of matched carves `carve1/2`, A2 variant on surfaces).
3. Rim and back: `carve4..7` take v-domain bands of the revolved surface (`domainv1 0.113`, `0.2`; `carve5`
   and `carve7` copy their partner's `domainv1` by reference) → `ends` unroll → section stack `transform5/6/7`
   (tz −0.04, −0.01, scale 0.9, 0.642) → `skin4` back cone, `transform8 tz −0.5` → `skin5` neck → `NeckOut`.
4. Feed arm: `grid1 size = bbox("../EndOut", D_XSIZE)*.8`, positioned at `centroid("../EndOut", D_Z)` (B1) →
   copy at `tz 0.7879` (dragged) → `skin6`.
5. `merge2` → convert (lod 0.001) → fuse → `EdgeBev1` (group only — **no bevel follows**) → `transform10`
   pivot at `centroid("../NeckOut", D_Z)` (identity — inferred placeholder for an aim rotation).
Dead: `box1` 0.2×1×0.3 mount bracket placed at `bbox("../NeckOut", D_XMAX)` (`transform9`) is not merged;
`bound1`/`transform11` unwired.

## 4. Hard-surface technique
Profile → revolve (candidate lathe pattern, cf. ModernLight), shell by offset surface + skin, bands by carve
fractions (B3 on surfaces), section stack for cone and neck (A2). No bevels, no UVs, no normals.

## 5. How it stays procedural
No FAIL. REVIEW, judged:
- R7 `transform1 "0 2"` — **acceptable**: the end points of a 3-point Line.
- R1 `transform1 tz 0.4` (dish depth), `transform3 −0.02` (shell), `transform4/5 ±0.04`, `transform6 −0.01
  /0.9`, `transform7 0.642`, `transform8 −0.5` (neck), `transform12 0.7879` — **real as a class**: the dish's
  defining proportions (f/D ratio via depth 0.4 on a 1 m line, neck, arm length) are typed; 0.7879 is a
  dragged value. These should be parms (diameter, depth, neck length).
Everything else (arm size and placement, pivots) is measured.

## 6. Output contract
**No `s@name`, no materials, no UVs**; group `EdgeBev1` leaks; `Cd` only from uvquickshade preview. Does not
meet the E output contract.

## 7. Idioms
**3-point quadratic NURBS = parabola** · **revolve + offset + skin = shelled dish** · **carve bands with
referenced domains** · **arm sized from bbox of the rim**.

## 8. Weak spots
No parms; dead mount bracket; no zones/UVs; typed proportions; `transform10` placeholder.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes nothing by name (only its own `NeckOut`/`EndOut` via bbox/centroid).
(c) Emits nothing named; no attach point for mounting (the parked bracket would have been it).

## 10. Lessons for a new tool in Jordan's style
- Expose diameter and focal depth; the parabola trick (3-CV order-3 NURBS) makes them exact.
- Derive mount and arm positions from the reflector (already done for the arm) and wire the bracket in.
- Finish with `s@name` (Reflector, ReflectorBase — both are SHADING zones in the standard), UVs and normals.
