# FancyCurves 2.0: read of three networks (v001)

**Date:** 2026-12-02. **Asset:** `Sops/Curves/AB.FancyCurves.2.0.hda`, read headless in Houdini 22.0.368. Nothing
in the asset was changed or saved.

**Files**
- `read_fancycurves.py` → `fancycurves_read.json`: every node, non-default parameter and point in the three networks.
- `read_fancycurves_top.py` → `fancycurves_top.json`: what the asset outputs for the Column and Molding styles.
- `fancycurves_rebuild.py`: rebuilds each shape from parameters and checks it against the asset's points (exit 0).
- `fancycurves_rebuild.svg` / `.png`: asset points as dots, rebuild in red.

## 1. Defect: the Column Style menu does nothing
`CreateColumnCurves` has no Output node, so the asset reads whichever child has the display flag. That is
`CreateColumnCurve_03`, a third curve that is not on the menu. Measured: Column 01 and Column 02 give the same
output (68 points, four separate open arms, 6 units across). Columns 01 and 02 cannot be reached from the interface.
`Size` and `Uniform Scale` have no effect either, because curve 03 never reads them.
`CreateDoorTrim` has an Output node, and its two styles switch correctly.

## 2. Column 01: a lobed ring
**How it is built.** Four circles (radius 0.07, centres 0.125 from the middle) and one core circle (radius 0.115).
Points of each that fall inside the other are deleted with bounding spheres, and the leftover arcs are merged.

**As parameters.** `lobed_ring(n=4, core_r=0.115, lobe_r=0.07, lobe_d=0.125)`: the outline of a core circle joined
with n round lobes. As ratios of the core radius: lobe radius 0.61, lobe centre distance 1.09. Every asset point
lies within 0.0013 of this outline (the ring is 0.39 across).

**What is wrong in the asset**
- The output is **8 separate open pieces**, not one closed curve.
- One trimming sphere was placed by hand (centre 0.00003, 0.0025; size 0.22005 × 0.2 × 0.22168), so the four
  corners differ slightly: three core arcs have 3 points, one has 4.
- The core arcs are cleaned with a typed point list (`p17-18 p35-36 p53-54`) and a 359 degree arc. Changing the
  division count breaks it.
- The inside/outside split is dead. The pieces are grouped `piece_0`…, but the split looks for `piece0`… (no
  underscore). So `col_curve_inside` is empty, everything is tagged `col_curve_outside`, and the finer resample
  meant for the inside never runs.

## 3. Column 02: three nested plans
| Curve | Rebuilt as | Match |
|---|---|---|
| Shaft (`main_col_curve`) | square of half-side 2 with a half-round of radius 1 on each side, 16 divisions | same point set, gap 0.000001 |
| Inner base (`base1`) | four 130 degree arcs, radius 2.321, centres 1.357 from the middle, joined by short straights | point for point |
| Outer base (`base2`) | regular octagon, corner radius 4.381, turned 22 degrees | point for point |

All three are then divided by the octagon's width (8.125) so the set is 1 unit across, and scaled by `Uniform Scale`.
As ratios of the octagon width: shaft half-side 0.246, shaft lobe radius 0.123, inner base arc radius 0.286.

**What is wrong in the asset**
- The shaft curve is open and **doubles back on itself in 6 places** (81 points, 72 unique). Each arm redraws the
  corner the previous arm already drew. A sweep along it would make zero-width faces.
- The octagon is turned 22 degrees, not 22.5, so its flats are half a degree off the axes.
- The sizes (1.24, 0.4, 0.29, 3.82, 0.925, 4.68) are typed numbers with no relation to each other. Only the two
  division counts and the overall scale are controls.

## 4. Door trim, Molding Style 01: a grammar row
The profile is a half, mirrored about its centre line and closed across the back: 1.164 wide, 1.578 deep.
With X = across the face from the centre line and Y = depth, the half is this row (default values):

```
line(0.05,0) line(0,.1) line(.1,0) line(0,.1) line(.05,0) line(0,.1)
bead_on(0.122082,0.158410,180.9) bead(0.19,0.38)
line(0.1,0) line(0,0.1) bead(0.16,0.32) bead(0.16,0.32)
```

| Part of the row | Driven by |
|---|---|
| first `line` | `Center Width` |
| next five `line`s (three steps) | typed: 0.1, 0.1, 0.1, 0.05, 0.1 |
| `bead_on` (a round on a tilted flat) | `Circle 01 Scale`; tilt 38.07 degrees and sweep 180.9 degrees are typed |
| `bead` | `Circle 02 Scale` |
| two `line`s (the return) | `Return height`, `Return Length` |
| repeated `bead` | `Circle 03 Scale`, `Total Number` |

Every asset point lies within 0.0015 of the row's curve, and the overall size matches to four decimals.

- **One new element was needed:** `bead_on(dx, dy, sweep)`, a round whose flat side runs to (dx, dy) instead of along
  the face. The existing ten elements cover everything else.
- **Small flaw in the asset:** where the tilted round meets the large bead, the Join node blends the ends and leaves
  a kink of about 0.0015 (2 of 61 points).
- The row is in absolute units and its width is not normalised to 1, so it does not yet pass the grammar's own
  `verify()`. It needs dividing by 1.578 before it goes in the catalog.

## 5. What this means for the tools
- **Column plans are ring parameters.** Column 01 is `lobed_ring`; the Column 02 shaft is the same idea on a square
  (`lobed_square`). Flutes would be the same ring with the lobes cut in instead of added. Neither has been built
  as a concave version yet.
- **Nested plans are a list.** Column 02 is three plan figures with a size ratio each: the plan-first, nested-figure
  method in the Gothic notes.
- **A fix and a new version are separate jobs.** Giving `CreateColumnCurves` an Output node would make the existing
  menu work, but it changes what every scene using Column style gets (curve 03 today). That needs a new version and
  a check of the 8 tools that nest FancyCurves.

## Limits of this read
- Only default parameter values were read. Behaviour at other values is inferred from the expressions, not measured.
- Twist and the sweep that uses these plans were not read; they live outside these three networks.
- `CreateColumnCurve_03` was listed but not analysed beyond its output.
