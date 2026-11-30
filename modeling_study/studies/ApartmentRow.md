# Study: AB::ApartmentRow::1.2

Source `Sops/Buildings/AB.ApartmentRow.1.2.hda`, label "AB Apartment Row" (`labelparm`: "A tool for making brownstone
style of Apartments."). 1731 nodes (excl. locked nested contents; 191 of them are the unlocked `DoorsCreateCopies1`
copy). Description `networks/ApartmentRow.md`; check `networks/ApartmentRow.check.md`: FAIL 0, REVIEW 36, INFO 91.
Sibling: VictorianHouses 1.1 is a fork of this network (see that study, section 1, for the shared/different map).
Pass 3 (buildings), 2026-11-30. Everything below was read offline; nothing was cooked.

## 1. What it builds; top-level architecture
A free-standing brownstone/apartment block (default 20 x 45 m, 26 m tall) with notched corner piers carrying
rusticated quoins, a stoop and railing at one front door, punched windows on front and alternate side bays, blank
back wall, and either a flat roof (parapet + roof props) or a gable roof, plus an optional swept cornice.

Root (`/`): `CreateBldBase` → `BuildingBaseOut` → `ProcessWalls` (→ `WallsOut`) and `ProcessRoofs` (→ `RoofOut`)
→ `object_merge1/2` → `merge2` → `switch_ColorOff` (`use_color`) → `null2` → `switch1` (**constant `0`**: `pack1`
never used) → `output0`. One output.

Stages and their subnets:
| stage | path |
|---|---|
| footprint (generated) | `/CreateBldBase/FootprintSquare1` → `switch1/switch3` → `BLD_FOOTPRINT_IN` |
| input-curve footprint (dead prototype) | `/BaseFromCurve` (fed by input 0; its result `/switch4` has no consumer) |
| massing per floor type | `/CreateBldBase/{LowerFloor,GroundFloor,Mezzanine,MidFloor,TopFloor,Top}_ModBase` |
| bay classification | `.../*_ModBase/CreateBays*` |
| corner piers + quoins | `/ProcessWalls/ProcessCorners` |
| per-floor facades, openings, windows | `/ProcessWalls/ProcessWalls/{LowerWalls,EntryLevelWalls,MezzanineWalls,MidFloorWalls,TopFloorWalls,TopWalls}` |
| door, stoop, railing, lamps | `EntryLevelWalls/CreateDoorWalls/{DoorsCreateCopies1,CeateSteps}`, `EntryLevelWalls/ProcessDoorWallAttatchPts` |
| roof | `/ProcessRoofs/{CreateFlatRoof,CreatePeakedRoof}` by `switch8` (`RoofStyle`) |
| cornice | `/ProcessRoofs/CreateCornice` by `switch7` (`AddCornice`) |
| roof props | inside `CreateFlatRoof` (StairwayTops, RoofVent x2, Skylight) |
| materials | none bound; `Cd` from colour parms; `unreal_material` attribcreates behind constant switches |

## 2. How each stage is constructed
**Footprint (generated, B1/A4).** `FootprintSquare1` builds the outline from eight Add SOPs chained by expressions
(A4): four 3-point corner L's of leg `BldCornerSize` (`add1/3/5/7`, coloured red `color2` etc., groups `Corner_01..04`
named after the node, C4) alternating with four wall segments (`add2/4/6/8`, green, groups `WallLeft/WallFront/
WallRight/WallBack`) of length `BuildingDepth|Width − 2·BldCornerSize`; each wall is `resample`d by
`length = base_mod_size`; `transform8` centres (B6). Output 1 is a 4-point closed NURBS rectangle (trim line).
- **Shapes handled: rectangle only.** `switch1`/`switch3` that pick Square/L/RoundCorner are typed `input = 0`, and
  `switch_ToolModeOn` merely chooses between those two identical constants. `BuildingShape` drives only `switch4`
  (trim line), whose output `BuidlingTrimLineOut` is read only by the dead mezzanine/mid trims. `FootprinL` (49
  nodes) and `FootprintRoundCorner` (78) are therefore dead; `FootprintSquare` (35) is an unwired near-copy of
  `FootprintSquare1`. No concave, curved, party-wall or input-driven footprint reaches the output.
- `/BaseFromCurve` (input-curve path: resample by `base_mod_size`, corner points found by copying spheres onto the
  input's points and grouping by bounding object — A19) is complete but `/switch4` (`npoints("../INPUT_1")==0`)
  has no consumer; its `resample1` reads `../../../ApartmentRow1/base_mod_size`, which climbs above the root (T4).

**Floors (massing).** Each `*_ModBase` object-merges `BLD_FOOTPRINT_IN`, `polyextrude`s the open outline straight up
by its floor height (`translate y`), so **every resample segment becomes one wall module quad**. Then
`groupexpression "@Cd.r > .8"` separates corner quads (colour as class id, G), `GroupWalls` (2.0) tags faces by
exact normal (`x1 x2 z1 z2`, angle 0), and groupcreates named after the node give `<Floor>Front` (z1),
`<Floor>Sides` (x1 x2, via `CreateBays*`), `<Floor>Back` (z2), `<Floor>Corners`. Stacking is by typed parm sums
(`GroundFloor transform1 t = LowerFloorHeight`; `Mezzanine t = Lower+Entry`; `MidFloor copy1 ncy = MidFloorNumber,
t = MidFloorHeight`, offset `Entry+Lower(+MZ_WallHeight)` by `switchAddMezzanine`) and by measurement for the top
two (`TopFloor transform1 t = bbox("../MifFloorIn", D_YMAX)`, `Top transform1 t = bbox("../TopFloorIn", D_YMAX)`,
B2). Floor heights `LowerFloorHeight 2`, `EntryFloorHeight 5`, `MidFloorHeight 4`, `TopFloorHeight 5`,
`TopHeight 2` are **integer** parms (whole metres only); only `MZ_WallHeight` (4) is a float.

**Module division.** Module width = `base_mod_size` (integer, default 4) per resample segment; the remainder of
`side − 2·BldCornerSize` becomes one shorter last module (inferred from Resample-by-length behaviour; e.g. front
20 − 6 = 14 → 4, 4, 4, 2). **base_mod_size is an exact width, not a maximum.** `CreateBays*` (per floor) makes,
per side wall, `<Floor>EndGroup1/2` = the first prim (`grouprange start 1 end 1 invert`) → `<Floor>EndWalls`, and
`<Floor>EveryOtherBay` = every second remaining prim (`selecttotal 2`). Corners are their own pieces (no window).

**Openings and window sizes.** Wall modules go through `AB::WindowsCreateCopies::2.0` (locked, 8 instances), which
cuts a window plane into each module quad (margins `WinWallSides` each side, `WinWallBaseHeight` below,
`AboveWindowHeight` above, recessed `win_wall_open_z`) and names pieces `WindowWalls`/`WindowPlanes`/`WinPlaneGeo`
(from `networks/WindowsCreateCopies.md`) and writes prim `width`/`height`. The tool then: `delete @name=WindowPlanes`
→ for-each piece `normal` → `transform scale 0` about `$CE*` + `fuse` (collapse to centre point with N, B4) → second
for-each per point → `WindowGenerator` with `WindowWidth = point("../foreach_begin2", 0, "width", 0)`,
`WindowHeight = …"height"…` → `copytopoints` (E1 + E2). The window glass plane itself is kept, recoloured cyan and
renamed `WindowsMiddleFloors` (e.g. `MezzanineWalls/attribcreate2`).
- `MidFloorWalls` departs from this: `primitive2/1` collapse all planes at once and `WindowGenerator1/2` read
  `point("../WindowFrontPoints", 0, …)` — **point 0's size for every window** (copytopoints without a for-each), so
  a remainder module receives a window sized for a full module (inferred, needs a cook).
- Which floors use the global sizing parms: only `MidFloorWalls/CreateFrontWindowPlanes/WindowsCreateCopies1`
  reads `win_wall_open_z`, `WinWallBaseHeight`, `AboveWindowHeight`. Every other instance types them (entry front
  1.5/1; mezz, side and top 1/1; top front 1/**2**; `win_wall_open_z` 0.5, 0.2, or the helper's default 0.1 on the
  entry front) and reads only `WinWallSides`
  (sides `+.2`).

**Door, stoop, railing, lamps.** `EntryLevelWalls/DoorWalls` = prim 0 of the entry front (one door per building).
`CreateDoorWalls/DoorsCreateCopies1` is an **unlocked `AB::DoorsCreateCopies::1.0`** (76 + 39 nodes): knives at
`bbox(WinPlane) ± WinWallSides` (= `WinWallSides2`) give the door width; **door height is typed: `CreateWindowWallDivs/
knife1 origin y = 3`**; the plane is inset `InsetDoorDepth`; the `magic` wrangle (quad → `f@width/f@height`, groups
`square/horizontal/vertical`) measures it; `DoorGenerator1` (4.0, locked) is sized `RS_DoorWidth/RS_DoorHeight =
point("../foreach_CreateWindows", 0, "width"|"height", 0)` (E2) and copied with `idattrib variant`;
`asign_instance_id` writes `i@id`, `colorid`, `bld_id` from loop metadata (B14). Attach points
`DoorLeft/Right/AboveAtatchPt1` (collapse-to-centre, B4) are published as `AttatchPointsOut`; `ProcessDoorWallAttatchPts/
AttatchPointsSwitches/switch_AttatchPointOptions` (**constant `3`** = left+right) copies `BuildingLightGenerator1`
(2.0, all defaults) onto them. `CeateSteps` (100 nodes, a copy of the DoorsCreateCopies measuring scaffold): a
platform extruded `2` m, steps `copy1 ncy = CONTROL/StairCalculation = rint(LowerFloorHeight/.15)`, riser −0.15 /
tread 0.3 typed (`copy1 t`, `transform7/8`), side walls by `GroupWalls` x1/x2, railing = `resample 0.4` posts of
height `LowerFloorHeight*0.8` + rails at `ty 0.2` and **`BldCornerSize − 0.3`** (`transform15`) → `polywire r 0.04`
→ `FrontFence` (name from node, C4).

**Corners (ProcessCorners).** Corner quads (`*Corner*`) are cut (`knife1/5` at `MZ_WallHeight`, `knife6/7` at typed
`0.64` → `GF_Base`; `knife4` at a missing node, see 4), extruded out `BldCornerDepth` (`polyextrude2`); the face is
re-gridded (`grid1 rows = rows`, sized `bbox("../IN1")`) and every second row (`CornerDetails1/2`, `selecttotal 2`)
becomes a quoin block (`polyextrude6 0.06`, `polyextrude5 0.14 inset 0.14`, all typed) — copy-to-points per corner
piece; zone `Corners`.

**Roofs.** `CreateFlatRoof`: footprint `polyfill` → up-facing patch (`RoofPlaneOut`) → `polyextrude1 inset 0.5`,
`polyextrude2 −1` → parapet groups `RF_ParapetSide`, `RF_PararpetTop` [sic] → `RoofPlane`/`RoofParapet`. Roof props:
roof plane inset 3 (`polyextrude3`) → half by `knife1/2` at x 0 (`switch4` constant 1) → `divide brick 4 2` → keep
`square` quads (`attribwrangle1`) → random 0–2 `subdivide` (`SubDiv = int(rand($PT)*3)`) → `measure area` → large
(> 10) / medium (> 2, ≤ 24) classes (F3/G) → seeded sorts (`pointseed 70`) + every 2nd/4th/10th (`grouprange`) →
one `StairwayTops1` (only point `0` kept, `delete4`; size `RoofPlaneWidth/Depth − 1`), `RoofVentGenerator1/2`
(`core_size = RoofPlaneWidth*0.2`), random 4-way `@orient` (`attribwrangle2`, `rand(@ptnum)`, no seed),
`SkylightGenerator1` on a 7-row grid sized by `bbox("../SkylightPlaneOut")` (`width/depth` from `point()`).
`CreatePeakedRoof`: `grid2` sized **`BuildingWidth+.1 × BuildingDepth+.1`** (parms, not the measured footprint), points
`"1 4"` raised `PeakHeight` (`transform10`) → `ray` the roof outline onto it → `skin` outline-to-projection → gable;
gable ends (z1 z2) become `Walls`, slopes `Roof`. Gable only, ridge axis fixed.
**Cornice:** `FancyCurves2` (`CurveStyle 3` Cornice, `LowerFaceDepth = ch("../../../../ProcessCorners/polyextrude2/
dist")+.2`, T4) swept along the roof outline (flat) or the gable eave (`switch1` follows `switch8`); facade-only
variant keeps the part `above` `knife3 z = BuildingDepth*0.5 − 3.0` (typed 3 m return); zone `TF_Cornice`.

## 3. Placement and proportions
Measured: floor stacking above mid floors (`bbox D_YMAX`), corner grid (`bbox IN1`), window/door sizes (prim
`width/height` → `point()`), roof-prop sizes (`RoofPlaneWidth/Depth` from `bbox`), centring (B6). Typed absolutes:
door height 3, stoop depth 2, riser 0.15/tread 0.3, railing 0.4 spacing/0.04 radius, quoin 0.06/0.14, corner base
0.64, parapet 0.5/1, prop inset 3, cornice return 3.0, window margins per floor (1, 1.5, 2), entry window drop
`transform2 ty −0.1`. Ratios: railing post `LowerFloorHeight*0.8`, vent `RoofPlaneWidth*0.2`, prop `−1`. Randomness:
roof props only (`rand($PT)`, `rand(@ptnum)`, sort seed 70) — none exposed (B14 counter). Facades have no
randomness. US-style stoop proportions are implied by 0.15/0.3 (inferred intent).

## 4. Hand-edit / fragility findings
Checker REVIEW 36 judged:
- R1 `scale 0` ×15 (ProcessCorners `transform1/2`, `DoorsCreateCopies1/*`, `*Walls/transform1/6`) — **false
  positive** (collapse-to-centre idiom). R1 `sy 0` on `MezzanineWalls|MidFloorWalls/transform3` — dead and an
  intentional flatten.
- R1 `CeateSteps/copy1 ty −0.15 tz 0.3`, `transform7/8/14`, `EntryLevelWalls/transform2 ty −0.1` — **real, minor**:
  typed stair/offset values (should be parms or ratios).
- R7 `CeateSteps/delete2 group 1`, `CreateFlatRoof/delete4 0`, `polyfill1/2 0`, `CreatePeakedRoof/transform10 "1 4"`
  — acceptable while the upstream grid/carve topology is fixed by typed rows/cols; `delete4 0` is a **design limit**
  (exactly one stairway top). R3 `divide1/2 size 4 2` — real (typed brick size).
- R5 `DoorsCreateCopies1` unlocked — **real, high**: a stale 1.0 body frozen in place; library fixes (1.2) never arrive.
- R9 ×2 climbing refs — **real** (T4), listed below. Dead-branch items (`FootprintRoundCorner`, `BaseFromCurve`) —
  correct, dead.
Traps found by reading:
- **T3 missing nodes:** `ProcessCorners/knife4 origin y = ch("../../ProcessWalls/EntryLevelWalls/UpperWalls/
  AboveWallsDetails/knife1/originy")` (no `UpperWalls` subnet exists); `MezzanineWalls|MidFloorWalls/transform2 t =
  −ch("../FancyCurves1/TrimHeight")*0.5` (node is `FancyCurves2`; dead branch); `MidFloorWalls/transform4/5 tz =
  ch("../WindowsCreateCopies1/win_wall_open_z")` (the instance lives in `CreateFrontWindowPlanes/`, so mid-floor
  windows get tz 0 — inferred); `DoorsCreateCopies1 AboveWindowHeight = ch("../../MD_WindowsCreateCopies1/…")` and
  inner `knife1 origin y = ch("../../../MD_WindowsCreateCopies1/WinWallBaseHeight")` (no such node);
  `FootprintRoundCorner/object_merge2 objpath1 = ""` (dead).
- **T4:** `CreateCornice/FancyCurves2 LowerFaceDepth` (`../../../../ProcessCorners/…` climbs one level too far — the
  correct path is `../../../ProcessWalls/ProcessCorners/…`), `BaseFromCurve/resample1` (`ApartmentRow1`).
- **Constant switches hiding behaviour (C3 counter):** `CreateBldBase/switch1/3` (footprint), root `switch1` (pack),
  `CreateFlatRoof/switch5/6` (all `unreal_material` attribcreates never applied), `switch_AttatchPointOptions 3`,
  `ProcessCorners/switch1/3/4`, `*Walls/switch4/5 = 1`.
- **Name read but never written:** `TopFloorWalls/color2` and `TopWalls/color2` colour `@name=BuildingTop` — no node
  emits it. `TopFloorWalls/color1` reads `@name=WindowWall` (singular, WindowGenerator's).
- **Unclosed backtick** `groupname = `opname(".")` on every groupcreate (C4 assumption, cook-check pending, grammar
  open item).
- Hidewhen bugs: every floor's casing block hides on `{ WindowShape != 0 }` (the ground-floor menu), not its own.

## 5. Interface
Folders by label + separator: boilerplate (`tool_mode_on`, `UVLayoutOn`, `LightmapsOn`, `UdimOn`, `vis_uv`,
`use_color`), Base, Corner, Floor, Door, Window Sizing, four per-floor window blocks (suffixes `3`, none, `4`, `2`
— ground, mezz, mid, top; the numbering does not follow the floor order), Roof, Colour.
- **Dead (0 readers):** `LightmapsOn`, `vis_uv`, `bld_mod_size` (invisible).
- **Effectively dead:** `BuildingShape` (trim line only, see 2), `tool_mode_on` (switches between identical
  constants); `RS_DoorStyle`, `RS_HandleStyle`, `handle_side`, `RS_DoorFrameColor`, `RS_DoorGlassColor` are relayed to
  the unlocked `DoorsCreateCopies1` but nothing inside reads them — `DoorGenerator1` has `RS_DoorStyle` typed `"3"`
  (= Paneled, which in DoorGenerator 4.0 selects the 5x4 grid stub `CreatePaneled1`; see `DoorGenerator.md` 2) and
  default handle; `win_wall_open_z`, `WinWallBaseHeight`, `AboveWindowHeight` reach only the mid-floor front.
- Only in some styles: `PeakHeight` (Peaked), `AddCorniceFacade` (cornice), mezzanine block (`AddMezzanine`).
- Missing controls a user would expect: per-side window rules, door count/position, door height, stoop depth/riser,
  window shape per side (side windows on every floor ignore `WindowShape*`), roof-prop density/seed, parapet height,
  material style, units of floor height below 1 m.

## 6. Limits of the design as built
- Rectangular, axis-aligned footprint only (switches typed 0; `GroupWalls` classifies by exact ±X/±Z normal, so a
  rotated or curved segment would fall out of every `x1 x2 z1 z2` delete and vanish — inferred from angle 0).
- No input footprint, no party walls: all four sides are always built and dressed (back blank, sides alternate);
  a row of attached houses cannot be made without hiding sides.
- One facade grammar per floor type: front = every module a window (except door at prim 0), sides = end blank +
  every other bay, back = blank. No pilasters, bays, balconies, fire escapes or storefronts on the facade.
- One door per building, always first front module; door height fixed 3 m.
- Floors are whole metres (integers); no setbacks (every floor extrudes the same outline).
- Roof: flat + parapet or a single gable whose size comes from parms, not the outline; no hip/mansard.
- Remainder module is narrower and on mid floors gets a full-width window (inferred).

## 7. Cross-tool contract
**(a) Nested:**
| type | n | where | lock | driven parms |
|---|---|---|---|---|
| `AB::GroupWalls::2.0` | 16 | each `*_ModBase` (×12 incl. dead BaseFromCurve), ProcessCorners, CeateSteps ×2, CreatePeakedRoof | locked | none |
| `AB::WindowsCreateCopies::2.0` | 8 | Entry ×2, Mezz ×2, Mid ×2 (in `Create*WindowPlanes`), Top ×2 | locked | `WinWallSides` (+.2 sides), `win_wall_open_z`, `WinWallBaseHeight`, `AboveWindowHeight` (mostly typed) |
| `AB::WindowGenerator::3.1` | 8 | two per window floor | locked | `WindowWidth/Height` from `point(width/height)`; front only: `WindowShape*`, `CasingDepth*`, `CasingWidth*`, `WinFrameWidthRect*`, `SK_WinFrameDepthRect*`; entry/top front: `NumberOfWindowSides 3`, `BayWallOpeningWidth = width + WinWallSides*0.2` |
| `AB::DoorsCreateCopies::1.0` | 1 | `EntryLevelWalls/CreateDoorWalls` | **UNLOCKED** (library latest **1.2**) | `InsetDoorDepth`, `WinWallSides ← WinWallSides2`, `WinWallBaseHeight 1.199` (unread), `color`, door parms (unread) |
| `AB::DoorGenerator::4.0` | 1 | inside `DoorsCreateCopies1` | locked | `RS_DoorStyle "3"`, `RS_/CM_DoorWidth/Height` from `point()`; `MasterDoorStyle` default 0 Residential |
| `AB::BuildingLightGenerator::2.0` | 1 | `ProcessDoorWallAttatchPts` | locked (library latest **2.1**) | none |
| `AB::FancyCurves::2.0` | 3 | Mezz/Mid `FancyCurves2` (`CurveStyle 5`, dead), `CreateCornice/FancyCurves2` (`CurveStyle 3`, `LowerFaceDepth` T4) | locked | as listed |
| `AB::StairwayTops::3.0` | 1 | `CreateFlatRoof` | locked | `stairweel_top_width/depth = RoofPlaneWidth/Depth − 1` |
| `AB::RoofVentGenerator::3.0` | 2 | `CreateFlatRoof` | locked | `core_size = RoofPlaneWidth*0.2`, `color2 0.5 0 0` |
| `AB::SkylightGenerator::2.0` | 1 | `CreateFlatRoof` | locked | `width/depth` from `point(width/height)` |
No unresolved nested types.
**(b) Consumed by name:** `@name=WindowWalls` (14 nodes) and `@name=WindowPlanes` (17), `@name=WinPlaneGeo` (6,
delete) — producer WindowsCreateCopies 2.0 (and the DoorsCreateCopies copy); `@name=WindowWall` (TopFloorWalls/color1)
— producer WindowGenerator 3.1 (Round Top/Bay); `@name=BuildingTop` — no producer; `@name=RoofPlane|RoofParapet` (own).
Groups: GroupWalls `x1 x2 z1 z2`; DoorsCreateCopies `DoorAboveAtatchPt1 DoorLeftAtatchPt1 DoorRightAtatchPt1`,
`DoorPlaneGeo`; own floor groups (`*Front/Sides/Back/Corners`, `*EndWalls`, `*EveryOtherBay`, `*Corner*`); point
attribs `width`, `height` (WindowsCreateCopies → WindowGenerator), `RoofPlaneWidth/Depth`, `SubDiv`, `GeoSwitch`.
**(c) Emitted:** own `s@name`: `Walls`, `Corners`, `WindowsMiddleFloors`, `WindowWalls`, `WindowPlanes`,
`FrontFence`, `RoofPlane`, `RoofParapet`, `Roof`, `TF_Cornice` (`MF_Trim` only in dead branches); passed through:
WindowGenerator (`WinCasement`, `WindowFrame`, `WindowGlass`, `WindowPlane`, `WindowWall`, `WindowTrim*`, `WindowSill`,
`Mullions`…), DoorGenerator Residential (`DoorFrame`, `DoorGlass`, `Glass`, `Mullions`, `DoorPanel` + DoorHardware),
BuildingLight 2.0 (names of 2.0 not studied; 2.1 emits `LightMetal/LightEmit/LightBase`), StairwayTops, RoofVent
(`VentBody` + lower-case group names), Skylight (`SkylightGlass/Metal`, `HW_*`). Zone-standard violations traced:
`WindowWall` (WindowGenerator, not renamed here) beside `WindowWalls` (WindowsCreateCopies); `WinCasement`;
`WindowPlane`/`WindowPlanes` (synonyms of WindowGlass); `RoofPlane` (→ Roof), `RoofParapet` (→ Parapet),
`FrontFence` (→ Railing), `WindowsMiddleFloors` (a lit-window plane with floor in its name, on every floor).
Door-loop attribs `colorid`/`bld_id` (point) and `id` (prim) are deleted by `DoorsCreateCopies1/attribdelete6`. No
`unreal_*` (switches 5/6 typed 0). **Unnamed sources (inferred): the stoop platform and steps** (`CeateSteps/
color2` branch has no name stamp) and any RoofVent/StairwayTops prims without names — candidates for the 98.
**(d) Rename impact:** renaming WindowsCreateCopies' `WindowWalls`/`WindowPlanes`/`WinPlaneGeo` silently empties
17+14+6 deletes/colours (windows disappear or wall colour is lost); renaming WindowGenerator's `WindowWall` breaks
`TopFloorWalls/color1`; DoorsCreateCopies is frozen, so its renames never arrive.

## 8. Lessons
1. Keep: outline built as named segments → resample → extrude per floor → classify faces by group → one window
   module per segment. It is the right skeleton.
2. Make footprint an input with a generated default (C8) and finish `BaseFromCurve`; classify walls by normal
   with a tolerance (not exact axis) so non-axis footprints survive.
3. Replace the five near-identical `*_ModBase` + per-floor wall subnets with one floor subnet driven by a floor-type
   attribute (the copies have already drifted: sizing parms reach one floor only, mid floors use point 0).
4. Re-lock and update `DoorsCreateCopies1` to 1.2 and BuildingLight to 2.1; route `RS_DoorStyle`/handle parms; drive
   door height from `EntryFloorHeight`.
5. Fix the T3/T4 references (cornice depth, corner knife, mid-floor window depth) and the hidewhen bug.
6. Name every piece at creation (stoop, steps) and finish with one zone-normalising pass (as VictorianHouses
   `CleanUp` started): `WindowWall→WindowWalls`, `RoofPlane→Roof`, `RoofParapet→Parapet`, `FrontFence→Railing`.
7. Treat `base_mod_size` as a maximum (count = ceil(len/max), equal widths) to remove the remainder module.
