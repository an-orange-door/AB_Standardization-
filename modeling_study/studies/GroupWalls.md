# Study: AB::GroupWalls::2.0

Source `Sops/BuildingHelpers/AB.GroupWalls.2.0.hda`, label "AB Group Walls". 8 nodes (7 + root), no parms, no
nested HDAs. Description `networks/GroupWalls.md` (now exists — pass-2 summaries said it did not); check
`networks/GroupWalls.check.md`: no findings.

**Nested by** (all 2.0, never with parms overridden): WindowGenerator ×9, ApartmentRow ×16, VictorianHouses ×16,
DowntownBuilding ×4, DestructionBuilding ×4, RoadSimpleGenerator ×4, CityGridGenerator ×3,
ElectronicComponentGenerator ×3, SkyscraperGenerator ×1, FuturisticBuildings ×1, HighwaySignGenerator ×1,
PlanterGenerator ×1, ResortGenerator ×1, RooftopMechanicals ×1, StairwayTops ×1 — **15 tools, 66 instances**, the
most-nested helper in the library.

## 1. What it does
Adds six primitive groups by face normal: `x1` (+X), `x2` (−X), `z1` (+Z), `z2` (−Z), `y1` (+Y), `y2` (−Y).

## 2. Construction
A straight chain of six Group SOPs, each `groupname = `opname(".")`` (C4 — the node name is the group), `grouptype
primitive`, `groupnormal on`, `dir` the axis, **`angle 0`** (spread angle), then `OUT` null. Display flag on `y2`,
not on `OUT` (harmless — output is the last node; there is no Output SOP, T2 does not apply because nothing is
switched).

## 3. Placement and proportions
Nothing measured or typed except the six axis directions.

## 4. Fragility
- **Spread angle 0** means a face is grouped only if its normal matches the axis exactly *(inferred from Group SOP
  semantics; floating tolerance unknown)*. Rotated buildings, non-orthogonal footprint edges, curved walls, sloped
  roofs and bevel faces fall into **no group**. Consumers then drop them (`DowntownBuilding ProcessCorners/delete2
  "x1 x2"`, `CreateSolidWall/delete4 "x1 x2 z1 z2"`, `RooftopMechanicals delete8`) or catch them explicitly
  (`DowntownBuilding GroupedWalls/ArcOut` = faces in no group → windows). Behaviour differs per consumer.
- "Front" = `z1` (+Z) is a convention every building relies on (DowntownBuilding door bay on `z1`), so a building
  rotated in its own space loses its entrance side.
- The checker raises nothing; there is no hand edit.

## 5. Interface
None. Nothing a consumer can set: no tolerance, no prefix, no local/world frame choice, no "nearest axis" mode.

## 6. Limits
World axes only; six fixed names; a face can be in at most one group; no grouping relative to a footprint's own
edges (front = longest street edge, etc.).

## 7. Cross-tool contract
(a) Nested: none. (b) Consumes: nothing. (c) Emits primitive groups `x1 x2 y1 y2 z1 z2`. Consumers by name: e.g.
DowntownBuilding `"x1 x2"`, `"z1 z2"`, `"x1 x2 y1 y2 z1 z2"`, `y*`, `z1`; RooftopMechanicals `"x1 x2 z1 z2"`;
Planter `y*`; ElectronicComponent `z1`, `z2`; WindowGenerator side groups (see `studies/WindowGenerator.md`).
(d) Any change of name, axis sign or spread angle changes 66 instances in 15 tools at once; a tolerance change is the
only safe improvement (strictly more faces grouped), and even that changes what `ArcOut`-style "none of the above"
branches receive.

## 8. Lessons
- Add a `SpreadAngle` parm (default 0 to stay compatible) and an optional "nearest axis" mode so rotated or
  faceted walls are classified instead of dropped.
- For buildings, classify walls relative to the **footprint** (street-facing, side, rear) rather than world axes;
  that is what "front" means architecturally.
- Keep it tiny and dependency-free — its value is that 15 tools agree on six names.
