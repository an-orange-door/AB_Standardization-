# Study: AB::ModulesCyberPunk::2.0 (unit wall-panel library; the only Modules library a building nests)

Source `Sops/Modules/AB.ModulesCyberPunk.2.0.hda`, label "AB Modules Cyber Punk", 1017 nodes (48 subnets).
Description `networks/ModulesCyberPunk.md`; check `networks/ModulesCyberPunk.check.md`: FAIL 493 (H1 173,
H2 9, H3 309, H5 1, H6 1), REVIEW 83 (R7 69, R1 14), INFO 8. Pass 3, group F.

## 1. What it is — the catalogue
Thirteen wired facade panels `WallBase_001..013` (root subnets) plus two unwired prototypes `WallBase_014`,
`WallBase_015`. Every wired module is one kind: a **flat wall panel** (no corners, cornices, roof or door
pieces). Each subnet has three outputs, relayed through nulls `WB_0NN_01/02/03` to three root switches.

| module | nodes | how it is made (evidence) |
|---|---|---|
| 001 | 11 | procedural: `grid4` 1 × 1 xy, `r 0 180 0`, 2×2 — a blank panel |
| 002, 003 | 35, 40 | procedural with typed sketch values: `grid4` 1 × 1 → `knife1..4` (origins `-0.4 0.3`, `0.3 0.3` diag) → `polyextrude1` inset 0.005 → `polyextrude2` dist −0.1 → groups `Fronts` (normal), `CP_WallBase_00N`, `CP_WallEmits_00N` (C4 `opname`) |
| 004, 006 | 107, 100 | hand-modelled: `edit`/`polysplit`/literal-list bevels (H1 40 / 17, H3 34 / 32) |
| 005 | 172 | hand-modelled + locked `subnet1/subnet3/blast4.data`, `fuse3.data`; `transform2 scale 10` about `$XMIN $YMIN` |
| 007 | 73 | mixed: locked hand `curve1` (`curve1.data`, T9), `circlefromedges1`, `attribvop1` density, `transform1 scale 0.62` |
| 008 | 17 | **baked**: `subnet1/file1` locked (`file1.data`) |
| 009, 010 | 81, 68 | **baked**: locked `subnet1/subnet2` (`subnet2.data`) wrapping a hand-edit history |
| 011 | 128 | hand edits ending in locked `subnet2/subnet1/edit2` (`edit2.data`) + nested `AB::FlangeGenerator::2.0` |
| 012, 013 | 38, 21 | **baked**: locked `subnet2/subnet1` (`subnet1.data`) |
| 014, 015 (unwired) | 30, 31 | procedural prototypes: `grid1` **10 × 10** with knives `ch("../grid1/sizex")*0.5 - 1` — the one parm-linked recipe, never wired |

Sizes: modules are authored or normalised to **1 × 1 unit** in the xy plane (grid `size 1 1`;
`WallBase_008/transform2 s = 1/$SIZEX 1/$SIZEY 1`; `WallBase_011/transform6 s = 1/$SIZEX 1 1`). Depth is not
normalised (relief −0.1 in 002/003). The consumer scales by 10 (FuturisticBuildings `FT_Style_02/transform7
scale 10`) — so a module is a **10 m panel in use** (inference from the consumer).

## 2. Construction
- Procedural modules (001–003): grid panel → knives at typed fractions → inset/extrude recess → role groups
  named after their node (C4) → UV per role (`uvunwrap` fronts spacing 0 / sides 0.1) → `uvlayout` → `normal`
  cusp 22 → **colour as material class**: `color1` red on `CP_WallBase_00N`, `color2` green on
  `CP_WallEmits_00N` → groups deleted → `attribcreate1 name = CP_WallBase_00N` (A9 frame-and-panel by
  knives, with absolute rather than parm-linked knife positions — B7 counter).
- Hand modules (004–007, 009–011): poly-modelling sessions kept as nodes (T14), like ArchitecturalPlantOns.
- Baked modules (008–013): `file` nodes whose path is **`chs("../../SC001_CityFronts_00N/sopoutput")`** —
  ROP nodes that do not exist in the asset (T3). They cook only because the file node or an enclosing subnet
  is locked (`.data`). If anyone unlocks them, they read nothing.
- Normalisation is **per module, inconsistent**: 008 `1/$SIZEX 1/$SIZEY` + `-$CEX`; 011 `scale 0.1` → `-$CEX
  -$CEY` → `1/$SIZEX` (x only); 005 `scale 10` about the min corner; 010/012/013 `-$CE*` centring inside the
  locked subnet; 001–003 are born centred. No module sets back-on-z = 0 explicitly.
- `WallBase_011/transform3` places the nested flange at typed `t = 4.5315 1.7415` (R1, real hand placement).

## 3. Selection and delivery
- `MastertModuleSwitch` (integer, range 1–13) → root `switch1 input = ch("../MastertModuleSwitch") - 1`;
  `switch2`/`switch3` follow `ch("../switch1/input")`. 13 inputs = 13 entries: no T5 overrun.
- `newparameter` "Align Modules" (default **on**) → `switch4` → `merge1` of all 13 → `attribdelete Cd` →
  `labs::align_and_distribute` contact sheet. **Default output0 is the contact sheet, not a module.**
- Three outputs: `output0` = module (or sheet); `output1` = the same module in 12 of 13 (005: `polyreduce1`
  30 % — a low LOD); `output2` = a `bound1` box in 003, 004, 006–013; the module itself in
  001/002, the reduced mesh in 005. *Inferred* intent: 0 = hero, 1 = LOD, 2 = proxy/collision — realised
  for one module only.
- Not packed. Pivot: centre of the panel (grid at origin; `-$CEX` / `-$CEY` in the normalised ones),
  matching the consumer, which copies onto collapsed primitive centroids.

## 4. Fragility
- FAIL H1/H3 (482) are the hand-modelling history: content, but stored as live nodes. Many sit **inside
  locked subnets** (009, 010, 012, 013) and never cook — checker over-counts (it does not treat a locked
  subnet as a leaf).
- H2 ×9 locked data = the real content. H6 ×1 `WallBase_003/SP_WallModule_003` `rop_fbx` →
  `Z:/FBX/Geometry/Urban/Architecture/Modules/CyberPunk/$OS/$OS.fbx` (dead branch, export ×100 scale).
- H5 `labs::align_and_distribute` on the **default** output path (T13) — live unless the parent turns it off.
- T3 ×6: `SC001_CityFronts_008..013/sopoutput` missing. T9: `WallBase_007/curve1.data`. C5: constant
  `switch3 input 0` (001), `switch2 input 0` (002) park a `u@st = (vector2) v@uv` wrangle branch.
- I-convention: parm named **`newparameter`** (leftover default) and `Mastert` misspelling (I).

## 5. Interface
Two parms only, both promoted: `MastertModuleSwitch` (1–13) and `newparameter` (Align Modules). No size,
depth, seed, LOD or style parms. A parent addresses a module by setting `MastertModuleSwitch` and turning
`newparameter` off — exactly what FuturisticBuildings does. For artists: a menu with module names, a depth
parm, and default Align off are the minimum.

## 6. Output contract
- `s@name` = **`CP_WallBase_001..013`** — one value per module: a **piece id** (packing key), not a shading
  zone. Shading classes travel in **`Cd`**: red (1,0,0) = base, green (0,1,0) = emissive
  (`CP_WallEmits_00N` group, deleted before output), blue (0,0,1) = third class in 011 (flange, `color6/8`).
  So the library's "zones" are colours, contradicting the `s@name` zone standard.
- Groups: all deleted (`groupdelete *`). Detail attribs deleted (`attribdelete dtldel *`). `uv`, vertex `N`.
  `uv1` in 009 (`attribcopy1`). No attach points, no native-size record.

## 7. Release view
Rename `newparameter`/`MastertModuleSwitch`, make the selector a menu, default Align off, replace the Labs
node; restore the six `SC001_CityFronts_*` sources or replace the file nodes with stashes (and strip the
dead edit history inside locked subnets); convert colour classes to `s@name` zones (`WallBase`,
`WallEmissive`, `Metal`) while keeping the piece id in a separate attribute; one normalisation rule
(unit width and height, back on z = 0, centred); record provenance of the baked panels (scene "SC001").

## 8. Lessons
- A module library needs **one** normalisation step at its output, not one per module.
- Keep piece id and shading zone in different attributes; colour is not a zone.
- The unwired 10 m prototypes (014/015) are the right direction: knives tied to `sizex`, so a panel can be
  rebuilt at any module width.
- An integer selector with a "−1" offset invites off-by-one consumers (see §9).

## 9. Cross-tool contract
(a) Nests `AB::FlangeGenerator::2.0` ×1 (`WallBase_011/FlangeGenerator1`, locked, live; `flange_height 0.8`,
`flange_depth 0.7`, `Bevel_Options 0`, `setinset 0 0`) and `labs::align_and_distribute` ×1 (live by
default). No AOD types, none missing. (b) Consumes nothing (no inputs used). (c) Emits as §6.
(d) **Consumed by `AB::FuturisticBuildings` `FT_Style_02/ModulesCyberPunk2`** (the only building nesting
any Modules library): `MastertModuleSwitch = point("../forMainWalls", 0, "WallModuleSwitch", 0)`,
`newparameter off`; `attribcreate1 WallModuleSwitch = int(rand($PT)*12)` (0–11) → **off by one**: value 0
→ switch −1 (clamps to module 001, *inferred*), so 001 is picked twice as often and **012, 013 are never
picked**; `transform7 scale 10`; copied to collapsed panel centroids (`primitive2 s 0`, `upvector @N`) in a
per-piece for-each; `asign_instance_id i@id = iteration`. Only `output0` is used. The nest is live only for
`FT_BuildingStyle = 1` ("FT 02"; root `switch1`); the default style 0 does not use the library (traced
upstream from `FT_Style_02/output0`).

## 10. Lessons for the fix
Feed the consumer's random index through `fit`/`% nmodules + 1` from the library's own count (detail attr
`module_count`), never a typed `12`.
