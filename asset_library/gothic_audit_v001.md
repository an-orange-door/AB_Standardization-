# Gothic / Prague cemetery photogrammetry set: sale-readiness audit (v001)

**Set:** `U:/FinalAssets/AB_models_pg/gothic` (88 GB) · **Audited:** 2026-11-25 · **Against:** `kitbash_competition_plan_v001.md` §4.3 spec sheet and §4.8 QA checklist
**Method:** strictly read-only. Every FBX/OBJ/bgeo was loaded in its own throwaway `hython` 22.0.368 process (File SOP in `/obj`, nothing saved), measured with numpy, and the process was closed. FBX headers were parsed directly for up axis and unit scale. Textures were read with `iinfo` (resolution, bit depth, channels, colour-space tag). Normal-map handedness was measured by correlating green channels between export presets. Basecolour atlases were downsampled into a scratch folder and checked by eye for inscriptions. Raw numbers: `gothic_audit_v001.json` (same folder).

**Measured vs assumed.** Counts, bounding boxes, UV ranges, UDIM tiles, piece counts, open edges, n-gons, texture specs and normal handedness are **measured**. Real-world scale, hero vs set-dressing choice and hour estimates are **[EST]**. UV overlap is only *bounded*: the summed UV area per tile is under 1.0 on every game mesh, so nothing is *forced* to overlap. No pixel-exact overlap test was run.

---

## Executive summary

- **Verdict: not sale-ready yet, but the capture is good and the gaps are mostly mechanical.** All 14 assets have usable game meshes with clean single-tile UVs (59–80 % packing, inside 0–1). 12 of 14 have full PBR sets at 4K, and 10 also at 8K. What is missing is the *packaging* the spec requires: real-world scale, ground-centre pivots, LODs, UCX collision, a lightmap UV, USD, OpenGL normals, consistent names and one canonical texture set per asset.
- **Two hard blockers:** **015 has no exported textures** (only its 2.8 GB .spp), and the **church wall has no BaseColor** (only a `vcols` bake plus utility EXRs over 2 UDIMs). Fix or drop both from v1.
- **Scale is wrong on every asset.** The FBX files say "cm" but the numbers fit neither cm nor m. ×0.1 turns 12 of 13 cemetery meshes into plausible 1.6–3.9 m monuments; **002 is a further 100× off**. This rests on inference, so the owner must confirm one real measurement per asset. **Pivots** are nowhere near ground-centre (base Y from −11.9 to +6.4).
- **Common fixes (all automatable):** scale + pivot, floater removal (6 assets, up to 30 pieces), triangulate n-gons (5 assets), normals for 012, strip DCC attributes and give canonical `s@name`, decimate to a photoscan tier (4 assets over 150k tris), LOD1–3, UCX, UV1, a G-flip for OpenGL normals (every shipped map today is DirectX except two Unity sets), colour-space tagging, rename, an 8K/4K/2K tier, USD + binary FBX export.
- **Housekeeping:** the HR/MR/MASTER labels mean different things in different folders, two scan files are misnamed (007's scan is saved as `…002_HR.bgeo.sc`, 014's as `…033_MASTER.fbx`), there are duplicate texture sets (001 has 4), and 59 of the 88 GB are .spp source projects that should not ship.
- **IP/content questions for the owner (not decided):** readable **inscriptions/personal names** on at least 009, 004 and 001; **where and on what terms** the cemetery was photographed; a **winged-angel sculpture (012)** and carved ornament that could be protected works; what "AD" in the church-wall name means; and what happened to 011/013.
- **Per-asset "minor work" is real: about 2–4 h each [EST]**, **37 h for all 14**, once a pipeline exists. Building that pipeline once (`AB_PhotoscanPublish` TOPs batch) is **16–24 h**, and IP clean-up of lettering is **+1–2 h per affected asset** if required. **Total ≈ 55–70 h (1.5–2 focused weeks)** to a shippable v1. Much of the pipeline cost is shared with the street-kit P0.
- **Proposed kit: "AB Old-World Cemetery, Vol. 1: Prague Photoscans"** with 13 SKUs. Hero: 001, 004, 007, 009, 012. Set dressing: 002, 003, 005, 006, 008, 010, 014. Inserts: 015 (relief plaque) and the church-wall backdrop. Details in §5.

---

## 1. What is actually in the folder

| Asset | Game mesh (textures baked to it) | Scan master | Texture sets (res, bit depth) | .spp source |
|---|---|---|---|---|
| PG_AD_church_wall_001 | `AB_AD_church_wall_rebuild_001_LR_Merged_AB_AD_church_wall_rebuild_001_LR_Merged.obj` | — | `flats` 8K/16b | — |
| PG_prague_cemetery_001 | `PG_prague_cemetery_001_MR_01.fbx` | `PG_prague_cemetery_001_HR_01.fbx` | `bake` 8K/16b; `textures/PG_prague_cemetery_001_set_000/base` 8K/16b; `textures/PG_prague_cemetery_001_set_000/ue4_16b_packed` 8K/16b; `textures/PG_prague_cemetery_001_set_000/uni_16b_standard` 8K/16b; `textures/PG_prague_cemetery_001_set_001/ue4_16b_packed` 8K/16b; `textures/PG_prague_cemetery_001_set_002` 8K/16b; `textures/set_01/ue4_packed_4k` 4K/8b | 4.0 GB 2020-05-04 |
| PG_prague_cemetery_002 | `PG_prague_cemetery_002_MR.fbx` | `PG_prague_cemetery_002_HR.fbx` | `textures/PG_prague_cemetery_002_set_01/8k_packed` 8K/16b; `textures/PG_prague_cemetery_002_set_01/8k_unity` 8K/16b; `textures/PG_prague_cemetery_002_set_01/ue4_packed_4k` 4K/8b; `textures/PG_prague_cemetery_002_set_02/set_02_8k_packed` 8K/16b; `textures/PG_prague_cemetery_002_set_03/ue4_16b_packed` 8K/16b | 3.8 GB 2020-05-04 |
| PG_prague_cemetery_003 | `PG_prague_cemetery_003_MR.fbx` | `PG_prague_cemetery_003_HR.fbx` | `textures/PG_prague_cemetery_003_set_001/ue4_16b_packed` 8K/8b; `textures/PG_prague_cemetery_003_set_001/ue4_packed_4k` 4K/8b | 3.7 GB 2023-05-20, 3.6 GB 2023-05-20, 3.7 GB 2023-05-20 |
| PG_prague_cemetery_004 | `PG_prague_cemetery_004_HR.fbx` | `PG_prague_cemetery_004_MASTER.fbx` | `textures/PG_prague_cemetery_004_HR/set_01/ue4_16b_packed` 8K/16b; `textures/PG_prague_cemetery_004_HR/set_01/ue4_packed_4k` 4K/8b; `textures/PG_prague_cemetery_004_HR/set_02/ue4_16b_packed` 8K/16b | 3.8 GB 2020-05-04 |
| PG_prague_cemetery_005 | `PG_prague_cemetery_005_HR.fbx` | `PG_prague_cemetery_005_MASTER.fbx` | `texture/hr/ue4_packed` 8K/8b; `texture/set_01` 4K/8b | 4.1 GB 2020-05-05 |
| PG_prague_cemetery_006 | `PG_prague_cemetery_006_HR.fbx` | `PG_prague_cemetery_006_MASTER.fbx` | `textures/PG_prague_cemetery_006_HR/set_01` 8K/16b; `textures/PG_prague_cemetery_006_HR/set_01/ue4_packed_4k` 4K/8b | 4.2 GB 2020-05-04 |
| PG_prague_cemetery_007 | `PG_prague_cemetery_007_MR.fbx` | `PG_prague_cemetery_002_HR.bgeo.sc`, `PG_prague_cemetery_007_MASTER.fbx` | `textures` 4K/16b | 3.4 GB 2020-04-11 |
| PG_prague_cemetery_008 | `PG_prague_cemetery_008_HR.fbx` | `PG_prague_cemetery_008_MASTER.fbx` | `textures/set_001` 4K/8b; `textures/set_01/4k` 4K/8b | 4.5 GB 2020-05-05 |
| PG_prague_cemetery_009 | `PG_prague_cemetery_009_HR.fbx` | `PG_prague_cemetery_009_MASTER.fbx` | `textures/PG_prague_cemetery_009_HR/set_01/ue4_16b_packed` 8K/16b; `textures/PG_prague_cemetery_009_HR/set_01/ue4_packed_4k` 4K/8b | 4.1 GB 2020-05-05 |
| PG_prague_cemetery_010 | `PG_prague_cemetery_010_HR.fbx` | `PG_prague_cemetery_010_MASTER.fbx` | `textures/PG_prague_cemetery_010_HR/set_01` 8K/16b; `textures/PG_prague_cemetery_010_HR/set_01/ue4_packed_4k` 4K/8b | 4.2 GB 2020-05-05 |
| PG_prague_cemetery_012 | `PG_prague_cemetery_012_MR.fbx` | `PG_prague_cemetery_012_HR.fbx` | `textures` 8K/8b; `textures/set_01` 4K/8b | 3.6 GB 2020-05-05 |
| PG_prague_cemetery_014 | `PG_prague_cemetery_014_HR.fbx` | `PG_prague_cemetery_033_MASTER.fbx` | `textures/hr/set_01` 8K/8b; `textures/set_01/ue4_packed_4k` 4K/8b | 3.4 GB 2020-05-05 |
| PG_prague_cemetery_015 | `PG_prague_cemetery_015_MR_01.fbx` | `PG_prague_cemetery_015_HR_01.fbx` | **none** | 2.7 GB 2020-05-05 |
| (stray) `textures/` | — | — | `PG_prague_cemetery_016_HR.exr` 8K float32 multi-layer ortho render, 2.0 GB, 2019-03-13 | — |

**Structure findings**
- **The "HR" label means two different things.** For 001, 002, 003, 007, 012 and 015, `HR` is the raw scan and `MR` is the game mesh. For 004, 005, 006, 008, 009, 010 and 014, `HR` *is* the game mesh (the textures are named `_HR_`) and `MASTER` is the raw scan. Standardise this before anything ships.
- **Mislabelled files:** `PG_prague_cemetery_007/geo/bgeo/PG_prague_cemetery_002_HR.bgeo.sc` is **007's** scan. It is identical to `007_MASTER.fbx` (6,436,165 tris, same bbox 20.58 × 36.93 × 22.19, materials `PG_prague_cemetery_007_v001_fbx`), so it is a misnamed duplicate. `PG_prague_cemetery_014/geo/PG_prague_cemetery_033_MASTER.fbx` is **014's** scan: its height (33.85) matches 014_HR. Its material paths still say `033`.
- **Texture names carry pipeline junk:** `…_014_HR.bgeo.sc_1001_BaseColor.png`, `…_HR_DefaultMaterial_BaseColor.png` (005, 006, 009), `1001_Base_Color.png` (001 base set), and 003's `ue4_16b_packed` folder actually holds **8-bit** files.
- **Duplicate texture sets.** 001 has 4 sets (set_000 base + UE4 + Unity, set_001, set_002, set_01 4K). 002 has 3 sets plus Unity. 004 has 2. 008's `set_001` and `set_01/4k` are identical in size. The owner has to name the canonical set per asset; this audit cannot tell which look is final.
- **Numbering gaps:** 011 and 013 are missing. There is also a stray **016**: `textures/PG_prague_cemetery_016_HR.exr` (2.0 GB, 8192², float32) is an **orthographic Mantra render** with P/N/Z/basecolor/ao/tnorm layers from 2019-03-12. There is no 016 geometry. It is a flat capture, not a sellable 3D asset (possible decal/trim source).
- **Source projects:** 15 `.spp` files total about **59 GB of the 88 GB**. 003 carries two extra autosaves (7.5 GB). Treat the .spp files as archive and keep them out of the deliverable. Dates: 001/002/004/006 2020-05-04 · 005/008/009/010/012/014/015 2020-05-05 · 007 2020-04-11 · 003 (+2 autosaves) 2023-05-20.
- **Bake leftovers:** `PG_prague_cemetery_001/bake/` holds two 8K EXRs (2020-04-14), and `PG_prague_cemetery_001_HR_.1001.exr` has an empty map name (channels C + basecolor). This is archive material.
- `.DS_Store` sits at the root. It is junk; strip it from the zip.
- 30 of the 33 FBX files are **ASCII FBX (SDK 2016.1.1)** exported from Houdini in 2019–2020. The exceptions are the three `geo_export(s)` files, which are binary 7500. Re-export everything as binary. (The prompt says 34 FBX; 33 were found on disk, plus 2 OBJ and 1 `.bgeo.sc`.)

---

## 2. Per-asset table (game meshes)

Size column: raw bbox in file units (X × **Y-up** × Z) → metres **if** the file unit is a decimetre (×0.1; ×0.001 for 002). That is the only factor that makes the set read as cemetery monuments (see §4.1). Texel density = measured 4K px per raw unit, converted at the same factor. Pivot = where the origin sits relative to the bbox.

| Asset | Tris | Pieces (floaters) | Raw bbox → m [EST] / unit verdict | Pivot | UVs / UDIM | Maps (res) | Issues | Fix list | Est. h |
|---|---|---|---|---|---|---|---|---|---|
| PG_AD_church_wall_001 | 2,084 | 3 (0 tiny) | 11.21 × 14.84 × 1.45 → 15 m façade (×1) or 1.5 m panel (×0.1)? **unknown** | base Y -7.70; XZ ctr (+0.01, -0.27) | `uv` only; 1001,1002; pack 75%/tile | 8K float16 EXR ×2 UDIM: normal, height, roughness, specular, AO, bent/os normals, curvature, vcols. **No BaseColor** | No BaseColor (vcols only); 2 UDIMs (spec prefers single atlas); 2,084-tri proxy that relies on maps; "AB_AD…rebuild" naming; scale ambiguous | Owner: vcols = albedo? → derive BaseColor; decide UDIM vs atlas; scale; rename; pivot | 4 |
| PC_001 | 215,533 | 1 | 20.12 × 38.65 × 16.46 → **2.01 × 3.86 × 1.65 m** (dm-like) | base Y -0.90; XZ ctr (+0.30, -0.91) | `uv` only; 1001; pack 74%/tile; 960 px/m @4K | 8K 16-bit full set (BaseColor, Normal GL-named + DX, Rough, Gloss, Metal, Height, AO, Mixed AO, Spec) + 3 more 8K sets + 4K UE4 | 147 n-gons; 216k tris; 4 competing texture sets; lettering on a plaque; base 0.9 units below origin | Pick set; triangulate n-gons; decimate to hero cap; pivot; inscription review | 3 |
| PC_002 | 33,632 | 2 (1 tiny) | 840 × 1361 × 1017 → **0.84 × 1.36 × 1.02 m** (×0.001; 100× siblings) | base Y -29.68; XZ ctr (-16.11, +68.71) | `uv` only; 1001; pack 65%/tile; 1,700 px/m @4K | 8K 16-bit UE4 + Unity (set_01), 8K set_02/03 (Unity-style AlbedoTransparency), 4K UE4 | **100× bigger than siblings** (1,360 units); 1 floater; 3 competing sets | ×0.001 scale; delete floater; pick set; pivot | 2.5 |
| PC_003 | 358,516 | 1 | 13.41 × 16.23 × 11.95 → **1.34 × 1.62 × 1.20 m** (dm-like) | base Y +0.21; XZ ctr (+0.61, +7.16) | `uv` only; 1001; pack 76%/tile; 1,656 px/m @4K | 8K **8-bit** UE4 (folder says 16b) + 4K UE4 | 359k tris; 8 legacy Material_100x on one tile; `geo_export` FBX unwelded (12k pieces); LR LOD chain has mismatched UVs; 2 autosave .spp (7.5 GB) | Use geo/MR; collapse materials; decimate; regenerate LODs; drop geo_export + autosaves | 3 |
| PC_004 | 162,635 | 1 | 11.32 × 26.91 × 5.09 → **1.13 × 2.69 × 0.51 m** (dm-like) | base Y -11.89; XZ ctr (+0.20, +1.99) | `uv` only; 1001; pack 70%/tile; 1,227 px/m @4K | 8K 16-bit UE4 ×2 sets + 4K UE4 | Origin at mid-height (base −11.9); 25 n-gons; 163k tris; lettering bands; 2 sets | Pivot; triangulate; decimate; pick set; inscription review | 2.5 |
| PC_005 | 49,999 | 4 (3 tiny) | 15.83 × 31.26 × 7.73 → **1.58 × 3.13 × 0.77 m** (dm-like) | base Y +6.37; XZ ctr (-1.16, -1.04) | `uv` only; 1001; pack 69%/tile; 953 px/m @4K | 8K 8-bit UE4 + 4K UE4 ("DefaultMaterial" names) | Floating 6.4 units above origin; 3 floaters; low texel density at 4K | Pivot; delete floaters; rename maps | 2 |
| PC_006 | 69,531 | 27 (24 tiny) | 20.00 × 18.73 × 20.79 → **2.00 × 1.87 × 2.08 m** (dm-like) | base Y -0.22; XZ ctr (+0.00, -3.40) | `uv` only; 1001; pack 76%/tile; 1,050 px/m @4K | 8K 16-bit UE4 + 4K UE4 ("DefaultMaterial") | 26 floaters; flat box-clip sides (X ±10, Z +7) | Delete floaters; pivot; rename | 2 |
| PC_007 | 28,854 | 31 (30 tiny) | 20.63 × 36.66 × 22.22 → **2.06 × 3.67 × 2.22 m** (dm-like) | base Y -1.04; XZ ctr (+3.59, -4.44) | `uv` only; 1001; pack 63%/tile; 759 px/m @4K | **4K only**, 16-bit UE4 | 30 floaters; 18 non-manifold edges; only 4K; scan stored as misnamed `…002_HR.bgeo.sc`; heavy baked shade in BaseColor | Delete floaters; clean; rename scan; optionally re-bake 8K from scan; delight check | 2.5 |
| PC_008 | 43,110 | 1 | 14.56 × 20.39 × 14.07 → **1.46 × 2.04 × 1.41 m** (dm-like) | base Y -0.12; XZ ctr (-0.51, +1.53) | `uv` only; 1001; pack 64%/tile; 1,259 px/m @4K | **4K only**, 8-bit UE4 (two identical copies) | 2,460 open edges (highest of the cemetery game meshes); 2 zero-area prims; duplicate texture folders | Clean; check holes vs ground cut; dedupe maps; pivot | 2 |
| PC_009 | 123,485 | 26 (17 tiny) | 20.35 × 36.68 × 27.61 → **2.04 × 3.67 × 2.76 m** (dm-like) | base Y +1.15; XZ ctr (+2.16, +0.28) | `uv` only; 1001; pack 59%/tile; 669 px/m @4K | 8K 16-bit UE4 + 4K UE4 ("DefaultMaterial") | **Full script inscription panel**; 25 floaters; 123k tris; lowest texel density (669 px/m @4K) | Inscription decision; delete floaters; decimate; ship 8K for hero | 2.5 |
| PC_010 | 244,576 | 13 (4 tiny) | 8.54 × 24.99 × 13.36 → **0.85 × 2.50 × 1.34 m** (dm-like) | base Y +2.13; XZ ctr (+0.64, -0.07) | `uv` only; 1001; pack 65%/tile; 1,102 px/m @4K | 8K 16-bit UE4 + 4K UE4 | 245k tris (all quads); 12 floaters in HR (4 in `geo_exports` copy); origin 2.1 below base | Use geo_exports copy; decimate; pivot | 2.5 |
| PC_012 | 121,588 | 1 | 5.96 × 17.98 × 11.10 → **0.60 × 1.80 × 1.11 m** (dm-like) | base Y +2.13; XZ ctr (-0.37, +1.02) | `uv` only; 1001; pack 65%/tile; 1,540 px/m @4K; **no N** | 8K 8-bit UE4 + 4K UE4 | **No normals**; 45 n-gons; 122k tris; sculpture → copyright question | Add normals; triangulate; decimate; IP check | 2.5 |
| PC_014 | 166,620 | 1 | 26.68 × 33.64 × 20.00 → **2.67 × 3.36 × 2.00 m** (dm-like) | base Y +0.21; XZ ctr (+1.66, -5.00) | `uv` only; 1001; pack 67%/tile; 826 px/m @4K | 8K 8-bit UE4 + 4K UE4 (`HR.bgeo.sc` in names) | Scan saved as `…033_MASTER.fbx`; texture names contain `.bgeo.sc`; 167k tris; box-clip sides | Rename scan + maps; decimate; pivot | 2 |
| PC_015 | 228,636 | 1 | 0.97 × 0.96 × 0.10 → normalised ~1 unit; **unknown** | base Y -0.48; XZ ctr (-0.00, -0.00) | `uv` only; 1001; pack 80%/tile | **None exported** (only .spp) | **No textures**; size normalised to ~1 unit; 219 n-gons; 9 non-manifold; 2 zero-area; 229k tris | Export maps from .spp; owner gives real size; triangulate; clean; decimate | 4 |

Columns that are the same everywhere and so left out: up axis = **+Y** in every FBX header (`UpAxis=1`, `UnitScaleFactor=1.0`, i.e. labelled cm) and on the geometry. There is only one UV set (`uv`) and **no UV1/lightmap channel** anywhere. There are **no LODs** (except 003's old LR chain), **no UCX collision**, **no USD** and **no material names worth keeping** (the FBX game meshes import with no material assignment; 003_MR has 8 legacy `Material_100x`). Normals are present on every mesh except **012**. Every cemetery game mesh sits in UDIM 1001 only. The church wall uses 1001–1002, and the raw scans use multi-tile layouts with one `Material_10xx` per tile (§2.1).

### 2.1 All geometry files measured (scan masters, LOD leftovers, duplicates)

| File | Size MB | Date | Tris | Pieces | Raw bbox | UDIM tiles | Open edges | Total s | Peak RAM GB |
|---|---|---|---|---|---|---|---|---|---|
| `PG_AD_church_wall_001/AB_AD_church_wall_rebuild_001_LR_Merged_AB_AD_church_wall_rebuild_001_LR_Merged.obj` | 0.2 | 2020-04-10 | 2,084 | 3 | 11.21 × 14.84 × 1.45 | 1001–1002 | 412 | 0.3 | 0.61 |
| `PG_prague_cemetery_001/geo/PG_prague_cemetery_001_HR_01.fbx` | 692.9 | 2019-03-08 | 4,000,000 | 4 | 22.40 × 39.29 × 19.07 | 1001–1016 | 2,924 | 140.4 | 4.12 |
| `PG_prague_cemetery_001/geo/PG_prague_cemetery_001_MR_01.fbx` | 39.0 | 2019-03-08 | 215,533 | 1 | 20.12 × 38.65 × 16.46 | 1001 | 855 | 6.9 | 0.74 |
| `PG_prague_cemetery_002/geo/PG_prague_cemetery_002_HR.fbx` | 1,941.5 | 2020-04-01 | 11,913,214 | 2 | 1352 × 1369 × 1318 | 1001–1009 | 4,324 | 320.0 | 10.82 |
| `PG_prague_cemetery_002/geo/PG_prague_cemetery_002_MR.fbx` | 8.7 | 2020-04-01 | 33,632 | 2 | 840 × 1361 × 1017 | 1001 | 1,414 | 1.9 | 0.64 |
| `PG_prague_cemetery_003/geo/PG_prague_cemetery_003.obj` | 37.8 | 2020-04-14 | 358,514 | 1 | 13.41 × 16.23 × 11.95 | 1001 | 5,094 | 5.4 | 0.9 |
| `PG_prague_cemetery_003/geo/PG_prague_cemetery_003_HR.fbx` | 201.8 | 2019-03-07 | 1,263,123 | 1 | 13.41 × 16.24 × 11.95 | 1001 | 4,523 | 44.3 | 1.69 |
| `PG_prague_cemetery_003/geo/PG_prague_cemetery_003_LR_01.fbx` | 6.8 | 2019-03-08 | 70,904 | 1 | 12.80 × 15.86 × 10.36 | 1001 | 554 | 1.4 | 0.65 |
| `PG_prague_cemetery_003/geo/PG_prague_cemetery_003_LR_02.fbx` | 1.3 | 2019-03-08 | 12,363 | 1 | 12.81 × 15.85 × 10.37 | 1001 | 169 | 0.6 | 0.62 |
| `PG_prague_cemetery_003/geo/PG_prague_cemetery_003_LR_03.fbx` | 0.6 | 2019-03-08 | 5,697 | 1 | 12.81 × 15.83 × 10.37 | 1001 | 103 | 0.4 | 0.62 |
| `PG_prague_cemetery_003/geo/PG_prague_cemetery_003_LR_04.fbx` | 0.3 | 2019-03-08 | 2,729 | 1 | 12.81 × 15.82 × 10.37 | 1001 | 63 | 0.4 | 0.62 |
| `PG_prague_cemetery_003/geo/PG_prague_cemetery_003_LR_054.fbx` | 0.2 | 2019-03-08 | 1,347 | 1 | 12.81 × 15.78 × 10.37 | 1001 | 45 | 0.5 | 0.61 |
| `PG_prague_cemetery_003/geo/PG_prague_cemetery_003_MR.fbx` | 58.0 | 2019-03-07 | 358,516 | 1 | 13.41 × 16.23 × 11.95 | 1001 | 5,094 | 12.8 | 0.92 |
| `PG_prague_cemetery_003/geo_export/PG_prague_cemetery_003.fbx` | 33.6 | 2020-05-05 | 358,514 | 12,386 | 13.41 × 16.23 × 11.95 | 1001 | 198,432 | 5.5 | 1.04 |
| `PG_prague_cemetery_004/geo/PG_prague_cemetery_004_HR.fbx` | 29.3 | 2020-04-12 | 162,635 | 1 | 11.32 × 26.91 × 5.09 | 1001 | 347 | 5.4 | 0.71 |
| `PG_prague_cemetery_004/geo/PG_prague_cemetery_004_MASTER.fbx` | 708.1 | 2020-04-12 | 2,404,642 | 4 | 21.95 × 29.96 × 10.97 | 1001–1006 | 6,286 | 111.0 | 2.89 |
| `PG_prague_cemetery_005/geo/PG_prague_cemetery_005_HR.fbx` | 12.8 | 2020-04-13 | 49,999 | 4 | 15.83 × 31.26 × 7.73 | 1001 | 529 | 4.8 | 0.66 |
| `PG_prague_cemetery_005/geo/PG_prague_cemetery_005_MASTER.fbx` | 430.7 | 2020-04-13 | 1,429,211 | 2 | 15.94 × 33.65 × 7.81 | 1001–1009 | 2,241 | 82.0 | 2.01 |
| `PG_prague_cemetery_006/geo/PG_prague_cemetery_006_HR.fbx` | 17.3 | 2020-04-12 | 69,531 | 27 | 20.00 × 18.73 × 20.79 | 1001 | 1,107 | 3.3 | 0.67 |
| `PG_prague_cemetery_006/geo/PG_prague_cemetery_006_MASTER.fbx` | 698.9 | 2020-04-12 | 3,999,999 | 48 | 30.68 × 18.73 × 27.72 | 1001–1015 | 4,073 | 118.7 | 4.23 |
| `PG_prague_cemetery_007/geo/bgeo/PG_prague_cemetery_002_HR.bgeo.sc` | 269.4 | 2019-03-02 | 6,436,165 | 34 | 20.58 × 36.93 × 22.19 | 1001–1008 | 7,521 | 42.5 | 4.87 |
| `PG_prague_cemetery_007/geo/fbx/PG_prague_cemetery_007_MASTER.fbx` | 949.7 | 2020-04-10 | 6,436,165 | 34 | 20.58 × 36.93 × 22.19 | 1001–1008 | 7,521 | 171.0 | 5.63 |
| `PG_prague_cemetery_007/geo/fbx/PG_prague_cemetery_007_MR.fbx` | 7.2 | 2020-04-10 | 28,854 | 31 | 20.63 × 36.66 × 22.22 | 1001 | 622 | 2.1 | 0.64 |
| `PG_prague_cemetery_008/geo/PG_prague_cemetery_008_HR.fbx` | 11.4 | 2020-04-12 | 43,110 | 1 | 14.56 × 20.39 × 14.07 | 1001 | 2,460 | 2.2 | 0.65 |
| `PG_prague_cemetery_008/geo/PG_prague_cemetery_008_MASTER.fbx` | 1,481.9 | 2020-04-12 | 4,999,999 | 1 | 14.56 × 20.41 × 14.07 | 1001–1007 | 2,421 | 233.2 | 5.39 |
| `PG_prague_cemetery_008/geo_exports/PG_prague_cemetery_008.fbx` | 3.4 | 2020-05-05 | 43,110 | 1 | 14.56 × 20.39 × 14.07 | 1001 | 2,460 | 0.8 | 0.66 |
| `PG_prague_cemetery_009/geo/PG_prague_cemetery_009_HR.fbx` | 30.8 | 2020-04-12 | 123,485 | 26 | 20.35 × 36.68 × 27.61 | 1001 | 2,299 | 5.1 | 0.72 |
| `PG_prague_cemetery_009/geo/PG_prague_cemetery_009_MASTER.fbx` | 554.5 | 2020-04-12 | 3,999,999 | 26 | 20.35 × 36.68 × 27.61 | 1001 | 2,143 | 345.2 | 3.97 |
| `PG_prague_cemetery_010/geo/PG_prague_cemetery_010_HR.fbx` | 43.5 | 2020-04-12 | 244,576 | 13 | 8.54 × 24.99 × 13.36 | 1001 | 1,104 | 10.8 | 0.76 |
| `PG_prague_cemetery_010/geo/PG_prague_cemetery_010_MASTER.fbx` | 938.5 | 2020-04-12 | 3,185,906 | 2 | 8.52 × 26.59 × 12.85 | 1001–1006 | 4,442 | 145.4 | 3.6 |
| `PG_prague_cemetery_010/geo_exports/PG_prague_cemetery_010.fbx` | 11.3 | 2020-05-05 | 244,576 | 4 | 8.54 × 24.99 × 13.36 | 1001 | 440 | 1.8 | 0.77 |
| `PG_prague_cemetery_012/geo/PG_prague_cemetery_012_HR.fbx` | 636.1 | 2020-04-10 | 3,993,941 | 1 | 12.51 × 20.14 × 15.56 | 1001–1007 | 2,659 | 129.2 | 3.95 |
| `PG_prague_cemetery_012/geo/PG_prague_cemetery_012_MR.fbx` | 8.4 | 2020-04-10 | 121,588 | 1 | 5.96 × 17.98 × 11.10 | 1001 | 448 | 1.9 | 0.67 |
| `PG_prague_cemetery_014/geo/PG_prague_cemetery_014_HR.fbx` | 42.1 | 2020-04-13 | 166,620 | 1 | 26.68 × 33.64 × 20.00 | 1001 | 1,094 | 7.9 | 0.76 |
| `PG_prague_cemetery_014/geo/PG_prague_cemetery_033_MASTER.fbx` | 203.5 | 2020-04-13 | 671,817 | 1 | 49.95 × 33.85 × 45.00 | 1001–1013 | 1,561 | 42.7 | 1.28 |
| `PG_prague_cemetery_015/geo/PG_prague_cemetery_015_HR_01.fbx` | 4,497.0 | 2019-03-08 | 17,007,500 | 1 | 1.00 × 0.98 × 0.10 | 1001–1018 | 38,000 | 735.8 | 17.04 |
| `PG_prague_cemetery_015/geo/PG_prague_cemetery_015_MR_01.fbx` | 42.0 | 2019-03-08 | 228,636 | 1 | 0.97 × 0.96 × 0.10 | 1001 | 1,230 | 8.5 | 0.75 |

All 37 geometry files loaded without errors, and the 6 GB free-RAM guard never fired. The heaviest was 015_HR_01: a 4.5 GB ASCII FBX with **17.0 M tris**, which took **736 s** and **17 GB** peak RAM. 002_HR (11.9 M tris) took 320 s and 10.8 GB. Scan masters are 2.4–17 M tris over 6–18 UDIM tiles (one `Material_10xx` per tile). They are bake sources, not deliverables. 015_HR also has 157 zero-area prims and 38k open edges.

### 2.2 Textures as measured

| Folder | Files | Resolution | Bit depth | Maps | MB | Date |
|---|---|---|---|---|---|---|
| `PG_AD_church_wall_001/flats` | 24 | 8192×8192 | 16 bit float | Height, Normal, concavity, convexity, curvature, normal, occlusion, roughness, specular, vcols | 3,885 | 2020-04-10 |
| `PG_prague_cemetery_001/bake` | 2 | 8192×8192 | 16 bit float, multi-layer | 01_HR_basecolor.1001, emetery_001_HR_.1001 | 448 | 2020-04-14 |
| `PG_prague_cemetery_001/textures/PG_prague_cemetery_001_set_000/base` | 10 | 8192×8192 | 16 bit | Ambient_occlusion, Base_Color, Glossiness, Height, Metallic, Mixed_AO, Normal, Normal_DirectX, Roughness, Specular | 804 | 2020-04-14 |
| `PG_prague_cemetery_001/textures/PG_prague_cemetery_001_set_000/ue4_16b_packed` | 3 | 8192×8192 | 16 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 502 | 2020-04-14 |
| `PG_prague_cemetery_001/textures/PG_prague_cemetery_001_set_000/uni_16b_standard` | 3 | 8192×8192 | 16 bit | AlbedoTransparency, Normal, SpecularSmoothness | 454 | 2020-04-14 |
| `PG_prague_cemetery_001/textures/PG_prague_cemetery_001_set_001/ue4_16b_packed` | 3 | 8192×8192 | 16 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 618 | 2020-04-12 |
| `PG_prague_cemetery_001/textures/PG_prague_cemetery_001_set_002` | 3 | 8192×8192 | 16 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 313 | 2020-04-10 |
| `PG_prague_cemetery_001/textures/set_01/ue4_packed_4k` | 3 | 4096×4096 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 67 | 2020-05-04 |
| `PG_prague_cemetery_002/textures/PG_prague_cemetery_002_set_01/8k_packed` | 3 | 8192×8192 | 16 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 534 | 2020-04-09 |
| `PG_prague_cemetery_002/textures/PG_prague_cemetery_002_set_01/8k_unity` | 3 | 8192×8192 | 16 bit | AlbedoTransparency, Normal, SpecularSmoothness | 478 | 2020-04-09 |
| `PG_prague_cemetery_002/textures/PG_prague_cemetery_002_set_01/ue4_packed_4k` | 3 | 4096×4096 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 66 | 2020-05-04 |
| `PG_prague_cemetery_002/textures/PG_prague_cemetery_002_set_02/set_02_8k_packed` | 3 | 8192×8192 | 16 bit | AlbedoTransparency, Normal, SpecularSmoothness | 607 | 2020-04-11 |
| `PG_prague_cemetery_002/textures/PG_prague_cemetery_002_set_03/ue4_16b_packed` | 3 | 8192×8192 | 16 bit | AlbedoTransparency, Normal, SpecularSmoothness | 609 | 2020-04-12 |
| `PG_prague_cemetery_003/textures/PG_prague_cemetery_003_set_001/ue4_16b_packed` | 3 | 8192×8192 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 287 | 2020-04-12 |
| `PG_prague_cemetery_003/textures/PG_prague_cemetery_003_set_001/ue4_packed_4k` | 3 | 4096×4096 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 78 | 2020-05-04 |
| `PG_prague_cemetery_004/textures/PG_prague_cemetery_004_HR/set_01/ue4_16b_packed` | 3 | 8192×8192 | 16 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 588 | 2020-04-12 |
| `PG_prague_cemetery_004/textures/PG_prague_cemetery_004_HR/set_01/ue4_packed_4k` | 3 | 4096×4096 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 61 | 2020-05-04 |
| `PG_prague_cemetery_004/textures/PG_prague_cemetery_004_HR/set_02/ue4_16b_packed` | 3 | 8192×8192 | 16 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 521 | 2020-04-12 |
| `PG_prague_cemetery_005/texture/hr/ue4_packed` | 3 | 8192×8192 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 308 | 2020-04-14 |
| `PG_prague_cemetery_005/texture/set_01` | 3 | 4096×4096 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 59 | 2020-05-05 |
| `PG_prague_cemetery_006/textures/PG_prague_cemetery_006_HR/set_01` | 3 | 8192×8192 | 16 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 639 | 2020-04-12 |
| `PG_prague_cemetery_006/textures/PG_prague_cemetery_006_HR/set_01/ue4_packed_4k` | 3 | 4096×4096 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 79 | 2020-05-04 |
| `PG_prague_cemetery_007/textures` | 3 | 4096×4096 | 16 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 146 | 2020-04-11 |
| `PG_prague_cemetery_008/textures/set_001` | 3 | 4096×4096 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 91 | 2020-05-05 |
| `PG_prague_cemetery_008/textures/set_01/4k` | 3 | 4096×4096 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 91 | 2020-05-05 |
| `PG_prague_cemetery_009/textures/PG_prague_cemetery_009_HR/set_01/ue4_16b_packed` | 3 | 8192×8192 | 16 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 569 | 2020-04-12 |
| `PG_prague_cemetery_009/textures/PG_prague_cemetery_009_HR/set_01/ue4_packed_4k` | 3 | 4096×4096 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 75 | 2020-05-05 |
| `PG_prague_cemetery_010/textures/PG_prague_cemetery_010_HR/set_01` | 3 | 8192×8192 | 16 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 654 | 2020-04-12 |
| `PG_prague_cemetery_010/textures/PG_prague_cemetery_010_HR/set_01/ue4_packed_4k` | 3 | 4096×4096 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 80 | 2020-05-05 |
| `PG_prague_cemetery_012/textures` | 3 | 8192×8192 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 249 | 2020-04-11 |
| `PG_prague_cemetery_012/textures/set_01` | 3 | 4096×4096 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 72 | 2020-05-05 |
| `PG_prague_cemetery_014/textures/hr/set_01` | 3 | 8192×8192 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 216 | 2020-04-14 |
| `PG_prague_cemetery_014/textures/set_01/ue4_packed_4k` | 3 | 4096×4096 | 8 bit | BaseColor, Normal, OcclusionRoughnessMetallic | 70 | 2020-05-05 |
| `textures` | 1 | 8192×8192 | multi-layer | ague_cemetery_016_HR | 2,019 | 2019-03-13 |

**Normal-map handedness (measured).** Green channels were correlated over a 64-row band. 001 `ue4_16b_packed/…Normal` is identical to `base/1001_Normal_DirectX` (corr +1 on G). 001 `uni_16b_standard/…Normal` has G inverted against both (corr −0.92). 002 `8k_packed` vs `8k_unity` is an exact G flip (corr −1.000). So **UE4-preset exports = DirectX, Unity-preset exports = OpenGL**, as the Substance presets imply. ⚠ 001's `base/1001_Normal.png` is **not** the OpenGL twin of `1001_Normal_DirectX`: G correlates **+0.92**, so it has the same handedness and a different layer stack. Do not label it OpenGL. Every map except the two Unity sets is DirectX. The spec wants **OpenGL in USD/Blender**, so a G-flip belongs in the pipeline.

**Colour-space tags.** `iinfo` reports `srgb` for every PNG, including Normal and ORM. PNG carries no tag, so this is the reader's default. The exporter must tag BaseColor = sRGB and Normal/ORM/Height = raw/non-colour (USD `inputs:sourceColorSpace = raw`). EXRs are linear float16 (church wall) or float32 (016).

---

## 3. Blockers and questions for the owner

**Blocks sale until resolved**
1. **015 has no exported textures.** Only the .spp exists (2.8 GB, 2020-05-05). Export the maps from Substance, or drop 015 from v1. Its game mesh is also normalised to about 1 unit (0.97 × 0.96 × 0.096: a flat plaque/relief facing +Z), so its real size is unknown.
2. **The church wall has no BaseColor.** The `flats/` EXRs are bake utilities (bent normal, concavity, convexity, curvature, height, normal, occlusion, object-space normals, roughness, specular, `vcols`) at 8K × 2 UDIMs, float16, mip-mapped. `vcols` (a vertex-colour bake) is the only colour source. Either confirm that `vcols` is the intended albedo or re-texture it. The game mesh is 2,084 tris, so it is a normal/displacement-driven backdrop panel and not a standalone prop.
3. **Scale is not real-world on any asset** (§4.1). One real measurement per asset (or per capture session) is needed before the spec's "metres, real-world" claim can be made.
4. **002's game mesh is 100× larger than its siblings** (1,360 units tall vs 15–38). This is a separate scale error on top of item 3.

**IP / content: questions only, not decided here**
5. **Inscriptions and personal names.** Lettering is visible on the downsampled basecolour atlases of **009** (a full script-lettered inscription panel), **004** (lettering bands around the ornamented arch stone) and **001** (a partly legible plaque, "…WIT…"). Other assets may carry lettering that is unreadable at thumbnail size. *Question:* are personal names on real graves acceptable in a commercial kit, or should the lettering be cloned out of BaseColor + Normal + Height? This is also a dignity question, not only a legal one.
6. **Which cemetery, and on what terms was it photographed?** Some Prague cemeteries are run by institutions with photography and commercial-use rules. *Question:* where were these captured, and was commercial reuse of the captures permitted?
7. **Sculptural works.** **012** is a winged-angel sculpture, and several others carry carved ornament. If any sculptor died less than 70 years ago, a 3D likeness could still be protected, and freedom-of-panorama rules may not cover 3D reproductions. *Question:* dates or artists, if known.
8. **"AD" in `PG_AD_church_wall_001` / `AB_AD_church_wall_rebuild_001`.** What does AD stand for, and is it a location or client marker that should not ship?
9. **011 and 013:** never captured, lost, or held back?

---

## 4. Common pipeline fixes, written as a future AssetBash HDA / TOPs batch

One TOP network (working name `AB_PhotoscanPublish`) with one work item per asset, driven by a small per-asset manifest (`asset.json`: canonical texture-set folder, scale factor, class hero/dressing, kit name, zone names). Every stage below is deterministic and needs no hand edits; the only manual inputs are the manifest values.

### 4.1 Scale to metres (one owner input per asset)
- **Finding:** no asset is in metres. 12 of 13 cemetery game meshes are **15.8–38.6 units tall**. Read as metres (the Houdini default) they would be 15–38 m monuments, which is implausible. Read as cm (the FBX label) they would be 16–39 cm, which is too small, and several include ground patches. At **×0.1** they become **1.6–3.9 m tall and 0.6–2.8 m wide**, which fits headstones, tomb chests and grave plots. **002 needs ×0.001** to land in the same range (1.36 m). The ×0.1 factor is an inference, not a measurement. (Several crop bounds are exact foot multiples, 2.1336 = 7 ft, 7.3152 = 24 ft, 9.144 = 30 ft, so the scenes were trimmed on a feet grid. That says nothing about the scan's own scale.)
- **Stage:** `xform` (uniform scale = `manifest.scale_to_m`), then a guard that fails the work item if the height falls outside the family range (headstone 0.4–2.5 m, monument/tomb 1–5 m, plot footprint ≤ 6 m). This is the §4.8 "bbox inside expected range" check.
- **Church wall** (11.2 × 14.8 × 1.45 units) is ambiguous: a 15 m façade section at ×1, or a 1.5 m wall panel at ×0.1. Owner call.

### 4.2 Pivot to ground-contact centre
- **Finding:** no asset meets §4.3. Base Y ranges from **−11.9** (004, centred vertically) through about 0 (003, 006, 008, 014) to **+6.4** (005, floating). XZ centres are off-origin by up to 7 units (003). The bottoms of 006 and 014 are exact box-clip planes, which is good for grounding.
- **Stage:** `matchsize` (justify X/Z centre, Y min) → origin. For plots with a captured ground patch (001, 009 and others whose atlases show leaf litter), use the 2nd-percentile Y of the ground zone instead of the absolute min so that one stray vertex does not sink the asset.

### 4.3 Geometry clean-up
- **Floaters:** 007 (30 tiny pieces), 006 (26), 009 (25), 010 (12), 005 (3), 002 (1). Use `connectivity` → drop pieces under X % of total area → `blast`. Do not use KeepLargestPiece blindly: 001/009 plots may legitimately be several disconnected monuments.
- **N-gons > 4:** 015 (219), 001 (147), 012 (45), 004 (25), 014 (1). Fix with `divide` (convex) or triangulate. The §4.3 topology rule fails today on these five.
- **Non-manifold edges:** 007 (18), 015 (9), 003 (2). **Zero-area prims:** 015 (2), 008 (2), 003 (2). Fix with `clean` (remove degenerate, fix overlaps).
- **Open edges:** every mesh is open at the ground cut (347–5,094 boundary edges). That is normal for set dressing. Optionally run `polycap` on the base loop so the asset can sit on any surface. Do **not** try to make the scans watertight.
- **003 `geo_export/PG_prague_cemetery_003.fbx` is unwelded at UV seams:** 12,386 pieces and 198,432 open edges, against 1 piece and 5,094 open edges for the same mesh in `geo/`. Never ship it. 010's `geo_exports` copy has the same triangle count as 010_HR but fewer floaters (4 vs 13 pieces), so prefer it.
- **Missing normals on 012:** `normal` SOP (cusp ~60°), or transfer from the scan master.
- **Strip DCC attributes:** `fbx_translation/rotation/scale` (identity everywhere), `varmap`, `coverage`, `numnonpacked`, `Material_100x_group` groups, `tangentu/v`, `Cd/Alpha` (003 export), and `name` values such as `uvlayout4`, `attribdelete2`, `file1`, `transform1`. Write a canonical `s@name` per zone (for example `Stone`, plus `Ground` where a plot has soil) so that ZoneAudit (§4.8 of the plan) passes. Collapse 003's 8 legacy materials to one.

### 4.4 Polycount tiers and LODs
- The plan's §4.3 tiers (≤ 5k / 15k / 40k) were written for procedural street props. Photoscans need their own tier. **Proposed [EST]:** hero LOD0 ≤ 150k tris (Nanite-friendly); set-dressing LOD0 ≤ 50k. **Over the hero cap today:** 003 (359k), 010 (245k), 015 (229k), 001 (216k). **Over the dressing cap, if classed as dressing:** 014 (167k), 004 (163k), 009 (123k), 012 (122k), 006 (70k).
- **Stage:** `polyreduce` with keep-boundaries and keep-UV-seams → LOD0 at the tier cap, LOD1 50 %, LOD2 15 %, LOD3 card or box for anything over 3 m (as in §4.3). For any asset decimated hard at LOD0, re-bake the normal from the scan master (masters are listed in §2.1). LOD1+ reuse the LOD0 texture set.
- 003's `LR_01…LR_054` chain (71k / 12k / 5.7k / 2.7k / 1.3k tris) has **a separate UV layout per LOD** (`uvlayout1…5`), so the 003 textures do not fit it. Regenerate the chain instead of shipping it.

### 4.5 Collision + lightmap UV
- **UCX:** convex decomposition (Houdini `Convex Decomposition` SOP) with hulls < 255 tris, named `UCX_<Asset>_##`. Plots (001, 009) get one hull per monument plus one flat hull for the ground.
- **UV1 / lightmap:** `uvlayout` into a second attribute (`uv2`), non-overlapping, padded for 2K. None exists today.

### 4.6 UV and texel checks
- **Measured:** every game mesh's UVs sit in 0–1 (max 1.0009: a few verts are 0.001 over, so clamp them), in one tile, with **59–80 % packing** by summed UV area. That is good for photoscans.
- **Texel density at 4K, ×0.1 scale [EST because scale is assumed]:** 670–1,660 px/m. Below the plan's 1,024 px/m target: 009 (669), 007 (759), 014 (826), 005 (953), 001 (960). 8K masters exist for every asset except 007 (4K only), 008 (4K only) and 015 (none).
- **Stage:** texel-density report per asset with a ±15 % band (§4.8), plus a raster overlap test (rasterise UV triangles into a 1K buffer and count double hits) to close the overlap question this audit left bounded but open.

### 4.7 Textures: canonical set, rename, convert, tier
- **Pick:** one canonical folder per asset from the manifest; everything else goes to archive.
- **Rename** to `AB_<Kit>_<Asset>_<Map>_<Res>.<ext>` (PascalCase, e.g. `AB_PragueCemetery_Monument004_BaseColor_4K.png`). Drop `DefaultMaterial`, `.bgeo.sc`, `HR`/`MR` and the `1001_` prefix.
- **Maps to ship:** BaseColor (sRGB) · Normal **OpenGL** (USD/Blender) and **DirectX** (UE) via a G-flip of the existing DirectX map · ORM packed (all UE4 sets already have it) plus split Roughness/AO for the MaterialX path · Height where it exists (only the 001 base set and the church wall). Height stays optional per spec.
- **Tiers:** 8K master (16-bit PNG/EXR, archive) → 4K hero and 2K default (8-bit colour, 8- or 16-bit normal) → JPG preview. Use `iconvert` or COPs, with no sharpening on normals.
- **Delighting check (quality, not a blocker):** several atlases (007, 001, 004) show directional shade or cavity darkening baked into BaseColor. Add a metric (mean luminance of up-facing vs down-facing texels) and flag outliers for a delight pass.

### 4.8 Export
- **USD component** per asset: `geo` (LOD variant set, `proxy` purpose = LOD2, `render` = LOD0), `mtl` (MaterialX standard_surface + UsdPreviewSurface fallback), `metersPerUnit = 1`, `upAxis = Y`. Validate with `usdchecker` (it ships in 22.0.368/bin).
- **FBX (binary 7.x)** per asset in cm for UE with `_LOD0…_LOD3` + `UCX_`; OBJ LOD0 fallback; `LICENSES.json` row per texture (source = own capture, date, location; see question 6).

### 4.9 Effort to build the batch [EST]
About **16–24 h** to build `AB_PhotoscanPublish` once (TOPs + 6–8 SOP stages + exporters + QA report). Much of it overlaps the plan's P0 pipeline and counts against that budget.

---

## 5. Proposed kit

**Name [EST]:** *AB Old-World Cemetery, Vol. 1: Prague Photoscans.* "Gothic" is the folder name, but the content reads as 18th–19th-century central-European cemetery monuments, so the kit is named after what buyers will search for.

| Role | Assets | Why |
|---|---|---|
| **Hero** (8K + 4K, LOD0 ≤ 150k, turntables) | 001 (multi-tomb plot with ground), 004 (ornate arched headstone), 007 (tall mossy monument group), 009 (pediment tomb plot), 012 (winged angel) | Largest silhouettes and the richest carving/ornament on the atlases; 001/009 include their own ground, so they drop in as finished vignettes |
| **Set dressing** (4K + 2K, LOD0 ≤ 50k) | 002, 003, 005, 006, 008, 010, 014 | Repeatable mid-size monuments to fill rows around the heroes |
| **Inserts / modules** | 015 (relief plaque, once textured), church wall (backdrop panel, once BaseColor is settled) | Wall and plaque pieces let buyers build an enclosure |
| **Not in v1** | 016 (ortho render only, no geo), 011/013 (absent) | |

Hero vs dressing is a **first pass from measured size/detail and the atlas thumbnails only**; no turntables were rendered. The owner should re-rank after seeing LOD0 renders. If the inscription question (§3.5) goes the conservative way, 009 and 004 need lettering removal before they can stay hero.

**Fit to the plan:** this is a fourth kit outside the plan's first three (§4.1 there). It is a natural candidate for an early Fab/Superhive listing because it needs no procedural tooling, only the publish batch in §4. Delivery should follow §4.6 of the plan: a USD master zip plus per-DCC zips, with no .spp files.


---
_Totals: per-asset estimate 37 h (14 assets). Generated from `gothic_audit_v001.json`. Tooling: hython 22.0.368, iinfo, OpenImageIO 2.5.18 (inside hython). Nothing under `U:/FinalAssets` was written._
