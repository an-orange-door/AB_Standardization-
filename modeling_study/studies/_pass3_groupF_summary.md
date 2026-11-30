# Pass 3 — group F summary: the Modules libraries (2026-11-30)

Studies: `ModulesArtDeco.md`, `ModulesBrutalist.md`, `ModulesClassical.md`, `ModulesCyberPunk.md`,
`ModulesGothic.md` (sampled — see its header), `ModulesModernist.md`, `ModulesSkyscrapers.md`,
`ModuleAssembler.md`. Evidence = node paths in `networks/<Tool>.md`. Inference is marked.

## (i) Table

| library (operator) | modules: procedural / baked | parms | selection | consumers | missing / non-AB types | baked-source paths |
|---|---|---|---|---|---|---|
| ArtDeco (`AB::MModulesArtDeco::2.0`) | 4 "AD_BD" variants (1 delivered: a 3-tier 10 m bay) — mixed: Classical master file + hand dressing; 3 dead GF/MF/TF sketches | 0 | typed `switch1 input 0` | none | none | `$JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc` ×4 (locked) |
| Brutalist (`AB::ModulesBrutalist::1.0`) | one elevation strip: 6 GF bays + 6 MF tiles + 6 TF tiles, hand-edited on the sketch; walkway sweep (procedural, dead) | 0 | none | none | none (`AB::ExtendedSweep::2.0` resolves, dead) | none |
| Classical (file 2.0, `AB::ModulesClassical::1.0`) | 3 bay columns (GF + n×MF + TF; 001 = 3 bays) — mixed; MF baked | 4 (`ModuleChoiceSwitch` 0–10, 3 GF window adjusters) | integer → switch (T5) | none | `AOD::MOD::FireEscapeMaker::1.5` (dead) | `$JOB/bgeo/arch/clas/mf/CL_MF_001_base_master_v001/…bgeo.sc` ×2 |
| CyberPunk (`AB::ModulesCyberPunk::2.0`) | 13 unit wall panels: 3 procedural (001–003), 4 hand (004–007), 6 baked (008–013); 2 unwired 10 m prototypes | 2 (`MastertModuleSwitch` 1–13, `newparameter` align) | integer − 1 → switch; 3 outputs | **FuturisticBuildings `FT_Style_02`** | none (`AB::FlangeGenerator::2.0` live, resolves; `labs::align_and_distribute` live by default) | `chs("../../SC001_CityFronts_00N/sopoutput")` ×6 → missing ROPs (locked data); `Z:/FBX/…/CyberPunk/$OS/$OS.fbx` ROP (dead) |
| Gothic (`AB::ModulesGothic::2.0`) | 8 categories, ~34 menu items; walls/roofs/trim/plant-ons baked (locked files + 1 stash), doors/towers/set-dressing/roof-interior hand-modelled live | 10 (category menu + per-category variants + `UnrealOn`) | menu → switch → sub-switch | none | `AOD::arch_creator::1.0` ×2 + `AOD::fancy_curves::1.0` ×2 (**live**, Towers); `AOD::stair_generator`, `AOD::connect_and_partition`, `AB::gt_rampart_mod_01`, `AB::GT_rosette_window_001::1.0` (dead) | 39 × `$JOB/bgeo/arch/gothic/…`; `$JOB/assets/gothic/roofs/…abc`; abs `/obj/geo1/ModulesGothic1/…`, `/obj/trim/…` (live) |
| Modernist (`AB::ModulesModernist::1.0`) | one tower corner: 2 × 10 m bays × (GF + 20 MF) + GF corner — hand + one hand NURBS window curve; locked `10_METER_BASE` (dead) | 0 | none | none | none (T3 `../../MO_BD_002/MD_MID_OUT_01`, inert) | none |
| Skyscrapers (`AB::ModulesSkyscrapers::2.0`) | one hand-modelled 1 × 1 curtain-wall panel, tiled ~5 × 5 | 0 | none | none | none | none |
| ModuleAssembler (`AB::ModuleAssembler::1.0`) | generator, not library: footprint + `GF*/MF*/TF*` modules → facade | 0 | n/a | **none (orphan, confirmed)** | none | none |

## (ii) The module contract as it actually exists

| aspect | Classical family (ArtDeco, Brutalist, Classical, Modernist) | Unit-panel family (CyberPunk, Skyscrapers) | Gothic | ModuleAssembler expects |
|---|---|---|---|---|
| size | **10 m bay**; GF 6 m, MF 4 m, TF 10 m (shared sketch template `grid1/2/3`; Modernist `10_METER_BASE`) | **1 × 1 unit**, scaled ×10 by the consumer | native size, no scaling (2.7–13.4 m walls) | all tiers one width (`bbox(IN, D_XSIZE)`) |
| pivot | none: world position from the sketch (GF y 0, MF y≈10, TF y≈20) | panel centre (grid at origin, `-$CEX/-$CEY`) | centre x/z, **base on y = 0** (`-$CEX -$YMIN -$CEZ` ×32) | recentres `-$CEX -$CEY`, z untouched |
| facing | +Z (Classical 002 deletes −Z faces — inferred) | −Z (`grid r 0 180 0` — inferred) | mixed (`r 0 180 0` in Basilica walls, plant-ons) | from face `N` (inferred) |
| naming | groups `gf*/mf*/tf*`, `GF/MF/TF`, role groups; `s@name` only in Classical 002 | `s@name = CP_WallBase_NNN` (piece id) + `Cd` colour classes | module groups + `s@unreal_material` per UDIM tile; 9 `s@name` writers | groups `GF*`, `MF*`, `TF*` |
| delivery | whole bays/elevations/towers, by display flag (T2 in at least 9 subnets) | one module per output; 3 outputs (hero / LOD / bound — realised once) | one item per menu choice (Roofs Exterior: all three) | — |
| piece id vs zone | ids: `CL_002_PilastersHR/Walls`; zones: `WindowLowerSill`, `WindowGlassLower`, `WindowSillUpper`, `main_supports`, `window_wall`, `ceiling`, `BK_Metal`, `BK_Glass` | `CP_WallBase_001..013` = **piece id only**; zones in `Cd` | ids: `ExteriorArchedWall_001`, `Gothic*PlantOn_*`; zones: `DoorArch/Metal/Wood`; materials by `unreal_material` | passes `name` through |

Disagreements: unit vs 10 m vs native size; centre vs base vs world pivot; +Z vs −Z; colour vs group vs
`unreal_material` vs `s@name` for shading. No library records native size, module count, or attach frame
as data, except Gothic's `win_pts*` and Classical's unused `AttachWidth/AttachHeight` points.

## (iii) How libraries connect to building generators today
- **Exactly one nest**: `AB::FuturisticBuildings` `FT_Style_02/ModulesCyberPunk2` ← `AB::ModulesCyberPunk::2.0`,
  live only for `FT_BuildingStyle = 1`. Driven per panel by `WallModuleSwitch = int(rand($PT)*12)` →
  `MastertModuleSwitch` (off by one: 001 double-weighted, 012/013 never chosen), `transform7 scale 10`,
  copied to collapsed panel centroids (E1). Grep of all ten building networks for every Modules type name
  finds nothing else; ModuleAssembler is nested by no tool.
- The building generators speak the same **tier vocabulary** — `GF/MF/TF` heights and a module size
  (`base_mod_size` 4 ApartmentRow/Victorian, `BaseModSize` 5 Downtown/Destruction, `MainModuleWidth` 10
  Skyscraper, `WallModuleSize` 10 Futuristic, `Gen_MainModuleSize` City) — but build their own facades
  (e.g. FuturisticBuildings root `WallMod_001..003`).
- Missing for a general plug-in: (1) per-piece access (most libraries return whole bays/buildings);
  (2) one size/pivot/facing contract; (3) a module index that a parent can drive per point with the count
  published by the library; (4) slot data (attach frames + `Width/Height`) so windows/doors from
  WindowGenerator/DoorGenerator can fill bays (E2); (5) `s@name` zones in the standard vocabulary so the
  building's material binding and zone selectors work; (6) ModuleAssembler's group contract (`GF*/MF*/TF*`)
  met by at least one library.

## (iv) Proposed grammar additions (candidates — not written into grammar/)
- **L1 Library sheet → piece by group**: one stored sheet, each module a named group, `delete keep group` per
  item, normalise at the end (Gothic `WallStyle_01`). Add a detail `module_count` and native size.
- **L2 Category menu → variant sub-switch**, sub-menus hidden by category (Gothic interface).
- **L3 Tier groups as the assembly API**: `GF*/MF*/TF*` on module geometry (ArtDeco master, Classical 002,
  ModuleAssembler input) — the facade equivalent of attach points.
- **L4 Attach points inside baked content**: `win_pts*` point groups in the wall; library copies a window
  piece packed onto them (Gothic). Generalise to door/window/sign slots with `Width/Height` (Classical's
  `AttachWidth/AttachHeight`).
- **L5 Footprint → tier extrude → per-face collapse → copy module** (ModuleAssembler): B4 + E1 applied to
  facades; corners by bounding-object colour, `partition` by colour (G).
- **L6 Hero / LOD / proxy outputs** per module (CyberPunk 0/1/2) — the contract, even if only one module
  realises it.
- **L7 Engine extras behind one toggle** (`UnrealOn` → `unreal_material`, `LightMapResolution`,
  `collision_geo_ucx_*`) — D5 extended; note it bypasses `s@name`.
- Traps to add: **T15 delivery by display flag decides the product** (ArtDeco ×2, Brutalist ×3, Modernist ×2,
  Classical ×2); **T16 selector offset mismatch between parent and library** (CyberPunk `-1` vs Futuristic
  `rand*12`); **T17 Output SOP with a non-zero index as the only output** (Classical `outputidx 3`).
- Checker gaps seen here: content inside a **locked subnet** is counted live (CyberPunk 009/010/012/013);
  `$JOB` paths not flagged by H6; object-merge reachability (Modernist corner, Brutalist tiers false-dead).

## (v) Ranked blockers for shipping any of these
1. **No per-piece contract** (size/pivot/facing/naming) — without it no building tool can consume a library.
2. **Unresolved AOD/legacy types on live paths**: Gothic Towers `AOD::arch_creator` ×2 (+ `fancy_curves`);
   dead-path ones still break loading in a clean install (Classical FireEscapeMaker, four in Gothic).
3. **Absolute / external references on live paths**: Gothic `/obj/geo1/ModulesGothic1/…`, `/obj/trim/…`;
   Classical `res_change`/`uv_layout_on` above the root; CyberPunk missing `SC001_CityFronts_*` ROPs.
4. **Provenance of baked content**: `$JOB/bgeo/arch/{clas,gothic}/…`, `Z:/…`, double storage (file + stash);
   Gothic stash 2025-12-13 by `jorda` is the only dated source.
5. **Delivery by display flag** (T15) and selector defects (T5 overruns, CyberPunk off-by-one, Labs node and
   contact-sheet default on CyberPunk's output).
6. **Zones**: none follows `s@name` standard; shading in `Cd` or `unreal_material`; two live T11 slips in Gothic.
7. Naming: `MModulesArtDeco`, Classical type 1.0 vs file 2.0, `newparameter`, `MastertModuleSwitch`.

## (vi) Could not determine
- Gothic beyond the sampled modules (Doors/SetDressing/Towers/RoofsInterior internals, Windows/Columns/
  Furniture details); exact module sizes where they live only in locked data.
- What the locked files contain (groups like `gf*`, `win_pts*` inferred from consumers, not read).
- Whether `AB::GT_rosette_window_001`, `AB::gt_rampart_mod_01` and the AOD types exist in another library
  file outside `inventory.md`.
- Geometry-level claims needing a cook: facing directions, CyberPunk `-1` clamp result, Skyscrapers tiling
  overlap, Classical `outputidx 3` behaviour, ArtDeco window-bay subnet returning a bound face.
- Whether the Classical-family "sketch template" was meant as content or as a starter scene.
