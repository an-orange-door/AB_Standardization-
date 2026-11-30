# Study: AB::SingleBlockGenerator::2.0 — one city block: sidewalk, curbs, corner ramps, street props

Source `Sops/CityGen/AB.SingleBlockGenerator.2.0.hda`, 499 nodes, **397 flat at the root** plus
`CreateCurves` (49), four 9-node noise VOPs and `subnet1` (16). Description
`networks/SingleBlockGenerator.md`; check `networks/SingleBlockGenerator.check.md`: FAIL 0, REVIEW 31,
INFO 22; 9 findings dead. Pass 2, group C.

## 1. What it makes
A `BlockWidth` x `BlockLength` (100 x 100 m) city block: raised sidewalk with curbs on four sides, rounded
corners of `CurbRadius` (2 m) with a dropped corner (curb ramp — inference from the sphere-bounded soft
transform), yellow anti-slip pads (`AddPadDetails`), the building pad inside (`BuildingBlock`), and, with
`AddStreetProps`, street signs and fire hydrants along the kerb from nested `AB::StreetSignGenerator::2.0`
and `AB::FireHydrantGenerator::2.0`.

## 2. Interface
Eight parms: `MaterialStyle` (Principled/Unreal/Unity), `PackOn`, `UVLayoutOn`, `BlockLength`,
`BlockWidth`, `CurbRadius`, `AddStreetProps`, `AddPadDetails`. **`PackOn` and `UVLayoutOn` have no
reader** (the pack switch `switch5` is hard-set `input 0`). "Unity" clamps to Unreal (`switch6` two
inputs). No seed or prop-density parms.

## 3. Order of construction
Corner: `circle1` (quarter arc, `scale = CurbRadius`) → `carve1` (0.5) → `grouprange1` → `sphere1`
(radius `CurbRadius*0.5`) copied there → `group1` (points inside that sphere, bounding object) →
`softtransform1` lowers them by `ch("../transform2/ty")` (the ramp) → section stack with `transform1`
(`scale 0.2`) and `transform2` (`ty -0.2`) → `merge1` → `skin1` (A2 section stacking + skin) → `Corners`
→ `CornersOut`.
`CreateCurves`: corner copies translated by `BlockWidth - 2*circle1/scale` and `-BlockLength +
2*circle1/scale` (B1 from parms), mirrored, skinned side to side → groups `Sidewalk_01..04`,
`Curb_01..04`, `MainCorner` → `SidewalkProjectNurbsOut`.
Sidewalk/curb surfaces: object merges of `SidewalkProjectNurbsOut`, `CreateCurves/Curve_02/04/06/08`,
extrusions → `Curb`, `Sidewalk`, `SidewalkCorner`, `SidewalkCornerCurb`, `SidewalkCurb` names (stage
nulls `OutToSidewalkProcessing`, `OutToCurbProcessing`, `CurbsProccesedOut` sic, `ProcessedSidewalksOut`,
`ProcessedBuildingBlockOut`, `SidewalkFinalOut`). Pads: grids sized `CurbRadius*0.25` → `AntiSlipBase`,
`AntiSlipPads` → `AntiSlipPadsOut`. UVs in `subnet1` (`uvtransform` `s = BlockLength`).
**Street props (decorating, per side, four copies):** `CurveIn_01` → keep `Sidewalk_0N` → `carve` a
fraction (`0.4–`, `0.3199–0.6`) then `0.1–0.9` (keep clear of corners) → `resample` (10 or 20 segs) →
`grouprange` → `attribvop1..4` (flow-noise jitter on P) → `sort` by seed 13 → `KeepPts1..4` (every other
point) → per-side typed `v@orient` / `@N` (`{0,0,-1}`, `{1,0,0}`, `{1,0,1}` ...) → `merge9` → random
point attribs: `SignSwitch = int(rand($PT)*10)`, `SignSwitch2 = int(rand($PT)*10)`, `SignSwitch3 =
int(rand($PT)*3)`, `SignHeight` 2–4 (`attribrandomize1` seed 5759), `InputSwitch = int(rand($PT)*2)` →
for-each per point: `switch2` (`input = point(.., "InputSwitch")`) picks the hydrant
(`FireHydrantGenerator1` → `unreal_material2`) or the sign (`StreetSignGenerator1` with `pole_hgt =
SignHeight`, `PrimarySignGroup = SignSwitch2`, `SecondSignType2 = SignSwitch3`) → `copytopoints5` →
`StreetEdgeSignOut`.
Root: `merge8` (pads + sidewalk) → Unreal `unreal_material`/`unreal_material1` → `switch6` → `merge11`
with props (`switch4` `AddStreetProps`) → `null1` → `switch5` (pack, hard 0) → `output0`.

## 4. Technique
A2 section stack + skin for the curb/ramp corner; the block outline is four corner instances translated by
measured parm expressions; props are a **decorating pass** (carve run → resample → jitter → shuffle +
keep-every-other → orient → random type/height attributes → attribute-driven nested HDA per point). It is
SidewalkProcessor's recipe done inside the block, duplicated per side.

## 5. How it stays procedural / findings
No hand edits; layout follows the three size parms. Review classes: R1 `transform1 scale 0.2` /
`transform2 ty -0.2` — the curb section's height drop is an absolute 0.2 m (a real-world curb height:
acceptable as a standard, but not exposed); `scale 0.9999` x4 (z-fight shrink) and `sy 0` x4 (flatten) —
acceptable utility; `ty 2`, `rz 45` on pads; R7 `delete8 group 0`, `polyfill2 groups 0` — local, acceptable;
R3 `divide` sizes — inert (false positive); dead R6 keyframes on `transform30` (an animated collider) feeding
a dead `rbdbulletsolver1` (an RBD sim test with no consumer — left in a modeling tool). Not flagged, real:
props use `rand($PT)` with no seed (not re-rollable); `SignSwitch` and `SignSwitch2` are the same
expression (identical values) and `SignSwitch` is never read; per-side typed orientations assume an
axis-aligned block; `v@orient` written as a 3-vector (`{1.0, 0.0, 1.0}`), not a quaternion (inference:
copytopoints ignores it and uses `N`).

## 6. Output contract
`s@name`: **`BuildingBlock`, `Sidewalk`, `SidewalkCorner`, `SidewalkCornerCurb`, `SidewalkCurb`,
`AntiSlipBase`, `AntiSlipPads`** plus the nested props' names. Unreal: `ConcreteTriplanar_01` for the five
concrete names, `PlasticYellow_01` for `@name=AntiSlip*`, `Firehydrant_01` for the whole hydrant (one
material over all its zones). Never packed (switch hard-set). Props points' attributes deleted
(`attribdelete1` `* ^P`).

## 7. Idioms
**Quarter-arc corner instanced four times by measured offsets** · **soft-transform inside a bounding sphere
for a ramp** · **carve 0.1–0.9 to keep props off corners** · **shuffle + keep-every-other** · **random type
switch per point → nested HDA in a for-each**.

## 8. Weak spots
397-node flat root (no part subnets for most stages, C1 only partial); four duplicated per-side prop chains;
unseeded randomness; nests the *old* `StreetSignGenerator::2.0` while 3.0 (SignLibrary-based) is current.

## 9. Cross-tool contract
(a) Nested: `AB::FireHydrantGenerator::2.0` x1 (no parm overrides), `AB::StreetSignGenerator::2.0` x1
(`pole_hgt`, `PrimarySignGroup`, `SecondSignType2` from point attributes). (b) Consumes the nested tools'
output wholesale; overwrites the hydrant's `unreal_material` for all of its zones. (c) Emits the zone list
above. **Nested by:** BlocksRGB uses the AOD predecessor `AOD::BlockSingle::1.3` (same `BlockLength`,
`BlockWidth`, `AddStreetProps`, `MaterialStyle` parm names — inference: same lineage); CityGenerator and
CityGridGenerator do not nest it (nested-type lists checked).

## 10. Lessons for building in Jordan's style
- Build one side's decorating chain and run it in a for-each over sides (orientation from the side's
  tangent, not typed per side).
- Seed every random attribute from an HDA `Seed` parm; give each attribute its own offset.
- When nesting a sibling tool, track its version — the block still uses StreetSign 2.0.
- Expose real-world standards (curb height 0.2 m) as parms with the standard as default.
