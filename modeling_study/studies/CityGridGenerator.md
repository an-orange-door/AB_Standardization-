# Study: AB::CityGridGenerator::1.4 — street pattern, blocks, sidewalks, lots, kerb curves

Source `Sops/CityGen/AB.CityGridGenerator.1.4.hda`, 979 nodes (80 at root). Description
`networks/CityGridGenerator.md`; check `networks/CityGridGenerator.check.md`: FAIL 319 (live 314),
REVIEW 110, INFO 17; 25 findings dead. Pass 2, group C.

## 1. What it makes
A city ground plan on a 512–4096 m square (`GridSize`): a street pattern (`CityPattern` 0/1/2), blocks
cut from it, raised sidewalks with curbs and bevels per block, sidewalk paving grids, building lots inside
each block (nested `AB::SubdivideLots`), and the kerb curves of every block. **Four outputs** (the only
group-C tool besides RoadSimple with more than one): `output_VisMode` (0) a preview selected by `VisMode`
(Pattern Base / Lot Base / Final Output), `output_BuildingPlanes` (1) lots, `OutputBlocks` (2) sidewalks
and curbs, `OutputCurves` (3) kerb curves.

## 2. Interface
`VisMode`, `CityPattern`, `GridSize`, `UE_Attributes`; lot-division block (`alignment`, `min_lot_size`,
`iterations`, `shape_seed`, `irregularity`, `vertical_bias`, `vertical_packing`, `AreaDelete` — passed
1:1 into `ProcessPlanes/SubdivideLots1`, shown only in `VisMode 1`); pattern counts `npts1..5` (labels
"Diagnol Street Count" sic); `seed`; area filters (`MaxSmallArea`, `DeleteSmallAreas`, `MaxLargeArea`,
`DeleteLargeAreas`); street/sidewalk/curb parms; colour parms. **No reader (22 of 40):** `UE_Attributes`
(the switch inside `SidewalkPrep` is hard-set `input 1`), `npts3`, `npts4`, `npts5`, `DeleteSmallAreas`
(`switch2` hard-set 1), `StreetBaseWidth`, `SidewalkMinWidth`, `SidewalkMaxWidth`, `curb_height`,
`offset`, `divisions`, `cuspangle`, all eight colours, `PK_cornerRad`, `divisions2`. Pattern 02's
`ManhattenDistance3.ScatterPoints` reads `npts1` — a parm hidden when `CityPattern == 1`.

## 3. How the layout is derived (deterministic from `seed`)
`CreateBaseGrid`: four `MAP_GRID_MASTER*` grids (512…4096) → `switch1` (`GridSize`) → `polyextrude1` →
nested `RadialFalloff2` (`min_dist 100`, `max_dist 600`: a centre-dense density field) → `BaseGridOut`.
Pattern 01 (`CreatePattern_001`): density VOP → `scatter1` (`npts1`, `seed`, density attribute) →
`voronoifracture1` → per cell divide/convert/refine → blocks = **Voronoi cells of a centre-weighted
scatter**. Pattern 02 (`CreatePattern_002`): nested `AB::ManhattenDistance::2.0` (unlocked, `FinalSize
4096`; VEX `Manhattan_Dist` assigns each grid point its nearest scatter point by |dx|+|dz| = an
axis-aligned "Manhattan Voronoi") + `RadialFalloff2` (100–4096) + `scatter1` (`npts2`) → Voronoi →
`GroupWalls1` → boolean → blocks. Pattern 03 (`CreatePattern_003`, 112 nodes + nested subnets): a
**hand-modelled street layout** (see §5). `switch1` (`CityPattern`) → `BasePatternOut`.
Root: `measure1` area → `LargeAreas` / `SmallArea` groups (`MaxLargeArea`, `MaxSmallArea`) → optional
deletes → `facet2` → `attribcreate6` `SidewalkWidth = int(rand($PT)*5)+1` → `OutPreProcessedBlocks` →
`foreach_CreateSidewalks` per block: inset/extrude (`polyextrude4/5`, `polybevel1`, `polyextrude_CurbHeight`)
→ `SidewalkTop`, `SidewalkCurb`, `Sidewalk` groups, `EdgeBev1` → `polybevel2` → `uvunwrap1`;
`DivideSidewalks` (bound → `xformbyattrib` → divide → paving cells named `SidewalkGrids`);
`GenerateCurves` (carve the block outline into three offset curves; `OutsideCurve` = prim 0,
`CenterCurve` = 1, `InsideCurve` = 2; `polyframe` + `orient` copied; group `SidewalkCurves`) → merge →
`attribwrangle1` **`i@BlockNumber = iteration`** → three consumers: `subnet2` (curves only) →
`OutputCurves`; `SidewalkPrep` (paving coloured by `Ramp_Color`, grouped by colour string
`Cd_%0.3f_%0.3f_%0.3f`, named `BlockGroup_01..05`, `unreal_material` `M_Sidewalk_JRH`) → `OutputBlocks`;
`ProcessPlanes` (`BuildingPlane` faces → `SubdivideLots1` → per lot facet → `BuildingLots`;
`subnet1` classifies lots into `HighResLots`, `MedResLots`, `LowResLots`, `TriangleLots`) →
`output_BuildingPlanes`.

## 4. Technique
Layout patterns (candidates): **density field → scatter → Voronoi = blocks**; **Manhattan-metric nearest
point = grid-like blocks**; **inset/extrude per block = sidewalk + curb**; **carve the block outline into
offset rails and publish them as an output** (the decorating input for SidewalkProcessor);
**lot subdivision delegated to a nested HDA** and lots classified by size/shape into named LOD classes.

## 5. How it stays procedural / FAIL classes
316 of the 319 FAILs (313 of them live) are inside **`CreatePattern_003`**, live only when `CityPattern = 2`:
- **H1 220** — 68 `edit` nodes (each counted twice: node type + stored `.gdelta`) and 84 `polysplit::2.0`
  nodes across `CreatePattern_003` and its `subnet1/2/4/6`: the street plan was drawn by hand, split by split.
- **H3 94** — `blast` and `edit` groups by literal prim/point lists (`"2 7 30 121 140 179 182 187"`,
  `"584-585 1168-1169"`) that only make sense on that hand-made topology.
- **H2 2** — locked `subnet` payloads (`subnet1/subnet2/subnet1/subnet2` and its child).
- Dead residue in the same subnet: `file1/file2` reading `$JOB/bgeo/Honda_Accord_2002_v001.bgeo.sc` and
  `Jaguar_XJ6_1978_v001.bgeo.sc` (car models), `object_merge3` = `../../../../Road/color5` (climbs above
  the asset into a scene), `transform21` `tx 1497.5 tz 869.06 ry -360.77` (scene placement).
Judgement: Pattern 03 is **a scene's street plan frozen into the tool** — not a pattern; it should be
removed or replaced by an input curve network. The other three FAIL: **H5 x3 Labs nodes inside the
nested, unlocked `SubdivideLots1`** (1 live). REVIEW: R7 89 (78 in Pattern 03; the rest
`GenerateCurves` prim 0/1/2 picks — deterministic on the carve's output, acceptable); R5 x4 **unlocked
nested HDAs** (`ManhattenDistance3` x3 including the dead `CreatePattern_002_Copy`, `SubdivideLots1`) —
real: fixes to those HDAs will not reach this tool; R6 x3 keyframed `carve2 domainu2` inside the
unlocked ManhattenDistance copies (an animated road-line reveal with a `timeshift` — motion-graphics residue);
R3 grid sizes / divide sizes — false positives.

## 6. Output contract
Output 1 lots: prim `s@name` `BuildingLots` → reclassified `HighResLots`, `MedResLots`, `LowResLots`,
`TriangleLots`; `Cd`, `area` from SubdivideLots. Output 2 blocks: `s@name` `BlockGroup_01..05`
(paving), `Sidewalk`/`SidewalkTop`/`SidewalkCurb` groups, `unreal_material` (always on). Output 3
curves: group **`OutsideCurve`**, `CenterCurve`, `InsideCurve`, `SidewalkCurves`, point `orient`,
`N`, point `i@BlockNumber` (point wrangle), `SidewalkWidth` (attribcreate default class); `subnet2` deletes `SidewalkCurves` and `@name=SidewalkGrids`
only from the *blocks* side. Output 0 preview by `VisMode`.

## 7. Idioms
**Several output connectors, each a contract (lots / blocks / curves / preview)** · **`BlockNumber` from the
for-each iteration** · **colour → string group (`Cd_%0.3f...`) → named zone** · **area thresholds as
groups, deletion behind toggles** · **nested lot HDA with every parm passed through 1:1**.

## 8. Weak spots
Pattern 03; 22 dead parms; unlocked nested HDAs; a hidden parm driving Pattern 02; the dead
`CreatePattern_002_Copy` (27 + 61 nodes) duplicating Pattern 02.

## 9. Cross-tool contract
(a) Nested: `AB::ManhattenDistance::2.0` x3 (unlocked; `ScatterPoints = npts1`, `divsu 2`, `FinalSize
4096`), `AB::RadialFalloff::1.0` x3 (`min_dist 100`/`max_dist 600` or `4096`), `AB::GroupWalls::2.0` x3,
`AB::SubdivideLots::2.0` x1 (unlocked; all eight lot parms passed through; `Ramp_Color` keys set),
`labs::*` x3 (inside SubdivideLots). (b) Consumes from SubdivideLots: prim `Cd`, `area`, group
`AreaGroup` (via its own `SmallArea` handling — inference). (c) Emits for others: **`OutsideCurve`
(consumed by name by `AB::SidewalkProcessor` `delete1`)**, `@name=SidewalkGrids` (referenced by
SidewalkProcessor's unwired `delete12`), `SidewalkWidth`, `BlockNumber` (both deleted by
SidewalkProcessor `attribdelete4/6`, which also deletes `bld_id colorid id` — names this tool's curve
output does not carry; inference: SidewalkProcessor was written against a CityGenerator-era output).

## 10. Lessons for a layout tool in Jordan's style
- Publish each product (lots, blocks, rails) as its own output and keep names stable — decorating tools
  depend on them (`OutsideCurve`).
- A hand-drawn layout belongs in an *input*, never inside the generator.
- Nest helper HDAs locked; pass parms through, never edit them in place.
- Every pattern must read only parms visible for that pattern.
