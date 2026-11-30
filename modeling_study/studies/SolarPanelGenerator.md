# Study: AB::SolarPanelGenerator::3.0

Source `Sops/BuildingProps/AB.SolarPanelGenerator.3.0.hda`, label "AB Solar Panel". 96 nodes, no nested HDAs.
Description `networks/SolarPanelGenerator.md`; check `networks/SolarPanelGenerator.check.md`: FAIL 0, REVIEW 5
(3 live), INFO 4.

## 1. What it makes
A tilted rooftop solar array: a panel frame `mainpanel_width` 3 × `mainpanel_height` 1 × `mainpanel_depth`
0.05 m, divided into `main_panel_divisions` (5) modules across and `main_panel_divisions2` (5) down, each module
a `cols` × `rows` (4 × 4) grid of cells, tilted `panel_angle` 35° on `num_of_legs` (6) leg pairs. One part subnet
`create_solar_panels` (internal nulls `GRID_OUT`, `PAN_SIZE`, `PAN_SIZE1`, `PANEL_GRID_OUT`, `CUTER`,
`LEGS_OUT`) → root `SOLAR_OUT` → vis/colour switches → `output0`.

## 2. Interface
Boilerplate block (`MaterialStyle`, `PropTypeToolMode`, `ToolModeOn`, `uv_layout_on`, `light_map_uvs`,
`vis_uvs`, `use_color`) + snake_case geometry parms. `uv_layout_on` and `light_map_uvs` **are wired** here
(`switch3`, `switch4`), unlike AirCon/Antenna/Dish; `MaterialStyle`, `PropTypeToolMode`, `ToolModeOn` are dead;
`material1` has an empty path. `panel_angle` is an integer (whole degrees only).

## 3. Order of construction
1. **Hierarchical subdivision by measured sample cells** (candidate pattern): `grid1` (width × height, `cols =
   main_panel_divisions`) → inset 0.059 per element → keep fronts → `delete2` keep face `0` → centre →
   `PAN_SIZE` (one module, used only for its size) → `grid2` sized `bbox("../PAN_SIZE", D_XSIZE/D_ZSIZE)`, `rows
   = main_panel_divisions2` → facet → `primitive1` scale 1.2/0.96 per face → copy onto the module centres
   (`primitive2 s 0` → fuse, B4 collapse idiom) → `delete3` keep face `0` → `PAN_SIZE1` → `grid3` sized from
   `PAN_SIZE1` with `rows`/`cols` = cells → `scalePts` (bounding by a stretched `transform3/4` copy) → `transform5
   sx 1.3` → facet → `primitive3` scale 0.906 → copy onto `PANEL_GRID_OUT` → extrude 0.01 = cells (black).
2. Frame: `GRID_OUT` → extrude `-mainpanel_depth` (grey) → merge.
3. **Tilt and trim the legs by a cutter:** `bound1` of the panel with `maxpad 10 10 10` → centred → group
   `cutter` → merge with panel → `transform6 rx = panel_angle` → `CUTER`. Legs: `line1` (`width*0.8`) → `@N up`
   → `resample segs = num_of_legs` → two rows at `±mainpanel_height*0.25` → copy a 0.1 × 1 × 0.1 box (rx 90) →
   `transform12 sy 2` → **`boolean1` subtract the rotated `cutter`** — the legs are trimmed exactly to the tilted
   panel's underside for any angle (candidate pattern "trim supports with a padded bound of the part they carry").
4. UVs (`uvunwrap` + optional `uvlayout`, optional `create_light_map` → `uv1`), normals, ground (`-$YMIN`).

## 4. Hard-surface technique
Grid → inset → per-face copies (cells), extrusions for frame/cells, boolean trim for supports. No bevels.

## 5. How it stays procedural
No FAIL. REVIEW, judged:
- R7 `delete2 "0"`, `delete3 "0"` **[checker: dead] — false positive on "dead"**: both feed `PAN_SIZE`/`PAN_SIZE1`,
  which are read through `bbox()` expressions (the reachability pass doesn't follow expression references, same
  as AwningGenerator `delete1`). Face 0 of a uniform grid is a valid size sample — **acceptable**.
- R1 `transform3 sx 0.7 sy 2`, `transform5 sx 1.3`, `create_legs/transform12 sy 2` — acceptable ratios (B7);
  `transform5` is the cell spacing and could be a parm.
Typed absolutes: inset 0.059, cell thickness 0.01, leg section 0.1, `primitive1 1.2/0.96`, `primitive3 0.906`.

## 6. Output contract
**No `s@name` at all**, no groups exported (`cutter` deleted), `material1` empty, `Cd` grey/black preview,
`uv`/`uv1`. A material cannot be bound to cells vs frame without re-deriving them (inferred: by `Cd`).

## 7. Idioms
**Sample one cell, measure it, subdivide again** · **collapse faces to centres and copy** · **padded bound
of the tilted part as a boolean cutter** · **legs from resample `segs = N`** · **light-map UV subnet**.

## 8. Weak spots
No zones; dead MaterialStyle; integer angle; typed insets/spacing.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes only its own groups `extrudeFront`, `scalePts`, `cutter`. (c) Emits nothing
named; `uv`, `uv1`, `Cd`. No attach points for roof placement (the footprint is the leg bottoms at y=0 after
`-$YMIN`).

## 10. Lessons for a new tool in Jordan's style
- Measure a representative piece (`bbox` of face 0) to size the next level of subdivision — no typed cell sizes.
- Trim supports with a boolean against a padded bound of the part they hold; the fit survives any angle.
- Stamp `s@name` per part (`SolarCells`, `SolarFrame`, `SolarLegs`) before output.
