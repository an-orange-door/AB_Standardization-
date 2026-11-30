# Study: AB::RooftopMechanicals::3.0

Source `Sops/BuildingProps/AB.RooftopMechanicals.3.0.hda`, label "AB Rooftop Mechanicals". 231 nodes. Nested:
`AB::PipesAndEnds::1.0`, `AB::GroupWalls::2.0`, **`labs::measure_curvature::3.0`**. Description
`networks/RooftopMechanicals.md`; check `networks/RooftopMechanicals.check.md`: FAIL 2 (live), REVIEW 13,
INFO 9.

## 1. What it makes
A rooftop HVAC unit: a rounded box body (`ACMainBodyWidth` 3 × `ACMainBodyHeight` 2 × `ACMainBodyLength` 6 m) with
recessed side panels, a top fan opening with bezel and wire grate, and a random spray of pipes leaving the
side walls (`PipesLengthMin/Max` 1–3 m, `PipesSizeMin/Max` 0.1–0.2 m, `PipePlacementSeed` 96). Parts (C1): 
`CreateMainBody` → `BodyOut` (internally `MainBodyOut`, `FanBaseOut`, `TopPointOut`), `CreatePipes` →
`PipesOut`, `CreateFanBezel` → `FanBezelOut`, `CreateFanGrate` → `FanGrateOut`; root merges the four `*In`.

## 2. Interface
Label/separator sections (F): boilerplate (`PropTypeToolMode`, `ToolModeOn`, `uv_layout_on`, `light_map_uvs`,
`vis_uvs`, `use_color`), geometry (PascalCase), colours incl. three **ramp** parms (`PipesRandomColor`,
`Pipe_Ends_Color`, `Nuts_Bolts_Color`) relayed into wrangles' spare ramps channel by channel. **No
`MaterialStyle`** — the root `switch2` (Principled/Unreal) is a constant `input = 0`. Dead: `PropTypeToolMode`,
`ToolModeOn`, `light_map_uvs`, `vis_uvs`, `use_color` (no reader); only `uv_layout_on` is wired.

## 3. Order of construction
1. **Body:** `box1` (three parms) → `SideEdgeBev1` (edge group by **bounding box sized from the box**: x+1,
   y×0.5, z+1 — the horizontal mid-band) → round bevel 0.36 → `EdgeBev1` → bevel 0.2 → ground. Panels:
   `CreateMainBody/CreateMainBody` cuts with **8 knives at typed origins** (z ±1.7/1.75/1.8, x −1/−0.95/
   0.975/1.025) → `PrimExtrude1..4` bounding-box groups **positioned from the knife origins** (`t =
   ch("../knife4/originz")`, `size = box1/sizey*2`) → `polyextrude3 group PrimExtrude*` inset 0.016, depth
   −0.0314 → bevel on `extrudeBackSeam`.
2. **Fan base:** `ProcessTop` re-cuts with **paste-relative copies of `knife1`/`knife3`** → top faces (+Y) →
   `TopWidth`/`TopDepth` point attributes = `bbox("../IN", D_XSIZE/ZSIZE)` → collapse to centroid (`scale 0`
   → fuse → `@N {0,1,0}`) → `TopPointOut`; `circle2 scale = point(..., "TopWidth")*0.3` copied onto it →
   extruded, boolean-subtracted from the body (fan hole). **Sizes travel as point attributes** on the attach
   point (candidate pattern "attach point carries the size of the face it came from").
3. **Bezel / grate:** from `FanBaseOut`: inset −0.2, extrude 0.1, angle bevel → `FanBezel`; grate =
   circle→NURBS → scaled copy 0.2 → `skin1` → `carve1 divsv 8` isoparms → `delete3 "0 1 8"` → rings by
   `polywire` 0.015, spokes `copy1 ncy 12, ry = 360/ch("ncy")` (radial array), grate lifted by
   `ch("../../CreateFanBezel/polyextrude5/dist")*0.5` → `FanGrate`.
4. **Pipes:** `CreatePipePoints`: `BodyOut` → **`GroupWalls1` (AB::GroupWalls) gives side groups `x1 x2 z1
   z2`** → shrink, `divide3` brick 0.5 → `measure area` → drop faces `@area < .2` → `sort primsort seed
   PipePlacementSeed` → per piece `grouprange` 1 of 20 → collapse faces to points → `attribrandomize`
   `Length` [min,max] and `Size` → for each point: `line1 dist = point(..,"Length")` copied onto it → keep
   end, drop to ground (`-$YMIN`) → `add1` polyline → `polybevel3 point 1, offset = Length*0.3` (elbow) →
   **`PipesAndEnds1 main_rad = point(..,"Size")`** → per-iteration wrangle (`attribwrangle1` with
   `foreach_begin2_metadata1`). Split by `Hose`, `HoseEnd`, `@name=HW_Bolt @name=HW_Nut @name=HW_Washer` →
   names `Pipes`, `PipeEnds` (bolts keep HardwareMaker names) → random ramp colours → `attribdelete "Length
   Size id"`.
5. Root: `measure_curvature1` (Labs) → `uvtexture1` (`uv1`) → optional uvlayout → `material1`
   (`../mats/Metal_GalvanizedRusty_01`) → `switch_CurvatureAttrsOff` (constant 0: curvature attrs kept).

## 4. Hard-surface technique
Bevel bands chosen by bounding box; panel recesses from knife cuts + bounding groups; boolean fan hole; wire
grate (polywire, radial copy); pipes via a nested pipe HDA on random points (**candidate pattern "scatter on
area-filtered wall faces with seed sort → per-point random attributes → nested generator"**).

## 5. How it stays procedural
- **H5 `measure_curvature1` (labs) — real and live**: a Labs dependency on the output path (release blocker
  per the library analysis). Its curvature attributes are not even removed (switch constant 0).
- **H3 `CreateFanGrate/delete3 "0 1 8"` — technically a literal list but stable**: indices of isoparms a
  `carve divsv 8` generates; fixed count, so deterministic. Should be a `grouprange`/expression to be robust.
- R7 `CreatePipes/delete8/10 "1"`, `polybevel3 "1"` (2/3-point lines) — acceptable. `CreateFanBezel/
  polyextrude1 group 0`, `CreateFanGrate/delete4 8`, `delete5 0` — acceptable on generated counts.
- R1 `transform1..4` sy 0.75/0.8, sx/sz 0.9 — acceptable ratios (B7). `transform11 0.2` ratio. `scale 0` —
  false positive (collapse idiom).
- **Unflagged and real:** the 8 knife origins and the bounding-group `t.x 0.0082`, `size.z 0.2011` are typed
  absolutes for the default 3×2×6 body — panels do not follow `ACMainBody*` (inferred). Bevels 0.36/0.2.

## 6. Output contract
`s@name`: **`MainBody`, `FanBezel`, `FanGrate`, `Pipes`, `PipeEnds`** + from PipesAndEnds/HardwareMaker
**`HW_Bolt`, `HW_Nut`, `HW_Washer`** (inferred to pass through `attribwrangle4`). One `shop_materialpath` for all;
`uv` + `uv1`; `Cd` (ramps); point attribs `concavity`/`convexity` leak (from Labs). Groups deleted per part.

## 7. Idioms
**Bounding-box groups positioned from knife origins** · **attach point carrying face size attributes** ·
**seeded sort + every-Nth for random placement** · **attribrandomize ranges from min/max parms** · **radial
copy `ry = 360/ncy`** · **ramp parm relayed into a wrangle's spare ramp**.

## 8. Weak spots
Labs dependency; typed knife positions; no MaterialStyle; dead boilerplate; curvature attrs leak; Unreal
branch deletes `name` first (dead today, a trap if enabled).

## 9. Cross-tool contract
(a) Nested: `PipesAndEnds1` — drives `main_rad` from per-point `Size`; `GroupWalls1` — no parms overridden;
`measure_curvature1` (labs) — defaults. (b) **Consumes by name from nested tools:** groups `x1 x2 z1 z2` (from
GroupWalls), groups `Hose`, `HoseEnd` and names `@name=HW_Bolt @name=HW_Nut @name=HW_Washer` (from
PipesAndEnds / its HardwareMaker); point attribs `Length`, `Size`, `TopWidth`, `TopDepth` (own). (c) Emits the
8 zones above, `uv1`, `Cd`, `concavity`, `convexity`.

## 10. Lessons for a new tool in Jordan's style
- Position panel cuts from the box size (`ch("../box1/sizez")*k`), not typed knife origins; the bounding groups
  already follow the knives, so only the knives need deriving.
- Carry a face's dimensions on its attach point as attributes; downstream parts size themselves from it.
- Random placement = filter faces by area, seed-sort, take every Nth; keep the seed exposed.
- Never put a Labs node on the output path of a shipped HDA.
