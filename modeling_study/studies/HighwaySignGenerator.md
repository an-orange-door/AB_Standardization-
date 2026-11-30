# Study: AB::HighwaySignGenerator::5.0

Source `Sops/Signs/AB.HighwaySignGenerator.5.0.hda` (working tree is modified vs HEAD — an LFS pointer
change, not inspected further). 796 nodes (excl. locked nested HDAs). `authoritative_versions.json` still says
4.9 is newest — stale; 4.8, 4.9, 5.0 are on disk. Description `networks/HighwaySignGenerator.md`; check
`networks/HighwaySignGenerator.check.md`: FAIL 5 (live 4), REVIEW 29 (live 23).

## 1. What it makes
An overhead highway sign structure: a tubular gantry (default span `HwyMainSupportWidth` 20 m, height 8 m,
tube radius 0.4 m, elbow radius 2 m), concrete footers with base plates, bolts and washers, support brackets,
and a row of `NumOfHwySigns` (default 3) sign panels (`AB::SignHighway::2.0`: back-frame grid, metal
grid platform), plus optional traffic signs on the post from `AB::SignLibrary` (MUTCD size class default
`freeway`). Two styles: `SignStyle` 0 Side Supports (`HwyStyle_01`), 1 Single Support (`HwyStyle_02`).

## 2. Interface
One flat page, sectioned by `label` parms and separators rather than folders ("Main Support Options",
"Highway Sign Options", "Footer Options", "Support Bracket Options", "Traffic Sign Options", "Color
Options") with two real folders for Primary/Secondary sign (`Set`/`Shape`/`Sign` with Python callbacks that
re-select a valid sign when filters change). Standard block at the top: `MaterialStyle`
(Principled/Unreal/USD), `AddUVLayout`, `AddLightmapUVs` + `DCCEngine`, `VisUVs`, `AddNameAndPack`,
`PrepUSD`, `ColorMaterialID`, `ToolModeOn`. Conditional visibility by `hidewhen` on toggles
(`AutoSignGeneration`, `AddTrafficSigns`, washer toggles). Hidden parm `second_angle_translater`
(invisible) — also in PoleGenerator and StreetSignGenerator (lineage from the old SignMaker).
Colour parms per part (`MetalColor`, `ConcreteColor`, …) feed Color SOPs for the vertex-colour preview.

## 3. Order of construction (HwyStyle_01)
Root: `HighwaySigns` (style switch) → three material subnets (`PrincipledMaterials` / `UnrealMaterials` /
`NoMaterials`) → `switch1` by `MaterialStyle` → `Cops` (switch2 hard-set 0) → `transform1` (`ty = -$YMIN`,
sit on ground) → optional unpack/pack by `AddNameAndPack` → `output0`.
Inside `HwyStyle_01` the parts are separate subnets each ending in an `*Out` null, pulled back with
relative `object_merge`s and merged: `CreateMainTube` → `MainTubeOut` (+ second output `MainTubeAttachPtsOut`),
`CreateSupportBrackets`, `CreateFooter`, `CreateSigns`. Traffic signs: `SignLibrary` → rename
`SignFront`→`TrafficSignFront_0` → `copytopoints` onto the attach points; the second sign is offset by
`-(bbox(sign0).y/2 + bbox(sign1).y/2 + SignSpacing)`.
`CreateMainTube`: `line1` (post, `dist = Height - elbow`) + quarter `circle1` (elbow, `angle 0..90`, moved to
`$XMIN`/line top) → `join` → mirrored copy translated by `HwyMainSupportWidth` (`ry 180`) → `join2`
→ **sweep with `circleMaster` (radius `HwyMainSupportRadius`) as the cross-section** → convert → normal
(cusp 60) → `name` MainSupport → group. The sign line is `carve`d out of the swept tube's curve (domain
0.41–0.59) and post attach points from `carve` 0.2–0.75 on the side lines, `delete` point 0, `@N={0,0,-1}`.

## 4. Hard-surface technique
Skeleton curves (line + arc) → **sweep a circle** for tubes; `polyextrude` for plates; `polybevel` on
edge groups made by angle (`EdgeBev1`, the same 88–91-style group-by-dihedral) with `MetalPlateBevelShape`
/`Size`/`Divs` exposed; bolts/washers from nested `AB::HardwareMaker`; I-beam/channel members from nested
`AB::MetalExtrusionMaker` swept along lines; UVs by `uvunwrap` per part, optional `uvlayout`; 14
`uvlayout::3.0` and 11 `uvunwrap` in the asset.

## 5. How it stays procedural
Placement is solved from geometry: `bbox()`/`centroid()` expressions (`line2.origin.y =
bbox("../MainSupportCurveOut", D_YMAX)`), `$CEX/$YMIN` recentre xforms, carve **fractions** of a curve,
copy-to-points onto attach points. No Edit/Paint/Blast-by-list anywhere live.
Review items (live): hand-typed **ratio** scales on cross-section copies (`scale` 0.8, 0.85, 0.9, 1.1),
`tz=-0.1` in `CreateFooter/transform1`, carve fractions 0.41/0.59 and 0.2/0.75, `divide1 size 0.25`,
point-index picks `delete3 group 0`, `WedgeAdjPts basegroup "10 11"` (R7), and `scale = 0` about the
centroid (`CreateSigns/transform2`, `transform11`) — collapse-to-a-point (inference: used to derive a
single attach point).

## 6. Output contract
Parts carry `s@name` (MainSupport, SignFront_*, TrafficSignFront_0/1, …), `groupdelete *` and
`attribdelete dtldel *` clean groups and detail attribs before output (so SignLibrary's `sign_*` detail
attribs do NOT survive); vertex normals (cusp 33); optional `MaterialStyle` branches write
`shop_materialpath` or `unreal_material`; optional pack by name.

## 7. Idioms
**Part-subnet + `*Out` null + relative object_merge** · **skeleton curve → sweep circle** · **mirror by
translate + ry 180, then join** · **carve fractions as placement** · **attach points as a second subnet
output (`output1`)** · **bbox-stacking** of variable-height parts · **MaterialStyle switch of material subnets**
· **ToolModeOn switch** (outputs a simplified/structure view) · **`ty = -$YMIN` ground the asset**.

## 8. Weak spots
- **H6 (live):** `HwyStyle_02/PrimarySignLib` and `SecondarySignLib` hard-code
  `U:/Git/AssetBashTools/config/signs_library.csv` and `U:/Textures/SignsSymbols/_Traced`, while
  `HwyStyle_01` passes `chs("../../../LibraryFile")`. Breaks on any other machine.
- **H5 (dead):** `labs::measure_curvature::3.0` behind `switch3 input 0` — a Labs dependency in the file
  even though it never cooks.
- Two styles duplicate whole sub-networks (`CreateFooter` 72 nodes appears in both styles).
- Shared sub-networks copied from SignMaker: `CurveTypes` (18 nodes) and `Parts/LightSign_001` also exist
  verbatim in CommercialSignGenerator — unwired here (`CurveTypes`, `Parts` have no consumer at root).
- `switch2` (Cops) and `HighwaySigns/switch2` hard-set to 0: dead alternates kept in the asset.
- Nested `AB::HardwareMaker::2.0` has **228 live hand-edit FAILs of its own** (library sweep) — the
  sign tools inherit them. Study it in the next pass.
- `AB::GroupWalls::2.0` (a 7-node `Sops/BuildingHelpers` utility) is nested here — a sign tool depending
  on a building helper.
