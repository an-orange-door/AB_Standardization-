# Study: AB::BusStopGenerator::2.0

Source `Sops/CityProps/AB.BusStopGenerator.2.0.hda`, 162 nodes, no nested HDAs, not nested by other tools.
Description `networks/BusStopGenerator.md`; check `networks/BusStopGenerator.check.md`: FAIL 0, REVIEW 10
(all live), INFO 1. City-prop template. **Release-prep additions 2026-11-30 (assistant, not Jordan):** root
`ZoneNames` and the `bus_stop_height` parm (help text "Height of the support posts. The roof sits on top of
them.") feeding `box1/box2.size z`.

## 1. What it makes
A bus shelter: four posts on the corners of a `cus_stop_width` x `cus_stop_depth` (3 x 2 m) footprint,
height `bus_stop_height` 2.3 m, a roof slab (`bus_stop_roof_thick` 0.1) with front overhang (1 m) and a
bevelled raised top detail, three glass walls (back + two sides) in metal frames, a slatted bench
(`bench_height1` 0.45, `bus_stop_bench_slats` 3), and an optional sign copied from an external object.
Everything lives in `CreateBusStop` with sub-subnets `create_details` → `create_bench` → `create_top`,
`sign_attatch_pt`, `final_grouping`, `create_light_map`, `mats`; root null `BUS_STOP_OUT`.

## 2. Interface
Template toggles (`uv_layout_on`, `lightmaps_on`, `vis_uv`, `use_color`, `tool_mode_on` - the last dead),
then shelter/bench sizes, `bus_stopadd_sign` + `sign_object` (oppath), colours. Naming: `cus_stop_width/
depth` (typo for bus), `bench_height1`, `bus_stop_*`.
- **Broken:** `sign_object` is never read. `object_merge1.objpath1 = chsop("../../objpath1")` points at
  a parm that does not exist on the HDA, so the sign branch merges nothing (an R9-class dangling ref the
  checker misses because it only scans `ch()`).

## 3. Order of construction
`grid1` (footprint, 2x2) → `@N = {0,1,0}` → posts: `box1` (0.2 x 0.2 x height, laid along Z then
`-$ZMIN`) `copytopoints1` to grid points `0 1`; `box2` (0.2 x 0.1) to points `2 3` (front vs rear posts).
Posts are knifed at x=0 and faces grouped by normal per side (`insideLeft`, `frontLeft`, `backRight`, ...
C4). Roof: top faces (`group1`) → `polyextrude1` (`roof_thick`) → `bound1` (pad 0.05) → front face moved
by the overhang (`transform3`) → top inset/extrude/bevel (`bus_stop_top_det`). **Glass panels are sized
from the posts**: `delete3/4/5` isolate left/right/inside post faces → `bound2/3/4` (pad y -0.2) →
nulls `BBOX_O1..3` → `create_details/grid2..4` take `size = bbox("../../BBOX_O1", D_ZSIZE/D_YSIZE)` and
`t = centroid("../../BBOX_O1", D_X/Y/Z)` - **B1 measure, don't type**, spanning the gaps between posts.
Frames by inset 0.05 + extrude 0.05; glass by extrude 0.01 centred with `ch("../polyextrude7/dist")*0.5`.
Bench (`create_bench`): back panel's `extrudeBack` face → knife → bound `box3` → face `2` → knife at 0.2
→ extrude 0.75 → raised `bench_height1` → face point `4` shifted by `bench_width_adjust`; seat top
(`create_top`): face `3`, extruded `bench_top_height` with `divs = bus_stop_bench_slats`, front faces →
`facet` → `primitive s 1 0.9 1` (slat gaps) → extrude `slats_thick`. Sign attach: back glass collapsed
to a point (`scale 0`, pushed `inset*0.75`) → `@N {0,0,1}` → group `attach_sign`. Tail: colours by
group, optional sign copy, normals, UVs, lightmap, `final_grouping` (four `delete`+`groupdelete *`+
`SP_*` branches) → `normal2` → `material1` (four `../mats/SP_*`).

## 4. Hard-surface technique
Boxes + normal-direction face groups + extrude/inset; frames as inset-then-extrude of measured grids;
slats as a divided extrude with each face scaled 0.9 (gap by primitive scale). One `polybevel` on the
roof detail (`bus_stop_top_det_bev`, all edges).

## 5. How it stays procedural
No hand edits; glass panels measured from posts.
- **R3 `box1/box2` size 0.2 x 0.2 / 0.2 x 0.1 + expression z** - acceptable post section (a real
  absolute); flagged only because the 2026-11-30 edit made z an expression.
- **R7 `copytopoints1/2` target `0 1` / `2 3`** - acceptable (Grid point order is fixed for rows=cols=2).
- **R7 `create_bench/delete9` `2`, `transform1` `4`, `create_top/delete1` `3`** - fragile but bounded
  (fixed box/knife topology); a normal-direction group would document intent.
- **R1 `sign_attatch_pt/transform1 scale 0`** - false positive (collapse-to-point, B4).
- **R1 `transform4 ty 0.5948495864868164`** - real: dragged absolute sign height; the sign does not
  follow `bus_stop_height` (moot while the sign branch is broken).
- **R1 `create_top/transform2 ty 0.1, sz 0.1`** - absolute/ratio mix; bench back offset absolute.
- Not flagged: `transform3.tz = ch("../../bus_stop_roof_overhang")0000000000000004` - the raw
  `.chn` holds this fused literal (`default = 0.80000000000000004`); evaluation status unknown offline.

## 6. Output contract
`ZoneNames` (recent): `SP_metal → "BusStopMetal"`, `SP_glass → "BusStopGlass"`, `SP_benchTop → "BenchTop"`,
`SP_benchBase → "BenchBase"`. `final_grouping` makes those groups from the build groups (`bench_seat`,
`bench_top`, `bus_stop_glass`, `bus_stop_met1/2/3 bus_stop_top_det postRear`); `shop_materialpath
../mats/SP_*`; `Cd`; `uv`/`uv1`; vertex N 22. SP groups survive to output.

## 7. Idioms
**Measure gaps with `bound` → `*_BBOX` nulls → `bbox()/centroid()` driving grids** (B1, a clean
instance) · **front/rear post variants by point index on a 2x2 grid** · **slat gaps by per-face
`primitive` scale** · **`final_grouping` subnet: build groups → material groups** (candidate E-pattern:
build-time groups are remapped to a small set of `SP_*` material groups in one place) · centre-by-half
-extrude (`ch("../polyextrudeN/dist")*0.5`).

## 8. Weak spots
- Sign branch dead through `chsop("../../objpath1")`; sign height dragged.
- Fused literal on the overhang expression; index picks in the bench.

## 9. Cross-tool contract
(a) Nested: none. (b) Consumes: an external object by `objpath1` (broken); internally groups
`attach_sign` (point), `extrudeBack`, `extrudeFront`, `bench_seat`, `bench_top`, `bus_stop_glass`,
`bus_stop_met*`, `postRear`, side groups; node paths `../../BBOX_O1..3`. (c) Emits `s@name`
`BusStopMetal`, `BusStopGlass`, `BenchTop`, `BenchBase` (root `ZoneNames`); groups `SP_metal`, `SP_glass`,
`SP_benchTop`, `SP_benchBase`; `shop_materialpath`.

## 10. Lessons for a new tool in Jordan's style
- Size infill panels from measured gaps (`bound` → null → `bbox()`), never from typed widths.
- Do the build-group → material-group remap once, at the end, in a named subnet.
- Wire oppath parms by their real name and check that `chsop()` targets exist.
- Bench/roof offsets should be ratios of the shelter size.
