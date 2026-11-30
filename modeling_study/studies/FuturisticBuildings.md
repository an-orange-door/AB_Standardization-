# Study: AB::FuturisticBuildings::2.2

Source `Sops/Buildings/AB.FuturisticBuildings.2.2.hda`, label "AB Futuristic Buildings". 575 nodes. Nested
`AB::ModulesCyberPunk::2.0` ×1 (locked, latest; 1017 nodes, not studied in this pass) and `AB::GroupWalls::2.0` ×1.
Not nested by any extracted tool. Description `networks/FuturisticBuildings.md`; check
`networks/FuturisticBuildings.check.md`: FAIL 9 (all dead, in `WallMod_003`), REVIEW 14, INFO 18.

## 1. What it builds — architecture
Two unrelated "futuristic" towers behind root `switch1` by `FT_BuildingStyle` (C2; objects merged from
`OutFT_Style_01/02` nulls, C1):
- **FT 01** (`/FT_Style_01`): an organic tower — a tube deformed by a noise VOP (`CreateBuildingBase/MasterNoise`,
  parms `freq`, `offset`, `amp`, `rough`, `flow`, `flowrate`, `advect`, ramp `NoiseMult`), banded into GF / MZ / MF
  floors / TF by knives and extrudes, glazed by per-face insets, with a parapet and roof. Two variants
  `CreateBuilding_01/Building_001` and `Building_002` behind **constant `switch1 = 0`** (Building_002, which adds
  `BuildingSkin` and `ExteriorSupports`, is dead). Large parts of the top network (Voronoi "creep" shapes, polywire
  lattices, `clay1`) feed nothing (checker dead-branch tags agree).
- **FT 02** (`/FT_Style_02`): a **kit-of-parts cluster** — random boxes scattered inside the footprint volume,
  their union cut by a ground knife, every wall divided into square modules and each module replaced by a
  nested `ModulesCyberPunk` panel chosen at random; roofs split by area; materials by group; packed by name.
Root also holds three unwired 21–31-node subnets `WallMod_001..003` (hand-modelled wall modules, §4).

## 2. How it is constructed (FT 02, the live, more general style)
1. **Massing by random boolean union.** `box1` (`bld_footprint_x/y/z`) grounded (`-$YMIN`) → `vdbfrompolygons1`
   (fog, voxel 10) → `scatter1` (`npts`, `seed` — promoted, good) → `attribrandomize1 pscale` (`scale_min`/
   `scale_max`, seed 3248 typed) → `copytopoints1` of a typed `box2` 20 × 20 × 20 m → `boolean1 intersect` of the
   copies with themselves (resolves overlaps — inferred) → `transform3 ty -20` (typed) → `knife1` at y 0 (cuts the
   sunk part away) → `roofs` (up normals) vs walls; walls grouped `x1 x2 z1 z2` inline and coloured.
2. **Roofs.** `measure1` area in range 100–1000 → those `polyextrude3 inset 14.4`, `polyextrude4 dist -1` (typed
   parapet); per piece `divide-SetRoofDivSize` brick 10 m (typed; `RoofModuleSize` exists as a parm but this node
   uses 10) → `NotModules` (`@area < 90`) → `roofs_final` → renamed `Roofs` → Name SOP `name2` (name from groups).
3. **Walls → modules (E1).** Per wall piece: centre (`transform4 addattrib on`) → `divide-SetWallModSize` brick =
   `WallModuleSize` → restore (`xformbyattrib`) — the **centre / process / restore** idiom also in RooftopProcessor
   → `group_if_prim_is_a_square` (a variant of the `magic` wrangle) → `group1` = `@area < 99 || @numvtx > 4`
   (non-square leftovers) → square modules collapse to centroid points (`primitive2 s 0` with `upvector @N`) →
   `WallModuleSwitch = int(rand($PT)*12)` → per point `ModulesCyberPunk2` (`MastertModuleSwitch = point(
   "../forMainWalls", 0, "WallModuleSwitch", 0)`) → `transform7 scale 10` → `copytopoints3`. Leftover (non-square)
   faces → `ExtCeilings` (inset 0.5 / extrude −0.5 per piece).
4. **Materials and output.** Module zones coloured, split by colour channel (`groupexpression1/4/5` `@Cd.r/g/b > .9`
   → `WallsMain`, `Glows`, `Details`), UV tiles offset per module by `@name=CP_WallBase_<opdigits>`
   (`uvtransform2..11`, C10), lit windows `grouprange2 WindowsLit` 1-of-4 recoloured (`Seed_Windows_Lit` spare);
   `material1` binds groups `Roofs`, `WallsMain`, `Glows`, `Details` to **local** `mats/` Principled shaders →
   `divide convex` → `pack1` by name with `createpath on` → `output0`.
A plinth/sidewalk (`bound1 → delete19 "4" → scale 1.25 → polybevel1 offset 20.8 → polyextrude1 dist
1.5686531066894531 → inset 8.8` → `SWalkIn` → `sidewalk` → `name4`) is built but **not merged** into `merge1`
(inferred dead; the extrude height is a dragged literal, T8).

**FT 01** in brief: tube → noise → `knife` bands at `FT_GF_Height`, `+FT_MZ_Height`, top `−FT_TF_Height`;
`polyextrude6 dist = FT_MF_Height*BD_NumberOfFloors, divs = BD_NumberOfFloors−1` (floors as extrude divisions, as
in SkyscraperGenerator); `GroupWalls1` → `y1` roof / `y2` base; windows = per-face `polyextrude inset 0.2` (front
`MF_/MZ_WindowGlass`) → names `WindowFrame`, `WindowGlass`, `WindowGlassLit` (1-of-4 `grouprange1`), `Parapet`,
`RoofPlane` (opname attribcreates, C4); roof `inset 2`, `dist -1`.

## 3. Placement and proportions
Measured: areas (roof classes, module squareness), centroids. Parms: storey heights (FT 01), footprint box and
module size (FT 02). Typed: 20 m box, sink 20 m, roof inset 14.4 / parapet 1, roof divide 10, area thresholds
90/99/100–1000, module scale 10, ceiling inset 0.5, FT 01 window inset 0.2. Randomness: scatter `seed` (promoted),
`attribrandomize seed 3248`, `rand($PT)` unseeded module choice, `rand(@colorid*Seed_*)` colour ramps (spares).
Ranges contradict defaults: `FT_GF_Height` 15 (range 1–10), `bld_footprint_z` 100 (range 1–10).

## 4. Fragility findings
- FAIL ×9 — all in **`/WallMod_003` (unwired)**: `edit1` Edit SOP with `.gdelta` and `group "0-599 677-704"`
  (H1/H3), four Group SOPs with literal point lists (H3), `EdgeConn` literal edge list, `stash1` (H2) — a
  hand-modelled wall module kept as history (T14). `WallMod_001/002` are their procedural siblings (Name SOPs
  `WallMod_01*`); FT 02 still references their zone strings (`delete11/8 group WallMod_01_Glass`, `groupdelete9
  "WallMod_01 WallMod_01_Glass @name=WallMod_01"`), so those branches act on names nothing emits any more *(inferred)*.
- **Module scale typed**: `transform7 scale 10` assumes ModulesCyberPunk panels are unit-size and
  `WallModuleSize = 10`; changing `WallModuleSize` divides walls differently but the panels stay 10 m (real defect).
- **Off-by-one variant pick**: `int(rand($PT)*12)` gives 0–11, ModulesCyberPunk's `MastertModuleSwitch` (range 1–13)
  feeds `switch input = MastertModuleSwitch − 1`, so 0 → −1 (clamped, inferred) and module 13 is never chosen.
- **Dead parm** `RoofModuleSize`: no expression reads it (grep of the whole network); `divide-SetRoofDivSize` uses a
  typed 10.
- REVIEW: `FT_Style_02/transform3 ty -20` (real, typed sink), `transform7 scale 10` (real, above),
  `polyfill groups 0` (acceptable), the FT 01 dead `rev sx 2 sz 2`, `transform3 sy 0.89 scale 1.1`,
  `transform5 sy 1.05` (hand-tuned sculpt values, dead).
- Constant switches: `FT_Style_01/switch1 = 0`, `CreateBuilding_01/switch1 = 0`; FT 01 `convert19` is
  **bypassed** (bypass flag in a live chain).
- No T1, no climbing references.

## 5. Interface
26 parms: style, four storey heights and `BD_NumberOfFloors` (FT 01 only), FT_01 noise folder, FT_02 folder
(`npts`, `seed`, scale range, footprint x/y/z, `WallModuleSize`, `RoofModuleSize`). The FT_ prefix is the
family namespace later copied into SkyscraperGenerator (`FT_BuildingStyle`). Missing: material style, UV/lightmap
toggles, module set choice, lit ratio, module-variant seed, plinth toggle.

## 6. Limits
FT 02 can only make **orthogonal box clusters** (all masses are copies of one axis-aligned cube); module panels are
square and one size; non-square leftovers become flat "ceilings"; no ground floor, entrances, podium or crown
logic; roof treatment by area only. FT 01 is a single sculpted form with per-face glazing, not modular.

## 7. Cross-tool contract
(a) `ModulesCyberPunk2` (`AB::ModulesCyberPunk::2.0`, locked): `MastertModuleSwitch ← point attrib
WallModuleSwitch`, `newparameter "off"`. `Building_001/GroupWalls1` (`AB::GroupWalls::2.0`): none.
(b) Consumes `@name=CP_WallBase_###` (ModulesCyberPunk zones, `uvtransform2..11`), groups `WallMod_01_Glass`,
`WallMod_01` (legacy), `y1`, `y2`, `square`, `inrange` (Measure), `patch`, colour groups; point attrib
`WallModuleSwitch`; parm `ch("../CreateBuildingBase/tube1/rad1")` across subnets.
(c) Emits (FT 02): names `Roofs`, `Walls`, `Sidewalk` (Name SOPs from groups; `Sidewalk` inferred dead), the
ModulesCyberPunk `CP_WallBase_###` names, groups `WallsMain`, `Glows`, `Details`, `ExtCeilings`, `WindowsLit`;
`shop_materialpath` to local `mats/*`; packed prims with `path`. (FT 01): `WindowFrame`, `WindowGlass`,
`WindowGlassLit` (state in name), `Parapet`, `RoofPlane`, plus `BuildingSkin`, `ExteriorSupports` in the dead
variant. No `unreal_*`. Against the standard: `Roofs` → `Roof`, `RoofPlane` → `Roof`, `WindowGlassLit` (state in
name), `CP_WallBase_###` (numbered per variant).
(d) A ModulesCyberPunk rename of `CP_WallBase_###` silently drops the per-module UV tiling; a change to its module
count or switch offset changes which panels appear.

## 8. Lessons
- Keep: random-box union for clustered massing and **module-per-face via point attribute → nested module HDA**
  (E1) — the closest thing in the library to a facade kit system.
- Drive the panel scale from `WallModuleSize` (or normalise panels to the module) and pick variants with a seeded
  `rand(@ptnum + seed)` over the real variant count.
- Remove `WallMod_001..003` and the FT 01 dead experiments, or move them to a prototype file.
- Give FT 02 a ground floor and roof-edge rule set; the cluster massing is the most architecturally varied form
  any building tool produces today.
