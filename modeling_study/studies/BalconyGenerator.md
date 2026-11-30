# Study: AB::BalconyGenerator::2.0

Source `Sops/BuildingProps/AB.BalconyGenerator.2.0.hda`, label "Balcony Generator". 187 nodes (excl. locked
nested HDAs). Nested `AB::MetalExtrusionMaker::2.0` ×1, `AB::HardwareMaker::2.0` ×1. Description
`networks/BalconyGenerator.md`; check `networks/BalconyGenerator.check.md`: FAIL 0, REVIEW 9 (all live),
INFO 9.

## 1. What it makes
A cantilevered steel balcony: two tapered I-beams (MetalExtrusion section extruded `BalconyDepth` 1.25 m)
with bolted back plates against the wall, a floor plate (`balc_flr_height` 0.1 m, bevelled), and a tubular
railing of `BannisterVerticalCopies` (3) rails `BannisterVertSep` (0.2 m) apart, radius `BannisterRadius`
0.04 m, corner fillet `BanisterCornerBevel` 0.1 m, with mount plates where rails meet the wall. `length` 3 m
is the beam spacing.
Parts: root-level beam chain → `BalconyStructureOut`; `CreateFloorPlate` → `FloorPlateOut`; `CreateBannisters`
(sub-subnets `prep_sweep_curve`, `CreateBannister`, `CreateBannisterMounts`) → `BannistersOut`;
`LowerSupportsOut` (= the structure re-merged); all merged at `merge1` → `OUT_base` (C1).

## 2. Interface
`MaterialStyle` (Principled/Unreal/Unity/MaterialX), `add_pack`, `AddLightmapUVs` + `lightmap_style`
(UE/Unity), dimensions, floor bevel (`filletshape` menu with string tokens, `flr_bev_size`, `divisions2`),
banister block, hardware block copied from HardwareMaker (`HardwareStyle`, `FinalScale`, `BoltHeight`, …),
colours. Mixed snake/Pascal (F).
Dead: `add_pack` and `add_bevels` (no reader); `FinalScale` (HardwareMaker2's `FinalScale` is a typed 0.3,
not `ch()`). `switchAddBolts input = 1`, `switch2 = 1`, `CreateBannisters/switch2 = 1` are constant switches —
bolts, UV layout and mounts are always on with no toggle.

## 3. Order of construction
1. **Beam:** `MetalExtrusionMaker1` (width 0.2, height 0.4, thick 0.02 typed; `bev_size`, `divisions` from
   banister parms) → `polyextrude1 dist -BalconyDepth` → `IBeamBase` → `BottomPts` (bounding-box point group
   placed at `bbox(IBeamBase, D_YMIN/D_ZMIN)`, B1) → `transform2 tx = length/2` → `transform1` lifts
   `BottomPts` by 0.1 → **tapered cantilever** → `EdgeBev1` (edges 61–120°, D1) → `polybevel1` 0.002 → name
   `Ibeam`.
2. **Back plate:** `bound2` of the beam → `Back1` (+Z faces) → `transform3` scale 2 × 1.5 about
   (`$CEX`,`$YMAX`,`$CEZ`) → `polyextrude2` 0.04 → name `MetalBackPlate` → `BackPlateOut`.
3. **Bolts:** `delete3` keep `extrudeBack` → `transform4` scale 0.8/0.9 → `@N = {0,0,-1}` → for-each piece →
   `copytopoints1` HardwareMaker onto the **face's own corner points** (B4 variant: a shrunk face is the
   bolt pattern).
4. `mirror1` (x, keep original) = second beam (A6 by Mirror SOP) → `transform6 -$YMAX` → `BalconyStructureOut`.
5. **Footprint:** `BalconyStructureIn` → `bound1` → `delete1` keep prim `5` → `BaseBoundsOut` (one face of
   the bounding box = the floor outline, B1).
6. **Floor:** `BaseBoundsIn2` → `transform8` scale 1.05 about `$ZMAX` (wall side fixed) → `polyextrude2`
   `balc_flr_height` → `polybevel2` (menu-driven) → `FloorPlate`.
7. **Rail path:** `BaseBoundsIn1` → scale x 0.95 → `prep_sweep_curve`: `add1` (keep points, drop prim) →
   `sort1` shift → `add2` (open polyline through the points = U path) → `-$YMIN` → `transform4` lift →
   `polybevel1` points `1 2` (round the two front corners, D2: fillet on the path before sweep).
8. **Rail tube:** `polyframe1` → convert NURBS → `copytopoints1` circle (`BannisterRadius`) → `skin1`
   (**A1 done as copy-section-to-framed-points + skin**); end caps by `copytopoints2` + `divide` →
   `BanisterBacks`; `copy1` stacks rails (`ncy` copies, `ty BannisterVertSep`). Mounts: `BanisterBacks`
   split by a bounding group at `bbox(BannisterOut, D_XMIN)` → face → scale 1.1 → `polyextrude` 0.0144869.
9. Root: centre (`-$CEX -$YMIN -$ZMAX`, wall at z=0, B6) → `uvlayout1` → `object_merge3 ../OUT_base` →
   lightmap UV copies (`uv1`/`uv2`) → `ry 180` → MaterialStyle switch.

## 4. Hard-surface technique
Nested steel section (A7) extruded, then **taper by moving a bounding-box point group** (candidate
pattern "bbox point group + transform = taper/deform"); angle-group bevel; plates from bound faces; tube
by framed-points skin; per-part `uvunwrap`/`texture sarclen` and global `uvlayout`.

## 5. How it stays procedural
No FAIL. Live REVIEW, judged:
- R7 `/delete1 group 5` — **acceptable but opaque**: prim order of a Bound SOP box is fixed; a `+Y` normal
  group would say what it means.
- R7 `prep_sweep_curve/polybevel1 "1 2"` — **fragile**: correct only because `sort1` shift and the 4-point
  bound face give a fixed order.
- R1 `transform3` 2/1.5, `transform4` 0.8/0.9, mount `transform7/8` 1.1, `CreateBannisters/transform7`
  0.95, `CreateFloorPlate/transform8` 1.05 — **acceptable** (B7 ratios about measured pivots).
- R1 `/transform1 ty 0.1` — **real**: taper amount absolute.
- **Missed by the checker (R9-class, real bug):** `prep_sweep_curve/transform4 ty =
  ch("../../../MD_metal_extrusion_maker1/height") + …` — no node `MD_metal_extrusion_maker1` exists (the
  instance is `MetalExtrusionMaker1`), so the beam-height term evaluates to 0 (inferred: renamed from an older
  `MD_` node). Rail height silently ignores the beam.
Other typed: beam section 0.2/0.4/0.02, bevel 0.002, plate 0.04, mount 0.0144869 (dragged float).

## 6. Output contract
`s@name`: **`Ibeam`**, **`MetalBackPlate`**, **`FloorPlate`**, **`Bannisters`**, **`BannisterMountPlate`**, plus
HardwareMaker's **`HW_Bolt`, `HW_Nut`, `HW_Washer`**. Groups deleted. `uv` + optional `uv1`/`uv2` lightmap
copies. Materials: one `material1` path for everything (`../mats/Metal_GalvanizedRusty_01`), or
`unreal_material` = `MaterialInstanceConstant'/Game/Materials/BuildingProps/BalconyMetal_01…'`, Unity
placeholder path, or MTLX `material2`. Wall plane at z=0 then `ry 180` (asset faces −Z, inferred).

## 7. Idioms
**Footprint = a face of the bound of the structure** · **taper via bounding point group** · **shrunk face
corners as bolt points** · **path fillet by point polybevel before sweep** · **framed-points + skin tube** ·
**lightmap uv copy switch (uv1 Unreal / uv2 Unity)**.

## 8. Weak spots
Dangling `MD_metal_extrusion_maker1` reference; three constant switches with no toggle; three dead parms;
one material for all zones; Unity branch writes a placeholder path string.

## 9. Cross-tool contract
(a) Nested: `MetalExtrusionMaker1` — drives `bev_size ← BanisterCornerBevel`, `divisions ← CornerDivisions`
(a banister parm driving the beam's fillet — inferred unintended), typed width/height/thick.
`HardwareMaker2` — drives `HardwareStyle`, `BoltHeight`, `BoltResolution`, `AddWasher`, `WasherThickness`,
`WasherResolution`, `ColorBolt/Nut/Washer`; `FinalScale` typed 0.3.
(b) Consumes: `@name=HW_Bolt @name=HW_Nut @name=HW_Washer` (from HardwareMaker) and its own names in
`/unreal_material group`; groups `extrudeBack`, `BanisterBacks`, `BottomPts`, `Back1`, `group1..3`;
`copytopoints idattrib name` (inferred harmless).
(c) Emits the 8 `s@name` above; `unreal_material`; `uv1`/`uv2`; no attach points or pack.

## 10. Lessons for a new tool in Jordan's style
- Derive the floor from the structure's bound (one face) and the rail path from the floor — a chain of
  measured parts, not typed sizes.
- Reference nested HDAs by their real node name; a renamed node turns a `ch()` into a silent 0.
- Use a normal group (`+Y`) rather than a bound prim index.
- Never leave a toggle-shaped feature on a constant switch; expose it or delete the alternative.
