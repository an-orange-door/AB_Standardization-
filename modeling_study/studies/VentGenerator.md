# Study: AB::VentGenerator::2.0

Source `Sops/Parts/AB.VentGenerator.2.0.hda`, 157 nodes, nests `AB::HardwareMaker::2.0` x1. Not nested by
other tools. Description `networks/VentGenerator.md`; check `networks/VentGenerator.check.md`: FAIL 0,
REVIEW 7 (all live), INFO 16.

## 1. What it makes
Wall/duct vent covers in three styles (`VentStyle`): **Round** (`RoundVents/Vent_RoundWithFans`: ring
frame `VentRoundWidth` 0.5 m, `VentFanAmount` 10 louvres, a back box), **Square**
(`SquareVents/subnet1`: rectangular frame `VentWidth` 1 x `VentHeight` 0.6, 10 louvres, optional corner
bolts from HardwareMaker), **Designed** (`DesignedVents/Vent_01`: a dome cap vent from a half sphere,
fixed size). Textbook C1 + C2: each style subnet → `*Out` null → root `object_merge1..3` → `switch1`
(`VentStyle`) → `output0`; inside each style, `Vent_*` subnet → `VentOut_01` → object merge → a
one-input `switch1` (`input 0`, a slot for future variants).

## 2. Interface
`VentStyle` menu (all three entries live), then two folders "Round Vents" / "Rectangular Vents" with
PascalCase parms, duplicated per style with numeric suffixes (`VentFanAmount2`, `AddFrameBevels3`,
`filletshape2`, `divisions2`). Bolt block hidden by `hidewhen { AddCornerBolts != 1 }`.
- **Dead:** `BoltHeight`, `AddWasher`, `WasherThickness`, `WasherResolution`, `BoltResolution` - the
  nested `HardwareMaker1` only receives `FinalScale`; none of these five is referenced (grep of `../Parm`).
- `divisions`/`divisions2` `disablewhen { filletshape == none }`: correct for the first folder, wrong for
  the second (should test `filletshape2`).
- The Designed style has no parms.

## 3. Order of construction
Round: `circle1` (`divs = FrameRes`, scale `VentRoundWidth`) → extrude `FrameThickness` → inset
`FrameWidth` → push back half (`-ch("../polyextrude1/dist")*0.5`) → split: ring (`delete1` → optional
D1 bevel `EdgeBev1` → `polybevel1`, `switch2 AddFrameBevels` → `uvflatten` → `VentRingOut`) and opening
face (`delete2` → `GridBaseOut`). Louvres: `grid1` **sized and placed by `bbox()/centroid()` of
`GridBaseOut`** (B1) with `rows = VentFanAmount`; optional every-other by `grouprange` + `switch1`;
**for-each piece** over the slats: `TopMovePts` (points `2 3` of each quad) pushed `tz -0.01` (the tilt)
→ `polyextrude4` (-0.005) → `foreach_end1`. Back box: `GridBaseOut` inset -0.287, extruded -0.475 →
`boolean1` union with the louvres → chamfer → `transform4` (`-polyextrude3/dist - 0.01`) → `VentFans`.
Merge ring + fans + base, `groupdelete *`, `uvlayout`, normals 22, `name`.
Square: same recipe on `grid1` (inset frame, extrude 0.1, `GridBaseOut`, louvres by for-each with
`tz -0.034`, `GridBaseOut1` placed at `bbox("../VentRingOut", D_ZMIN)+0.01`). Bolts: frame front face →
NURBS surface → `carve1` (u 0.5) → `add1` keep points only → `attribrandomize` `RotZ` (-360..360, seed
2946) and `pscale` (1-1.1, seed 4676) → `@N {0,0,1}` → for-each point: `HardwareMaker1` (`FinalScale =
VentFrameThickness*.8*BoltScale`) → `transform6 rz = point("../foreachBolts", 0, "RotZ", 0)` →
`copytopoints1` → `ConerBoltsOut` → `switchAddCornerBolts`.
Designed: half `sphere1` + rings by `circle1/2` tied to `ch("../sphere1/radx")`, `scale*0.96`, `rows*2`;
`copyxform` (`rz 90`) for the cross bars, `transform2 scale 0.98` on `copyGroup1`.

## 4. Hard-surface technique
Flat 2D frames extruded/inset (A3 without normalise), louvres as a measured grid whose quads are
individually tilted in a for-each, D1 angle-group bevels with exposed shape/size/divs, boolean union to
join louvres to the back box, nested HardwareMaker for bolts (A7).

## 5. How it stays procedural
No hand edits; louvre count, grid size and bolt placement all derive from parms or measured frames.
- **R7 `TopMovePts` basegroup `2 3`** (both styles) - acceptable: inside a for-each, each piece is a single
  Grid quad whose point order is fixed; this is the "tilt one edge of each slat" trick.
- **R7 `DesignedVents/Vent_01/polyfill1` `0`** - acceptable (fixed knife output).
- **R1 `transform2 tz -0.01` / `tz -0.034`** - real: louvre tilt is absolute, so a 0.2 m vent and a 2 m
  vent have the same tilt depth; should be a ratio of slat height. **R1 `transform1 ty 0.025`, `transform2
  scale 0.98`** (Designed) - acceptable-ish ratio / small absolute on a fixed-size variant.
- Unflagged absolutes: Round back box `inset -0.287`, `dist -0.475` (does not follow `VentRoundWidth`),
  `polyextrude2 0.1` Square frame depth, bevel `0.0005`.

## 6. Output contract
`s@name` overwritten per style at the end: Round `"VentRound_001"` (`attribcreate1`), Square
`"VentrECTANGLE_001"` (`attribcreate1`; an intermediate `"SquareVent"` by `attribcreate2` is overwritten,
and so is whatever HardwareMaker stamped on the bolts). Designed: no name. Numbered, mis-cased names are
**packing keys, not shading zones** by the zone standard; frame, louvre and bolt are not separated. `uv`
laid out, `N` vertex; `coverage`/`numnonpacked` detail attribs removed; groups deleted. Point attribs
`RotZ` and `pscale` exist only on the bolt template points (consumed by copy).

## 7. Idioms
**Measured louvre grid** (grid sized by `bbox()` of the opening null) · **for-each piece to tilt each
slat by moving points `2 3`** - candidate new pattern "per-piece local edit in a for-each" · **every-other
by `grouprange`** · **seeded `attribrandomize` → per-iteration `point()` lookup inside a for-each** for
varied bolt rotation (deterministic variation, seed typed) · **nested-HDA scale from a frame dimension**
(`FinalScale = VentFrameThickness*.8*BoltScale`) · style subnet → `*Out` → switch (C1 + C2).

## 8. Weak spots
- Five dead bolt parms; wrong `disablewhen` in folder 2; numbered/mis-cased `s@name`.
- Absolute louvre tilt and back-box sizes.
- Designed style is fixed-size with no interface.

## 9. Cross-tool contract
(a) Nested `AB::HardwareMaker::2.0` (`SquareVents/subnet1/HardwareMaker1`): drives only `FinalScale`.
(b) Consumes: node paths `../GridBaseOut`, `../GridBaseOut1`, `../VentRingOut`, `../VentFans`,
`../ConerBoltsOut`, `../VentOut_01`; groups `extrudeFront`, `EdgeBev1`, `TopMovePts`, `grouprange1`,
`copyGroup1`; point attrib `RotZ` via `point()`; `pscale` (implicitly by copytopoints). (c) Emits
`s@name` `VentRound_001` / `VentrECTANGLE_001`; no groups, no attach points.

## 10. Lessons for a new tool in Jordan's style
- Size infill grids from the measured opening (`bbox()` of a named null), then vary counts by parm.
- Use for-each-piece for per-slat edits; keep the edited point indices local to a fixed primitive.
- Forward every exposed nested-HDA parm (bolt height, washer) or do not expose it.
- Emit material zones (`VentFrame`, `VentLouvre`, `Bolt`) rather than one numbered name per style.
