# Study: AB::WindowsCreateCopies::2.0

Source `Sops/BuildingHelpers/AB.WindowsCreateCopies.2.0.hda`, label "AB Windows Create Copies". 87 nodes, no
nested HDAs. Description `networks/WindowsCreateCopies.md`; check `networks/WindowsCreateCopies.check.md`: FAIL 0,
REVIEW 2 (R1 `scale 0`), INFO 4. **Nested by** (all at 2.0): DowntownBuilding ×8 (one unlocked copy in
`MF_walls`), DestructionBuilding ×7, SkyscraperGenerator ×3, ApartmentRow ×8, VictorianHouses ×11 — the most
reused building helper after GroupWalls.

## 1. What it does
Despite the name it **copies no windows**. It rebuilds every input wall module (quad face) as a wall with a knifed,
optionally recessed opening, and returns two named sets: `WindowWalls` (the wall around the opening) and
`WindowPlanes` (one plane per opening). Parents turn `WindowPlanes` into points and instance WindowGenerator there
(DowntownBuilding §2). It is the opening-cutter half of the building facade pipeline.

## 2. Construction
1. `foreach_begin3` per face → `magic` (shared measuring wrangle: `f@width`, `f@height` of a 4-point quad, groups
   `square/horizontal/vertical`, spares `e 0.01`, `Up 0 1 0`, `dot_range` unused) → `OUT_COMBINED`.
2. `fuse1` → per face `attribpromote2` → collapse to centroid (`transform4 scale 0`, `fuse4`) with `N` (B4).
3. Per point (`foreach_WindowPlaneCreate`): `grid2` = `point(…,"width")` × `point(…,"height")`, `ry 180`, `-$YMIN`
   → `CreateWindowWallDivs` → `-$CEY` → `copytopoints4` (orient from `N`).
4. `CreateWindowWallDivs` (A9, knife lines from the bbox): `knife4/5` at `D_XMAX − WinWallSides` / `D_XMIN +
   WinWallSides` → `WinWallSideL`, `WinPlaneGeo`, `WinWallSideR`; `knife3/9` at `WinWallBaseHeight` →
   `WinWallBase`; `knife1/10` at `D_YMAX − AboveWindowHeight` → `WinWallTop`; regions coloured (colour classes);
   `polyextrude1 group WinPlaneGeo dist = -win_wall_open_z` (side group `WinInsetSides`) behind `switch1`
   (`AddInsetWindows`, C3). `switch2 = 1` constant (the `WinWallBase` cut is always on).
5. Split by group: `WinPlaneGeo` → `WinPlanes` → `magic1` w/h → centroid points → `grid1` sized to the opening →
   `copytopoints5` → `asign_instance_id` (`i@id`, point `colorid`, `bld_id` from iteration) → ids deleted →
   **`attribcreate1 name = WindowPlanes`** → `WindowPlanesOut`. The rest → `WinWalls` → **`CreateNameAttr1 name =
   WindowWalls`**, `uvunwrap2` → `WindowWallsOut`. `output1` (idx 0) = merge of both.

## 3. Placement and proportions
All sizes measured from the module (bbox and `magic`); jamb, sill-wall and head-wall are absolute metres
(`WinWallSides 0.5`, `WinWallBaseHeight 0.75`, `AboveWindowHeight 0.75`, recess `win_wall_open_z 0.1`). The opening
therefore shrinks with the module and goes negative for modules narrower than 2·`WinWallSides` or shorter than
base + head *(inferred; no guard)*. No randomness.

## 4. Hand-edit / fragility findings
- R1 `transform4`, `transform7` `scale 0` — false positives (collapse idiom).
- **Quad assumption**: `magic` reads points 0–3 only; a 5+-sided module (e.g. after a boolean, or an arc facet
  with extra points) is measured wrongly *(inferred)*. Horizontal faces get `width`/`height` by the up-vector test
  and produce nonsense openings.
- **The input face is discarded and rebuilt** as a fresh grid copied to its centroid: primitive groups and attributes
  on the input module (e.g. the parents' `grouprange1`, `x1…z2`, `name`) do not survive; only point attributes
  copied by `copytopoints` *(inferred)*. Parents re-derive groups afterwards.
- `switch2 = 1` constant (C3 counter); `dot_range` spare read but unused in `magic`.
- No T1, no climbing references, no missing nodes; every subnet has an Output.

## 5. Interface
5 parms, all read: `AddInsetWindows`, `win_wall_open_z` ("Window Depth"), `WinWallSides`, `WinWallBaseHeight`,
`AboveWindowHeight`. Parents drive them per floor band. Missing: opening proportion as a ratio of the module,
min-size guard, arched/round head, multiple openings per module, centring offset.

## 6. Limits
One rectangular opening per module, centred horizontally, same jambs on both sides; no paired windows, no
shopfront (full-width) opening without zero jambs; no lintel/sill geometry (left to WindowGenerator).

## 7. Cross-tool contract
(a) Nested: none. (b) Consumes: input faces (any prim; quads expected); own groups `WinPlaneGeo`, `WinWallSideL/R`,
`WinWallBase`, `WinWallTop`, `WinInsetSides`; loop metadata `iteration`.
(c) Emits `s@name` **`WindowWalls`** (walls) and **`WindowPlanes`** (openings — `WindowPlanes`/`WindowPlane` is a
synonym of `WindowGlass` in the zone standard; here it is a placeholder the parents consume and delete); point
attribs `N` and (on intermediate points) `width`, `height`; `uv` on walls; `Cd` colour classes. Parents consume
`@name=WindowPlanes` (DowntownBuilding `PrepWindowPoints/delete4`, `UpperWalls/delete4`, `MF_walls/delete6`,
`TF_top/PrepPts/delete4`) and `@name=WindowWalls` (DowntownBuilding wall list `delete1/3`, `CreateDoorWalls/delete1`).
(d) Renaming either name breaks every building that nests it: windows stop being placed and walls lose their
`Walls` rename. `WindowWalls` is also stamped by DoorsCreateCopies on door walls — the two helpers share one name.

## 8. Lessons
- Rename to what it does (`CutWindowOpenings`) and publish the opening as **points with width/height** directly —
  every parent repeats the same collapse-to-point chain on `WindowPlanes`.
- Express jamb/sill/head as ratios of the module (or clamp them) so small modules cannot invert.
- Carry input prim attributes (`name`, side groups) through the rebuild (`attribcopy` or copy-to-points attribute
  transfer) so parents need not re-derive them.
