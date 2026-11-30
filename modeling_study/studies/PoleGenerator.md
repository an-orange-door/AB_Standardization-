# Study: AB::PoleGenerator::1.0 (pole recipe shared with StreetSignGenerator 3.0 and CommercialSignGenerator 4.8)

Sources `Sops/Signs/AB.PoleGenerator.1.0.hda` (139 nodes) and `Sops/Signs/AB.StreetSignGenerator.3.0.hda`
(181 nodes; 3.0 was cut from 693 nodes on 2026-08-14 by replacing `CreateSignGraphics` with
`AB::SignLibrary`). Checks: Pole FAIL 0, REVIEW 12 (live 7); StreetSign FAIL 0, REVIEW 16 (live 9).
Studied together because **PoleGenerator's `CreateRoundPole`/`CreateSquarePole` are the same sub-networks
as StreetSign's `CreatePoles/CreateRoundPole`/`CreateSquarePole`** (same node names, same literals
`scale 1.2/0.8`, `sy 0.95`, `ry 90`) and the same pair also sits in CommercialSignGenerator's
`CreatePoles` — one pole recipe copied into three tools rather than nested as one HDA.

## 1. What they make
- PoleGenerator: a sign post, round (12-division NURBS circle, radius `PoleSize` 0.1) or square, height
  `PoleHeight` 3 m, with a flared cap; no sign. Has an unused `cop2net` `ImageProcessing` with a stored
  `.cop2` raster named `SignMaker__4_8_Metal_RuggedIron_2k_s_tga` (R8) — lineage residue.
- StreetSignGenerator: a pole (`st_pole_shape` Round / Square / …, `pole_thick` 0.1, `pole_hgt` 3) carrying
  a primary sign (`PrimarySignScale` 0.75) and optional second sign (`SecondarySignScale` 0.5), each from
  `AB::SignLibrary`, with front bolts from `AB::HardwareMaker`.

## 2. Interface
Both open with the standard block (`MaterialStyle`, `AddUVLayout`, `AddLightmapUVs`/`DCCEngine`, `VisUVs`,
`AddNameAndPack`, `DelMatPaths`, `ColorMaterialID`, `ToolModeOn`) then a flat list sectioned by
`label`/separator parms; StreetSign adds Primary/Secondary sign folders identical to HighwaySign's
(Set/Shape/Sign with the same Python callback) and `LibraryFile` `$ASSETBASH/config/signs_library.csv`.
Naming is mixed: `st_pole_shape`, `pole_thick`, `pole_hgt` (snake) beside `PrimarySignScale` (Pascal).

## 3. Order of construction
Pole (round): `circle2` (zx, rad `PoleSize`) → `transform1` (`ty = PoleHeight`) → chained xforms that
**scale the section about its own centroid** (`p = $CEX $CEY $CEZ`; `scale 1.2` → `ty PoleSize` → `scale 0.8`)
→ merge the stack → **`skin`** (polys) = the cap; `skin` of base+top circles = the shaft → `convert` →
merge via `MainPoleIn1/2` object merges of `MainPoleOut`/`PoleTopOut` → `fuse` → `EdgeBev1` (group edges by
angle) → `polybevel` (0.01, round, 3 div) → `normal` → `groupdelete *` → `attribcreate name=PoleMetalRound`
→ `material` (`../../mats/Metal_Galvanized_01`) or `attribcreate unreal_material` (switch by
`MaterialStyle`) → `RoundPoleOut`. Seams: `Seam1` groupcreate by normal direction → `uvflatten` (SCP) with
`seamgroup Seam*`. A second output is the pole-top attach point: `group1` (prims facing +Y) → `delete`
others → `transform5 scale 0` about centroid → `fuse` → `@N = {0,1,0}`.
StreetSign: `CreatePoles` → `PoleOut`; `StreetSign` subnet object-merges the pole, reads
`PrimarySignLib` → `SignIn` null; `line1.dist = pole_hgt - (bbox("../SignIn", D_YSIZE)*0.5 + 0.1)`
**solves sign height from the sign's measured size**; `attribwrangle1 @N={0,0,1}`; `copytopoints1`
(target group `1` — R7) places the sign; bolts by `HardwareMaker2` → copytopoints; second sign stacked by
transform; materials and `switch` per `MaterialStyle`.

## 4. Hard-surface technique
**Section stacking + skin** (profile copies scaled/translated about their centroid, then skinned) is the
pole/cap method — profile thinking rather than box modelling. Edge bevel on an angle-made edge group;
SCP `uvflatten` with seams made from normal-direction groups.

## 5. Procedural?
No hand edits. Review: the cap proportions are typed **ratios** (1.2, 0.8, 0.9 — they scale with
`PoleSize`) but the cap offsets are **absolute** (`ty 0.2` PoleGenerator, `ty 0.02/0.01/0.026` StreetSign,
`ty -0.1`, `scale 5`, `1.24` in StreetSign `CreatePoles`): a 1 m pole and a 0.05 m pole get the same 0.2 m
cap rise (inference from the values; not rendered). The `0.1` gap in the sign-height solve is also typed.
Bevel 0.01 absolute and `grouptype` saved as `4` (an index, not a token — see the menu-token trap).

## 6. Output contract
`s@name` per part (`PoleMetalRound`, … and from SignLibrary `SignFront`/`SignBack`), `shop_materialpath` or
`unreal_material` by `MaterialStyle`, groups deleted, attach point carries `@N`.

## 7. Idioms
**Section stacking + skin** · **scale about `$CE*` pivot** · **attach point = faces filtered by normal →
scale 0 about centroid → fuse** · **bbox height solve** · **part `name` attribcreate then material switch** ·
**seam group by normal direction → uvflatten**.

## 8. Weak spots
- Three copies of the pole recipe (PoleGenerator, StreetSign, CommercialSign) — fixes must be made three
  times; PoleGenerator itself is not nested by StreetSign.
- Absolute cap offsets inside otherwise proportional sections (above).
- PoleGenerator: dead `ImageProcessing` cop2net with a stored raster from the dead `SignMaker::4.8` type.
- StreetSign `copytopoints1 targetgroup 1` — index pick of an attach point (R7).
