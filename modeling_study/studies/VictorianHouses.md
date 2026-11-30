# Study: AB::VictorianHouses::1.1

Source `Sops/Buildings/AB.VictorianHouses.1.1.hda`, label "AB Victorian Houses" (its `labelparm` still reads "A tool
for making brownstone style of Apartments." — copied from ApartmentRow). 1422 nodes (excl. locked nested contents).
Description `networks/VictorianHouses.md`; check `networks/VictorianHouses.check.md`: FAIL 0, REVIEW 38, INFO 71.
Read `studies/ApartmentRow.md` first: this tool is a fork of it and only the differences are described in depth.
Pass 3 (buildings), 2026-11-30; offline read, nothing cooked.

## 1. What it builds; architecture; shared vs different
A detached Victorian house: the ApartmentRow block (default 20 x 45 m, same floor parms) with a **canted front bay
rising through all floors**, a **front-facing gable** projecting over the bay, a gable roof built from the top band,
string-course trims at floor lines, the stoop/railing/door/lamp kit, and a final name-consolidation pass.

**Shared by copy with ApartmentRow (node-for-node comparison of the two network files):**
| subnet | ApartmentRow | Victorian | verdict |
|---|---|---|---|
| `/CreateBldBase/FootprintSquare1`, `FootprintSquare`, `FootprinL`, `FootprintRoundCorner` | 35/35/49/78 | same | identical except `FootprintSquare1/resample2` (front wall): Apt `length = base_mod_size`; Vic **`dosegs on, segs 2`** (front = exactly 2 modules) |
| `.../CreateDoorWalls/DoorsCreateCopies1` (+`CreateWindowWallDivs`) | 76+39 | same | **identical** (unlocked `DoorsCreateCopies::1.0`, same typed door height 3) |
| `ProcessDoorWallAttatchPts` (+`AttatchPointsSwitches`) | 6+8 | same | identical (BuildingLight 2.0) |
| `CreateDoorWalls`, `CreateBaseWalls`, `CreateBackWindowPlanes` | 12, 4, 4 | same | identical |
| `ProcessCorners` | 89 | 89 | 82 same, 7 changed: corner knives typed `4` (Apt: `MZ_WallHeight`); quoin extrudes linked (`polyextrude6 dist = BldCornerDepth`, `polyextrude3/4` reference 5/6; quoin `0.1/0.1`) |
| `*_ModBase` (Lower, Ground, Mid, TopFloor, Top) | 20–26 | 23–108 | Apt core kept; Vic adds `sort1/sort2` + constant `switch1` + `BayGroup` (`basegroup 0`) + `DoorWalls` per floor; Top grows 24 → 108 (gable) |
| `CeateSteps` | 100 | 116 | 94 same, 16 added (top piece, extra extrude, `uvunwrap1` output) |
| Entry/Mid/TopFloor walls | 93/77/73 | 103/90/121 | core kept; Vic adds trims, bay-window instances, cross-subnet parm links |
| `MezzanineWalls`, `Mezzanine_ModBase`, `/BaseFromCurve`, `CreateFlatRoof`, `CreatePeakedRoof`, `CreateCornice` | present | **absent** | removed |
| `/ProcessRoofs` | 7 (switch flat/peaked/cornice) | 22 | rewritten: thickens the gable planes from `TopBaseOut` |
| `/ProcessWalls/ProcessWalls/CleanUp` | — | 11 | **new**: zone consolidation |
**Consequence:** fixes to `DoorsCreateCopies1`, the footprint subnets, corner quoins, the CreateBays scaffold and
the per-floor window pattern (WindowsCreateCopies → collapse → WindowGenerator) apply to both by the same edit;
roofs, bays, trims and naming do not.

Root: identical to ApartmentRow minus `BaseFromCurve/INPUT_1/switch4`, plus `BuildingTrimLine` (← `CreateBldBase`
output 1). `CreateBldBase` gains a second output (top outline of the `Lower*` floors, `polyfill1` → `GroupWalls1` y1
→ `facet1`). Pack switch constant 0, as in ApartmentRow.

## 2. How each stage is constructed (differences)
**Footprint.** Same rectangle with notched corners (`FootprintSquare1`); all shape switches typed 0
(`CreateBldBase/switch1/3/4/5`), `BuildingShape` removed from the interface. No input. Front wall = 2 modules.
**Bay.** Per floor `*_ModBase`: front prims sorted by X (`sort1 primsort byx`, `sort2` same + `primreverse on`) →
`switch1` **typed `1`** (hidden side toggle) → `BayGroup` = prim 0 (`basegroup 0`), `DoorWalls` = prim 1. In
`CreateBldBase`: `delete1 BayGroup` → `knife1` (`clip both, origin x 1` — typed 1 m) and `knife2` (`bbox D_XMAX − 1`)
cut 1 m strips at the ends → `FrontMoveGroup` (bounding box 0.9 × the bay width) → `transform2 tz = BayWallDepth` —
the middle moves out and the end strips skew, giving a **canted bay** (inferred from the geometry ops; candidate
pattern "canted bay = move the middle of a clipped wall"). Lower floor: `LowerPoints` (bound pad `1 −1 1`) moved
`ty −3` (typed): a 3 m plinth below grade.
**Floors.** Same stacking and integer heights as ApartmentRow; no mezzanine (`MidFloor_ModBase/switchAddMezzanine`
typed 0; `transform9 t = 0 11 0` typed, dead).
**Gable (Top_ModBase, 108 nodes).** Top band extruded `PeakHeight` (`polyextrude8`); `TopPoints` (bound +1) scaled
`sx 0` about `($CEX, $YMAX, $CEZ)` (`transform2`) collapses the ridge — a gable along Z (B10 variant: scale a bounding
point group to zero); front gable: `FrontExtrudeGroup` faces extruded **`dist 4`** (typed; `BayWallDepth` is 3) →
`clip` at x 0 into `LeftRoof`/`RightRoof`; triangular end walls by `divide numsides 3` → `TopFrontWall`, `TopBackWall`,
`TopFrontUnderside`; colour-class groups from a wrangle (`attribwrangle1` writes `Cd_r_g_b` prim groups — G "colour
as class id"), deleted by literal `Cd_1_000_0_000_0_000` names.
**Roof (ProcessRoofs).** `TopBaseOut` groups `LeftRoof RightRoof` → `polyextrude2/3 dist 0.2` (typed thickness) →
`RoofTrim` (sides), `Roof` (front), `Underside` (back) named after their nodes (C4).
**Trims.** `EntryLevelWalls`: `BuildingTrimLine` (output 1) at `EntryFloorHeight` → `orientalongcurve` →
`sweep` of `FancyCurves1` (`CurveStyle 5` Mid Flr Trim, `TrimHeight 0.388`) → `Trim` → `UpperTrimOut`;
`MidFloorWalls/transform1` re-uses it at `MidFloorHeight` (`object_merge7`). The old ApartmentRow mid-trim chain
(`MidFloorWalls/FancyCurves2 … MF_Trim`, `transform2` → missing `FancyCurves1`) is still present and dead.
**Windows.** Same WindowsCreateCopies → collapse → WindowGenerator pattern. Front: bay module and plain module split
(`CreateFrontWindowPlanes/delete4|delete1 BayGroup` → `WindowsCreateCopies1|2`); top floor bay gets `WindowGenerator3`
(`WindowShape2`, `NumberOfWindowSides 3`, `BayWallOpeningWidth = width + WinWallSides*0.2`). Many instances now copy
their sizing from a "master" instance on another floor (C7 across subnets): `TopFloorWalls/WindowsCreateCopies1` ←
`../../EntryLevelWalls/WindowsCreateCopies1/*`, `WindowsCreateCopies4` ← `MidFloorWalls/CreateFrontWindowPlanes/
WindowsCreateCopies1/*`, `MidFloorWalls/WindowGenerator1|2 CasingDepth = ch("../CreateSideWindowPlanes/
WindowsCreateCopies2/win_wall_open_z")`. Window colours (`CasementColor`, `FrameColor`, `GlassColor`,
`WindowTrimColor`) are relayed to every WindowGenerator. Mid floors iterate per piece (`foreach_Windows`), fixing
ApartmentRow's point-0 sizing on the front; the side instance still reads `point("../WindowSidePoints", 0, …)`.
**Door, stoop, lamps.** As ApartmentRow (shared copies), door on `DoorWalls` (prim 1 of the front, i.e. beside the
bay). `CeateSteps` adds a top piece; railing height still `BldCornerSize − 0.3`.
**CleanUp (new, candidate J pattern "zone consolidation pass").** `delete1 "@name=*Walls @name=UpperPeakWalls"` →
`Walls`; `delete3 "@name=UpperPeakTrim @name=WindowTrimLower @name=WindowTrimSides @name=WindowTrimTop_01
@name=Trim"` → `Trim`; the rest passes through. Note `*Walls` also catches WindowsCreateCopies' `WindowWalls` (good)
but not WindowGenerator's singular `WindowWall`, and it folds the deliberately granular window-trim names into `Trim`.

## 3. Placement and proportions
As ApartmentRow, plus typed: bay end strips 1 m, bay depth `BayWallDepth` 3 but gable projection 4, plinth −3,
roof thickness 0.2, quoins 0.1, corner knives 4, trim `TrimHeight 0.388`, top-wall inset `0.705` / depth −0.2
(`TopWalls/polyextrude1/2`). The bay side is chosen by a typed switch, not a parm or seed.

## 4. Hand-edit / fragility findings
Checker REVIEW 38 judged: R1 `scale 0` items — false positive (collapse idiom); R1 `CeateSteps` stair values,
`EntryLevelWalls/transform2 ty −0.1`, `LowerFloor_ModBase/transform1 ty −3`, `CeateSteps/transform16 sx 0.6` — real,
minor (typed); R1 `Top_ModBase/transform2 sx 0` — false positive (ridge collapse); R7 `BayGroup basegroup 0` and
`DoorWalls group1 1` ×4 floors — **acceptable but a design limit** (bay = first module after an X sort; front is
exactly two segments); R5 unlocked `DoorsCreateCopies1` — real (shared with ApartmentRow).
Traps by reading:
- **T1 fused literal:** `MidFloorWalls/CreateSideWindowPlanes/WindowsCreateCopies2` and `WindowsCreateCopies3`
  `win_wall_open_z = ch("../../../../../win_wall_open_z")5` — text after the closing parenthesis.
- **T3:** `ProcessCorners/knife4` (missing `UpperWalls`, shared), `DoorsCreateCopies1` `MD_WindowsCreateCopies1`
  refs (shared), `MidFloorWalls/transform2` → `FancyCurves1` (dead), `FootprintRoundCorner/object_merge2 ""` (dead).
- **Group drift:** `CreateSideWindowPlanes/delete7/9` select `"EntryLevelEndWalls MidFloorEveryOtherBay"` on the
  mid floor, where the end group is `MidFloorEndWalls` — the end-wall exclusion is a no-op (inferred).
- **Dead parms with visible UI:** `RoofStyle`, `AddCornice`, `AddCorniceFacade`, `CorniceColor` (0 readers — the
  roof subnets they drove were removed), `CasingDepth2` (0 readers), plus the ApartmentRow set (`LightmapsOn`,
  `vis_uv`, `bld_mod_size`, door style/handle/colour relays). Every casing block's hidewhen reads `WindowShape`, a
  parm that **no longer exists** here (ground-floor shape menu removed), so the hidewhen is meaningless.
- Constant switches: per-floor bay side `switch1 = 1`, `switchAddMezzanine 0`, pack, attach-point option 3.

## 5. Interface
ApartmentRow's interface minus `BuildingShape`, mezzanine block, ground-floor `WindowShape`, mezzanine window
block; plus `BayWallDepth`, `TrimColor01`, `CasementColor`, `FrameColor`, `GlassColor`, `WindowTrimColor`,
`CornerTrimColor`. Label text and help unchanged from ApartmentRow ("brownstone"). Missing controls: bay side, bay
count/width, gable projection, roof pitch independent of `PeakHeight`, roof overhang, porch, siding/shingle bands.

## 6. Limits of the design as built
- Same rectangle-only, axis-aligned, all-four-sides-built limits as ApartmentRow; no row/party-wall mode (yet
  Victorian row houses are the common urban case).
- The front is always exactly two modules: one canted bay + one door bay; width changes stretch them rather than
  adding bays. No turret, porch, veranda, dormer, bracketed eave or decorative gable trim.
- One gable form (front-facing, ridge along Z); no cross-gable, hip or mansard.
- Bay projection (`BayWallDepth`) and gable projection (typed 4) are independent, so they misalign unless
  `BayWallDepth` = 4 (inferred from the two values).

## 7. Cross-tool contract
**(a) Nested:** `AB::GroupWalls::2.0` ×16 (locked, no parms); `AB::WindowsCreateCopies::2.0` ×11 (locked; sizing
typed, relayed from root, or referenced from a master instance on another floor; `AddInsetWindows off` on
`EntryLevelWalls/WindowsCreateCopies3`, `MidFloorWalls/CreateSideWindowPlanes/WindowsCreateCopies3`,
`TopFloorWalls/WindowsCreateCopies3`); `AB::WindowGenerator::3.1` ×7 (locked; `WindowWidth/Height` from
`point(width/height)`, `WindowShape4|2`, casing/frame parms, `ExteriorTrimWidth 0.25`, `TopTrimDetailDepth 0.1`, four
colours); `AB::FancyCurves::2.0` ×2 (`EntryLevelWalls/FancyCurves1` live, `MidFloorWalls/FancyCurves2` dead, both
`CurveStyle 5`); `AB::DoorsCreateCopies::1.0` ×1 **unlocked** (library 1.2) containing `AB::DoorGenerator::4.0` ×1
(`RS_DoorStyle "3"`, sizes from `point()`); `AB::BuildingLightGenerator::2.0` ×1 (defaults; library 2.1). No
StairwayTops, RoofVent or Skylight (flat roof removed).
**(b) Consumed by name:** `@name=WindowWalls`, `@name=WindowPlanes`, `@name=WinPlaneGeo` (WindowsCreateCopies);
CleanUp `@name=*Walls`, `UpperPeakWalls`, `UpperPeakTrim`, `WindowTrimLower`, `WindowTrimSides`,
`WindowTrimTop_01` (WindowGenerator 3.1), `Trim`; `@name=BuildingTop` / `@name=WindowWall` colour nodes inherited
from ApartmentRow (`TopFloorWalls`); groups `x1 x2 z1 z2 y1 y2`, `BayGroup`, `DoorWalls`, `*EveryOtherBay`,
`*EndWalls`, `LeftRoof RightRoof`, `TopCorners1`, `Lower*`, `Cd_*` wrangle groups, door attach groups.
**(c) Emitted:** `Walls`, `Trim`, `Roof`, `RoofTrim`, `Underside`, `Corners`, `WindowsMiddleFloors`, `WindowPlanes`
(DoorsCreateCopies copy), `FrontFence`, plus WindowGenerator names not folded by CleanUp (`WindowGlass`,
`WindowFrame`, `WinCasement`, `WindowPlane`, `WindowWall`, `WindowSill`, `Mullions`, `WindowTrim`, …), DoorGenerator
Residential names, BuildingLight 2.0 names. Zone-standard issues: `WindowPlanes`/`WindowPlane`/`WindowsMiddleFloors`
beside `WindowGlass` (synonyms), `WinCasement`, `WindowWall`, `RoofTrim`/`Underside` (non-canonical), `FrontFence`
(→ Railing). **Unnamed sources (inferred):** `CeateSteps` stoop/steps (no name stamp), as in ApartmentRow — the
likely bulk of the 55.
**(d) Rename impact:** CleanUp depends on WindowGenerator's trim names; renaming them (or making `WindowWall` plural
upstream) changes what lands in `Trim`/`Walls`. Same WindowsCreateCopies dependencies as ApartmentRow.

## 8. Lessons
1. ApartmentRow and VictorianHouses should become one tool (or one core + style layers): 9 subnets are identical,
   and the shared defects (unlocked DoorsCreateCopies 1.0, missing-node knife, typed door height, unnamed stoop)
   need one fix.
2. Keep and generalise `CleanUp`: one normalising pass mapping every incoming name to the standard vocabulary — but
   driven by a table, and without collapsing the deliberately granular window trims.
3. The canted bay (clip ends, move the middle) and ridge collapse (scale a bounding point group to 0) are good,
   reusable idioms; expose bay side, bay depth = gable projection, and bay count.
4. Cross-floor "master instance" references cut parm duplication but hide coupling; prefer root parms per floor type.
5. Delete the dead UI (roof style, cornice, casing depth) and repoint hidewhens to parms that exist.
