# Study: AB::ShippingContainers::4.0

Source `Sops/CityProps/AB.ShippingContainers.4.0.hda`, 247 nodes, no nested HDAs, not nested by other tools.
Description `networks/ShippingContainers.md`; check `networks/ShippingContainers.check.md`: FAIL 0,
REVIEW 1, INFO 30 (all object merges). The cleanest network in group B by checker count.

## 1. What it makes
A 40 ft ISO-style dry container: corrugated side, top and back walls, a frame (corner posts/rails as the
inset border of each face), front double doors, floor frame. Size from `box1` = **2.4384 x 2.62128 x
12.192 m** (8 ft x 8.6 ft x 40 ft). ISO 668 40 ft is 2.438 x 2.591 (8 ft 6 in) x 12.192 m: width and length
match; height 2.62128 m is "8.6 ft" decimal, i.e. 8 ft 6 in mis-converted (inference from the number). A
second size `box2` (2.4384 x 2.62128 x **6.81**) sits behind `switch1 input 0` (dead; 20 ft ISO is 6.058 m).
Root is flat (95 nodes in six network boxes) with three **sticky notes - "Create Pieces", "Assemble",
"Clean-Up"** (read from `hdaroot/__stickynote1..3.postitdef`, author `jorda@AOD-AW-01`) - stage labels.
Piece subnets: `ConstructSideFrame`, `ConstructTop`, `ConstructFront`, `ConstructBack`, `floor_const`,
`interior` (bypassed), `subnet1` (front split), then `CreateBase`, `CreateFrame`, `CreateEntrance`,
`CreateBottom` (clean-up/UV per material class).

## 2. Interface
One parm: `color`. No size, door, corrugation-count or material controls; the corrugation count is the
literal `cols 60` on `ConstructSideFrame/grid1`, shared by reference (`rows = ch("../../ConstructSide...")`).

## 3. Order of construction
"Create Pieces": `CONT_SIZE_OUT` (box) → `CONT_SIZE_IN` → face groups by normal named after node
(`container_base`, `sides_1`, `sides_2`, `top`, `floor`, `front`, `back`, C4) → `CONT_BASE_OUT`. Each face
is isolated and inset/pushed by one master value (`polyextrude1.inset 0.075`; every other face uses
`ch("../polyextrude1/inset")` and `-ch(...)`) → split into an infill panel (`*_BASE_OUT`) and a frame ring
(`*_FRAME_OUT_CU`). Corrugation: `ConstructSideFrame/grid1` **sized and placed by `bbox()`/`centroid()` of
`SIDE_BASE_OUT`** (B1) with 60 columns → `grouprange` every other strip (`$OS` group name) → extrude
0.005 with `scale 1 0.75 1` (trapezoid ribs) → two **bounding-box groups built from measured bounds**
(`size = bbox("../SIDE_BOUNDS_OUT", D_XSIZE)+1`, `D_YSIZE*.99`) trim the ribs' end caps → bevel 0.003 →
`side_walls`. Top/back reuse the same recipe and the same rib depth by reference
(`ch("../../ConstructSideFrame/polyextrude3/dist")`). Front (`subnet1`): front face inset, halved (`sx 0.5`
about `$XMAX`) for the door leaf, interior walls by extruding the inset face **-12.04200038909912** (back
through the box). `ConstructFront` builds door ribs and a door window (`glass`, `window_frame`) mirrored
about `centroid(...)-(bbox(...)*.5)`, but `switch1 input 0` selects the window version only (inferred
from the switch inputs: `normal1` (window branch) vs `front_doors`). "Assemble": object merges of
every `*_OUT` → `BaseOut`. "Clean-Up": `CreateBase/Frame/Entrance/Bottom` each select by group (`frame`,
`front`, `frame_base`, `side_walls back_walls`) and unwrap → `merge6` → `uvlayout1` → `normal1` (cusp 12)
→ ground (`-$YMIN`) → `color1` → `groupdelete *`.

## 4. Hard-surface technique
Face-group inset/extrude for frames; **measured grid + every-other grouprange + scaled extrude** for
corrugation (a pattern shared with VentGenerator's louvres); bounding-box groups derived from measured
bounds to trim; small uniform bevels (0.003-0.01). No literal component selections at all.

## 5. How it stays procedural
No hand edits; everything selected by named groups and measured bounds.
- **R1 `subnet1/transform1 sx 0.5`** - acceptable: halves the front face into one door leaf (a ratio).
- Unflagged: `polyextrude1` (`subnet1`) `dist -12.04200038909912` is a dragged absolute equal to the 40 ft
  interior depth - it would be wrong for the 6.81 m box; `CreateBase/box3`/`box4` (cutters with dragged
  sizes/positions) sit behind `switch1 input 0`, `switch2`, `switch3` constant 0 - parked prototypes (C5).
  `interior` subnet is bypassed.
- INFO `CreateBase/object_merge1/2` "dead" - they feed `merge7`, which feeds live `boolean2/3` only
  through constant switches; consistent with the parked cutter branch.

## 6. Output contract
**No `s@name`, all groups deleted** (`groupdelete1 *`), flat `Cd` from `color`, `uv` laid out, vertex N
(cusp 12), detail `coverage numnonpacked` removed, grounded. The internal groups `side_walls`,
`back_walls`, `frame`, `front`, `frame_base`, `window_frame`, `glass`, `front_doors`, `interior_walls`
are exactly the zone list and are thrown away; the container cannot be material-bound by zone.

## 7. Idioms
**Stage sticky notes "Create Pieces / Assemble / Clean-Up"** - Jordan's explicit three-stage layout;
candidate C-pattern (the order behind C1) · **one master inset referenced by every face** ·
**measured grid + `grouprange` alternate strips + scaled extrude = corrugation/louvres** - candidate new
A-pattern (also Vent) · **bounding-box group from measured bounds (+1 / *.99 padding)** to trim ·
**`*_OUT_CU` naming for cut-out frame rings** · object-merge assembly of `*_OUT` nulls (C1).

## 8. Weak spots
- No interface beyond colour; 20 ft variant unreachable; height mis-converted (2.62128 vs 2.5908 m).
- Zones discarded; dragged interior depth; parked cutters and bypassed `interior` in the shipping file.

## 9. Cross-tool contract
(a) Nested: none. (b) Consumes internally: node paths `../CONT_SIZE_OUT`, `../CONT_BASE_OUT`,
`../../SIDE_BASE_OUT`, `../../TOP_BASE_OUT`, `../../FRONT_DOOR_BASE_OUT`, `../../BACK_INSET_OUT`,
`../../BBOX`, `../../BaseOut`, `../../subnet1/OUT_WINDOW_BASE`; groups listed in section 6 plus
`extrudeFront`, `glass`, `front_ext`, `$OS`-named rib groups. (c) Emits only `Cd`, `uv`, `N`.

## 10. Lessons for a new tool in Jordan's style
- Lay the network out in the three labelled stages; it reads at a glance.
- Corrugation = measured grid, alternate strips, scaled extrude; drive the strip count by a parm.
- Keep the face groups to the end and stamp them as `s@name` (e.g. `ContainerWalls`, `ContainerFrame`,
  `ContainerDoors`, `ContainerFloor`).
- Use exact standard dimensions (ISO 668) and expose size as a menu (20 ft / 40 ft / 40 ft HC).
