# Pass 3 (buildings), group E2 — summary (2026-11-30)

Tools: ApartmentRow 1.2, VictorianHouses 1.1, IndustrialBuildings 2.1, RetailBuildings 3.2, ResortGenerator 3.0.
Studies: `studies/{ApartmentRow,VictorianHouses,IndustrialBuildings,RetailBuildings,ResortGenerator}.md`. All read
offline from `networks/<Tool>.md` (generated today); nothing cooked. Inference is marked.

## (i) Overview
| tool | nodes | stages (subnets) | nested tools (version, count) | zones emitted by the tool itself | worst fragility |
|---|---|---|---|---|---|
| ApartmentRow 1.2 | 1731 | CreateBldBase (footprint + 6 floor ModBases) → ProcessWalls (corners + 6 floor wall subnets) → ProcessRoofs (flat/peaked + cornice) | GroupWalls 2.0 x16, WindowsCreateCopies 2.0 x8, WindowGenerator 3.1 x8, FancyCurves 2.0 x3, RoofVent 3.0 x2, **DoorsCreateCopies 1.0 x1 UNLOCKED** (lib 1.2), DoorGenerator 4.0 x1 (inside it), **BuildingLight 2.0 x1** (lib 2.1), StairwayTops 3.0 x1, Skylight 2.0 x1 | `Walls`, `Corners`, `WindowsMiddleFloors`, `WindowWalls`, `WindowPlanes`, `FrontFence`, `RoofPlane`, `RoofParapet`, `Roof`, `TF_Cornice` | footprint switches typed 0 (shape menu and input path dead); unlocked stale DoorsCreateCopies; T3/T4 refs (cornice depth, corner knife, mid-window depth) |
| VictorianHouses 1.1 | 1422 | fork of ApartmentRow: same scaffold minus mezzanine/flat roof/cornice/input, plus bay, gable Top_ModBase, trims, `CleanUp` | GroupWalls x16, WindowsCreateCopies x11, WindowGenerator x7, FancyCurves x2, **DoorsCreateCopies 1.0 UNLOCKED**, DoorGenerator 4.0, **BuildingLight 2.0** | `Walls`, `Trim`, `Roof`, `RoofTrim`, `Underside`, `Corners`, `WindowsMiddleFloors`, `WindowPlanes`, `FrontFence` | shares ApartmentRow's door/corner defects; T1 fused literal; dead roof/cornice UI; typed bay side |
| IndustrialBuildings 2.1 | 449 | 4 styles x 3 res tiers: section profile → skin → colour partition → openings by template module | WindowGenerator 3.1 x3 | **none** (groups only) | no names (904 unnamed prims), no doors, Peaked/Warehouse are shells, Loft T4 refs, T1 |
| RetailBuildings 3.2 | 482 | U-plan Add SOP → base/facade-top → entrance bays → HR door/cladding → roof → UDIM clean-up | DoorGenerator 4.0 x1 (Commercial, Double) | **none** (groups + UDIM tiles) | H3 `"0 1 7 8"`, stale door group names, 10 dead parms |
| ResortGenerator 3.0 | 407 | module rectangle → GF/MF floor modules → copies → roof pool/clubhouse | GroupWalls 2.0 x1 | **none** (groups) | plan menus dead, H3 `"1 3 6"`, missing `RESORT_BLOCKS_IN`, `BD_industrial_buildings1` climb, no window/door generators |

## (ii) The building pipeline as Jordan builds it
Common stages (subnet names are Jordan's; numbers are grammar ids):
1. **Footprint, generated from parms** (all five). An Add SOP chain or box (A4); a rectangle with optional fixed
   modifications (notched corners in Apt/Vic, U-front in Retail, section profile in Industrial). Inputs exist but are
   not used (Apt `BaseFromCurve` dead; Resort `RESORT_BLOCKS_IN` missing). Footprint shape menus are dead in Apt
   (`BuildingShape`) and Resort (`building_footprint_style`, `bld_typ`).
2. **Segment classes by colour** — corner vs wall segments painted red/green/yellow at creation, recovered later by
   `@Cd.r > .8`, `partition color_r_g_b`, or `Cd_*` groups (G "colour as class id"): Apt/Vic ModBases, Industrial
   `partition1`, Retail `partition1`, Resort `partition1`, Vic `attribwrangle1`.
3. **Module division by resample / divisions** — Apt/Vic/Resort `resample length = module size` (exact width; a
   short remainder module); Industrial `convert divv = modules − 1` (count, equal); Retail grid `cols = door_num + 1`.
   Victorian front = `segs 2`. None treats module width as a maximum.
4. **Floors by extrusion per floor type, stacked by parm sums then by bbox** (Apt/Vic ModBases, Resort GF/MF + copy,
   Industrial Loft copy). Integer floor heights in Apt/Vic/Resort/Retail.
5. **Face classification by normal** — GroupWalls (`x1 x2 z1 z2 y1 y2`, exact axis, spread 0) or local copies of the
   same groupcreates (Industrial `CreateLoft/MR/x1…z2`). Front = z1, sides = x1 x2, back = z2.
6. **Bay rules by group range** — first/end module, every other bay (`CreateBays*`), 1 of N (Resort), user range
   (Retail promoted `start1/end1/…`).
7. **Openings**: either WindowsCreateCopies (Apt/Vic: per-module plane with margins, writes prim `width/height`) or
   local knives at parm heights (Industrial, Retail, Resort; A9).
8. **Instancing into openings** — two variants:
   - **attribute per opening** (Apt/Vic, StairwayTops, Retail door copy): collapse each plane to a centre point with
     N (B4), nested generator reads `point(foreach_begin, 0, "width"|"height")` per piece (E1 + E2), `copytopoints`;
   - **measure the first opening, stamp everywhere** (Industrial `WIN_BBOX`, Retail `DOOR_PLANE`, Resort door
     template, Apt mid floors via `point(…, 0)`): one size for all, cheap, wrong for remainders.
   Pivots are centred (DoorGenerator/WindowGenerator) so `copytopoints` with N places them flush.
9. **Trim/cornice** — FancyCurves profile swept along a measured outline (Apt cornice, Vic string course); corner
   quoins by grid + every-other-row extrude (Apt/Vic).
10. **Roof** — flat + parapet by inset/extrude (Apt, Retail, Industrial Loft); gable by projecting a raised grid
    (Apt), by collapsing a bounding point group (Vic), or by the section profile (Industrial); roof props by
    area-classified subdivisions (Apt, F3); pool/clubhouse by knife grid + literal tiles (Resort).
11. **Props** — nested: StairwayTops, RoofVent, Skylight (Apt flat roof); BuildingLight on door attach points (Apt,
    Vic); stoop + railing built inline (Apt, Vic).
12. **Naming/output** — node-named attribcreate (C4) per piece (Apt/Vic), a consolidation pass (Vic `CleanUp`),
    groups + UDIM tiles (Retail), groups + empty material slots (Resort, Industrial). Packing switch typed 0 (Apt,
    Vic). No `unreal_*` reaches the output in any of the five.

**ApartmentRow / VictorianHouses: shared vs different.** Compared node by node (`networks/*.md`):
- **Identical copies** (one fix serves both): `DoorsCreateCopies1` + `CreateWindowWallDivs` (115 nodes),
  `ProcessDoorWallAttatchPts` (+ switches), `CreateDoorWalls`, `CreateBaseWalls`, `CreateBackWindowPlanes`, the four
  footprint subnets (except Victorian's front `resample2 segs 2`), the `CreateBays*` scaffold (Vic adds one `sort1`).
- **Mostly shared, drifted**: `ProcessCorners` (82/89 same; Vic links quoin depth to `BldCornerDepth`, Apt types
  0.06/0.14), `CeateSteps` (94/100), Entry/Mid/Top wall subnets (core window pattern shared; Vic adds trims, bay
  windows, per-piece mid-floor sizing, cross-floor parm links), `*_ModBase` (Vic adds bay/door grouping per floor).
- **Different**: roofs (Apt `CreateFlatRoof`/`CreatePeakedRoof`/`CreateCornice`; Vic gable inside `Top_ModBase` +
  22-node `ProcessRoofs`), Apt-only mezzanine and input path, Vic-only `CleanUp` and bay.
- Interface: Vic keeps Apt's dead roof/cornice parms with no readers and hidewhens referring to a removed parm.

## (iii) Proposed grammar additions — candidate "J. Buildings"
| id | pattern | evidence |
|---|---|---|
| J1 | **Outline as named segments → resample → extrude per floor**: every resample segment becomes a wall module quad; corner segments carry a colour class | Apt/Vic `FootprintSquare1` + `*_ModBase/polyextrude*`; Resort `DefineFootprintModules` + `GF_LR` |
| J2 | **Floor-type subnets stacked by parm sum then bbox** (`t = Lower+Entry`; `t = bbox(prev, D_YMAX)`); counter: five near-identical copies drift | Apt `MidFloor_ModBase/copy1`, `TopFloor_ModBase/transform1`; Resort `MidFloor/copy1` |
| J3 | **Face roles from normals** (GroupWalls `x1 x2 z1 z2`, front = z1) — exact-axis only | all ModBases; Industrial `CreateLoft/MR/x1…z2` |
| J4 | **Bay rhythm by group range** (end module, every other bay, 1 of N, user-promoted range) | Apt `CreateBays*`; Resort `doorGroup 1/10`, `grouprange1 1/4`; Retail `create_entrance/grouprange1` |
| J5 | **Opening plane → width/height on a centre point → nested generator per point** (E1+E2 specialised); quad measured by the `magic` wrangle | Apt/Vic `*Walls` for-each + `WindowGenerator WindowWidth = point(...)`; `DoorsCreateCopies1/magic` |
| J6 | **Measure the first module, stamp it everywhere** (template module or one generator sized by `bbox(WIN_BBOX)`); counter to J5 — one size for all | Industrial `lower_window_wall`, `Create*Windows`; Retail `doors/DOOR_PLANE`; Resort `GF_LR/subnet1` |
| J7 | **Section profile skinned along depth + colour partition** for sheds | Industrial `ClearStoryBase/add1` → `skin1` → `partition1`; `create_peaked_base` |
| J8 | **Canted bay = clip end strips, move the bounded middle** | Vic `CreateBldBase/knife1/2` → `FrontMoveGroup` → `transform2 tz = BayWallDepth` |
| J9 | **Gable ridge by collapsing a bounding point group** (`scale x 0` about `$CEX, $YMAX`); alternative: ray outline onto a raised grid + skin | Vic `Top_ModBase/transform2`; Apt `CreatePeakedRoof/ray1` + `skin1` |
| J10 | **Quoins by re-gridding a corner face and extruding every other row** | Apt/Vic `ProcessCorners/grid1` + `CornerDetails1/2` |
| J11 | **Roof props by area class**: brick divide → random subdivide → measure area → class groups → seeded every-Nth → nested props | Apt `CreateFlatRoof` (F3 applied to roofs) |
| J12 | **Zone consolidation pass at the end** (`@name=*Walls` → `Walls`, trims → `Trim`) | Vic `/ProcessWalls/ProcessWalls/CleanUp` |
| J13 | **Zones as UDIM tiles** (group → `uvtransform t = n` → `Out_100n`) | Retail `clean_up`; Industrial `ClearStoryBase/uvtransform1-3` |
| J14 | **Door attach points published for lights** (left/right/above collapse points) | Apt/Vic `DoorsCreateCopies1/CreateWindowWallDivs` → `AttatchPointsOut` → BuildingLight |
Counters to record: footprint menus wired to typed switches (Apt, Resort); unlocked nested building helper (Apt/Vic);
no `s@name` in three of five tools; parms relayed into an unlocked HDA with no reader (Apt/Vic door block).
Trap-table additions (examples for existing ids): T1 Vic `WindowsCreateCopies2/3 …win_wall_open_z")5`, Industrial
`RoofLower/polyextrude5`, Retail `windows_above_door/polyextrude2`; T2 Industrial `CreateWarehouse`, Resort
`CreateFootprint`/`CreateModules`, Retail `entrance_above_door/subnet1`; T3 Apt/Vic `ProcessCorners/knife4`
(`UpperWalls`), Apt `MidFloorWalls/transform4/5`, Resort `RESORT_BLOCKS_IN`; T4 Apt cornice `LowerFaceDepth`,
Industrial Loft WindowGenerator, Resort `BD_industrial_buildings1`; T5 Industrial `MainRes` default 3, Retail
`switch2 input 4`. Proposed new trap **T15 — name or group read that no producer writes** (extends T6 from attributes to zones/groups): Apt/Vic `@name=BuildingTop`;
Retail `door_handle`/`door_glass`/`door_style_*` (not in DoorGenerator 4.0); Vic mid floor `EntryLevelEndWalls`.

## (iv) Consolidated dependency list
| parent | nested type @ version (count) | lock | library latest | parms driven |
|---|---|---|---|---|
| ApartmentRow 1.2 | GroupWalls 2.0 (16) | locked | 2.0 | — |
| | WindowsCreateCopies 2.0 (8) | locked | 2.0 | `WinWallSides`, `win_wall_open_z`, `WinWallBaseHeight`, `AboveWindowHeight` |
| | WindowGenerator 3.1 (8) | locked | 3.1 | `WindowWidth/Height` (point attribs), `WindowShape*`, `CasingDepth/Width*`, `WinFrameWidthRect*`, `SK_WinFrameDepthRect*`, `NumberOfWindowSides`, `BayWallOpeningWidth/Height` |
| | DoorsCreateCopies **1.0** (1) | **unlocked** | **1.2** | `InsetDoorDepth`, `WinWallSides`, (unread: `WinWallBaseHeight`, `AboveWindowHeight`, `handle_side`, `RS_*`, colours) |
| | └ DoorGenerator 4.0 (1) | locked | 4.0 | `RS_DoorStyle "3"`, `RS_/CM_DoorWidth/Height` (point attribs) |
| | BuildingLightGenerator **2.0** (1) | locked | **2.1** | — |
| | FancyCurves 2.0 (3) | locked | 2.0 | `CurveStyle 5|3`, `planeSet 0`, `LowerFaceDepth` (T4) |
| | StairwayTops 3.0 (1) | locked | 3.0 | `stairweel_top_width/depth` |
| | RoofVentGenerator 3.0 (2) | locked | 3.0 | `core_size`, `color2` |
| | SkylightGenerator 2.0 (1) | locked | 2.0 | `width`, `depth` |
| VictorianHouses 1.1 | GroupWalls 2.0 (16), WindowsCreateCopies 2.0 (11), WindowGenerator 3.1 (7), FancyCurves 2.0 (2), DoorsCreateCopies **1.0** (1, **unlocked**) ⊃ DoorGenerator 4.0 (1), BuildingLightGenerator **2.0** (1) | as Apt | | as Apt + window colours, `ExteriorTrimWidth`, `TopTrimDetailDepth`, `AddInsetWindows`, `TrimHeight 0.388` |
| IndustrialBuildings 2.1 | WindowGenerator 3.1 (3) | locked | 3.1 | `WindowWidth/Height = bbox(WIN_BBOX)`, `CasingDepth/Width`, `AddExtWindowTrim`, `RectangularWindowType`, `WindowStyleSplitH`, `WinFrameWidthRect` |
| RetailBuildings 3.2 | DoorGenerator 4.0 (1) | locked | 4.0 | `MasterDoorStyle "1"`, `handle_side "1"`, `door_bank_sytle "1"`, `RS_/CM_DoorWidth`, `CM_DoorHeight` |
| ResortGenerator 3.0 | GroupWalls 2.0 (1) | locked | 2.0 | — |
Second-level nesting (from earlier studies): StairwayTops ⊃ DoorGenerator 4.0, ElectricalPropGenerator 2.0,
GroupWalls; DoorGenerator ⊃ DoorHardware 2.0, HardwareMaker 2.0, FancyCurves 2.0; Skylight ⊃ HardwareMaker;
WindowGenerator ⊃ GroupWalls x9. No unresolved nested types in the five tools.

**Names consumed across a tool boundary:**
| consumer node(s) | name | producer |
|---|---|---|
| Apt/Vic `*Walls/delete*`, `color*` (Apt 14 / 17 / 6 nodes) | `@name=WindowWalls`, `@name=WindowPlanes`, `@name=WinPlaneGeo` | WindowsCreateCopies 2.0 (and the DoorsCreateCopies 1.0 copy) |
| Apt/Vic `TopFloorWalls/color1|color10` | `@name=WindowWall` | WindowGenerator 3.1 (`CreateRoundTopWindows`, `CreateBayWindows`) |
| Vic `CleanUp/delete1-4` | `@name=*Walls`, `WindowTrimLower`, `WindowTrimSides`, `WindowTrimTop_01` | WindowsCreateCopies 2.0, WindowGenerator 3.1 |
| Apt `TopFloorWalls/color2`, `TopWalls/color2`; Vic `TopFloorWalls/color2`, `color5` | `@name=BuildingTop` | **none** |
| Apt/Vic all ModBases, CeateSteps, CreatePeakedRoof, Vic Top_ModBase; Resort `MF_LR` | groups `x1 x2 z1 z2 y1 y2` | GroupWalls 2.0 |
| Apt/Vic `AttatchPointsSwitches/delete12-15` | point groups `DoorAboveAtatchPt1`, `DoorLeftAtatchPt1`, `DoorRightAtatchPt1` | DoorsCreateCopies 1.0 (unlocked copy) |
| Apt/Vic window for-each | prim/point attribs `width`, `height` | WindowsCreateCopies 2.0 / `magic` wrangle |
| Retail `doors/color1-3` | groups `door_handle`, `door_glass`, `door_style_bottom/left/right/top` | **not produced by DoorGenerator 4.0** (stale) |
| Resort `DefineFootprintModules/delete2` | group `buildingPlane` | missing input `RESORT_BLOCKS_IN` (layout tool, inferred) |
| Resort `create_clubhouse/switch_ADD_UV_LAYOUT` | parm `BD_industrial_buildings1/uv_layout` | an IndustrialBuildings instance outside the asset |
DoorGenerator zone change today (`DoorFrame` → `DoorFrameMetal` for Commercial/Industrial): no consumer in these five
reads either name; Retail's output now carries `DoorFrameMetal`; Apt/Vic use Residential (`DoorFrame`, unchanged).

## (v) Structural limits and defects, most consequential first
1. **Footprints are generated rectangles; inputs and shape menus are dead** (Apt `switch1/3` typed 0 + `BaseFromCurve`
   unconsumed; Vic same; Resort plan menus unread + `RESORT_BLOCKS_IN` missing; Retail one Add SOP; Industrial a
   section). No tool can take a city lot, a concave plan, a corner site or a party wall.
2. **Face classification by exact axis normals** (GroupWalls angle 0, Industrial local copies): any non-axis wall
   drops out of every front/side/back selection (inferred) — blocks rotated or curved plans even if inputs are added.
3. **Zone contract is broken in three of five tools**: Industrial, Retail, Resort stamp no `s@name` (groups/UDIM
   only); Industrial alone yields 904 unnamed prims. Apt/Vic stoops are unnamed; non-canonical names
   (`WindowWall`/`WindowWalls`, `WindowPlanes`/`WindowPlane`/`WindowsMiddleFloors` vs `WindowGlass`, `WinCasement`,
   `RoofPlane`, `RoofParapet`, `FrontFence`, `RoofTrim`, `Underside`, `TF_Cornice`).
4. **Stale, unlocked helper in the two richest tools**: DoorsCreateCopies 1.0 unlocked (lib 1.2) and BuildingLight 2.0
   (lib 2.1) in Apt and Vic; door style/handle/colour parms relayed into it are unread; door height typed 3.
5. **One facade grammar per side, fixed counts**: Apt/Vic front all windows + one door at a fixed module, sides
   alternate, back blank; Vic front exactly two modules; Resort periodic 1/4, 1/10; Industrial long sides only; no
   storefront/ground-floor commercial variant in the residential tools, no balconies, fire escapes, pilasters.
6. **No setbacks, one roof form per tool**: every floor extrudes the same outline; roofs are flat+parapet or one gable
   (no hip, mansard, cross-gable, dormer); roof props only in Apt.
7. **Copied subnets have drifted** (Apt five ModBases + wall subnets: sizing parms reach one floor; mid floors size by
   point 0; Vic group name `EntryLevelEndWalls` on mid floor): the same fix must be made many times.
8. **Broken references** (T3/T4): Apt cornice depth, corner knife, mid-floor window depth; Industrial Loft casing;
   Resort clubhouse UV and lot input. T1 fused literals in Vic, Industrial, Retail.
9. **Dead or misleading UI**: Apt `BuildingShape`, `tool_mode_on`, door block; Vic roof/cornice parms with no readers
   and hidewhens on a removed parm; Industrial 16 dead window/lot parms; Retail 10; Resort 8 + relays.
10. **Doors missing where the library has them**: Industrial none; Resort bare planes; Retail one fixed type.
11. Units and precision: integer floor heights (Apt/Vic/Resort/Retail); Resort module `*10` vs `bld_mod_size` and
    500 m default plan (inferred); module width exact, not a maximum (remainder modules).

## (vi) Could not determine (offline limits)
- Any cooked output: actual prim counts per zone, which nodes produce the 98 (Apt) / 55 (Vic) unnamed prims beyond
  the stoop (inferred source), Resort's real default size, whether remainder modules get mis-sized windows.
- Whether `ch(...)5` and `ch(...)0000000000000001` evaluate, whether missing-node `ch()` gives 0 or an error, how
  Switch treats out-of-range inputs (assumed clamp), whether `groupname = `opname(".")` (unclosed backtick) works.
- Names emitted by BuildingLightGenerator **2.0** (only 2.1 studied), by DoorHardware pull bars, and by
  WindowsCreateCopies beyond the three consumed (its network was read only for those).
- Exact difference between Apt `FootprintSquare` and `FootprintSquare1` (the extractor shows identical point
  expressions; the diff lies in parms not resolved here).
- Intent: whether `BaseFromCurve`, `RESORT_BLOCKS_IN`, access shafts, steel-section curves, above-door decor and
  Warehouse are parked prototypes to finish or to delete (C5 question for Jordan).
