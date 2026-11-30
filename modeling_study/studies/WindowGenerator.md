# Study: AB::WindowGenerator::3.1

Source `Sops/BuildingProps/AB.WindowGenerator.3.1.hda`, label "AB Window Generator". 1025 nodes. Nested
`AB::GroupWalls::2.0` ×9. Description `networks/WindowGenerator.md`; check
`networks/WindowGenerator.check.md`: FAIL 29 (live 4), REVIEW 42 (live ~30), INFO 74. All 25 dead FAILs are one
parked prototype; the live FAILs are 4 copies of one point list (`BottomAdjustPoints "4-7"`) in the trim subnets.

## 1. What it makes
A wall-opening window unit: casing (reveal) through the wall, frame, glass, optional exterior trim (sill, sides,
lintel), in three shapes by root `switch1` / `WindowShape` (C2): `CreateRectangularWindows` (5 layouts ×
styles), `CreateRoundTopWindows` (arched, single/double), `CreateBayWindows` (projecting 3–6-sided bay with
roof and lower detail). Defaults `WindowWidth` 0.9 × `WindowHeight` 1.5 m, `CasingDepth` 0.3 m (wall
thickness), `CasingWidth` 0.02, frame 0.08 × 0.1.
Shared base at root (C1): `CreateWindowBase` → `WindowBaseOut` (`BOX_set_window_opening` → `WIN_OPENING_MASTER`
→ `grid4` sized `bbox(WIN_OPENING_MASTER)` → `WindowPlaneMaster` → `ExtCasement` inset `CasingWidth`, front group
**`WindowPlane`**); `CreateWinPane` → `WindowPlaneOut` (the `WindowPlane` face only); `CreateCasement` →
`WindowCasingOut` (everything but `WindowPlane`, extruded `CasingDepth`, named `$OS` = `WinCasement`). Every
shape starts from `WindowPlaneOut`.

## 2. Interface
Global block (`WindowShape`, `WIN_MaterialStyle` [label "Pricipled"], `UV_layout`, `lightmaps_on`, `vis_uv`,
`use_color`, `ToolModeOn`), base/casing/frame/trim sections, per-shape sections with deep `hidewhen` chains
(e.g. `HorizMullions` hidden unless `MulliuonStyle == 0` and `WindowStyleSingle == 1` and `WindowShape == 0`), and
a folder **"Tool Options"** with `WindowSkyStyleSwitch` and `WindowCommercialCasementOn` — integer selectors
used when `ToolModeOn` is set (`switch5`/`switch6`, `switch11`/`switch12`), i.e. **an API for a parent building
tool** (inferred from the "Skyscraper" label and the `SK_` parm prefix on `SK_WinFrameDepthRect`,
`SK_HorizAdjustement_01`, `SK_WallBorder`… copied from the Skyscraper tool).
Dead (no reader, grep): `WIN_MaterialStyle`, `UV_layout`, `lightmaps_on`, `vis_uv`, **`WindowStyleSplitH`** (Double
Hung / Awning Top / Awning Bottom — a 3-entry menu that does nothing on the *default* layout `RectangularWindowType 2`),
`AwningTopOpen`, `AwningBottomOpen`. `NumberOfWindowSides` default 0 is outside its range `3!–6!` and has no
`hidewhen` (it drives `circle divs` in the bay — inferred: degenerate at default until touched). Misspellings in
names (`MullionDFoubleSided`, `MulliuonStyle`, `WindowSplitRioghtOpen`, `WidowBaseOptions`) are now API.

## 3. Order of construction
1. **Rectangular** (`CreateRectWindows/switch4` by `RectangularWindowType`; `switch5` by `WindowSkyStyleSwitch`
   in tool mode): each layout (`SingleWindow`, `SplitVertWindow`, `SpliHorizWindow`, `SpitVertTwoRight`,
   `SplitVertTwoLeft`) object-merges `WindowPlaneOut`, centres it, and **cuts frame and sashes with knives at
   `WinFrameWidthRect` offsets measured from `bbox("../IN")`** (`knife4 y = bbox(IN).ysize − WinFrameWidthRect`,
   `knife6 x = bbox(IN).xmin + WinFrameWidthRect`, split line `knife1 y = SK_HorizAdjustement_01`) → per piece
   extrude `SK_WinFrameDepthRect` → `FinalCleanUp` names **`WindowFrame`/`WindowGlass`** (attribcreates named after
   the zone, `string1 = $OS` or `` `opname(".") ``). `SingleWindow` styles: Casement, `CreateMullions` (66 nodes;
   three `GroupWalls` instances; even or edge mullions by `Horiz/VertMullions`, `MullionSize`, optional bevel,
   double-sided toggle → `Mullions`), Awning, `Jalousie` (`JalNumberOfPanes` louvres rotated `RotateOpen`).
   Opening angles (`WindowSplitLeftOpen/RioghtOpen`, `WindowGlideOpening`) rotate/slide the sash pieces.
2. **Trim** (`CreateWindowTrim/switch` by `WindowTrimStyle`): `TrimStyle_01/02` build sill, sides, lintel from the
   casing bound (`GroupWalls1` side groups), sized by `ExteriorTrimWidth/Depth`, `SillThickness`, `SillExtrusion`,
   `TopTrimDetailDepth`, `AdjustLowerTrimHeight` → names `WindowSill`, `WindowTrimLower`, `WindowTrimTop_01`,
   `WindowTrimSides`, `WindowTrimTopBase` (Style 01) / `WindowTrim` (Style 02).
3. **Round top**: arch `RoundTopRes` divs, wall border `SK_WallBorder`, optional wall/frame bevels (C3) →
   `WindowWall`, `WindowFrame`, `WindowGlass`.
4. **Bay** (169 nodes): `circle divs = NumberOfWindowSides`, `rad = BayWallOpeningWidth*0.5` → sides, lower and
   upper detail bands (`LowerDetailHeight`, `…ScaleAdjust`), roof → `WindowWall`, `WindowPlane` (Name SOP),
   `LowerDetail`, `LowerTrim`, `UpperTrim`, `UpperRoof`, `UpperRoofDetail`.
5. Per shape: colours by `@name=` (`WinCasement`, `WindowFrame`, `WindowGlass`, `WindowTrim`), `switch_AddTrim`
   (`AddExtWindowTrim`), normals, `attribdelete dtldel *`, colour on/off.

## 4. Hard-surface technique
Opening box → plane → casing inset/extrude (wall reveal); **frame-and-sash by knife lines measured from the
opening's bbox** (same technique as DoorGenerator — candidate pattern); per-piece extrude; GroupWalls side
groups for trims; louvres by copy + rotate; parm-driven bevels behind toggles.

## 5. How it stays procedural
- **Dead prototype (C5):** `CreateRectWindows/grid3` (size 0.8875 × 1.7801 at **`t = 3.22, 1.83, −15.03`** — scene
  coordinates), `polyextrude16 group p11-10-…`, **`edit1` (Edit SOP, points `123-166`)**, `group1` edge list,
  `mirror4 origin 2.7779 2.54 2.1336`, `subnet3/subnet2` edits → `WIN_OUT_01` — not referenced by `switch4/5`; all
  25 dead FAILs are here. A window modelled in a building scene and pasted in, then superseded. Delete at release.
- **Live H3 ×4 (`…/CreateWindowTrim/TrimStyle_01|02/BottomAdjustPoints basegroup "4-7"`, in both the rectangular
  and round-top copies)** — fragile rather than hand-edited: points 4–7 of a box-like sill block (the bottom
  vertices moved by `AdjustLowerTrimHeight`); stable while that block's topology is fixed. A bounding/normal point
  group would be robust. Four identical findings because the trim subnet is copied, not shared.
- R7 (live): `CreateRoundTopWindows/CreateRoundTopWindows` ×6 index picks — fragile on arch topology
  (`RoundTopRes` changes counts; inferred).
- R1 ×25 (BayWindows `transform2..21`, trim `transform*`) — offsets and ratios for bay detail bands; mostly
  typed proportions, acceptable-to-real case by case.
- Constant switches: `CreateWinPane/switch1 = 1`, `CreateRectangularWindows/switch8 = 1`, trim `input 1/0` pairs.

## 6. Output contract
`s@name` emitted: **`WinCasement`, `WindowFrame`, `WindowGlass`, `Mullions`, `WindowTrim`, `WindowSill`,
`WindowTrimLower`, `WindowTrimTop_01`, `WindowTrimSides`, `WindowTrimTopBase`, `WindowWall`, `WindowPlane`,
`LowerDetail`, `LowerTrim`, `UpperTrim`, `UpperRoof`, `UpperRoofDetail`**. Against the zone standard
(`ab-zone-name-standard`): `WinCasement` → canonical `WindowCasement`; **`WindowWall` (singular, from
`CreateRoundTopWindows` and `CreateBayWindows`) is the exact producer of the singular that Jordan ruled a mistake
(plural `WindowWalls` is canonical)**; `WindowPlane` → `WindowGlass` synonym; the `WindowTrimSides`/
`WindowTrimTop_01`/`WindowTrimLower` family is the one deliberately kept granular. `Cd` per zone; detail attribs
deleted; no materials applied (WIN_MaterialStyle dead).

## 7. Idioms
**Opening master box → plane → casing (one source for every shape)** · **knife frame-and-sash from the opening
bbox** · **zone name = attribcreate node name (`$OS`/`opname`)** · **tool-mode integer selectors for a parent
HDA** · **`SK_` parm prefix = parms inherited from the Skyscraper tool** · **GroupWalls for side groups**.

## 8. Weak spots
Dead parked prototype with scene coordinates and an Edit SOP; dead MaterialStyle/UV/lightmap/vis toggles; a dead
style menu on the default layout; out-of-range default; duplicated trim subnets with a numbered point list; three zone names
that the standard maps to other names.

## 9. Cross-tool contract
(a) Nested `AB::GroupWalls::2.0` ×9 (no parms overridden) — supplies side groups used by mullions and trims.
(b) Consumes groups `WindowPlane` (its own placeholder), `glass`, `Window0`, `extrudeFront*`, GroupWalls groups;
`@name=WinCasement|WindowFrame|WindowGlass|WindowTrim`. (c) Emits the 17 zones above. **Building tools consume
these names**: the zone standard traces `WindowWall` (singular) in ApartmentRow to `WindowGenerator*/
CreateRoundTopWindows` + `CreateBayWindows`, and `WinCasement` appears in DowntownBuilding's non-canonical list —
so renaming a zone here is a breaking change downstream. Parent tools are expected to drive it through
`ToolModeOn` + `WindowSkyStyleSwitch` / `WindowCommercialCasementOn` (inferred).

## 10. Lessons for a new tool in Jordan's style
- Build every window shape from one master opening (box → plane → casing) so building tools can size it by two
  numbers and the reveal always matches the wall.
- Cut frames and sashes with knives at offsets from the opening's bbox — the DoorGenerator technique, shared.
- Treat zone names and `SK_`/`ToolModeOn` parms as published API; rename only with the zone synonym map.
- Share the trim builder as one subnet/HDA instead of two copies with the same numbered point group.
- Remove scene-coordinate prototypes before release.
