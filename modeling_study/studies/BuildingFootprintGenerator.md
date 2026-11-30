# Study: AB::BuildingFootprintGenerator::1.0 — state mid-rewrite (parked)

Source `Sops/Buildings/AB.BuildingFootprintGenerator.1.0.hda`, label "BuildingFootprintGenerator". 189 nodes.
No nested HDAs. **Nested by**: SkyscraperGenerator ×1 (`Skyscraper_01/CreateFootprint/buildingfootprintgenerator`,
unwired, `BuildingDepth 91.7`, `BldCornerSize 10`). Description `networks/BuildingFootprintGenerator.md`; check
`networks/BuildingFootprintGenerator.check.md`: FAIL 0, REVIEW 2 (R7), INFO 9. Footprint work is **parked** with
rollback tag `pre-footprint-rewrite` (memory `ab-building-footprints.md`); this records what the file holds today.

## 1. What it is
A standalone extraction of DowntownBuilding's `/CreateBldBase` footprint subnets (`FootprintSquare`, `FootprinL`,
`FootprintRoundCorner` — same node names, same Add-SOP chains, `BuildingTrimLineOut` misspelt `BuidlingTrimLineOut`)
**plus** a new two-wrangle replacement at the root. The two halves coexist and feed different outputs.

## 2. Construction — two generations side by side
**Legacy half (Jordan's, copied from DowntownBuilding).** `FootprintSquare` / `FootprinL` / `FootprintRoundCorner`
build corner L-pieces (`BldCornerSize`) and wall runs resampled at **`ModuleWidth`** (here a float, default 10;
DowntownBuilding calls it `BaseModSize`, integer 5), colour-classed red/yellow and grouped by node name
(`Corner_01..`, `WallLeft/Front/Right/Back`, `WallRight_01/02`, `WallFront_01/02`), centred. Root `switch1`
(`BuildingShape`, 3 entries = 3 inputs — fixed relative to DowntownBuilding's 5-entry menu) and
`switch_ToolModeOn` (constant `switch3 = 0` → Rectangular in tool mode) → `CreateNUp` (`@N = {0,1,0}`) →
**`BLD_FOOTPRINT_IN` null (display flag) — which no output reads**. The trim-line chain (`switch4`,
`switch_ToolModeOn1`, `CreateNUp1`) → `BuidlingTrimLineOut` → **`output1`**.

**New half (2026-08, assistant-built — comments cite parity tests, an adversarial review and Jordan's rulings
dated 2026-08-15; excluded from the grammar as assistant work).** `FootprintOutline` (detail wrangle, **no input**):
writes one closed polygon per `BuildingShape` — Rectangular W × D, L with a W/2 × D/2 notch, Rounded = rectangle with
per-point `corner_style = 2`, `corner_radius = W*RoundCornerRatio` on one corner — plus `corner_style` /
`corner_radius` point attributes (−1/0 = inherit). `FootprintClassify` (detail wrangle): validates (one prim,
closed, planar on y = 0, no duplicates, no self-intersection — `error()`s), enforces **negative shoelace winding
(counter-clockwise seen from above)**, normalises the start vertex to the bbox minimum, classifies each vertex
convex / collinear / reflex, clamps corner extents so a wall always survives (`warning()`), and emits alternating
**`Corner_NN` polylines (3-point right angle, 2-point chamfer, or a true circular fillet of `CornerDivs`) and
`Wall_NN` 2-point polylines**, each with `s@name`, a same-named group, `corner_index/angle/convex/style` or
`wall_index/wall_length`, `element` = corner|wall; legacy aliases `WallFront/Back/Left/Right` by outward normal
(+Z = front) when `LegacyNames` and the outline has 4 corners; detail `footprint_corners`, `footprint_walls`,
`footprint_area` (emitted), `outline_area` (input) → **`output0`**.

## 3. Placement and proportions
All from parms: `BuildingWidth/Depth` (floats, range 4–100), `BldCornerSize`, `RoundCornerRatio` (new; the legacy
Rounded arc is a hidden 0.4 × width ratio, as in DowntownBuilding `circle1 rad = bbox(D_XSIZE)*0.4`), `CornerStyle`,
`CornerDivs`. Centred on the origin. No randomness.

## 4. State and fragility (what is unfinished)
- **Output 0 has no module division**: `ModuleWidth` is read only by the legacy resamples, which feed the dead-end
  `BLD_FOOTPRINT_IN`. The new `Wall_NN` are single 2-point segments, so a consumer expecting DowntownBuilding-style
  module points gets one module per wall. (Whether module division moves downstream is the open design question —
  the new wrangle's header says "structure is computed downstream".)
- **The two outputs come from different generations**: output 0 = new outline/classification; output 1 = legacy
  trim line. They agree only while the legacy and new shapes agree (the L notch and rounded radius were "derived by
  measuring the shipping tool" per the comments).
- **No input**: `FootprintOutline` takes no geometry, so an arbitrary user/city outline cannot yet be classified
  through the HDA, although `FootprintClassify` is written for "any vertex count".
- `ToolModeOn` and `ModuleWidth` affect only the legacy branch (effectively dead for output 0).
- R7 `FootprintRoundCorner/delete1 "1"`, `delete3 "0"` — acceptable (Add-SOP topology is fixed); they sit on the
  live output-1 path. Checker dead-tags on `SquareFootprintIn`, `LFootprintIn`, `RoundedFootprintIn` are correct for
  output 0 but those nodes still cook for the display flag.
- Naming changed in the new half: `Corner_NN` / `Wall_NN` (zero-padded, numbered from the bbox-minimum corner) vs
  legacy `Corner_01..` / `WallLeft..`; legacy aliases are only emitted for 4-corner outlines.

## 5. Interface
10 parms: `BuildingShape` (3, append-only warning in the VEX), `ToolModeOn`, `BuildingWidth`, `BuildingDepth`,
`BldCornerSize`, `CornerStyle` (Right Angle / Chamfer / Fillet, with help text), `RoundCornerRatio`, `CornerDivs`,
`LegacyNames` (deprecated aid), `ModuleWidth`. The help texts and labels are the assistant-era style.

## 6. Limits (as built)
Three shapes from parms; no U, courtyard, polygonal or curved plans; no input outline; no module division on the
live output; no notion of street side other than +Z = front.

## 7. Cross-tool contract
(a) Nested: none. (b) Consumes: nothing on input; reads own parms via `chi/chf("../Parm")` from the wrangles.
(c) Emits on output 0: polyline prims named `Corner_NN`, `Wall_NN` (+ groups of the same names, + `WallFront/Back/
Left/Right` groups and `s@compass` when legacy), prim attribs `element`, `corner_*`, `wall_*`, detail `footprint_*`,
`outline_area`; output 1: closed NURBS trim outline with `N` up. (d) DowntownBuilding and SkyscraperGenerator do
**not** consume it (Skyscraper's instance is unwired; Downtown has its own copy of the legacy subnets), so today
nothing breaks if it changes; the moment a building consumes output 0, `Corner_NN`/`Wall_NN`, `element` and the
winding convention become API.

## 8. Lessons
- The new classifier is the right contract for buildings: an ordered, validated perimeter with typed corners and
  walls, index relations (Wall_k follows Corner_k) and a documented winding. Finish it by (1) adding an input so any
  outline (city lots, curves) can be classified, (2) deciding where module division lives (here as a
  `ModuleWidth` resample per `Wall_NN`, or in the building), (3) removing the legacy subnets once DowntownBuilding
  consumes this HDA instead of its own copy.
- Until then, document that output 0 and output 1 come from different code paths.
