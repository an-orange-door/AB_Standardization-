# Study (short): AB::ManhattenDistance::2.0 ("AB Manhatten Distance", sic) — component

Source `Sops/Panels/AB.ManhattenDistance.2.0.hda` (61 nodes). Network `networks/ManhattenDistance.md`; check 1
REVIEW (R6, live). Pass 2, group D. **Nested by CityGridGenerator ×3** (`/CreatePattern_002/ManhattenDistance3`,
`/CreatePattern_003/...`, `/CreatePattern_002_Copy/...`), so its contract matters.

**What it does.** A Manhattan-metric (L1) Voronoi partition of a square: `grid1` (10 × 10, 20 × 20 rows/cols typed)
+ `scatter1` (`ScatterPoints`, seed 1 typed) → `Manhattan_Dist` (point wrangle: for each grid point, nearest scatter
point by `|dx| + |dz|`, writes index/`val`) → random `Cd` by `val` → `create_egdes` / `fill_triangle` prim wrangles
build cell faces → per-cell for-each (`divide`, NURBS → `refine` → poly) → `polyextrude1` inset 0.05 → cells
(prim group/name `Block`) and their outlines (`RoadLines`, `RoadLines1`, carved per line with `divsu`) →
`switch1 input = 2` (typed) → **unit-normalise** (`transform1 s = 1/$SIZEX`) → **× `FinalSize`** (`transform2`,
default 512) → `name2` (name from groups: `Block`) → `GF_signGraphic` ramp colours by `colorid`
(`seed_GF_signGraphic` spare). Produces orthogonal "city block" / circuit patterns.

**Outputs (three).** `output0` ← `normal1` (blocks + lines, UVs); `output1` ← `delete6` keep
`@name=RoadLines` (the road/line network only); `output2` ← `polyextrude2` (inset block faces, front group `Block`).

**Procedural?** **R6 `/carve2 domainu2` keyframed (2 segments) — real, live**: a line-reveal animation left inside a
component that CityGridGenerator nests for static geometry; the road lines therefore depend on the current frame
(inferred effect). `timeshift1` (spare `Shift`) also offsets `LinesOut` in time. Seeds typed; `FinalSize` 512 reads
as pixels (sign-graphic heritage: `GF_signGraphic`), but CityGrid sets 4096 and uses it as metres-scale geometry
(inference) — the unit is ambiguous.

**Interface.** `ScatterPoints`, `GF_signGraphic` (ramp, label "Gf Signgraphic"), `divsu`, `FinalSize`. Missing: seed,
grid resolution, inset.

**Contract (for nesting tools).** Consumes nothing. Emits prim `s@name` = `Block` and `RoadLines` (from groups via
`name2`/`delete5/6`), point `Cd` (ramp), `uv`; `Cd` on prims deleted by consumers (CityGrid `attribdelete1 primdel
Cd`). CityGridGenerator drives `ScatterPoints = ch("../../npts1")` or 200, `divsu 2`, `FinalSize 4096`, and overrides
the `GF_signGraphic` ramp keys.
