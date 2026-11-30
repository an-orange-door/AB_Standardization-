# Study: AB::ElectronicComponentGenerator::1.0

Source `Sops/Parts/AB.ElectronicComponentGenerator.1.0.hda`, 367 nodes, nests `AB::GroupWalls::2.0` x3
and `AB::HardwareMaker::2.0` x1. Not nested by any tool in `networks/` (grep). Description
`networks/ElectronicComponentGenerator.md`; check `.check.md`: FAIL 6 (all live), REVIEW 54, INFO 2.

## 1. What it makes
Small panel hardware for equipment/console dressing, chosen by `PartChoice`: 0 Knobs (six styles,
`CreateKnobs/CreateKnob_01..06` → `Knob_0n` nulls → `switch1` by `KnobStyle`), 1 Dials (`CreateDials/
Dial_01`: gauge with glass, graphic, arrow, rivets), 2 Switches & Toggles (`CreateToggles/Toggle_01`),
3 Brackets (`CreateSmallMetalHandle`), 4 Inputs (`CreateInputs`: a jack socket), 5 PowerLights
(`CreatePowerLights`, template flag on). Root: each part subnet → `*Out` null → `switch1` → `output0`; a
**second output** `output1` via `switch2` carries a **cutter** for Inputs (`InputsCutterOut` = `CreateInputs`
output 1) and PowerLights, empty `null1` for the others.

## 2. Interface
`PartChoice` menu (all six entries wired), then per-part blocks gated by `hidewhen`. `KnobStyle` is an
integer 0-5 (not a menu). **Dead:** `DialStyle` (range 0-1, only one dial exists, no reference) and
`SwitchToggleChoice` (no reference). `ToggleScale`, `ToggleRotate`, `color` are read. "Bracket Options"
has a label and no parms. No material/UV/name toggles.

## 3. Order of construction
Knob_01: `ptube1` (rad 0.5, `radscale 0.16`, height 0.01, 44 cols) → `GroupWalls1` → **eight extrude/
inset steps on group `z1`** (the face GroupWalls labels +Z: 0.004/0.002, inset 0.04, 0.03, ...) →
`EdgeBev1` (angle group) → `polybevel3` 0.002 → `Seam1` (literal edge list) → `uvflatten1` → `divide1` →
`name = "Knob_01"` → `color2` → `transform2` **normalise to unit width** (`s = 1/$SIZEX`, `sy = sz =
ch("sx")`, back at `-$ZMIN`). Other knobs and the dial are A2 section stacks (NURBS circles copied with
typed scales/pushes, skinned) - e.g. `Dial_01/transform1..13` (scale 0.96-1.2, `tz` 0.04/-0.05/...).
Dial rivets: `HardwareMaker1` (`HardwareStyle "1"`, `FinalScale 0.18`) copied onto points
(`attribwrangle1`). Inputs: `circle1` (scale 0.01) → `MasterCurveOut` → seven stacked copies (scales 1.186,
1.4, 1.51, pushes ~-0.001) → `skin1` → rowcol UV → `convert1` → `name = "InputJack_01"`; **cutter**: the
same `MasterCurveOut` → `convert2` (channel-references `convert1`) → extruded 1 m → centred →
`name = "Cutter"` → `output1`. PowerLights: `GroupWalls1` → split `z1` keep/delete → `PowerLightEmit` /
`PowerLightBase`.

## 4. Hard-surface technique
Turned parts by A2 section stacks and by face-group extrude cascades (GroupWalls `z1` as the "front" face);
D1 angle-group bevels; mostly `uvflatten`/`uvunwrap` per part, rowcol UVs on skins. Very small absolute
dimensions (2 mm insets) before normalisation.

## 5. How it stays procedural
Mostly typed-but-procedural: no edits except one.
- **H1 `Dial_01/edit1` (.gdelta)** - real hand edit.
- **H2 `CreateKnob_03/curve1` (`curve::2.0` `.data`)** - real: a drawn profile.
- **H3 `CreateKnob_01/Seam1`, `CreateKnob_04/polybevel23`, `CreateKnob_06/polybevel20` (`p2-3`)** -
  real literal edge lists; Seam1 binds to the 44-col tube.
- **R1 (42)** - the section-stack scales are B7 ratios (fine); the pushes are absolute and many are
  dragged (`tz 0.346516951918602`, `-0.0008569695055484772`) - acceptable only because every variant is
  normalised afterwards (the absolute pushes then act as ratios of the modelled size; inference).
- **R3 `divide1..3` `size = 1 ch("sizex") ch("sizex")`** - false positive (uniform-size idiom, as
  HardwareMaker `tube1`). **R2 `CreateSmallMetalHandle/add1`** (`0.05` beside expressions) - real.
- **R7** `delete group 0` in Knob_02..06 - acceptable (fixed primitives).

## 6. Output contract
`s@name` per part, PascalCase but mixed granularity: `Knob_01`, `Knob02BackPlate`, `Knob02MetalArrow`,
`Knob02BlackPlastic`, `KnobStyle_01..04`, `SmallMetalHandle`, `Dial01Glass`, `Dial01Graphic`,
`Dial01MainPlate`, `Dial01Arrow`, `ToggleBase`, `ToggleSwitch`, `InputJack_01`, `PowerLightEmit`,
`PowerLightBase`, and `Cutter` on output 1. The dial's HardwareMaker rivets keep `Rivet_001`. Numbered and
style-numbered names are packing keys by the zone standard; `Dial01Glass`/`PowerLightEmit` are real
shading zones. `Cd` (preview), `uv`, N; knobs normalised to unit width with the back on z=0; the Inputs jack
is not normalised (real 1 cm radius - inference from `circle1 scale 0.01` and no normalise node).

## 7. Idioms
**Second output = boolean cutter derived from the same section** (`output1`, `name = "Cutter"`) -
candidate new B-pattern ("publish a cutter beside the part", the negative-space twin of B4) ·
**GroupWalls face as the extrude target** (`z1`) · **normalise-to-unit + consumer scales** (HardwareMaker
idiom) · **variant subnet → `Knob_0n` null → integer switch** (C2) · **referenced converter**.

## 8. Weak spots
- Dead `DialStyle`/`SwitchToggleChoice`; integer `KnobStyle`; PowerLights templated.
- Size convention differs between parts (normalised knobs vs real-size jack).
- Zone names mix part, style and material meanings.

## 9. Cross-tool contract
(a) Nested `AB::GroupWalls::2.0` x3 (no parms) and `AB::HardwareMaker::2.0` (`Dial_01/HardwareMaker1`:
`HardwareStyle "1"`, `FinalScale 0.18`). (b) Consumes from GroupWalls the groups `z1`, `z2`; internal
paths `../MasterCurveOut`, `../convert1/*`. (c) Emits the `s@name` list above and a cutter on output 1
(`s@name = "Cutter"`) for a consumer to subtract; no consumer exists in the library today.

## 10. Lessons for a new tool in Jordan's style
- When a part sits in a panel, output its cutter on a second output built from the same section.
- Pick one size convention for a parts library (normalised + one scale parm) and apply it to every variant.
- Use menus for style choice and delete parms with no variants behind them.
- Name zones by material role (`KnobPlastic`, `KnobMetal`, `DialGlass`), not by variant number.
