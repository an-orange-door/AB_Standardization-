# Study: AB::SignHighway (file 2.0) — the single highway sign panel nested by HighwaySignGenerator

Source `Sops/Signs/AB.SignHighway.2.0.hda`, 236 nodes (178 at root, `Parts/LightSign_001` 34 +
`CreateTopDetails` 21). Description `networks/SignHighway.md`; check `networks/SignHighway.check.md`:
FAIL 0, REVIEW 7 (live 7), INFO 11. Pass 2, group C.
**Version identity is split three ways:** the library index (`C:/abtmp/mx/SignHighway_2.0/INDEX__SECTION`)
says `AB::SignHighway::2.0` "AB Highway Sign Single", modified 2026-09-21; the DialogScript (network file
header) still says `AB::SignHighway::1.0` "AB Sign Highway"; `authoritative_versions.json` maps
`AB::SignHighway::1.0` → `AB.SignHighway.2.0.hda`. HighwaySignGenerator 5.0 nests it 3x as
`AB::SignHighway::2.0`.

## 1. What it makes
One overhead guide-sign panel assembly: a `HwySignWidth` x `HwySignHeight` (4 x 2 m) face 0.02 m thick with
a rounded reflective border, `VerticalBackSupports` (5) and `HorizontalBackSupports` (4) steel members
behind it (nested `AB::MetalExtrusionMaker`), a maintenance platform below (frame + metal grating grid
`PlatformMetalGridWidth` x `Depth` cells) on support profiles, and sign lights on goosenecks over the
platform (`Parts/LightSign_001`, copied from SignMaker lineage; it also exists in CommercialSign).

## 2. Interface
`MaterialStyle` (Principled / Unreal / **Unity**), `UVLayoutOn`, sign size, support counts, platform frame
and grid sizes, `AddBevels`, `Triangulate`, eight colour parms (vertex-colour preview). PascalCase
throughout. **Menu entries that do nothing:** `switch6` has two inputs (0 = untouched, 1 = Unreal
attribcreates), so "Principled" assigns no material at all and "Unity" clamps to the Unreal branch.

## 3. Order of construction (parts → `*Out` nulls → `*In` merges, C1)
`grid1` (xy, size from parms, `ry 180`) → `SignIn` null = the measured reference for everything.
Sign face: `polyextrude2` (0.02, groups `SignFront`/`SignBack`) → `EdgeBev2` (88–91°) → `polybevel3`
(`AddBevels`, C3) → split `SignFront` (uvunwrap, UV to tile 0/+1 v, `name SignFront`, `polydoctor`) and rest
(`name SignMetal`, UV tile 2) → `clean1` → `SignFaceOut`.
Vertical supports: `MetalExtrusionMaker1` → `transform1` (`t = bbox(SignIn,XMIN)+.2`, `bbox(SignIn,YMAX)`,
`-$ZMAX`) → `copy1` (copyxform, `ncy = VerticalBackSupports`, `tx = (bbox XSIZE - width - .5)/(ncy-1)`, B5)
→ `polyextrude1` (`dist = grid1/sizey + MetalExtrusionMaker3/height + .1`) → bevel → `Ibeams` then
`VerticalSupportsMetal` name (UV tile 1) → `PlatformSupportsOut1`.
Horizontal supports: `MetalExtrusionMaker2` → `transform4/5` (`bbox(SignIn,YMAX) - 0.1`) → `copy2`
(`ncy = HorizontalBackSupports`, spacing from sign height) → `polyextrude3` (`dist = grid1/sizex`) →
`HorizontalSupportsMetal` (tile 6) → `HorizontalBackSupportsOut`.
Platform: `MetalExtrusionMaker3` → `copy3` (count = `copy1/ncy`) → `PlatformSupportProfiles` →
extrude 0.4 + 0.2 → `bound1` → `group1` (bounding object) lifts points by half a member height
(`transform12`) → `PlatformSupportsMetal` (tile 3). Deck: `grid2` (width = `grid1/sizex`, depth = sum of the
two extrudes) placed at `bbox(PlatformSupportsOut, YMAX)` → frame by inset `PlatformFrameWidth` →
`PlatformPlane` null → `grid3` **sized and centred by `bbox`/`centroid` of `PlatformPlane`** (B1) with
`rows/cols` from parms → `polyextrude10` (inset per element) → grating → `SignPlatformMetal` → `PlatformOut`.
Lights: support profiles → per piece `transform15 scale 0` about centroid → `fuse1` → points (`@N
{0,0,1}`) → `add1`/`convert1`/`carve1` (all breakpoints) → per segment `transform16 scale 0` = **midpoints
between supports** → `copytopoints1` of `line1` (0.6 m gooseneck) → `group2` (point `1`, the far end) →
`copytopoints2` of `LightSign_001` (scale 1.4) + `polywire1` (radius = `LightSign_001/circle1/scale*0.6`) →
names `LightCasing`, `LightEmit` (group renamed from `Emit`), `LightPipeMetal` (tile 4) → `LightsOut`.
Border: `object_merge1` (`../SignIn`) → `transform6` (`sx 1.02`, `scale 0.96`) → `polybevel1` (points,
0.5, 12 div) → inset 0.133 → extrude 0.002 → placed at `bbox(SignFaceOut, ZMAX)` → `WhiteReflective`
(tile 5) → `ReflectiveBorderOut`.
Root: `merge3` (`SignBaseIn1`, `ReflectiveBorderIn`, `PlatformIn1`, `LightsIn1`) → `transform3 tz -$ZMIN`
→ + `HorizontalBackSupportsOut` → optional `uvlayout1` → `attribdelete1` → optional triangulate →
`MaterialStyle` → `attribdelete3` (`profile_area profile_loop`, MetalExtrusion residue) → `output0`.

## 4. Hard-surface technique
Panel = grid → extrude (A3 without normalise); members = A7 nested MetalExtrusionMaker extruded to length;
D1 `EdgeBev*` groups by angle + `polybevel` toggled; gooseneck pipes by `polywire`; grating by per-element
inset. **One UV tile per part** (`uvtransform t = 1..6`) — candidate pattern "part-per-UV-tile" (also in
CeramicPotGenerator).

## 5. How it stays procedural / findings
Placement is measured from `SignIn`, `PlatformPlane`, `PlatformSupportsOut`, `SignFaceOut` (B1) and counts
come from parms (B5). Checker items:
- R1 `transform15`/`transform16 scale 0` — **false positive**: the documented collapse-to-centroid attach
  idiom (B4).
- R1 `transform6 sx 1.02 scale 0.96`, `transform17 scale 1.4` — ratios (B7), acceptable.
- R1 `Parts/LightSign_001/transform4 ty -0.03966` (16-digit, dragged) and `CreateTopDetails/transform1 ty
  0.02` — real but local to the light part.
- R7 `group2 basegroup 1` — far end of a 2-point line made in place, acceptable.
Not flagged, real: `Parts/LightSign_001/polyextrude6 dist =
ch("../../../ModernBillboard/HorizSupports/polyextrude1/dist")` — **a dangling reference into
BillboardGenerator's network** (copied part; evaluates to 0, inference). Typed absolute margins `.2`, `.5`,
`.1`, `0.1` in the member placement expressions (B7 inconsistency). `color2 group @name=SignBack` matches
nothing (no part is named `SignBack`).

## 6. Output contract
`s@name` zones: **`SignFront`, `SignMetal`, `VerticalSupportsMetal`, `HorizontalSupportsMetal`,
`PlatformSupportsMetal`, `SignPlatformMetal`, `LightCasing`, `LightEmit`, `LightPipeMetal`,
`WhiteReflective`** (the `Ibeams` name is overwritten). Unreal branch: `unreal_material` by `@name` lists —
`Metal_Galvanized_03` for the seven metal names (plus `LightPipe`, which is never stamped),
`Emit_VertexColors` for `LightEmit`, `HighwaySignFronts` for `SignFront`, `Signs_WhireReflective_01` (sic)
for `WhiteReflective`; **`LightCasing` gets no `unreal_material`**. Vertex `Cd` from colour parms; detail
attribs deleted; groups deleted per part. Not packed.

## 7. Idioms
**Reference null (`SignIn`) measured by every part** · **copyxform with count + 1 spacing from bbox** ·
**collapse-to-centroid for attach points, twice (supports → midpoints)** · **UV tile per part** ·
**`@name=` group strings for material assignment** · **ty/tz = -$ZMIN ground**.

## 8. Weak spots
Three-way version mismatch; dead Principled branch; dangling ModernBillboard reference; `LightCasing`
unmaterialled; MetalExtrusion's `profile_*` attribs leak until the last node.

## 9. Cross-tool contract
(a) Nests `AB::MetalExtrusionMaker::2.0` x3 (`MetalExtrusionMaker1` axis 1, 0.1 x 0.2, thick 0.02;
`MetalExtrusionMaker2` `ext_type 1`, axis 2, 0.1 x 0.2, thick 0.03, bevels on; `MetalExtrusionMaker3`
0.05 x 0.1114, thick 0.01). Reads their `width`/`height` back by `ch("../MetalExtrusionMaker1/width")` —
**parent reads child parms** (candidate pattern). (b) Consumes `profile_area`, `profile_loop` from
MetalExtrusionMaker (deleted). (c) Emits the zone list above; nested by HighwaySignGenerator 5.0
(`HwyStyle_01/CreateSigns/SignHighway2` etc.), which renames `SignFront` to `SignFront_*`.

## 10. Lessons for a new tool in Jordan's style
- A single reference null (`SignIn`) that every part measures is the cleanest assembly spine in group C.
- Express member margins as fractions of the measured panel; keep counts as `N-1` spacing.
- A MaterialStyle menu must have a branch per entry; assign `unreal_material` to every stamped zone.
- When copying a part from another tool, grep it for `../../../OtherTool/` references.
