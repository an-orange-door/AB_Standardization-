# Study: AB::ModulesGothic::2.0 — a baked Gothic kit (Great Hall / Basilica) behind a category menu

Source `Sops/Modules/AB.ModulesGothic.2.0.hda` (21 MB), label "AB Modules Gothic", 4051 nodes (261 subnets).
Description `networks/ModulesGothic.md` (5.3 MB, 16 423 lines); check `networks/ModulesGothic.check.md`:
FAIL 1693 (H1 606, H2 99, H3 982, H5 6), REVIEW 489, INFO 169; 924 in dead branches. Pass 3, group F.
**Sampled, not read whole**: root, every category network, `Walls/WallStyle_01..03` (all levels of
GH_wall_mod_001 and GT_BS_wall_mod_001), `RoofsExterior/ROOF_MOD_01_01..03`, `Doors/Door_001`,
`PlantOns/Rectangular`, `Towers` (wiring traced from `output0`), all file paths, all nested HDA instances,
all `name`/`unreal_material` writers. Per-category finding counts computed from the check file.

## 1. What it is — the catalogue
Root `switch1 input = ch("../ModuleType")` over 8 category subnets; five more root subnets are unwired.

| `ModuleType` | category | items (switch) | storage | live H-findings |
|---|---|---|---|---|
| 0 Walls | `Walls` → `WallStyle_01` (Great Hall `GH_wall_mod_001..005`), `_02` (Basilica `GT_BS_wall_mod_001..005`), `_03` (`open_arched_wall_mod_01/04`, `arched_wall_02/03`, `arched_wall_03_ruin`) by `WallModStyle` + `WallModuleNumber1/2/3` | 15 | baked sheets `$JOB/bgeo/arch/gothic/walls/GT_GH_wall_modules_v002`, `wall_modules/GT_basilica_mods/GT_basilica_mods_v006`, `GT_open_arched_wall_mod_03(_ruins)_v001` | 41 |
| 1 Doors | `Door_001`, `GT_door_single_002` by `DoorModuleNumber` | 2 | `doors/AB_gothic_door_001/GT_door_001_LR/HR` + live modelling | 166 |
| 2 Roofs Exterior | `ROOF_MOD_01_01..03` — **all three merged** (`output0 ← merge1`) | 3 | `roof_modules/lr/GT_roof_mod_01_0N_v005` | 3 |
| 3 Roofs Interior | `roof_fancy_create_001` (one) | 1 | live modelling, `$JOB/assets/gothic/roofs/GT_fancy_roof_001/geo/$OS.abc` ROP | 79 |
| 4 Trim | `Trim_01..03`, `trim_crown_create_001/002` by `GothicTrimStyle` | 5 | `trim/fancy_trim_001/…straight/round/arch`, `trim/crown/…`, `trim/GT_trim_002` | 14 |
| 5 Plant Ons | `Rectangular`, `Square`, `round` by `PlantOnsMenu` (`rosettes` unwired) | 3 | `details/GT_rect_tile_01_LR`, `GT_square_tile_01_LR/HR` | 7 |
| 6 Set Dressing | `Fountains`, `ArchitecturalPlantOns` (a copy of that tool's gothic tile), `WoodPaneling`, `Fireplaces` by `SetDressingMenu2` | 4 | mostly live modelling | **475** |
| 7 Towers | one tower (`Towers/output0 ← merge10`) | 1 | live modelling + nested AOD arch tools | 245 |
| unwired | `Columns`, `Floors` (`FloorModule_001..003`), `Windows` (25 subnets, holds the root display flag), `Collonades`, `Furniture` | — | files + modelling | 0 (all dead) |

Provenance: the one `stash` (`Walls/WallStyle_01/LokedFile/stash1`, beside a locked `file1`) decodes to
`hostname AOD-AW-01`, `date 2025-12-13 07:21:14`, `artist jorda`, `Houdini 20.5.550`. All 39 `file` nodes read
**`$JOB/bgeo/arch/gothic/…`** and are locked (`.data`) — 98 `.data` blobs in all; these are the product.
Exports point the same way: `rop_geometry` → `$JOB/bgeo/arch/gothic/{trim,columns,windows/…}/$OS.bgeo.sc`,
`rop_fbx` → `$JOB/fbx/gothic/windows/…` (all in dead branches).

## 2. How a baked module is stored and normalised
Pattern (`Walls/WallStyle_01`): **one locked sheet holds all five modules, each a named group**
(`LokedFile/file1` → `stash1`) → per module `delete5 group = GH_wall_mod_001 keep` → `attribcopy uv1` →
`transform6 t = -$CEX -$YMIN -$CEZ` (centre x/z, **sit on y = 0**) → optional Unreal branch → `output0`.
Normalisation census: `-$CEX -$YMIN -$CEZ` ×32, `-$CEX -$CEY -$CEZ` ×16, ten other variants (incl. `-$ZMIN`
back-on-z = 0 for plant-ons: `PlantOns/Rectangular/transform2`). **No unit scaling** (`1/$SIZE` appears 14
times, none on a wall module): modules keep native size — e.g. `GH_wall_mod_001` collision boxes span
13.44 × ~9.6 m, `GH_wall_mod_002` is 2.7 m wide (`CreateUnrealCollisonGeo/box1`).
Wall modules carry **attach points**: `WallStyle_01` deletes `win_pts*` points from the wall and
`copytopoints1` (`targetgroup win_pts*`, `pack on`, `idattrib variant`) a baked window
(`AddWindow/FileIn/file3` → `windows/windows_great_hall_small/…_MR.bgeo.sc`) onto them, centred `-$CEY`.
This is B4 attach points carried *inside baked content* — the only library that does it.

## 3. Procedural parts
Towers (`circle1` r 5 → `polyextrude1 -20` → literal-edge extrudes/splits → `revolve`, `skin`, UDIM-named
groups `tower_01_1001..1005`, `tower_detail_1007..1011` + `uvtransform` per tile), RoofsInterior
(sweeps, `connect_and_partition`), Doors and SetDressing are hand modelling recorded as nodes (T14).
Procedural idioms present: arch profiles from `AOD::arch_creator` (Towers), revolve/skin (lathed tower
parts, A2/A8), `copyxform` tiling. Nothing is driven by a promoted size parm.

## 4. Selection and delivery
Menus: `ModuleType` 8 entries = 8 inputs. `WallModuleNumber1/2` range 0–5 for 5 inputs and `GothicTrimStyle`
0–5 for 5 inputs (T5, one extra value each). Sub-menus hide by `ModuleType` (I). One output; module at its
native size, centred, base on y = 0 (walls/roofs), packed only for the windows inside WallStyle_01.
`RoofsExterior/switch1 input = ch("../../roofType")` reads a parm that does not exist (T3) — but only feeds
the unused `ROOF_MODULES` null; the live output is `merge1` = all three roof modules at once.

## 5. Fragility (live first)
- **T4 absolute paths on the live path**: `Walls/WallStyle_02/GT_BS_wall_mod_001/object_merge1 objpath =
  /obj/geo1/ModulesGothic1/Windows/WIN_BAS_ARCH_001_HR` → `merge3` → `output0` (windows appear only if the
  asset instance is literally `/obj/geo1/ModulesGothic1`); `SetDressing/Fountains/subnet13/subnet9/
  object_merge1/2/6 → /obj/trim/TILE_RECT_01_LR`, `/obj/trim/TILE_SQ_01_LR` (default Set Dressing item).
- **T3 relative paths to nodes outside the asset**: `GT_BS_wall_mod_00N/object_merge7 ../../../../
  GT_BS_wall_mod_00N/ENDS_OUT` ×5 (no such root node) — survive only because `object_merge7` is locked.
- **T11 material slots**: `RoofsExterior/ROOF_MOD_01_01/unreal_material` writes tile `roof_mod_01_1001` to
  group **`roof_mod_01_1002`** (then `unreal_material1` overwrites it) — group `roof_mod_01_1001` gets no
  material; `Walls/WallStyle_02/GT_BS_wall_mod_004/unreal_material1` uses group **`GT_wall_trim_002`**
  (module 002's) for tile `_1008`. Both copy-paste slips, both live.
- H5 / missing types: see §9(a). H1/H3 live counts above are content history; 924 findings are dead.
- R9 ×22 `Towers/uvtransform13..25 tandeg` reference `begintandeg/endtandeg` on `uvtransform12` (no such
  parm → 0; reference-copy artefact, C7).
- Size: 4051 nodes for a library; most live cost is SetDressing (475 live H) and Towers (245).

## 6. Interface
Promoted: `ModuleType`, `GothicTrimStyle`, `SetDressingMenu2`, `PlantOnsMenu`, `UnrealOn`, `WallModStyle`,
`WallModuleNumber1/2/3`, `DoorModuleNumber`. Good shape (category menu + per-category variant), the only
Modules library with a real picker. Missing: window choice for walls, roof choice (the switch exists),
a "deliver all as named pieces" mode for building tools, LOD (HR/MR/LR files exist).

## 7. Output contract
- **Shading identity is `s@unreal_material`**, not `s@name`: 51 writers of
  `MaterialInstanceConstant'/Game/Models/<set>/…_10NN'`, per **UDIM-tile group** (`roof_mod_01_1001`,
  `GT_wall_int_001`→`…_1001`, `tower_01_1001`…), plus `i@unreal_uproperty_LightMapResolution = 512`, both only
  when `UnrealOn` (`switch1 input = ch("../../../../UnrealOn")`). Engine collision `collision_geo_ucx_box*`
  groups ×67 (D5), also gated by `UnrealOn`.
- `s@name` only 9 writers: **piece ids** `ExteriorArchedWall_001`, `GothicReactangularPlantOn_01` (sic),
  `GothicSquarePlantOn_01_LR/HR`, `GothicPlantOn_01/02`; **shading zones** `DoorArch`, `DoorMetal`,
  `DoorWood` (Door_001). Name SOPs `celDel1`, `MainColumn` (internal).
- Groups in output: module groups (`GH_wall_mod_00N`, `GT_wall_int/trim/ext_00N`, `wall_solid_01`,
  `gt_trim_base_001`, UDIM groups) — the real selection contract. `uv` + `uv1`.

## 8. Release view
Provenance is clean in authorship (stash header) but every source path is `$JOB/bgeo/arch/gothic/…`, and
each locked file is stored once more if stashed; decide stash-only. Remove the four absolute object merges
and the `ENDS_OUT` references; fix the two material-slot slips; resolve or remove the AOD types on the
Towers live path; add `s@name` zones mapped from `unreal_material` tiles (zone standard) so
`MaterialStyle` works; wire Columns/Floors/Windows into the menu or delete them (their dead H/R findings, 561, are about a quarter of all findings).

## 9. Cross-tool contract
(a) Nested types — all instances:
| type | path | state | live? | in inventory? |
|---|---|---|---|---|
| `AOD::arch_creator::1.0` ×2 | `Towers/subnet8/arch_creator1/2` | **unlocked/edited**, own `.data`; `adjPtX -0.26 / 0.12`, `adjPtY2 -0.438 / 1` | **live** (Towers `output0` traced back through `transform21 ← subnet8`) | no → unresolved |
| `AOD::fancy_curves::1.0` ×2 | inside each `arch_creator` (`fancy_curves1`: `scale2 0.163`, `scale3 0.388`, `ncy 3`, `center_main_width 3.22`, `divs* 6`) | locked | live (inside the above) | no |
| `AOD::stair_generator::1.0` | `Towers/stair_generator1` (`stairType 1`, `numStair 150`) | locked | dead | no |
| `AB::gt_rampart_mod_01` (no version) | `Towers/subnet6` | locked | dead | no |
| `AOD::connect_and_partition::1.0` | `RoofsInterior/roof_fancy_create_001/center_details/create_4_circ/clean_up_sweep/connect_and_partition1` (`groupName curve`) | locked | dead (checker) | no |
| `AB::GT_rosette_window_001::1.0` | `Windows/win_cath_upper_001/subnet1/GT_rosette_window_001` | locked | dead (Windows unwired) | no |
| `AB::FancyCurves::2.0` | `Columns/column_cathedral_001/FancyCurves2` (`CurveStyle 1`, `MoldingStyle 1`) | locked | dead (Columns unwired) | yes |
(b) Consumes no inputs; reads `/obj/geo1/ModulesGothic1/…` and `/obj/trim/…` (T4). (c) Emits §7.
(d) **Not nested by any building generator** (Grep of all `networks/*.md`).

## 10. Lessons
- "One baked sheet, modules as named groups, delete-by-group, normalise base to y = 0" is a clean library
  pattern; add a detail `module_count` and a native-size record and it is addressable by a parent.
- Attach-point groups inside baked walls (`win_pts*`) are the bridge to E2 slot filling — make it universal.
- Material identity as engine paths ties the kit to one Unreal project; the zone standard needs `s@name`.
