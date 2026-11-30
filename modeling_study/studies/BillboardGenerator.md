# Study: AB::BillboardGenerator::2.1

Source `Sops/Signs/AB.BillboardGenerator.2.1.hda` (706 nodes; 2.0 also on disk). Description
`networks/BillboardGenerator.md`; check `networks/BillboardGenerator.check.md`: FAIL 1 (live 1),
REVIEW 16 (live 15).

## 1. What it makes
A roadside monopole billboard: round main column (`MainSupportHeight` 4, `MainSupportRadScale` 0.5) with a
welded base flange and bolt ring (`NumOfBolts` 12, optional `AddWeldLine` swept tube radius 0.02), a
torsion tube head (`TorsionTubeLength` 8, `TorsionSupportWidth` 1.3), a catwalk platform of wood planks
(`PlatformWidth` 2, `WoodPlankNumber` 9, `PlankSizeRandom`) on steel supports (I-beam or channel), and the
board's vertical and horizontal back-support members from two nested `AB::MetalExtrusionMaker::2.0`
(`ext_type`/`ext_type2`, `BaseWidth`, `BaseHeight`, thickness). `AddDoubleBillboard` mirrors a second face.
No standard cited in the network (inference: proportions are by eye, unlike the MUTCD sign tools).

## 2. Interface
Flat page, sections by `label` + separator parms (Button/Bolt, Platform, Platform Support, Vertical /
Horizontal Support…), `hidewhen` on toggles. Standard block is partial: `MaterialStyle` (Principled /
Unreal only), `UVLayoutOn`, `PackOn` — named differently from the sign tools (`AddUVLayout`,
`AddNameAndPack`). Duplicate labels ("Metal Ext  Width" for two parms), typos in labels ("Sopprt",
"PlatformMetalSyle"). The nested MetalExtrusionMaker menu is re-exposed with only the old five profiles.

## 3. Order of construction
Unlike HighwaySign, almost everything sits **flat in the asset root (438 nodes)** with a few helper subnets
(`MetalExtrusionProfiles`, `MainSupportCleanUp`, `MirrorOperation`, `TorsionTubeCleanUp`, materials). Parts
are still separated by `*Out` nulls and pulled with relative `object_merge`s (35 of them), e.g.
`BB_BackOut`, `BaseCircleOut`, `HorizontalSupportAttatchIn1`. Column: `circle2` (zx, radius
`CONTROL/RadScale`, 60 divs) and scaled copies (`circle3` = RadScale×0.9) → **skin** sections (skin1..skin10)
for flange and column; bolts as `tube` SOPs whose `radscale` is a multiple of another tube's
(`ch("../tube2/radscale")*1.5`, `*0.5`) copied to a carved ring; weld line = `sweep::2.0` tube along a carved
circle. Platform: `line1` with `points = WoodPlankNumber+1` centred by `origin = -dist*0.5` → planks copied to
points with random size. Back frame: `line2/line3` lengths **measured from the board** (`bbox("../BB_BackOut",
D_XSIZE) - BaseWidth`), `resample` to member count, `copytopoints` of the extrusion profiles.
Root output: `measure_curvature1` (Labs) → `OutToMaterials` → material branch → UV/pack switches → `output0`.

## 4. Hard-surface technique
Sections + **skin** for turned/flanged parts (same idea as the pole cap); tubes for bolts; sweep for weld
beads (an ornamental hard-surface detail done procedurally); steel members as swept MetalExtrusion
profiles; curvature measured (Labs) for wear/edge masks into the materials (inference from its position
before `OutToMaterials`).

## 5. Procedural?
No live hand edits. FAIL: **`labs::measure_curvature::3.0` is live** (feeds `OutToMaterials`) — a SideFX
Labs dependency on the output path, same class of release blocker as the cleared qLib cases.
Review: `polybevel10 group 1`, `delete1/31/33 group 1`, `copytopoints4 targetgroup 0`, `copytopoints8
"1 2"` (R7 index picks); hand-typed bolt heights `0.01`, `0.04` (absolute) beside proportional radii.

## 6. Output contract
`s@name` zones per part; Principled materials built in a `PrincipleMaterial` subnet with five embedded
material builders (StairtopWalls, Metal_Galvanized, Concrete_01/02, Wood_01 — a "StairtopWalls" material in
a billboard is copy-paste lineage from the rooftop tools); Unreal branch writes `unreal_material`.

## 7. Idioms
**`count+1` points on a centred line** (`origin = -dist*0.5`, `points = N+1`) for even distribution ·
**lengths measured from another part's bbox minus member size** · **parm-as-multiple-of-another-node's-parm**
(`ch("../tube2/radscale")*1.5`) — proportions chained through nodes rather than through the interface ·
**skin of scaled sections** · **sweep tube for welds**.

## 8. Weak spots
- Flat 438-node root — hardest of the seven to read or maintain; contradicts HighwaySign's subnet-per-part.
- Live Labs dependency (above).
- Interface naming inconsistent with the sign tools' standard block; MaterialStyle lacks USD.
- Only the old 5 MetalExtrusion profiles exposed.
- Copied rooftop materials.
