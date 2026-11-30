# Study: AB::StreetSignGenerator::3.0

Source `Sops/Signs/AB.StreetSignGenerator.3.0.hda` (181 nodes; 2.0 also on disk). Description
`networks/StreetSignGenerator.md`; check `networks/StreetSignGenerator.check.md`: FAIL 0, REVIEW 16 (live 9).

**The pole half of this tool is covered in `studies/PoleGenerator.md`** — `CreatePoles/CreateRoundPole` and
`CreateSquarePole` are the same sub-networks as PoleGenerator's (and CommercialSign's). This file covers
what is specific to the street sign.

## 1. What it makes
A street/traffic sign post: pole (`st_pole_shape`, `pole_thick` 0.1, `pole_hgt` 3) with a primary sign
(`PrimarySignScale` 0.75, `PrimarySignRotateY`) and optional second sign (`SecondarySignScale` 0.5), each a
1,383-sign `AB::SignLibrary` pick sized by MUTCD class, plus front bolts (`AddFrontBolts`) from
`AB::HardwareMaker::2.0`.

## 2. Interface
Standard block (`MaterialStyle` Principled/Unreal/USD, `AddUVLayout`, `AddLightmapUVs`/`DCCEngine`, `VisUVs`,
`AddNameAndPack`, `DelMatPaths`, `ColorMaterialID`, `ToolModeOn`), then pole parms (snake_case: legacy),
sign parms (PascalCase), `LibraryFile`, and two folders Primary/Secondary Sign (Set/Shape/Sign, identical
callback code to HighwaySign 5.0). Hidden `second_angle_translater`.

## 3. Order of construction
Root: `CreatePoles` → `StreetSign` → materials → output. `StreetSign`: object-merge the pole and its top
attach point → `PrimarySignLib` (SignLibrary) → `SignIn` null → `line1` with
`dist = ch("../../pole_hgt") - ((bbox("../SignIn", D_YSIZE)*0.5) + 0.1)` — **the sign's mounting height is
solved from its measured height** → `attribwrangle1 @N = {0,0,1}` (sign faces +Z, the SignPlate convention)
→ `copytopoints1` → group `PrimarySign`; bolts: `HardwareMaker2` → `line2` → `copytopoints2` → group
`PrimarySignBolts`; second sign stacked under the first by transforms; `material1`/`unreal_material` per
`MaterialStyle`.

## 4–5. Technique / procedural
All placement from parms and measured bboxes. Review: `copytopoints1 targetgroup 1` (index pick of a line
point, R7), typed `0.1` clearance in the height solve, pole-recipe absolute offsets (see PoleGenerator).

## 6. Output contract
`SignFront`/`SignBack` from SignLibrary, pole zone names, `shop_materialpath` or `unreal_material`, bolts
grouped. The integration seam (`StreetSign/SignIn`) is a null: any plate generator that honours SignPlate's
contract (+Z front, bbox = size) drops in.

## 7. Idioms
**Data-driven part via nested library HDA** · **`SignIn` null as the seam** · **bbox height solve** ·
**`@N` set before copy-to-points to orient copies**.

## 8. Weak spots
- 3.0 is the cleanest of the older-generation tools (it went 693 → 180 nodes when the bespoke sign
  graphics were replaced), so its style is half Jordan's original (pole) and half the 2026-08 rebuild (sign).
- Snake/Pascal mix in the interface.
- Pole recipe duplicated (see PoleGenerator).
