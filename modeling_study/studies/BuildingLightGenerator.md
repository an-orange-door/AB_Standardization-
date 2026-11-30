# Study: AB::BuildingLightGenerator::2.1

Source `Sops/BuildingProps/AB.BuildingLightGenerator.2.1.hda`, label "AB Building Lights". 285 nodes, no
nested HDAs. Description `networks/BuildingLightGenerator.md`; check
`networks/BuildingLightGenerator.check.md`: **FAIL 6 (all live, one subnet)**, REVIEW 29, INFO 1.

## 1. What it makes
Wall-mounted exterior building lights in four families, root `switchLightType` by `MasterLightStyle` (C2):
`Modern` (sub-switch `MN_LightStyle` → `Style_01` / `Style_02`), `ArtDeco` (`ArtDecoLight_01`), `Classic`
(`Light_CL_001`), `Industrial` (sub-switch `IndustrialLightStyle` → `WallHanging_01` gooseneck /
`LightIndustrialMounted_001` large security flood). Each variant is a subnet → `*OUT*` null (C1 naming varies:
`Light_MN_OUT_001`, `ArtDecoLightOut_01`, `Light_CL_OUT_001`). Sizes: Modern wall plate 0.2 × 0.2 × 0.01 m,
stem 0.04 × 0.1 × 0.2, shade radius 0.5 × `radscale` 0.1; Classic `circle1` scale 0.25 m; Mounted normalised to
`IND_MountedMasterScale` 0.5 m tall (see §3).

## 2. Interface
Flat page with `label` + separator sections gated by `hidewhen` (F): `MaterialStyle` (Principled/Unreal/Unity),
`UVLayoutOn`, `MasterLightStyle`, Modern block (`MN_*` + unprefixed `StemHeight`, `StemDepth`, `radscale`,
`LightTopHeight`, `LightEmitHeight`, emit-bevel trio), `CL_LightStyle`, Industrial block, `MetalColor`,
`EmitColor`, invisible `MN_WallPlateDepth` (superseded by `MN_WallPlateDepth2`).
Menus that do nothing: **`CL_LightStyle`** (Classic `switch1` has one input, `input = 0`); **`MN_LightStyle`**
tokens `0,1,3` — "002" selects `Style_02`, a 7-node stub of typed boxes with **no `s@name`**, and "003"
(token 3) clamps to the same stub. `StemDepth` default 0.2 exceeds its own range max 0.1. ArtDeco and Classic
have no shape parms at all; `MaterialStyle` Principled branch is "no material" (switch input 0 = untouched).

## 3. Order of construction
- **Modern/Style_01:** `box1` plate (parm sizes) `-$ZMAX` to wall + `box2` stem `-$ZMIN` → name `LightBase`;
  `tube1` (50 cols) split by `delete1/2 group 1` (side vs cap) → cap `polyextrude1 dist LightEmitHeight` with
  `outputfrontseamgrp` → optional `polybevel1` on `extrudeFrontSeam` (C3 `switch_BevEmitOn`) → `LightEmit`;
  shade offset `tz = (-radscale*0.5)+.025` (ratio + absolute).
- **ArtDeco:** `sphere1` (rows 44) knifed in half; `circle1/2` take `rad`, `scale*0.96`, `divs = rows*2` from
  the sphere (**B1 by channel reference — topology matched to the sphere**); rim `polyextrude` inset −0.03,
  `polyextrude3 inset = polyextrude1/inset*1.25`; `EdgeBev1` 88–91° → bevel 0.002; `mirror1` + `copy1 rz 90`
  (A6 ×2) → the four-fold metal frame; `polyfill1` half-sphere → `LightEmit`.
- **Classic:** a 6-sided `circle1` → 11 chained `polyextrude`s on the extrude-front groups (`extrudeFront1..6`,
  side group `LightGlass` from `polyextrude8`), two with `spinetype curved` + thickness ramps (lantern
  finial). **Box-modelling by extrude chain with all literals** (cf. Antenna) but selection by generated
  group, not by number.
- **Industrial/WallHanging_01:** `add3` 7-point arm whose coords read `../Control/LightSupportElbowHeight`
  (C6 `Control` null relaying top parms) → `transform1` group `"3 4"` scale z by `ElbowScaleAdjust` →
  NURBS → `resample1` → **`sweep1` circle 0.02** (A1) = pipe. End points (grouprange ends → `delete2 "0"`,
  `delete3 "1"`) get `@N` and a circle each → section stacks (`transform3..10`, scale 7.2/3/1.2/3.63…) →
  `skin` = wall rosette and shade (A2). The bulb: **`carve1` takes the last 25% of the swept pipe**
  (`domainu2` 0.75) → flatten (`sy 0`) → scale stack 1.55/2.11/0.74/0 → `skin4` → `LightEmit` (**candidate
  pattern "grow the next part from a carved section of the previous part"**). `polywire1` 0.01 cage.
- **Industrial/LightIndustrialMounted_001:** modelled in **imperial reference units** — `grid1` 3.048 ×
  2.4384 (10 × 8 ft) at `ty 2.7432` (9 ft), pivots 3.3528 / 1.2192 (11 ft / 4 ft) — plus a **hand-drawn
  `curve1` (`curve::2.0`) whose points are stored in `savedstashgeo`/`parmpoints`** (decoded `addpts` ≈
  (±1.8288, 1.2192|3.6576, 0) = a 12 × 8 ft U), then `transform1 s = (sy, 1/$SIZEY, sy) × IND_MountedMasterScale`
  — **normalise to unit height then scale** (candidate pattern; A3's normalise applied to a whole asset).
  Lamp rotation `XFormBody rx = IND_MountedRotX` about the typed hinge pivot; `transform8 ry` about the mount.

## 4. Hard-surface technique
Angle-group bevels (`EdgeBev1..5`, 88–91° and 22–91°) with round fillets; seam groups → `uvflatten` SCP
(`Seam*`, D4) in Mounted; `texture rowcol` UVs on skins; per-variant `uvlayout` behind `UVLayoutOn` (C3);
vertex normals cusp 22/33.

## 5. How it stays procedural
- **H3 ×6 (Mounted: `polybevel5` edges `p16-3 p32-35 …`, `Seam1..5` basegroups of long edge loops) — real.**
  Hand-picked edges for bevel and UV seams; any change to `grid1`, `tube1 cols`, bevel divisions renumbers
  them. Seams should come from normal-direction groups or `groupfindpath`.
- **Checker miss — `curve1` (`curve::2.0`) with stashed hand-placed points**: a drawn curve is H1/H2-class
  (frozen user geometry) but is not flagged. Recommend adding `curve::2.0` with non-empty `savedstashgeo` to H1.
- R1 ×20 (WallHanging transforms 7.2/3/3.63/2.11, ty −0.0118/−0.1228/−0.0662 dragged floats; Mounted
  imperial pivots) — **real as a class**: section ratios are fine (B7), but the dragged `ty` values and imperial
  pivots are hand placement. `transform15 scale 0` and `transform11 sy 0` — **false positive** (collapse /
  flatten idiom).
- R7 `Modern/delete1/2 "1"` (tube cap prim) — acceptable (fixed Tube topology). WallHanging
  `transform1 "3 4"`, `delete2 "0"`, `delete3 "1"` — **acceptable**: Add-SOP point order / two kept ends.
  `polyfill1/2 groups 0` — acceptable.
- R2 `add3 pt6 y −0.1`, R3 `divide1 size 1/ch/ch` — mild.

## 6. Output contract
`s@name`: **`LightMetal`, `LightEmit`, `LightBase`** (Modern/ArtDeco/Classic), **`LightMount`, `LightCover`,
`LightMainPipe`** (WallHanging), **`LightBody`, `LightBodySupport`, `LightMainSupport`, `LightRotatorsX`**
(Mounted). `LightEmit` is shared across all variants (good — one emissive zone). `unreal_material` paths differ
by variant (`/Game/Materials/Emits/Emit_VertexColors`, `/Game/Materials/Metals/MetalOld_001`,
`/Script/Engine.MaterialInstanceConstant'/Game/Material/Signage/MAT_Signs_Metal_Galv…'`,
`/Game/Material/Props/MAT_BuildingLights_01`) — two different folder roots (`Materials` vs `Material`).
`Cd` from `MetalColor`/`EmitColor` by `@name=` group. Groups deleted; detail attribs deleted.

## 7. Idioms
**Child primitives copy `rad`/`divs` from a parent sphere** · **sweep then carve the end to grow the next part**
· **section stack + skin for rosettes/shades** · **Control null relays parms into an Add SOP** ·
**normalise to unit height × scale parm** · **emit zone from an extrude's front/side group**.

## 8. Weak spots
Two dead/misleading menus; `Style_02` stub with no names; hand-picked edges ×6; drawn curve; imperial
hard-coded pivots; `StemDepth` default outside range; inconsistent Unreal paths.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes its own names in Color/unreal groups: `@name=LightEmit`, `@name=LightMetal`,
`"@name=LightBase @name=LightMetal"`, `"@name=LightCover @name=LightMainPipe @name=LightMount"`, `"@name=LightBody
@name=LightBodySupport @name=LightMainSupport @name=LightRotatorsX"`; groups `LightGlass`, `extrudeFront1..6`,
`extrudeFrontSeam`, `extrudeSide`, `DelGroup` (`@class == 0` on connectivity), `Seam*`, `EdgeBev*`.
(c) Emits the 11 `s@name` values above, `unreal_material`, `Cd`. No attach points; the wall plane is z=0
(`-$ZMAX`/`-$ZMIN` moves, inferred: consumer places at the wall without an attach point).

## 10. Lessons for a new tool in Jordan's style
- Match child topology to the parent by channel reference (`divs = rows*2`) — no hand alignment.
- Build a lamp from its arm: carve the swept pipe's end and skin a section stack from it.
- Model a reference at any size, then normalise (`1/$SIZEY`) and scale by one parm.
- Never select seam/bevel edges by number, and never ship a drawn Curve SOP; derive seams by normal groups.
- Every style menu entry must reach a finished, named variant.
