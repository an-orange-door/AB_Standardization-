# Study: AB::FireEscapeGenerator::2.0

Source `Sops/BuildingProps/AB.FireEscapeGenerator.2.0.hda`, label "Fire Escape Generator". 296 nodes. Nested
`AB::LadderGenerator::2.0` ×1. Description `networks/FireEscapeGenerator.md`; check
`networks/FireEscapeGenerator.check.md`: FAIL 2 (both dead), REVIEW 11 (live 7), INFO 22.

## 1. What it makes
A New-York-style steel fire escape: `num_of_floors` (2) platforms `fe_length` 8 m × `fe_depth` 1.6 m with
`floor_slats_number` (20) slats, a guard rail of uprights every `up_support_space` (0.2 m) and
`up_support_height` 1.5 m, triangular angle supports under each platform (`angle_support_height` 0.5), a
`stair_num` (21) step stair between floors, and a top module with a roof ladder (`AB::LadderGenerator`).
Parts at root (C1, upper-case nulls): `create_stairs` → `STAIRS_OUT`; `create_base` → `BASE_OUT`;
`create_angle_supports` → `ANGLE_SUPPORTS_OUT`; `establish_bounds` → `MOD_HEIGHT_OUT`; `CreateTopModule` →
`TOP_OUT`; `FE_BASE_OUT`; `FIRE_ESCAPE_OUT`.

## 2. Interface
No MaterialStyle; `uv_layout_on2`, `uv_light_maps_on`, `vis_uv`, `color_on` then dimensions, ladder block
(`ladder_*`, `parapet_height`, `radius`, `div`, `segs` — passed straight into the nested ladder), colours
`color`..`color7` (preview `Cd` per part group). snake_case (F, older style). Issues:
- `stair_num` default 21 is outside its range `1! 20`.
- `uv_light_maps_on` drives **UV layout** switches in `create_stairs`, `create_base`, `create_upright_supports`,
  `create_floor_slats` (`switch1 input = ch("../../uv_light_maps_on")`) and also the root `uv2` copy — the
  two toggles' meanings are crossed (inferred from the wiring).
- `ladder_tx_adj` / `ladder_tz_adj` are manual nudges exposed as parms (hand placement moved into the UI).

## 3. Order of construction
1. Footprint: root `grid1` (2×2, `fe_length` × `fe_depth`, `t = 1 0 0` typed) → group `base` → `-$ZMIN` (wall at z=0).
2. `create_stairs`: `line2` tread edge (0.4 m) → `copy1` ×`stair_num` with **typed `t = 0.2 0.2 0`** (rise =
   run = 0.2 m) → skins/extrudes (stringers, treads) → `STAIRS_OUT` lifted by the slat thickness
   (`transform5 ty = abs(ch(".../polyext_SLAT_THICK/dist"))`).
3. `establish_bounds`: base + stairs → `knife1` above y=0 → `bound3` → `MOD_HEIGHT_OUT`. **Storey height is
   measured from the stair** (B1): `copy1/copy2 t y = bbox("../MOD_HEIGHT_OUT", D_YSIZE)`, `ncy =
   num_of_floors-1`.
4. `create_base`: `add1` keeps the grid's 4 points; `add2 "0 2"`, `add3 "1 3"`, `add4 "2 3"` build the three open
   rail sides as polylines (**candidate pattern "edges of a footprint as Add-SOP point-group polylines"**) →
   `CURVE_01..03`, joined → `CURVE_ALL`. `create_rail` sweeps a 0.1 × 0.05 `grid1` section; `create_upright_supports`
   resamples the curves by `length = up_support_space` and extrudes down `up_support_height`; `create_floor_slats`
   resamples by `segs = floor_slats_number`; `create_base_supports` from `BASE_IN`.
5. `create_angle_supports`: `add1` triangle whose points are **all `bbox()` reads** of `BASE_BOUNDS_OUT`/`BASE_OUT`
   plus `-angle_support_height` → extrudes → mirror.
6. Floors: split `stairs` vs the rest, copy each `ncy` times by the measured height; top module = base + angle
   supports lifted by `copy2/ncy * H + H` (expression) + `LadderGenerator1` placed at `tx 4` (typed),
   `ty = bbox("../FLOOR_BBOX", D_YMAX)`, `ry 180`, plus the `ladder_*_adj` nudges.
7. Root: merge → `uvlayout1` → `uv2` copy (`attribname = " uv"`, leading space) → preview colours →
   `material1 ../mats/fireescape` (an empty `principledshadercore`) → `output0` → `FIRE_ESCAPE_OUT`.

## 4. Hard-surface technique
Rails as swept rectangle sections (A1), slats/uprights from resampled curves (B5-like counts), triangle
profile extruded for brackets (A4: Add SOP whose coords are bbox expressions), mirror (A6). No bevels;
per-part `uvunwrap`; several `uvlayout`s.

## 5. How it stays procedural
- **H1 `create_base/edit1` (Edit SOP + `.gdelta`, `t = 2 0 0` on points "1 3") — dead**: unwired leftover
  (C5 prototype). Should be deleted, not shipped.
- R7 `add2/3/4` point lists — **acceptable**: indices of a 2×2 grid's corners are fixed by construction.
- R7 `create_rail/delete1/2 "1"` — acceptable (two-point line ends).
- R1 `create_stairs/copy1 t 0.2 0.2` — **real**: rise/run is the stair's defining dimension and is typed; the
  floor height therefore = `stair_num × 0.2` (inferred), so the user cannot set a storey height directly.
- R1 `CreateTopModule/transform1 tx 4` — **real**: ladder x is half the default `fe_length` typed; changing
  `fe_length` misplaces the ladder, hence the `ladder_tx_adj` nudge parm (hand placement in disguise).
- R1 `create_stairs/transform3 sz −1` — acceptable (mirror). Dead: `transform2 ty −2`, `delete3 "0"`.

## 6. Output contract
**No `s@name` at all.** Zones are **primitive groups**: `FE_base_support`, `FE_floor_slats`, `FE_guard_rail`,
`FE_upright_supports`, `angle_supports`, `ladder`, `stairs` (consumed by the preview `color1..8`), and they are
**not deleted** (only `group1` is). One material path for everything. `uv` + optional `uv2`. Whatever
`s@name` LadderGenerator stamps passes through (see LadderGenerator study).

## 7. Idioms
**Storey height measured from the stair bound** · **footprint corners → side polylines** · **bracket profile
from bbox reads** · **copy floors by measured height** · **group-per-part preview colours**.

## 8. Weak spots
Typed stair rise/run and ladder x; crossed UV toggles; `" uv"` leading space in attribcopy (harmless — the
field is a space-separated pattern list; same habit in SkylightGenerator `" N"`); no zones; dead Edit SOP; `stair_num` default out of range; empty material.

## 9. Cross-tool contract
(a) Nested `LadderGenerator1` — drives `ladder_height`, `parapet_height`, `ladder_width`, `ladder_depth`,
`radius`, `div`, `segs` 1:1 from same-named top parms. (b) Consumes groups `base`, `stairs`, `FE_floor_slats`,
`FE_base_support`, `copyGroup0`/`copyGroup*`, and from the ladder the group `ladder` (colour) — inferred to be
emitted by LadderGenerator. (c) Emits groups only (list above), `Cd`, `shop_materialpath`, `uv2`; no attach
points. A building tool cannot zone this asset by `s@name`.

## 10. Lessons for a new tool in Jordan's style
- Derive storey height from one measured part (the stair) and copy floors by it — good; but expose the
  driving dimension (rise) as a parm rather than typing it in a Copy SOP.
- Place sub-assets by bbox of the part they sit on (`ty = bbox(FLOOR_BBOX)`), and do the same for x — never
  add "adjust" parms to fix a typed offset.
- Convert part groups to `s@name` and delete groups before output.
