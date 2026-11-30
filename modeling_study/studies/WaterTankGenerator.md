# Study: AB::WaterTankGenerator::2.0

Source `Sops/BuildingProps/AB.WaterTankGenerator.2.0.hda`, label "AB Water Tanks". 379 nodes. Nested:
`AB::TowerGenerator::1.0`, `AB::HardwareMaker::2.0`, `AB::MetalExtrusionMaker::2.0`,
**`labs::measure_curvature::3.0`**. Description `networks/WaterTankGenerator.md`; check
`networks/WaterTankGenerator.check.md`: FAIL 1 (live), REVIEW 16, INFO 22.

## 1. What it makes
A New York rooftop water tank in two styles, root `switch1` by `WaterTankStyle` (C2):
`WaterTank_01` "Style One" — timber-stave tank (`MainTankRadius` 2 m, `MainTankHeight` 7 m) with conical roof
(`RoofPeakHeight` 2 m), hoops, roof hatch, ladder, outlet pipe, on a steel tower from nested
`AB::TowerGenerator` (`TowerBaseHeight` 4 m, divisions, gussets); `WaterTank_02` "Style Two" — steel tank with
banded body, reducer, top, straps (`MidTankHeight`, `scale`, optional band bolts) on four hinged angled legs
(`MainSupportAngle` 60°, `LowerPipeRadius`, `lower_pipe_height`). Each style is a flat subnet with many
`*Out` nulls (`WaterTowerBaseOut`, `RoofOut`, `WaterTankBodyOut`, `LadderOut`, `MainWaterPipeOut`;
`MainTankOut`, `MainTankBandOut`, `LowerStrapOut`, `WaterTankLegsOut`, …) re-merged by relative object merges
(C1 within a level).

## 2. Interface
`MaterialStyle` with **different tokens from the rest of the library: 0 None, 1 Principled, 2 Unreal**
(elsewhere 0 = Principled) — read only in `WaterTank_01/switch3`; Style Two always applies `material1`.
`UV_LayoutOn` (a fourth spelling of the UV toggle). Tower block mirrors TowerGenerator's parms 1:1
(`TowerBaseHeight`, `TowerTopScale`, `AddeSecondaryTower` [sic], `Gusset*`). Style-Two block hidden by
`hidewhen`. A parm named `scale` "Uniform Scale" and `lower_pipe_height` range −1..1 with default 2.

## 3. Order of construction
- **Style One:** `TowerGenerator1` (`TowerBaseSize = ch("../circle4/scale")*1.5` — tower sized from the tank
  radius) → `WaterTowerBaseOut`; tank: `circle4` (r `MainTankRadius`, 44 divs) placed at
  `bbox("../WaterTowerBaseOut", D_YMAX)` (B1, sits on the tower) → copy up `MainTankHeight` → `skin8` (body);
  roof: lip `transform35` (ty −0.1, scale 1.1) + apex `transform36` (`ty = RoofPeakHeight`, **scale 0** → cone
  tip) → `skin7` (A2); hoops: `carve10 divsv 6` isoparms of the body between v 0.1–0.9 → `polywire` 0.02
  (`WatertankBodySeams`) (B3 + "rings from isoparms"); hatch: `line1` at `bbox(RoofOut).ymax/zmax−.5` →
  **`ray1` projects it down onto the roof** (`dir = @N`) → **candidate pattern "seat a part on a surface with
  Ray SOP"**; ladder and outlet pipe as further parts; zones by `opname` attribcreates.
- **Style Two:** body bands by skins and bevels; bolts by `HardwareMaker2` copied per band (loop metadata);
  legs: `line1` sized from `bbox(MainTankBandOut).ysize − 2·bevel·.9` → hinge plate (points `"2 3"` bevelled
  0.4) with a boolean pin hole; `MetalExtrusionMaker1` (width 0.2, height 0.5, thick 0.04 typed) as the leg
  section → **leg extruded `dist 100`** → rotated `-MainSupportAngle` about `centroid(PinForCenter)` →
  **`knife1` at y=0** trims it to the ground (overshoot-and-knife, cf. AwningGenerator) → foot plate `grid1`
  sized `bbox(LegsBottom).x + 0.2` → `copy1 ncy 4, ry 90` (radial ×4) → `WaterTankLegsOut`. Root:
  `measure_curvature1` (Labs) → `material1` → curvature attrs deleted.

## 4. Hard-surface technique
Section stacks + skin (tank, roof cone with a scale-0 apex), isoparm hoops, ray-seated parts, nested steel
sections and hardware, angle-group bevels (`EdgeBev*` → round 0.02/0.01), boolean pin holes,
overshoot-and-knife legs.

## 5. How it stays procedural
- **H5 `WaterTank_02/measure_curvature1` (labs) — real and live** (Style Two output path); its attributes are
  deleted after use (unlike RooftopMechanicals) — inferred use: curvature mask for the material
  (`Metal_GalvanizedRusty_01` VOP net has `curvature` nodes).
- R7 `polybevel3 "2 3"` — acceptable (two corner points of a Line+extrude); `group1 basegroup 2` on an Add SOP
  — acceptable; `polyfill1 0` dead.
- R1 `transform36 scale 0` (cone apex), `transform10 scale 0`, `transform13 sy 0` — **false positives**
  (collapse/flatten idioms). `transform35 −0.1/1.1` — ratio + small offset, acceptable. `transform3 ry 0.064` —
  **real**: a tiny hand rotation on the ladder (inferred: nudged to align with a stave). `transform4 ty 0.04`,
  `transform5 0.6`, `transform7 1.4`, `transform8/11 ty 0.5`, `transform9 ty 1 scale 0.75` — typed hatch/ladder
  proportions (B7-ish, not scaled with `MainTankRadius`).
- R2 `add1 pt1 z 0.5, pt2 y −0.5` — typed hatch profile.

## 6. Output contract
`s@name` — Style One (all via `` `opname(".") ``): **`WatertankRoof`, `WatertankBody`, `WatertankBodySeams`,
`Ladder`, `MainWaterPipe`** (+ whatever TowerGenerator stamps); Style Two: **`MainTank`, `MainTankBand`,
`MainTankTop`, `MainReducer`, `MidStrap`, `TopStrap`, `LowerStrap`, `LowerPipe`, `Hinge`, `Pin`, `Leg`** + HardwareMaker
`HW_*`. Zone standard Group A lists `WatertankBody`, `WatertankBodySeams`, `Ladder` as SHADING — this tool is their
producer. One material for everything (`Metal_GalvanizedRusty_01`) or one `unreal_material`
`/Game/Materials/RooftopProps/WaterTanks…`. Groups deleted; `uv` from texture SOPs + optional layout.

## 7. Idioms
**Host part measured, guest placed on it (`bbox YMAX`)** · **nested tower sized from the tank radius** ·
**scale-0 apex closes a cone** · **isoparm hoops** · **ray-seat onto a curved roof** · **overshoot-and-knife
legs** · **radial copy ×4**.

## 8. Weak spots
Labs node; MaterialStyle token order differs from the library; Style Two ignores MaterialStyle; mismatched
`lower_pipe_height` range; ladder hand-rotated; leg section typed.

## 9. Cross-tool contract
(a) Nested: `TowerGenerator1` — drives `TowerBaseSize` (= tank radius × 1.5), `TowerBaseHeight`,
`TowerBaseScale ← TowerTopScale`, `AddeSecondaryTower`, `TowerSecondaryHeight`, `TowerStructureDivisions`,
`VerticalSupportWidth`, `GussetPlate*`, `GussetBevels*`; `MetalExtrusionMaker1` — `axis 2`, width/height/thick typed;
`HardwareMaker2` — defaults (bolts); `measure_curvature1` (labs). (b) Consumes `@name=Pin`, `@name=Leg` (own),
groups `patch`, `EdgeBev*`; point attribs `concavity`/`convexity` from Labs (deleted). (c) Emits the zones above;
no attach points (sits on y=0 via the tower or legs).

## 10. Lessons for a new tool in Jordan's style
- Nest the support structure as its own HDA and size it from the part it carries (`radius*1.5`).
- Close a cone or dome with a scale-0 section — no separate cap geometry.
- Seat small parts on curved surfaces with a Ray SOP instead of typed heights.
- Keep the MaterialStyle token order identical across tools (0 = Principled).
