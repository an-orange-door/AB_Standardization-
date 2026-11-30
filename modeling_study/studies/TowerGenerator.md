# Study: AB::TowerGenerator::1.0

Source `Sops/CityProps/AB.TowerGenerator.1.0.hda`, 143 nodes, root network of 118 nodes laid out flat in
three network boxes (no part subnets), nests `AB::MetalExtrusionMaker::2.0` x2. Not nested by other
tools. Description `networks/TowerGenerator.md`; check `networks/TowerGenerator.check.md`: FAIL 0,
REVIEW 7 (live 6), INFO 6.

## 1. What it makes
A tapered lattice tower (water-tank / platform tower type, inferred from the open top frame): a square
base `TowerBaseSize` 4 m tapering to `TowerBaseScale` 0.6 at `TowerBaseHeight` 8 m, an optional straight
secondary section (`TowerSecondaryHeight` 4 m), L-angle corner legs, X-bracing with a gusset plate at
each crossing, and a top frame of I-beams. Parts are separated by nulls inside one network:
`BaseTowerOut` (guide frustum), `InteriorStructureOut` (bracing + gussets), `MainVerticalSupports` (legs),
`TopStructureOut` (top beams), recombined by relative `object_merge1/2/4` → `merge9` → `null1` →
`switch2` → `output0`.

## 2. Interface
PascalCase parms (newer style) with one typo (`AddeSecondaryTower`), a gusset block, and a bevel menu
`GussetBevelsShape` (none/solid/crease/chamfer/round) passed by `ch()`.
- **Dead:** `radius` "Wire Radius" and `div` "Divisions" - `polywire1` uses literal `radius 0.02`,
  `div 8`. `GussetBevelsDivisions` has `disablewhen { filletshape == none }` - a parm that does not
  exist here (copied from ElectricBox), so the disable never fires.
- No template block (no UV/colour/material/name toggles).

## 3. Order of construction
Guide: `add1` (unit square, points typed 0/1 - a unit primitive, fine) → `transform9` (`scale =
TowerBaseSize`) → NURBS curve → `transform1` (`ty = TowerBaseHeight`, `scale = TowerBaseScale` about
centroid) → optional third ring (`transform4`, `switch1`) → `skin1` → ground/centre → `BaseTowerOut`.
Bracing: `BaseTowerIn1` → `convert2` (`divv = TowerStructureDivisions-1`, i.e. bays) → **for-each piece**
over the frustum faces: each face shrunk (`transform3 sx 0.98`) → NURBS curve → a 0.95 copy and a 0.04
copy skinned → `carve4` (v 0.25-0.75) → `delete6` (prim 0) → `polywire1` (the X diagonals); face centre
by `transform7 scale 0` → `fuse4` → `attribvop1` (copies P into N-like vector, inferred from the VOP) →
`v@up` → `copytopoints2` a gusset plate (`grid2` → corner `polybevel1` → `polyextrude12` depth →
`EdgeBev1` 88-91° → `polybevel2`); `attribwrangle2` stamps `i@id = detail(1,"iteration")`. After the loop
`attribwrangle3` colours by `chramp('Structure_Color', rand(@id*chi("Seed_RampColor")))`.
Legs: `carve1` (`onlybreakpoints` on u - the frustum's corner edges) → knives into quadrants →
`polyextrude5..8` with `xformfront` **translate** of `VerticalSupportWidth` along X and Z (edges extruded
sideways into an L-angle; mirrored partners use `-ch("../polyextrude7/translatex")`) → thickness 0.02 →
mirror. Top frame: `MetalExtrusionMaker1` (`width = polyextrude7/translatex`, `height = x2`, `thick =
x0.2`) placed by `bbox("../TopBoundPlane", D_XMIN)-0.04`, `D_YMAX`, `D_ZMAX)+.1` and extruded
`bbox(..., D_ZSIZE)+.2`, mirrored → `TopIbeamsOut1`; `MetalExtrusionMaker2` (`axis 2`, all dims
`MetalExtrusionMaker1/* x 0.6`) placed on `bbox("../TopIbeamsOut1")` and extruded its `D_XSIZE`.

## 4. Hard-surface technique
A guide surface (skinned frustum) from which every member is derived: corner edges by `carve
onlybreakpoints`, bays by `convert divv`, braces by shrinking each face and wiring its diagonals - a
**candidate new pattern "guide hull → derive members from its faces/edges"** (the lattice equivalent
of A1). L-angles by **extruding a curve sideways** (`polyextrude` translate on an open curve) - a
candidate A-variant. I-beams via nested MetalExtrusionMaker (A7). D1 bevels on gussets.

## 5. How it stays procedural
No hand edits; dimensions chain from parms and measured bounds.
- **R1 `transform7 scale 0`** - false positive (B4 collapse to face centre).
- **R1 `transform3 sx 0.98`, `transform6 sx 1.02`, `transform8 0.95`, `transform5 0.04`** - typed
  ratios (B7), acceptable; the 0.98/1.02 pair is a deliberate shrink-then-restore so braces sit inside
  the legs (inferred).
- **R7 `delete6` group `0`** - acceptable (fixed carve output).
- **R7 `polyfill1` "dead"** and INFO `object_merge3` "dead" - **checker false positives on deadness**:
  that chain ends in `TopBoundPlane`, which is read by `bbox()` in `transform11` and `polyextrude2`.
- Unflagged absolutes: `polywire radius 0.02` (overrides the dead `radius` parm), `polyextrude10 0.02`,
  beam offsets `-0.04`, `+.1`, `+.2`, `polybevel3 0.001`.
- `switch3` and `switch2` are hard-set to `0` - the leg bevel (`polybevel3`) and the material
  (`material1`, `../matnet1/Metal_GalvanizedRusty_01`) never apply.

## 6. Output contract
`s@name` stamped by `attribcreate`: `"GussetPlate"` (`attribcreate1` on plates **and** `attribcreate2` on
the polywire braces - the braces are mis-zoned), `"MainVerticalSupports"` (`attribcreate3`),
`"UpperStructure"` (`attribcreate4`). Prim/point `Cd` per bracing piece from a ramp (vertex Cd after
`attribpromote1`); flat grey `Cd` on legs and top. `uv` by `uvunwrap` per part; vertex N. Groups deleted
(`groupdelete *`). No material in the live branch. Not grounded at the end (the guide is grounded early).

## 7. Idioms
**Guide hull, members derived** · **for-each piece with `detail(1,"iteration")` → `i@id` → ramp colour**
(an ID/preview idiom) · **ratio chain through a nested HDA's parms** (`MetalExtrusionMaker2.* =
MetalExtrusionMaker1.* x 0.6`) · **bbox placement against a measured plane null** (B1) · **mirror pairs
by negated parm reference** · `*Out` nulls inside a flat network (C1 without subnets).

## 8. Weak spots
- Dead `radius`/`div`; broken `disablewhen`; constant-0 switches hiding a material and a bevel.
- Braces named `GussetPlate`; absolute offsets around the top frame.
- Flat 118-node root (C1 contradiction again: nulls but no subnets).

## 9. Cross-tool contract
(a) Nested `AB::MetalExtrusionMaker::2.0` x2: drives `width`, `height`, `thick` (both), `axis = "2"`
(`MetalExtrusionMaker2`); `ext_type` left at default 0 = I Beam. (b) Consumes: node paths
`../BaseTowerOut`, `../TopBoundPlane`, `../TopIbeamsOut1`, `../polyextrude7/translatex`; group `Top*`,
`EdgeBev*`; detail `iteration` from the for-each metadata. (c) Emits `s@name` `GussetPlate`,
`MainVerticalSupports`, `UpperStructure`; `i@id` removed (`attribdelete1 ptdel id`); `Cd`; `uv`.

## 10. Lessons for a new tool in Jordan's style
- Build a guide hull from parms, then derive every structural member from its faces and edges.
- Size nested profile HDAs from one driver parm and express the secondary members as ratios of the first.
- Wire every exposed parm (here `radius`, `div`) or delete it; copy `disablewhen` conditions with care.
- Remove constant-0 switches before release, or expose them as toggles.
