# Study: AB::SkylightGenerator::2.0

Source `Sops/BuildingProps/AB.SkylightGenerator.2.0.hda`, label "AB Skylight Creator". 78 nodes. Nested
`AB::HardwareMaker::2.0` ×1. Description `networks/SkylightGenerator.md`; check
`networks/SkylightGenerator.check.md`: **FAIL 0, REVIEW 0**, INFO 4 — the cleanest check in group A.

## 1. What it makes
A gabled roof skylight (ridge lantern): `width` 4 m × `depth` 6 m, eaves `SideWallHeight` 1 m, ridge
`PeakWallHeight` +1 m, split into `divs` (4) bays of framed glass, with rivets along the side rails. Flat root
network (71 nodes) organised by network boxes, with internal `*Out` nulls (`BASE_SZ`, `BaseSkylightOut`,
`SkylightOut`, `RivetsOut`) and relative merges (C1 inside one level).

## 2. Interface
`MaterialStyle` (P/U/Unity), `work_mode` (Process/Output), `uv_layout_on`, `lightmaps_on`, `vis_uv`,
`use_color`, `PackGeo`; geometry (`width`, `SideWallHeight`, `PeakWallHeight`, `depth`, `divs` "Windows"),
frame insets `inset1/2/3`, `dist` "Glass Frame Depth", bevel block (`add_bev`, `bev_size`, `filletshape`,
`divisions`), colours + `EmitInt`/`EmitColor` (read by the glass shader in `mats`).
Dead: `work_mode`, `lightmaps_on` (no reader); `use_color` only drives `hidewhen` — `color1/2` always apply.
`MaterialStyle` "Unity" (index 2) clamps to Unreal (`switchMaterials` has 2 inputs).

## 3. Order of construction
1. `add1` — **5-point closed gable profile, every coordinate an expression** (`pt0 = width/2, 0`,
   `pt1 = (pt0x, SideWallHeight)`, `pt2 = (0, Side+Peak)`, `pt3/4` mirrored by `-ch("pt0x")`) (A4) →
   `polyextrude1 dist = depth, divs = divs` → `BASE_SZ`. Bays are the extrude's divisions (count from a parm
   with no copy at all).
2. `group1` = bounding-box group of **everything above y+0.1** of `BASE_SZ` (size/centre from `bbox`/
   `centroid`, B1) → `polyextrude2` inset `inset1` per element → `polyextrude3` (`dist = -ch("inset")` — a
   self-reference on its own inset, i.e. `-inset2`) → `polyextrude4` inset `inset3` → `polyextrude5`
   `-dist`, front group **`glass`** → `BaseSkylightOut`. **A3-like frame by successive insets on generated
   faces** — no selection by number anywhere.
3. Glass: keep `glass` → `SkylightGlass`, UV scale 8. Metal: delete `glass`, bounding group again (+0.01) →
   `bev_edges` 22–90° → optional `polybevel1` (C3 `switch2` by `add_bev`) → `SkylightMetal`.
4. Rivets: keep `extrudeSide` of the base → per piece NURBS → `carve1 u 0.5` (mid isoparm, B3) → resample
   `segs 3` → `@N` copied from the piece → per-point `HardwareMaker2` (FinalScale 0.2 typed) with loop
   `i@id` → `Cd = chramp('Rivet_Color', rand(@id*Seed))` → `RivetsOut`.
5. Root: merge → centre/ground (`-$CEX -$YMIN -$CEZ`, B6) → optional uvlayout → MaterialStyle → vis → optional
   `pack1` (by name, `PackGeo`) → `output0`.

## 4. Hard-surface technique
Profile-by-expression → extrude with divisions → inset chain for frames → bevel by angle group → per-piece
rivet rows from mid-isoparms (**candidate pattern "fastener rows on the mid-isoparm of each face"**).

## 5. How it stays procedural
Fully: every size is a parm or bbox read, every count is `divs`/`segs`, every selection is a generated group.
Remaining typed values: bound offsets `.1`/`.01`, `resample segs 3`, `FinalScale 0.2`, `uvtransform s 8` —
small, and the first two are clearances. This is the group-A model for Jordan's rule.

## 6. Output contract
`s@name` **`SkylightGlass`, `SkylightMetal`** + HardwareMaker names (`HW_Bolt`/`HW_Nut`/`HW_Washer`, stamped
by HardwareMaker's Name SOP from its `HW_*` groups — `networks/HardwareMaker.md`). Materials: Principled `@name=SkylightGlass →
../mats/SkylightGlass`, `"@name=Rivet_001 @name=SkylightMetal" → ../mats/SkylightMetal`; Unreal `group = "metal_frame
@name=HW_Bolt @name=HW_Nut @name=HW_Washer"` and `group = glass`. **Inconsistent:** `Rivet_001` is HardwareMaker's name for
its *Rivets* style (`networks/HardwareMaker.md` attribcreate `string1 = Rivet_001`), but `HardwareMaker2` leaves
`HardwareStyle` at its default (bolts/nuts/washers → `HW_*`), so the Principled branch binds a name that is not
produced while the Unreal branch binds `HW_*`; `metal_frame` is never created, and the `glass` group was deleted by
`groupdelete1` — so the Unreal glass/frame bindings most likely match nothing (inferred; not cooked). Optional pack by name. `$AB_TEX` textures; one transparency map uses
`opdef:/AB::Sop/SkylightCreator_::2.0?…` — an **old operator name**, so that embedded texture reference is broken
(inferred from the type name `AB::SkylightGenerator::2.0`).

## 7. Idioms
**Profile points as expressions** · **extrude divisions = bay count** · **bbox group "everything above the
eave"** · **inset chain to the glass group** · **rivets on mid-isoparms with per-piece tint** · **pack by name
toggle**.

## 8. Weak spots
Material bindings by names/groups that do not exist; stale `opdef:` path; dead `work_mode`/`lightmaps_on`;
self-referencing `polyextrude3 dist`.

## 9. Cross-tool contract
(a) Nested `HardwareMaker2` — only `FinalScale 0.2` set; style left default. (b) Consumes `@name=HW_Bolt
@name=HW_Nut @name=HW_Washer`, `@name=Rivet_001` (HardwareMaker names for two different styles, bound in two branches),
groups `glass`, `metal_frame`, `extrudeSide`, `group1/2`, `bev_edges`. (c) Emits `SkylightGlass`,
`SkylightMetal`, HardwareMaker names, `Cd`, `shop_materialpath`/`unreal_material`; packed prims by name when
`PackGeo`.

## 10. Lessons for a new tool in Jordan's style
- Start from a parm-driven profile and let one extrude carry both the length and the bay count.
- Select by bounding boxes derived from the base (`bbox("../BASE_SZ")`) and by extrude output groups.
- Bind materials only by `s@name` values you can prove exist; read nested-tool names from that tool's
  study, not from memory.
