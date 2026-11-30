# Study: AB::ArchitecturalPlantOns::2.0 (a hand-modelled ornament library wrapped as an HDA)

Source `Sops/PlantOns/AB.ArchitecturalPlantOns.2.0.hda`, 748 nodes in 33 subnets. Description
`networks/ArchitecturalPlantOns.md`; check `networks/ArchitecturalPlantOns.check.md`: FAIL 423 (H1 201,
H2 8, H3 214; live 351), REVIEW 103, INFO 9; 111 findings in dead branches. Pass 2, group C.

## 1. What it makes
Classical/Art-Deco facade ornaments ("plant-ons": applied mouldings, medallions), rosettes and a fireplace
surround, chosen by `PlantOnStyle` (Classic / Rosettes / Art Deco / Fireplaces). Each item is a modelling
session preserved node-by-node: the census is dominated by `polyextrude` 101, `blast` 91, **`edit` 77**,
**`polysplit` 47**, `knife` 32, `polybridge` 13, hand `curve` 8 — box/poly modelling, not profile thinking.
Unwired at root: `GT_plant_on_001` → `GT_PO_001` (gothic tile), `subnet1` (locked data),
`WoodPaneling_001` → `WoodPanelingOut_001`.

## 2. Interface
`PlantOnStyle` → root `switch1` (4 inputs, every entry has a branch). `ClassicalStyleSwitch` (0–10) →
`ClassicalPlantOns/switch1` (4 inputs: `CL_PlantOn_001`, `CL_PlantOn_002`, `PO_ROUND_OUT_01`,
`PO_ROUND_OUT_02`); `DecoStyleSwitch` (0–10) → `ArtDecoPlantOns/switch1` (2 inputs). The 0–10 ranges
promise more variants than exist (values above 3 / 1 clamp — inference). Rosettes and Fireplaces have one
item each; no size, depth or detail parms.

## 3. Order of construction (per item)
Item subnet = stages chained as unnamed `subnetN`s, e.g. `ArtDecoPlantOns/ad_plant_on_001`: `subnet4`
(starts from `curve1`, typed coords `5,6,0 4.6,6,0 ...`, then `edit1`...) → `subnet2` → three resolution
branches `subnet3` → `HR_OUT`, `subnet5` → `MR_OUT`, `subnet1` → `LR_OUT` → **`switch_Resolutions input
= 1`** (MR hard-set; HR/LR hand-built LODs kept beside it) → `reverse1` → `transform1` (`t = -$CEX -$CEY
-$ZMIN`, **`s = 1/$SIZEX`** with y/z following `ch("sx")`: unit-width normalisation, back face on z = 0) →
`normal1` (cusp 22) → `uvunwrap2` → `uvlayout2` → `attribdelete1` → `output1` (output index **1**, display
flag set on it). `AD_PO_001` nulls → object merges → style switch → `output0`.
Rosettes `rosette_001_HRE`: hand-drawn NURBS profile `curve1` → `resample` (100) → `refine` → `revolve::2.0`
(lathe) plus a `circle` arc bead — the one profile-driven item. Fireplace: `subnet2/...` (74 + 31 + 31
nodes) → `polybevel1` on a **literal edge list** (`p222-216-219 p225-219 ...`) → `blast3/4/5/6` by
primitive ranges (`0-7 171-176 340-395`, `114-157 276-319`) to split UV regions.

## 4. Technique
Interactive poly modelling recorded as nodes (polysplit, edit, knife, bridge). One pipeline idea worth
keeping: **HR/MR/LR resolution branches + an HR export to bakers** — `subnet3/AD_PO_001_HR` (`rop_geometry`
to `$JOB/bgeo/arch/plant_ons/ad/...`), `AD_PO_001_HR_KNALD` (bake source) and `AD_PO_001_HR_MARI`
(`rop_alembic`, Mari paint source): high-res for baking, mid-res shipped (inference from ROP names).

## 5. How it stays procedural (it does not — classes of finding)
- **H1 `edit` x77 / `polysplit` (201 FAIL)**: real hand edits; the models only exist as these edits. As a
  generator this fails Jordan's rule; as *content* it is a frozen library that should be stored as geometry
  (like PlantOnsFuturistic), not as 700 live nodes that re-cook every time.
- **H3 literal component lists (214)**: blasts and bevel/edge groups by number on the hand-built topology.
  They are consistent with the edits (the topology never changes), so they do not break at cook — but they
  are unmaintainable; converting the library to stashed geometry removes them.
- **H2 (8)**: locked subnets/file data (e.g. root `subnet1`, `GT_plant_on_001/LockedCurve1/2`), mostly dead.
- **R7 (65)**, R1 (29), R2 (8) follow the same pattern (hand topology, typed curves).
- Dead weight: `GT_plant_on_001`, `WoodPaneling_001`, `subnet1` (most of the 111 dead findings) and the unused HR/LR
  branches.
- `$JOB/...` paths in ROPs and the gothic `file` nodes (`$JOB/bgeo/arch/gothic/details/...`) — not AB
  variables; H6 does not flag `$JOB` (inference: the checker only flags drive letters).

## 6. Output contract
Unit-width, back-on-z=0, centred pieces with `uv` and vertex normals. **No `s@name`, no material, no
groups kept, no attach data.** The only `name` node (`name1 = group1`) is inside a modelling stage.

## 7. Idioms
**Unit-size normalisation with back face on z = 0** (ready to stick on a wall) · **HR/MR/LR switch** ·
**HR → bake ROPs** · **style switch per category + `*_OUT` nulls + object merges (C1)**.

## 8. Weak spots
Everything is hand modelled and re-cooked live; LOD branches hard-set; variant ranges overstate content;
subnet output index 1 reached through the display flag (fragile if the flag moves — inference); no zones.

## 9. Cross-tool contract
(a) No nested HDAs. (b) Consumes nothing. (c) Emits one ornament, unit width, origin at back-centre, `uv`.
Not nested by any group-C tool.

## 10. Lessons for a new tool in Jordan's style
- Hand-modelled hero ornaments are **content**: model once, stash/save as geometry with `s@name` and an
  attach frame; keep the HDA as a picker (cf. PlantOnsFuturistic) — and respect the product thesis
  "don't proceduralise what he models faster".
- Where an ornament is a profile (rosette, moulding), build it as profile + revolve/sweep (A1/A2) instead.
- Keep the unit-size + back-face-at-z=0 normalisation; it is the placement contract a facade tool needs.
