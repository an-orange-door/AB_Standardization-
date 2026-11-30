# Study: AB::ModernLightGenerator::1.0

Source `Sops/BuildingProps/AB.ModernLightGenerator.1.0.hda`. 112 nodes (incl. the `mats` VOPs), no nested HDAs. Description
`networks/ModernLightGenerator.md`; check `networks/ModernLightGenerator.check.md`: FAIL 0, REVIEW 3 (all
dead), INFO 3. **The clean check is misleading** — see §5.

## 1. What it makes
Three revolved interior table/floor lamps (`CreateTableLight_001..003`), each a lathe of one profile split
into a body and an emissive shade. Not a building prop (inferred from names `TableLights`, Unreal path
`/Game/Geo/SetDRessing/Lights/…`). Root `switch1` by `LightStyle` (one entry "Table Lights") →
`TableLights/switch1` by `TableLightStyle` → `TableLightOut_00n` nulls (C1).

## 2. Interface
`LightStyle` (single entry), `MaterialStyle` (Principled/Unreal, default **Unreal**), `TableLightStyle` integer
0–10 for three variants (values 3–10 clamp to `_003`). No size, shape or emit parms.

## 3. Order of construction (each variant)
`curve1` (**`curve::2.0` with hand-placed points stored in `savedstashgeo`/`parmpoints`**) → `revolve3`
(`divs 100`) → `carve2` v 0–0.9 → convert → fuse → `uvflatten3` → second UV set `uvtexture1 uvattrib uv1` →
`color19` → `LightSmall_001_Body`; `carve3` v 0.9–1 → … → `uvtransform1 t 1 0 0` (next UDIM tile) →
`color20` → `LightSmall_001_Emit` → merge → reverse → normal (cusp 33) → `matchsize1` (goal "same", inferred
no-op) → `LightOut` → `material1` (empty path) or two `unreal_material` attribcreates.
Decoded `parmpoints` of `CreateTableLight_001/curve1`: (0,0,0), (0,0,1.4224), (0,0,1.524), (0,0,1.6256),
(0,0.1016,1.6256), (0,0.2032,1.6256), (0,0.2032,1.7272), (0,0.2032,1.8288), (0,0.3302,1.8288) … — all on a
**0.1016 m (4 in) grid**, i.e. snapped viewport clicks in imperial units. The three variants' curves start
with identical points (the subnet was duplicated and then the curve re-edited — inferred from equal prefixes
and different blob sizes 7911/8356/8542 bytes).
A parked **FBX export rig** sits beside the output: `transform3/4/5` (`scale 100` about `$YMIN`, cm export),
`uvtransform1/2` (UDIM offsets 2 and 4), `attribdelete*` (strip `Cd`, `uv1`, `unreal_material`) and four
`rop_fbx` writing `$JOB/fbx/SetDressing/$OS.fbx` — not wired to `output0` (C5-style "parked" stage).

## 4. Hard-surface technique
Profile → **revolve** (a construction pattern absent from v001: candidate "A-lathe: profile revolve, then
carve the surface's v-range into zones" — the zone split is a carve fraction, B3 applied to a surface). Two UV
sets (`uv` SCP flatten, `uv1` texture), UDIM tile per zone. No bevels.

## 5. How it stays procedural
- **Checker miss (real hand edit, live):** `curve1` ×3 are drawn Curve SOPs; the lamp silhouette exists only
  as stored clicks. H1 lists `DrawCurve` but not `curve::2.0` with a non-empty `savedstashgeo` — recommend
  adding it (same finding as BuildingLightGenerator `curve1`).
- R1 `scale 100` ×3 — dead export rig; **acceptable** to flag but should be removed from the shipped HDA.
- Carve fractions 0.9 split body/shade — B3 (proportional).
- `$JOB` ROP paths — not H6 (no absolute path) but outside the approved variable set (`$ASSETBASH`, `$HIP`, …);
  checker does not flag it (inferred gap).

## 6. Output contract
`s@name` **`LightSmall_001_Body`, `LightSmall_001_Emit`** — the same two names in all three variants (the
`_001` suffix is not the variant number). `unreal_material` `/Script/Engine.MaterialInstanceConstant'/Game/Geo/
SetDRessing/Lights/TableLightEmit_01…'` and `…/Lights_Metal_01…'`; `uv` + `uv1`; `Cd`. Principled branch has an
empty material path.

## 7. Idioms
**Revolve a profile, split by carve fraction into zones** · **UDIM offset per zone** · **second UV set via
texture SOP** · **export rig parked in the asset**.

## 8. Weak spots
All shape data in drawn curves; no parms beyond a variant index; misleading clean check; duplicated variant
subnets; zone names numbered; dead FBX rig with `$JOB` paths.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes `@name=LightSmall_001_Emit`, `@name=LightSmall_001_Body` (unreal
attribcreates). (c) Emits those two `s@name`, `unreal_material`, `uv`, `uv1`, `Cd`. Zone names do not follow
the `LightEmit`/`LightMetal` vocabulary of BuildingLightGenerator — **two light tools, two emissive zone names**.

## 10. Lessons for a new tool in Jordan's style
- A lathe profile should be an Add/Wrangle profile driven by height/radius parms (A4), then `revolve`.
- Keep export rigs (scale 100, FBX ROPs) outside the HDA.
- Reuse the library's emissive zone name (`LightEmit`) so one material binding serves every light tool.
