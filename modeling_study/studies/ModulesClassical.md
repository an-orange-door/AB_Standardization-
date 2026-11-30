# Study: AB::ModulesClassical (file 2.0, operator `AB::ModulesClassical::1.0`) — three stacked classical bays

Source `Sops/Modules/AB.ModulesClassical.2.0.hda`; **operator `AB::ModulesClassical::1.0`** (file says 2.0,
type says 1.0 — version staleness layer, cf. memory `ab-hda-version-staleness`), label "AB Modules Classical".
1182 nodes (75 subnets). Description `networks/ModulesClassical.md`; check `networks/ModulesClassical.check.md`:
FAIL 494 (H1 213, H2 9, H3 271, H5 1), REVIEW 133 (R7 63, R1 54, R9 10, R2 6), INFO 25; 125 in dead
branches. Pass 3, group F.

## 1. What it is — the catalogue
A switch over **three "modules", each a whole facade bay column** (ground floor + stacked mid floors + top
floor), not a set of tiling pieces:

| module | root path | content (evidence) | build |
|---|---|---|---|
| 001 | `CL_CreateModule_001` → `Module_001` | `CL_CreateGroundFloor` + `CL_CreateMidFloor` × 6 (`copy1 ncy 6`, step `bbox("../IN", D_YSIZE)`) + `CL_CreateTopFloor` at `bbox("../MidFloorHeightOut", D_YMAX)` → `copy2` **× 3 bays at `t 10 0 0`** | mixed; MF baked |
| 002 | `CL_CreateModule_002` → `Module_002` | `main_tile_create` → `CreateGroundFloor` / `CreateMidFloor` × 5 / `CreateTopFloor`, same bbox stacking (B2), one bay | mixed; window walls locked |
| 003 | `CL_CreateModule_003` → `Module_003` | ground floor only: `CL_GF_03_MAIN` + `CL_GF_03_DOOR` (`subnet4`: door bay; `CreateDoorTrim`, `CreateWallBase`) | hand/knife |
| (unwired) | root `GroundFloorModule`, `MidFloorModule`, `TopFloorModule` | the shared sketch template: `grid1` 10 × 6 @ `t 5 3 0`, `grid2` 10 × 4 @ `t 5 12 0`, `grid3` 10 × 10 @ `t 5 25 0` + typed knives — **identical** in ArtDeco, Brutalist, Modernist | dead |
| (unwired) | root `subnet1` → `edit7`…`uvunwrap3` | a hand-modelled 0.25-unit glass/metal panel tiled 5 × 5 (`copy3/4`) — the ModulesSkyscrapers panel recipe | dead |

Sizes: bay width **10 m** (`copy2 t 10 0 0`; `CL_CreateModule_001/mirror1 origin 10 0 0`); ground-floor and
mid-floor heights are measured, not typed (`bbox(...D_YSIZE)`) — the one library that stacks by measurement.

## 2. Construction
- Window/wall bays: knife-cut walls, `polyextrude` reveals, sills, glass, pilasters (`pilasters_HR`),
  named per role by `attribcreate name` (C4, mostly literal strings, `$OS` in `WindowSillUpper`).
- **Attach points with measured size (B4 + E2):** `CL_CreateGroundFloor/CreateAttachPts1` — wall faces
  grouped `LowerWallLeft/Right`, `UpperWallLeft/Right` **by literal prim lists** (`basegroup "32 35 34"` …,
  H3) → promote to points → per piece `AttachWidth = bbox("../IN", D_XSIZE)`, `AttachHeight = …D_YSIZE` →
  collapse (`scale 0` about `$CE*`) → fuse. Also `FinalCleanUp/subnet1` (same width/height) and
  `CL_CreateTopFloor/attribcreate1` `WindowWidth`, `WindowHeight`. This is the slot contract a nested
  window/door generator would consume — but **nothing in the asset reads it** (`GroundFloorPtsOut` ← output 1
  of `CL_CreateGroundFloor` leads nowhere).
- **The only promoted modelling controls**: `GFAdjustWindowSides/Bottom/Bottom2` move point groups
  `WindowLeftAdjPts`, `WindowLowerAdjPts`, `WindowUpperAdjPts` (`CL_CreateGroundFloor/transform1..3`,
  `t = ch("../../../GFAdjust…")`) — B10 stretch-by-group, a good artist handle.
- Baked: `CL_CreateMidFloor/subnet1/file1` and `subnet3/subnet2/file1` →
  **`$JOB/bgeo/arch/clas/mf/CL_MF_001_base_master_v001/CL_MF_001_base_master_v001.bgeo.sc`** (both locked,
  `.data`); `CL_CreateGroundFloor/ModuleOut/edit1.data` and a locked `subnet1`; three locked
  `CreateWindowWall/subnet1` in module 002.
- Orientation: module 002 deletes faces with normal `0 0 -1` (`CreateGroundFloor/group1` → `delete1`), so
  the facade faces **+Z** (inferred). Not normalised, not centred: modules sit where they were modelled.

## 3. Selection and delivery
- `ModuleChoiceSwitch` (integer, **range 0–10**, 3 inputs) → root `switch1` (T5: 3–10 clamp to 003, inferred).
- Root output node `output0` has **`outputidx = 3`** — the asset's only Output SOP writes port 3; port 0
  falls back to the display flag, which sits on that same node (inferred: works by accident, fragile).
- `CL_CreateModule_001` has no Output node (display `copy2`, T2); 002 has `output0`; 003 returns `merge1`
  by display flag (T2). One geometry output; not packed.

## 4. Fragility
- FAIL H1/H3 (484) = modelling history and literal-list groups (incl. the attach-point groups) — content.
- H5 `AOD::MOD::FireEscapeMaker::1.5` at `CL_CreateModule_001/FireEscapeMaker1` (locked instance, parms
  `up_support_height 1.2`, `num_of_floors 9`, `execute = ch("../../RFX_city_sign__execute2")`,
  `execute2 = ch("../../RFX_city_sign__execute")` — parms that do not exist, T3/T4). Its result
  `transform3` (typed `t 3.89 0.57 -0.18`) feeds nothing: **dead**, so the missing type is not on a live
  path (the checker also marks it dead). AOD type, not AB: would error on load in a clean install.
- R9 / T4: `res_change` (`…/make_window1/switch1`, `CL_CreateTopFloor/subnet2/switch1`) and `uv_layout_on`
  (`pilasters_HR/switch1` × 3) are read **above the asset root** — they evaluate against whatever parent
  holds them, else 0 (T3). `vis_ub` likewise (dead).
- `$JOB` master path above (not flagged by H6). T5 on `ModuleChoiceSwitch`. Output index 3.

## 5. Interface
Four parms: `ModuleChoiceSwitch` and the three GF window adjusters (0–1). No bay width, floor count, floor
height or seed — the floor counts (6, 5) and bay count (3) are typed inside. To serve a building tool:
a menu of 3, floor count, bay count, and publishing the attach points as a second output.

## 6. Output contract
- `s@name` (module 002 only, ×3 floors): **`CL_002_PilastersHR`, `CL_002_Walls`** (module-prefixed piece
  ids) and **`WindowLowerSill`, `WindowGlassLower`, `WindowSillUpper`** (role zones, unprefixed). Module 001
  and 003 stamp no `name`.
- Groups: `GF`, `MF`, `TF` (002), `GF_WindowPlanes`, `GF_Walls`, `TF_Walls`, `TF_win_frame`, `TF_glass`,
  `TF_win_wall` (001), wall-quadrant groups; `Cd` colour classes (red/green/blue/cyan) as in CyberPunk.
- Point attributes (internal only): `AttachWidth`, `AttachHeight`, `WindowWidth`, `WindowHeight`.

## 7. Release view
Bump the operator to match the file (2.0); menu with 3 entries; Output node at index 0 in every module;
resolve or delete the AOD FireEscapeMaker; replace above-root parm reads with promoted parms; embed the
`$JOB` masters (ArtDeco loads a sibling Classical master, `$JOB/bgeo/arch/clas/CL_basic_module_MASTER_001`,
that no network in this set writes — embed both in one place); decide one naming style
(prefixed piece ids vs role zones) and stamp it on 001 and 003; publish the attach points.

## 8. Lessons
- Measured stacking (`bbox D_YSIZE`/`D_YMAX`) is already here: floors stack by what they are, not by typed
  heights — keep it.
- Attach points with `AttachWidth/Height` are the bridge to DoorGenerator/WindowGenerator (E2) — expose them.
- The GF/MF/TF sketch template appears in four libraries unchanged: it is a starter file, not content.

## 9. Cross-tool contract
(a) Nested: `AOD::MOD::FireEscapeMaker::1.5` ×1 (locked, dead, unresolved in AB). (b) Consumes nothing
from inputs; reads parent parms `res_change`, `uv_layout_on` by climbing (T4). (c) Emits §6.
(d) **Not nested by any building generator** (Grep of all `networks/*.md` for `ModulesClassical`). ModulesArtDeco's bay comes from a Classical master in the same `$JOB/bgeo/arch/clas/` folder
(`CL_basic_module_MASTER_001.bgeo.sc`); no extracted network contains the ROP that wrote it (inferred:
exported from an older Classical scene).

## 10. Lessons for the fix
Classical is closest to a facade *generator*: measured stacking + slot attach points + artist handles. Make
bay width a parm, drive the knives from it, and let the building tool supply floor count and height.
