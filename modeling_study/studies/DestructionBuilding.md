# Study (short): AB::DestructionBuilding::1.0 — out of scope (ruled broken by Jordan)

Source `Sops/Buildings/AB.DestructionBuilding.1.0.hda`, **label "AB Downtown Buildings"** (same tab label as
DowntownBuilding 3.6). 1271 nodes. Nested: `WindowsCreateCopies::2.0` ×7, `GroupWalls::2.0` ×4,
`WindowGenerator::3.1` ×4, `FancyCurves::2.0` ×3, `DoorsCreateCopies::1.2` ×1, `BuildingLightGenerator::2.1` ×1 — all
locked, latest. Check: FAIL 0, REVIEW 29 (same classes as DowntownBuilding). Description
`networks/DestructionBuilding.md`.

## What it shares with DowntownBuilding
Everything structural: the same root (`switch4 npoints("../INPUT_1") == 0` input-or-default, `/Classical` +
`/SimpleModern`, ToolMode constant switches, output 1 = roof points), the same `/CreateBldBase` and
`/BaseFromCurve` (incl. the unwired `FootprintU`/`FootprintRound` and the 5-entry `BuildingShape` over 3-input
switches), the same module → opening → WindowGenerator / DoorsCreateCopies chains, the same typed mezzanine cut
`AboveWallsDetails/knife1/2 origin y = 5.3089994659423825`, the same roof/parapet/roof-point recipe, the same
GroupRanges case-collision nulls, the same dead parms (`WinWallBaseHeight2`, `handle_side`, `RS_HandleStyle`,
`RS_DoorStyle`, `InsetDoorDepth`, `bld_mod_size`) and the same zone emitters (`Walls`, `BuildingTrim`, `TF_Cornice`,
`Corners`, `RoofPlane`, `RoofParapet`, `GF_SolidBays`, WindowGenerator / DoorsCreateCopies / BuildingLight zones).
**There is no destruction content in the network**: no fracture, Voronoi, boolean, RBD or debris node (grep of the
network); the name is the only difference of intent.

## What differs (reads as an *earlier* DowntownBuilding)
- No root window instancing (`WindowPaneProto`, `CreateWindowPoints`, `PromoteInstanceAttribs` absent) and no
  `attribwrangle6`/`PackWindowData`/`PackAbandonedWindow`/`CreateWallUV2` — i.e. none of the 2026-08 Unreal work;
  `pack1` packs by name only.
- `MaterialStyle` is **dead**: `/Classical/switch1 input = 1` (constant) always applies the `UE_MAT_*` attribcreates.
- One glass string `UE_MAT_Glass` (`@name=DoorGlass @name=WindowGlass`) instead of separate window/door glass.
- **`ProcessWalls/ProcessWalls/WindowTrim` is wired** here (`delete7` → `WindowTrim` → `merge2`), so the six window
  trim zones are renamed `WindowTrim` and receive `UE_MAT_Trim` (`@name=BuildingTrim @name=TF_Cornice @name=WindowTrim`).
  In DowntownBuilding 3.6 that node is unwired — a regression in the newer tool, or an intended change that left
  `@name=WindowTrim` in `UE_MAT_Trim` orphaned *(inferred; ask Jordan)*.
- Its trim list (`delete6`/`delete7`) has **no door names** (`DoorFrame`, `DoorFrameMetal`, `Backplate`,
  `DoorGlass`, `LightBase/Emit/Metal`, `PullBar` were added only in DowntownBuilding); here `delete6` (the
  complement) is merged straight through, so door parts are not lost.
- **Window streams are unfiltered**: GF `CreateWindowWalls` goes `foreach_end1 → attribdelete3 → merge1` with no
  `@name=WindowGlass` / `@name=WinCasement @name=WindowFrame` keep-lists, no per-window colour wrangles and no
  `switch1`. So every WindowGenerator zone (sills, trims, mullions) survives here. DowntownBuilding's keep-list +
  constant `switch1 = 1` arrived with its per-window random colour step and is what drops the trims there.
- No "Add Exterior Trim" parms (DowntownBuilding added `AddExtWindowTrim`, `AddExtWindowTrim2/3`).
- MF `WindowsCreateCopies1` is **locked** here (unlocked in DowntownBuilding); no `CreateBuildingWideUVs` subnet.
- Node spellings DowntownBuilding later corrected: `merue3`, `SeperateWalls`, `ProcessDoorWallAttatchPts`,
  `AttatchPointsSwitches`.

## Cross-tool contract (delta only)
Same consumed names as DowntownBuilding minus the door/light entries in the trim list; emits `WindowTrim`
additionally. Not nested by any extracted tool.

## Lessons
- Treat it as a frozen snapshot of DowntownBuilding before the 2026-08 Unreal pass; it is useful only as a diff
  baseline (it shows the `WindowTrim` wiring DowntownBuilding lost).
- Give it a distinct label or retire it — two HDAs labelled "AB Downtown Buildings" in one tab menu is a user trap.
- A real destruction building would be an operator *on* DowntownBuilding's output (WallDestructionSystem-style),
  not a copy of the generator.
