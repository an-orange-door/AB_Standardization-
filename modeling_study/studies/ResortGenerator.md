# Study: AB::ResortGenerator::3.0

Source `Sops/Buildings/AB.ResortGenerator.3.0.hda`, label "AB Resort Generator". 407 nodes. Nested:
`AB::GroupWalls::2.0` x1. Description `networks/ResortGenerator.md`; check `networks/ResortGenerator.check.md`:
FAIL 1, REVIEW 12, INFO 14. Pass 3, 2026-11-30; offline read, not cooked.

## 1. What it builds; architecture
A resort hotel slab tower: a tall ground floor (`grnd_flr_hght` 10), `num_of_floor` (20) identical mid floors of
`mid_floor_height` 5 with projecting floor slabs (`floor_slab_overhang` 4, `floor_slab_height` 1), extruded corner
piers, punched windows and terrace door openings, and a roof with a pool and an optional rooftop clubhouse. Two detail
tiers by `bld_vis_mode` (Low/High Res). Footprint **in modules**: `bld_footprint_x` (50) x `bld_footprint_z` (30)
times the invisible `bld_mod_size` (10) — at defaults a 500 x 300 m plan and ~115 m tall (inferred from the
expressions; needs a cook to confirm the intended scale).
Root: `CONTROL` null (spare parms relaying root parms, C6) → `CreateFootprint` (`add3` rectangle →
`BLD_SHAPE_OUT`; no Output node) → `DefineFootprintModules` (output0 = resampled outline with red corner points) →
`FootprintOut`; `CreateModules` (no Output node; publishes `GF_OUT`, `MF_OUT`, `ROOF_OUT`, `ACCESS_SHAFTS_OUT`) →
root `object_merge5/4/3` (GF, MF, ROOF) → `merge2` → `material1` (4 slots, **all `shop_materialpath` empty**) →
`output0`. `mats` holds one Principled shader.
| stage | path |
|---|---|
| footprint | `/CreateFootprint/add3` (closed rectangle from `CONTROL/bld_footprint_x|z * bld_mod_size`) |
| module points | `/DefineFootprintModules` (`resample3 length = bld_mod_size`; corners by copied spheres + bounding group, A19) |
| ground floor | `/CreateModules/GroundFloor/GF_LR` (HR = `GF_HR` object-merging LR) |
| mid floor | `/CreateModules/MidFloor/MF_MOD_LR|MF_MOD_HR` → `copy1 ncy = num_of_floor` |
| roof | `/CreateModules/Roof/{create_roof_pool,create_clubhouse}` |
| access shafts (dead) | `/CreateModules/create_access_shafts` (→ `ACCESS_SHAFTS_OUT`, not merged at root) |
| lot placement (dead, broken) | `/DefineFootprintModules/object_merge9 ../../RESORT_BLOCKS_IN` → `OUT_BBOX` → `OUT_PTS` (`resLotSizeX/Z`) |

## 2. How each stage is constructed
**Footprint and modules.** `add3` (4 points, closed) sized by `CONTROL` relays; `resample3` by `bld_mod_size` makes
module points; corner points found by copying spheres onto the original 4 points and grouping by bounding object
(`cornerPTS`, A19), coloured red vs yellow (G "colour as class id"). Rectangle only: `building_footprint_style`
(Rectilinear/Circular/Profile Base/Modular Based) and `bld_typ` (Rectangular/Arc) have **no readers**; the L-insets
`bld_l_inset_1/2` are read only by `CONTROL` (relay without consumer).
**Ground floor (GF_LR).** Footprint extruded `grnd_flr_hght` → `partition color_r_g_b` → corner faces
(`color_255_0_0`) optionally extruded `dist3` (−5 default; `switch1 = add_corner_extrudes2`) → `GF_corners`; wall
faces (`color_255_255_0`) → `GF_walls` → `grouprange1` **1 of every 4** → `GF_doorWalls`: `subnet1` builds one
door module from the **first** door wall (`delete7 group 0`): knife at **typed y 4**, door width **centroid ± 2
(typed 4 m)**, frame inset 0.4 → copied to every door-wall centre (collapse `transform3 scale 0`, for-each,
`copytopoints1`) — "measure the first module, stamp it everywhere" (as IndustrialBuildings); other walls → inset
`0.4` frames (`polyextrude3`) → `GF_winFrame`, `GF_winGlass`.
**Mid floor (MF_LR).** Footprint extruded `mid_floor_height`; corners vs walls by partition; walls through
`GroupWalls1` (z1 only for the door template, `delete9 group 0`); `doorGroup` = **1 of 10** modules (terrace doors:
`subnet1` knife typed y 3, width centroid ± 2), `solidWallGroup` = 1 of 3 of the rest (`MF_solidWalls`), the rest →
window inset `0.2` (`polyextrude4`); corners extruded `MF_corner_extrude` (`MF_add_corner_extrudes`). `create_floorSlab`:
`box1` sized **`bld_footprint_x*10 + floor_slab_overhang`** (typed 10, not `bld_mod_size`). `MF_MOD_HR` re-derives
windows (`MF_create_windows`: inset `MF_win_frame_thick`, depth `−MF_win_frame_depth`), door walls, solid walls,
corners, slabs from the LR result, each with its own UV switch. Stacking: `MidFloor/copy1 ncy = num_of_floor`, `t =
bbox("../MF_MOD_OUT", D_YSIZE)` (B2); offset `grnd_flr_hght` (`MF_MOD_LR/transform3`).
**Roof.** `create_roof_pool`: slab box (same `*10` sizing) → knives at ±25 % of each side → 3 x 3 grid of roof tiles
→ centre tile `poolPlane` (bounding group) inset 1, sunk −1 (water `RT_PoolWater`) and −4 (pool walls) →
`RT_roof`; `selectRoofTiles basegroup "1 3 6"` (**H3 FAIL**, literal tile list) → `ROOF_TILES` → `create_clubhouse`:
`BB_resampleWithCorner` (resample with corner detection), walls `CB_wall_height`, `RT_windows`, `RT_corners`,
`RT_roof` (`delete9 group 5`, bound face) → `CB_*` groups; `switch_ADD_UV_LAYOUT input = ch("../../../../../../
BD_industrial_buildings1/uv_layout")` (T4, see 4). `Roof/transform6` lifts the roof to `bbox("../../MF_OUT", D_YMAX)`.
Clubhouse presence: `switch_ADD_CLUBHOUSE` (`RT_add_clubhouse`) or `switch_ADD_CLUBHOUSE1` (`input`, an integer
named "input") chosen by `tool_mode` (E3-like Manual/Script twin).

## 3. Placement and proportions
Module-based (`bld_mod_size` invisible, 10). Typed: door opening 4 x 4 (GF) and 4 x 3 (MF), frame insets 0.4/0.2,
pool inset 1 / depth 1 and 4, roof-tile split at 25 %, slab sizing factor `*10` (duplicates `bld_mod_size`),
`CONTROL` constants `door_orgin_left 1.09`, `grn_floor_foor_width 3.6`, `grn_floor_door_height 3.61` (no readers).
Patterns by `grouprange` period (doors 1/4 on GF, 1/10 on MF, solid 1/3), not by seed; no randomness. Integer floor
heights.

## 4. Hand-edit / fragility findings
- **H3 FAIL** `create_roof_pool/selectRoofTiles basegroup "1 3 6"` — **real**: hand-picked tiles of the 3 x 3 knife
  grid; holds only while the knives give exactly that topology; the clubhouse sits on whichever prims those are.
- R7 `GF_LR/subnet1/delete7 0`, `MF_LR/delete9 0` — design limit (one door template); `create_clubhouse/BB_resample…/
  delete6 5`, `RT_roof/delete9 5` (bound faces), `polyfill1 0` — acceptable. R1 `GF_LR|MF_LR/transform3 scale 0` —
  false positive (collapse idiom). Dead-branch items (`DefineFootprintModules/delete1`, `transform6 s 0`,
  `create_access_shafts/polyfill1`) — correct, dead.
- **R9 / T4** `create_clubhouse/switch_ADD_UV_LAYOUT` reads `BD_industrial_buildings1/uv_layout` six levels up —
  evidence this subnet was copied from an IndustrialBuildings scene (inferred); clubhouse UV layout never follows the
  resort's `uv_layout`.
- **T3** `DefineFootprintModules/object_merge9 ../../RESORT_BLOCKS_IN` — no such node; the lot-driven chain is dead.
- **T2** `CreateFootprint`, `CreateModules`, `GF_HR` have no Output node (work via named nulls / display flags).
- Effectively dead: `create_access_shafts` (47 nodes; `ACCESS_SHAFTS_OUT` not merged), `GF_HR` (= LR).

## 5. Interface
Boilerplate (`work_mode`, `uv_layout`, `lightmaps_on`, `newparameter` [labelled "Vis UV"], `use_color`, `tool_mode`),
a "Processing Options" folder with sub-folders Rectilinear / Ground / Mid / Top / Roof, and an "Output Options"
folder (`file_option` Alembic/FBX with empty sub-folders).
- **Dead (0 readers):** `work_mode`, `lightmaps_on`, `newparameter`, `use_color`, `building_footprint_style`,
  `bld_typ`, `dist2` (invisible), `file_option`; relay-only (dead): `top_floor_height`, `bld_l_inset_1/2`.
- Leftover names: `newparameter`, `dist2`/`dist3` ("Distance"), `input`.
- "Top Floor Option" folder is empty; there is no top floor.
- Missing: balcony rails, room-unit rhythm, setbacks/podium, plan shape, real doors/windows (no nested generators).

## 6. Limits of the design as built
- Rectangular slab only; the four style/type menus that promise circular, profile and L plans do nothing.
- Every mid floor identical (one module copied `num_of_floor` times); no setback, no crown, no podium/tower split.
- Openings are bare inset planes — no WindowGenerator, DoorGenerator, balcony or railing; terrace doors without
  terraces.
- No `s@name`: zones are groups `GF_*`, `MF_*`, `RT_*`, `CB_*` (e.g. `GF_winGlass`, `MF_floorSlabs`, `RT_PoolWater`,
  `CB_roofTop`) used by `material1` with empty paths.
- Sizing inconsistency: module size `bld_mod_size` vs typed `*10` in slab/pool boxes.

## 7. Cross-tool contract
**(a) Nested:** `AB::GroupWalls::2.0` x1 (`MF_LR/GroupWalls1`, locked, no parms). No other AB tool.
**(b) Consumed by name:** none by `@name=`. Groups: GroupWalls `z1`; own `color_*` partitions, `cornerPTS`,
`buildingPlane` (from the missing `RESORT_BLOCKS_IN` — would be CityGrid/CityGenerator block output, inferred from
the name), `GF_doorWalls`, `doorGroup`, `solidWallGroup`, `MF_winWalls`, `poolPlane`, `selectRoofTiles`, `y*`, `x*`.
External parm read: `BD_industrial_buildings1/uv_layout` (T4).
**(c) Emitted:** groups `GF_corners`, `GF_walls`, `GF_winFrame`, `GF_winGlass`, `MF_corners`, `MF_solidWalls`,
`MF_floorSlabs`, `MF_winFrame`, `MF_winGlass`, `RT_roof`, `RT_PoolWater`, `CB_Corners`, `CB_roofTop`, `CB_roofTopSides`,
`CB_roofTopUnder`, `CB_winFrames`, `CB_winGlass` (from `material1` group lists); `uv`; `Cd`; detail/prim
`shop_materialpath` empty. No `s@name`, no `unreal_*`. Everything is unnamed (inferred).
**(d) Rename impact:** none across tools today; if `RESORT_BLOCKS_IN` were wired to a layout tool, its group
`buildingPlane` would become a cross-tool contract.

## 8. Lessons
1. Keep the module-point footprint (resample + corner classes) and the "stamp one module" idea, but drive the
   module from attributes (type: window/door/solid/corner) instead of `grouprange` periods and literal templates.
2. Use the library: WindowGenerator for glazing, DoorGenerator for terrace/entrance doors, a balcony/railing tool,
   Awning; this is the most under-detailed building in the set.
3. Make plan shape real (the menus exist) or remove them; fix the `*10` vs `bld_mod_size` split and state units
   (the defaults read as 500 m wide).
4. Finish the lot-driven path (`RESORT_BLOCKS_IN`) as a real input, or remove it with the access shafts.
5. Stamp `s@name` from the existing group names at the end, and either bind materials or drop `material1`.
