# Study: AB::FireHydrantGenerator::2.0

Source `Sops/CityProps/AB.FireHydrantGenerator.2.0.hda`, 1187 nodes, nests `AB::HardwareMaker::2.0` x3 and
`labs::measure_curvature::3.0` x2. Not nested by other tools. Description
`networks/FireHydrantGenerator.md`; check `.check.md`: FAIL 201, REVIEW 405, INFO 19. **Release-prep
additions 2026-11-30 (assistant):** `HydrantHeight` (help "The hydrant is modelled 1 m tall and scaled
uniformly to this height") + root `ScaleToHeight` (`scale = ch("../HydrantHeight")`), `MaterialStyle`
with help text and the `AB_UnrealMaterials` folder (`UE_MAT_Galvanized`, `UE_MAT_PaintedMetal`), root
`ZoneNames_002` (`@name=""` → `FireHydrantBody`) and `ZoneNames_003` (all → `FireHydrantBody`).

## 1. What it makes
A pillar fire hydrant in three styles (`HydrantStyle`): `FireHydrant_001` (default; `CreateMainStem`,
`CreateArm_01/02/03` (nozzles/caps), `CreateNutsAndBolts`), `FireHydrant_002` (`subnet1/2/4/7`),
`FireHydrant_003` (`subnet4/5/6/8/10/11/12`, deep nesting). Root `switch1` → `attribdelete1` (Cd) →
`switch2` (**hard-set `input 1`** - keeps Cd, the delete branch is dead) → `ScaleToHeight` → `output0`.
Each style normalises itself to 1 m tall (`transform1 s = ch("sy") 1/$SIZEY ch("sy")`) - so the real
size comes only from `HydrantHeight` (default 0.75 m - a typical US dry-barrel hydrant is ~0.6-0.9 m
above grade; observation). `/Parts` (5 part subnets) is unwired: parked parts library (all its findings
are dead).

## 2. Interface
`HydrantStyle`, `HydrantHeight`, `MaterialStyle` (Principled/Unreal/USD), `CoreCircleDivs` (48, drives every
section circle's `divs` in style 001), `CoreBevelAmount`, `CoreBevelDivs`, and the Unreal folder.
- **Dead/inert:** `MaterialStyle`, `UE_MAT_Galvanized`, `UE_MAT_PaintedMetal` are referenced by no node
  (grep of `../Parm`). The recent interface promises "Principled writes shop_materialpath. Unreal writes
  unreal_material", but no material/attribcreate node reads it yet (inference: binding is meant to happen
  downstream; flag for Jordan).
- `Core*` parms reach style 001 only; styles 002/003 ignore them.

## 3. Order of construction
Style 001 stem (`CreateMainStem`): **A2 section stack** - one NURBS `circle1` (`scale 0.15`, `divs =
CoreCircleDivs`) copied by `transform1..15` with **dragged values** (`t 0.007354356348514557
0.07880050502717495 -0.003339271992444992`, `s 1.4910077935453991`, ...) → merge → skin. Two sections
are published as nulls `BaseCurve_01`, `BaseCurve_02`. Arms: NURBS circles (yz/xy, `scale 0.82`) stacked
and skinned, bevelled by `EdgeBev1` + `polybevel` with `CoreBevelAmount`. Bolts (`CreateNutsAndBolts`):
`object_merge ../../CreateMainStem/BaseCurve_01/02` → skin → carve → resample → points →
`HardwareMaker2` (`ForwardAxis "1"`, `FinalScale 0.2`) copied around the flange - **the bolt circle is
measured from the stem's named sections** (B1/B4). Body: `color1` → `groupdelete *` → attribcreate
`FireHydrantBody` (`string1 = opname(".")`, zone named after its node) → merge bolts → `uvlayout1` →
fuse → divide → normalise to 1 m → `measure_curvature1` (Labs) → `attribdelete concavity convexity` →
`clean1` → output. Styles 002/003: section stacks plus Edit SOPs, 17 polysplits, literal-list bevels,
dissolves and polyfills (see section 5).

## 4. Hard-surface technique
Turned body by stacked/skinned NURBS sections (A2) at high resolution (48 divs), angle-group bevels with
exposed amount/divisions (D1), hardware from HardwareMaker (A7), one global uvlayout. The section stack is
a *profile captured by dragging* - procedural structure, hand-tuned numbers.

## 5. How it stays procedural
Style 001 (the default) is nearly clean; 002/003 are hand-modelled.
- **H5 live x2 - real release blocker:** `FireHydrant_001/measure_curvature1` and `FireHydrant_002/
  measure_curvature1` (`labs::measure_curvature::3.0`) sit on the output path; their `concavity`/
  `convexity` results are deleted immediately after (`attribdelete3`), and in 001 `viscolor` is off and
  `attribpromote1` is unwired - so the Labs dependency has no visible effect (inferred) and can be removed.
- **H1/H2/H3 live** - `FireHydrant_002/subnet1` (edit1/2 with gdelta, polysplit1-3; bevels on lists like
  `p430-429-...`), `subnet2` (22 H3: polyfill/dissolve/bevel lists), `subnet4` (10 H1, 37 H3),
  `FireHydrant_003/subnet11` (36 H1, 16 H3), `subnet5`, `subnet8`, `subnet4/6/10` - real.
  Style 001: only `CreateArm_02` (4 H3) and `CreateArm_03` (2 H3) - real but small.
- **R1 (339)** - mostly the dragged section-stack transforms; real in spirit (they encode a hand-shaped
  profile as numbers; nothing derives them) but acceptable for a fixed-silhouette asset that is
  normalised and scaled as a whole. Section *resolution* is parm-driven, which is what matters for LOD.
- **R7 (64)** - picks on fixed primitives; acceptable in 001, fragile after edits in 002/003.
- **R3** `FireHydrant_001/divide1 size 1 ch("sizex") ch("sizex")` - false positive (uniform-size idiom).

## 6. Output contract
`s@name`: `FireHydrantBody` (style 001 via attribcreate named after the zone; 002 via `ZoneNames_002` on
unnamed prims; 003 entirely via `ZoneNames_003`), plus HardwareMaker's `HW_Bolt`, `HW_Nut`, `HW_Washer`
(001 and 002). `Cd` kept (constant switch), `uv` laid out, groups deleted, detail attribs deleted (002),
normalised 1 m then scaled by `HydrantHeight`; grounded by construction (normalise keeps `$YMIN` - inferred).
No material attribute in any branch.

## 7. Idioms
**Model at 1 m, normalise, scale by one real-world parm** (recent `ScaleToHeight`, but the normalise
`1/$SIZEY` is Jordan's own in each style) · **global resolution parm** (`CoreCircleDivs`) feeding every
section · **named section nulls (`BaseCurve_01/02`) reused to place hardware** · **zone = name of the
attribcreate node** (`FireHydrantBody`, as StreetLight `MainPole`) · parked `/Parts` library (C5).

## 8. Weak spots
- Live Labs dependency (x2) with no effect; inert MaterialStyle/UE parms.
- Two of three styles hand-modelled (gdelta edits, polysplits, literal lists).
- Dragged section-stack numbers - the silhouette cannot be edited by parms.

## 9. Cross-tool contract
(a) Nested `AB::HardwareMaker::2.0` x3: `FireHydrant_001/CreateNutsAndBolts/HardwareMaker2`
(`ForwardAxis "1"`, `FinalScale 0.2`), `FireHydrant_002/subnet7/HardwareMaker2` (`ForwardAxis "1"`,
`FinalScale 0.1`), `Parts/subnet5/HardwareMaker2` (`ForwardAxis "1"`, `FinalScale 0.2`, `ToolModeOn "on"`
- forces the bolt style; dead, in the parked `/Parts`); `labs::measure_curvature::3.0` x2 (no parms of note). (b) Consumes:
`../../CreateMainStem/BaseCurve_01`, `BaseCurve_02`; `@name=""` (unnamed prims) in `ZoneNames_002`;
groups `EdgeBev1`. (c) Emits `FireHydrantBody`, `HW_Bolt/Nut/Washer`, `Cd`, `uv`. The `UE_MAT_Galvanized`
help text names `HW_Bolt, HW_Nut, HW_Washer` as its targets - the HardwareMaker vocabulary again.

## 10. Lessons for a new tool in Jordan's style
- Turned street furniture: one master section circle, a parm for its resolution, sections as named nulls.
- Expose the silhouette as a small set of ratio parms instead of dragged section transforms.
- Never leave an analysis node (Labs or otherwise) on the output path whose result is deleted.
- If MaterialStyle is on the interface, wire it (or document that binding happens downstream).
