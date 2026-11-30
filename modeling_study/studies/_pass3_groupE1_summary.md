# Pass 3 — Buildings, group E1 — summary (2026-11-30)

Studies: `DowntownBuilding.md`, `DestructionBuilding.md`, `SkyscraperGenerator.md`, `FuturisticBuildings.md`,
`BuildingFootprintGenerator.md`, `DoorsCreateCopies.md`, `WindowsCreateCopies.md`, `GroupWalls.md`,
`RooftopProcessor.md`. All read offline from `networks/`; nothing cooked. *(inferred)* = wiring conclusion a cook
would settle.

## (i) Overview

| tool | nodes | stages | nested tools | zones emitted | worst fragility |
|---|---|---|---|---|---|
| DowntownBuilding 3.6 | 1425 | footprint (gen/curve) → stacked massing → module faces → per-band openings → WindowGenerator/DoorsCreateCopies per point → cornice/trim → corners → flat roof + roof points → UE attrs → optional pack/instancing | WindowsCreateCopies ×8 (1 unlocked), GroupWalls ×4, WindowGenerator ×4, FancyCurves ×3, DoorsCreateCopies ×1, BuildingLightGenerator ×1 | Walls, BuildingTrim, TF_Cornice, Corners, RoofPlane, RoofParapet, GF_SolidBays, WindowGlass, WinCasement, WindowFrame, DoorGlass, DoorFrameMetal/DoorFrame, Backplate, PullBar, LightBase/Emit/Metal; out 1 points named small/medium/large | window keep-lists (`switch1 = 1`) drop every WindowGenerator trim; typed mezzanine cut 5.309; `BuildingShape` 5 entries over 3-input switch |
| DestructionBuilding 1.0 | 1271 | = earlier DowntownBuilding; no destruction nodes | same set (all locked) | as Downtown + WindowTrim | duplicate tab label "AB Downtown Buildings"; `MaterialStyle` dead |
| SkyscraperGenerator 2.1 | 1962 | 4 copied style subnets: footprint → extrude-with-divisions massing → per-face inset windows → roof (3 styles) → twist/taper → (Style 01 only) LR naming/UE + MR door/window pass | WindowsCreateCopies ×3, DoorsCreateCopies **1.1** ×2 (stale), BuildingFootprintGenerator ×1 (unwired), GroupWalls ×1 | BuildingWalls, BuildingRoof, GuardRail, WindowWalls, WindowsLit/Unlit, Style 02 GF_/MF_/TF_ prefixed names | Style 02 subnet has no Output (skips naming/UV/materials); hand-drawn footprint curve; dead prototype with above-root reference |
| FuturisticBuildings 2.2 | 575 | FT 02: random-box union → walls bricked into modules → ModulesCyberPunk per point → roofs by area → local materials → pack; FT 01: noise tube, per-face glazing | ModulesCyberPunk ×1, GroupWalls ×1 | Roofs, Walls, CP_WallBase_###, (FT 01) WindowFrame/WindowGlass/WindowGlassLit/Parapet/RoofPlane | module scale typed 10 (breaks when `WallModuleSize` changes); off-by-one variant pick |
| BuildingFootprintGenerator 1.0 | 189 | legacy Add-SOP footprints (→ dead-end null + trim output 1) beside new VEX outline + classifier (→ output 0) | none | Corner_NN, Wall_NN (+ legacy WallFront…) | output 0 has no module division and no input; two outputs from two generations |
| DoorsCreateCopies 1.2 | 135 | module → knifed door opening → leaves → DoorGenerator per leaf; attach points | DoorGenerator 4.0 | WindowWalls, DoorGlass, DoorFrame(Metal), Backplate, PullBar | keep-list deletes every other DoorGenerator zone; only CM_/RS_ sizes driven |
| WindowsCreateCopies 2.0 | 87 | module → knifed, recessed opening + opening plane (no windows) | none | WindowWalls, WindowPlanes | quad assumption; jambs absolute (openings invert on narrow modules) |
| GroupWalls 2.0 | 8 | six normal groups | none | groups x1 x2 y1 y2 z1 z2 | spread angle 0: non-axis faces get no group; 66 instances in 15 tools |
| RooftopProcessor 1.0 | 109 | RoofPlane → inset → brick zones → area classes → 1-of-7 antennas, tanks on large | AntennaGenerator, WaterTankGenerator | WaterTank zones; antennas zoneless | no parms; props not sized/oriented; deletes Antenna's zone groups |

## (ii) The building pipeline as Jordan builds it

1. **Footprint** — Add-SOP polylines chained by `ch()` (A4): corner pieces of `BldCornerSize` + wall runs, colour-classed
   (red corner / yellow wall) and grouped by node name; or an input curve whose own vertices become corners by
   proxy-sphere regroup (A19); centred `-$CE*`. Input-or-default switch `npoints(INPUT_1) == 0` (C8). *Diverges*:
   Skyscraper uses a hand-drawn unit curve, Add-SOP corner Ls with bowed NURBS walls, a circle; Futuristic FT 02 has no
   footprint (random boxes); BuildingFootprintGenerator's new half classifies an outline in VEX.
2. **Module division** — `resample` each run at the module width with `edge on` → equal modules ≤ width (module width
   is a maximum); corners a separate fixed class. *Diverges*: Futuristic bricks walls with `divide`; FT 01/Skyscraper
   per-face only.
3. **Massing / storeys** — extrude the outline per band (GF, MF, TF, parapet band `TF_top`); mid floors by
   `copyxform` of one storey (Downtown) or by `polyextrude divs` (Skyscraper, FT 01). Same outline every band.
4. **Classify faces** — colour partition (corners), normal groups (GroupWalls `x/y/z`, front = +Z), every-other
   `grouprange` (solid bays), bounding box for the door bay (Downtown: world origin; Skyscraper: front-wall centroid).
5. **Openings** — WindowsCreateCopies / DoorsCreateCopies rebuild each module with knife-cut jambs/sill/head and a
   recess, name `WindowWalls` + `WindowPlanes` (A9).
6. **Fill openings** — collapse each opening to a point with measured `width/height` and `N` (B4), for-each point
   cook WindowGenerator / DoorGenerator sized from `point(foreach,…)` (E1 + E2), copy to point. *Diverges*: Skyscraper
   and Futuristic use flat inset panels; Futuristic swaps whole modules (ModulesCyberPunk).
7. **Trim** — FancyCurves profile swept along the footprint trim line (cornice, floor trim copied per storey).
8. **Corners** — projecting piers + quoin grids (Downtown only).
9. **Roof** — inset parapet + recessed field (typed 0.5/1 m); roof zoning by area for prop points (Downtown out 1,
   RooftopProcessor). *Diverges*: Skyscraper multi-extrude / barrel vault + guard rail.
10. **Names / materials** — wall zones renamed by `@name` lists, `attribcreate` with `` `opname(".")` `` (C4) or Name
   SOP from groups; Unreal attrs by `@name` groups; local shaders (Futuristic). **Zones are the routing keys between
   stages**, not only material tags.

## (iii) Proposed grammar additions — candidate section "J. Buildings"

| id | pattern | evidence |
|---|---|---|
| J1 | **Footprint as corner + wall runs, colour-classed**; corners fixed size, walls resampled at a maximum module width | Downtown `CreateBldBase/FootprintSquare`, `FootprinL`; BFG legacy half |
| J2 | **Curve-input corners by proxy-sphere regroup on the input's vertices**, face class by `attribpromote Cd min/max` | Downtown `BaseFromCurve/CornerPts`, Skyscraper `CreateFootprint/CornerPts` |
| J3 | **Storey stacking**: band extrudes (GF/MF/TF/top band) with mid floors by `copyxform` or `polyextrude divs`; TF lifted by `bbox(MF, D_YMAX)` | Downtown `MF_ModBase/copy1`, `TF_ModBase/transform5`; Skyscraper `ProcessBuildingMass/polyextrude2 divs` |
| J4 | **Module → opening → point → nested generator** (the facade backbone; extends E1/E2) | Downtown GF/MF/TF; DoorsCreateCopies; StairwayTops |
| J5 | **Shared quad-measuring wrangle (`magic`)**: width/height from corner distances + up vector, groups square/horizontal/vertical — copied verbatim into ≥5 tools; should become one HDA or snippet | WindowsCreateCopies, DoorsCreateCopies, Downtown, RooftopProcessor, Futuristic |
| J6 | **Front = +Z face** (GroupWalls `z1`) as the entrance side | Downtown `ProcessFrontWallPlanes`, Skyscraper `FrontWall` |
| J7 | **Centre → process → restore** (`xform addattrib on` … `xformbyattrib`) for per-piece divide | RooftopProcessor, Downtown ProcessRoofs, Futuristic |
| J8 | **Area-zoning decorator**: inset clearance → brick divide → area classes → class → asset (extends F) | RooftopProcessor, Downtown `ProcessRoofs` out 1 |
| J9 | **Kit-of-parts module swap** via a per-point variant attribute into a module HDA | Futuristic FT 02 → ModulesCyberPunk |
| J10 | **Trim line as a second footprint output** swept with FancyCurves | Downtown `BuildingTrimLineOut`, BFG output 1 |
| Counter | **Keep-lists on `@name` behind a constant switch silently delete new zones** — rule: route by name pass-through; delete only by explicit list | Downtown window streams; DoorsCreateCopies `delete5` |
| Counter | **Style variants as copied subnets** drift (missing Output, constants replacing toggles) | Skyscraper `/Skyscraper_02`, guard-rail/support switches |

New traps for the table: **T15 case-insensitive extraction collision** (`hotl -X` on Windows: nodes whose names differ
only in case overwrite each other; extract shows self-wired nulls — Downtown `GroupRanges/grouprange1`, Skyscraper
`RN_bld_001`) — an extractor caveat; **T16 name used as group or vice versa** (`@name=WinPlaneGeo`, `@name=WindowWall`,
`delete11` group vs `@name=` strings); **T17 malformed hidewhen** (`{ MaterialStyle!= == 1 }`); **T18 GroupWalls spread
angle 0** drops non-axis faces. Checker defect: the dead-parm view must include folder-indented parms and VOP
`parameter` bindings (false dead `freq`, `offset` in Futuristic).

## (iv) Dependency list (who nests whom, version; names across boundaries)

- DowntownBuilding 3.6 → WindowsCreateCopies 2.0 ×8 (MF copy unlocked), WindowGenerator 3.1 ×4, GroupWalls 2.0 ×4,
  FancyCurves 2.0 ×3, DoorsCreateCopies 1.2, BuildingLightGenerator 2.1.
- DestructionBuilding 1.0 → same set, all locked.
- SkyscraperGenerator 2.1 → WindowsCreateCopies 2.0 ×3, **DoorsCreateCopies 1.1 ×2 (stale)**, BuildingFootprintGenerator
  1.0 (unwired), GroupWalls 2.0.
- FuturisticBuildings 2.2 → ModulesCyberPunk 2.0, GroupWalls 2.0.
- DoorsCreateCopies 1.2 → DoorGenerator 4.0. Also nested by ApartmentRow and VictorianHouses at **1.0 (stale)**.
- WindowsCreateCopies 2.0 → also ApartmentRow ×8, VictorianHouses ×11.
- GroupWalls 2.0 → 15 tools, 66 instances.
- RooftopProcessor 1.0 → AntennaGenerator 3.0, WaterTankGenerator 2.0; nested by nothing.
- BuildingFootprintGenerator 1.0 → nothing; consumed by nothing live.

Names crossing a tool boundary:
- WindowsCreateCopies → parents: `WindowWalls`, `WindowPlanes`; point attribs `width`, `height`, `N`.
- DoorsCreateCopies → parents: `WindowWalls`, door zones, out-1 groups `DoorLeftAtatchPt1`, `DoorRightAtatchPt1`,
  `DoorAboveAtatchPt1`; parm `DoorHeight` read back.
- DoorGenerator → DoorsCreateCopies keep-list: `DoorGlass`, `Backplate`, `DoorFrame`, `DoorFrameMetal`, `PullBar`;
  driven `CM_*`, `RS_DoorWidth/Height`, `MasterDoorStyle`, `HW_PullBarStyle`, `PB_01_*`.
- WindowGenerator → Downtown keep-lists: `WindowGlass`, `WinCasement`, `WindowFrame`; Downtown trim list also names
  `WindowSill`, `WindowTrimLower`, `WindowTrimSides`, `WindowTrimTop_01`.
- BuildingLightGenerator → Downtown: `LightBase`, `LightEmit`, `LightMetal` (UE groups).
- GroupWalls → `x1 x2 y1 y2 z1 z2`.
- FancyCurves → Downtown reads parm `TrimHeight`; drives `CurveStyle`, `planeSet`, `LowerFaceDepth`.
- ModulesCyberPunk → Futuristic: `CP_WallBase_###`; driven `MastertModuleSwitch`.
- Downtown/Destruction → RooftopProcessor: `RoofPlane`.
- Antenna → RooftopProcessor: groups `RoofAntennaMetal/Glow` (deleted there).

## (v) Structural limits and defects, ranked

1. **Facade = one module type per floor band, identical on all sides**, no rhythm beyond every-other, one storey
   height: no real-architecture hierarchy (base/middle/top variety, per-side frontage, bay rhythm). Downtown, Skyscraper.
2. **Window trims, sills and mullions are discarded** in DowntownBuilding by name keep-lists; door families other than
   Commercial/Industrial are destroyed by DoorsCreateCopies' keep-list. Silent, and grows with every new zone.
3. **No setbacks or non-prismatic massing**: every storey uses one outline (Downtown, Skyscraper); variation only by
   global twist/taper or random boxes (Futuristic).
4. **Footprints are axis-aligned and few**; curve input loses quoins, door bay and the SimpleModern branch; GroupWalls'
   spread angle 0 drops non-axis faces; BuildingFootprintGenerator (the fix) is unfinished and unconsumed.
5. **Duplicated recipes drift**: four Skyscraper style copies (one without Output), Destruction as a stale copy of
   Downtown, `magic` wrangle ×5+, RooftopProcessor ≡ Downtown ProcessRoofs.
6. **Typed geometry where parms/ratios belong**: mezzanine 5.309, parapet 0.5/1, quoins, cornice scales, module scale
   10, door 6 m, plinth −40.
7. **Interface mismatches**: `BuildingShape` 5 over 3; dead parms (Downtown 6, Skyscraper 2, Futuristic `RoofModuleSize`);
   GF trim toggle drives mezzanine; integer heights; defaults outside ranges; `MaterialStyle` Unity with no input.
8. **Zone-standard violations at source**: `WinCasement` (WindowGenerator via Downtown), `RoofPlane`/`BuildingRoof`/
   `Roofs` (Downtown, Skyscraper, Futuristic), `RoofParapet` (Downtown ProcessRoofs/attribcreate6), `BuildingWalls`
   (Skyscraper `CreateBuilding_LR/attribcreate1`), `WindowsLit`/`WindowsUnlit` (Skyscraper MR `WindowsLit`/
   `WindowsUnlit` attribcreates), `WindowGlassLit` (Futuristic FT 01), `WindowPlanes` (WindowsCreateCopies
   `attribcreate1`, placeholder), `WindowWall` singular only as a *consumer* string (Skyscraper `unreal_material6`),
   class names in `s@name` (`small/medium/large`, Downtown out 1); antennas zoneless after RooftopProcessor.
9. **Stale nested versions**: DoorsCreateCopies 1.1 in Skyscraper, 1.0 in ApartmentRow/VictorianHouses.
10. Rooftop decoration fixed to two props, unseeded, unsized, unoriented.

## (vi) Could not determine

- The GF door/solid/window 1-of-N rule in Downtown `GroupRanges` (case-collision in the extract).
- Real types and contents of Skyscraper `RN_bld_001` / `RN_BLD_001` (same cause).
- Cooked behaviour: Resample remainder handling, switch clamping on out-of-range menus (U/Circular, module variant −1),
  whether Name SOP "name from groups" picks the expected group on multi-group prims (Skyscraper LR), exact zones
  DoorsCreateCopies 1.1 keeps, whether the delete7/9 split in Downtown ever removes geometry.
- ModulesCyberPunk internals (not studied); DoorGenerator variant zones beyond the DoorGenerator study.
- Intent: whether DowntownBuilding's unwired `WindowTrim` and the window keep-list are deliberate (ask Jordan).
