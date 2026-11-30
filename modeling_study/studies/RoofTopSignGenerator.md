# Study: AB::RoofTopSignGenerator::4.8

Source `Sops/Signs/AB.RoofTopSignGenerator.4.8.hda`, 596 nodes. Description
`networks/RoofTopSignGenerator.md`; check `networks/RoofTopSignGenerator.check.md`: FAIL 4 (live 4), REVIEW
34, INFO 17; 22 findings dead. Pass 2, group C. Lineage: the asset carries a `HDA_SignMaker...` section and
the same dead `CurveTypes` (18), `Parts/LightSign_001`, `ImageProcessing` (`SignMaker__4_8_...tga`) and
`mats` (`AB_RoadSigns_01..10`, `BillboardFront`) sub-networks found in HighwaySign/CommercialSign — the
SignMaker 4.8 family.

## 1. What it makes
A rooftop sign structure (the "Barclay Hotel" type): `number_of_posts` (3) vertical steel posts
`sign_post_height` (12 m) tall on concrete footings with bolts, primary and secondary angle braces,
`number_of_supports` (6) horizontal members spanning `sign_length` (15 m) + overhang, and either a sign
face (`SignShapes/Shape_001`: casing with neon tube or light-bulb border) or three lines of extruded font
text (`add_text`).

## 2. Interface
Standard block (`MaterialStyle` Principled/Unreal/Unity, `AddUVLayout`, `AddUVLayoutSepBBFront`,
`AddLightmapUVs` + `DCCEngine`, `VisUVs`, `DelMatPaths`, `ColorMaterialID`), `quadrangulate`, sections by
labels for posts (`PostType` menu I Beam / C Channel / T Bar / Angle / Square Tube + W/H/thickness),
horizontals (`HorizSupportsType` + sizes, count, `vertical_spread`, `overhang_amount`,
**`horiz_supp_trans_tweak`** — an exposed manual nudge vector), angle braces (`prim_angle_rot` 45,
`start_height` 0.75 ratio, `second_angle_trans` 4), footings, bolts, sign shape (`Control_SideExtend`,
`CircleScaleY`, `AddCasingLighting`, `CasingLightStyle` Neon/Lightbulbs), colours, and a "Text Options"
folder (Top/Middle/Bottom line: font, text, res, size, divide, depth, transform). Naming mixes snake
(`sign_length`) and Pascal (`PostType`).
**`PostType` and `HorizSupportsType` only work when the HDA instance is named `RoofTopSigns2`:**
`MetalExtrusionMaker1.ext_type = ch("../../../../RoofTopSigns2/HorizSupportsType")` (and
`../../../../../RoofTopSigns2/PostType`) climbs out of the asset and back in by the *instance name* (R9).
`MaterialStyle` "Unity" clamps to Unreal (two-input `switch1`).

## 3. Order of construction
`RoofSign`: `CreateVerticalPosts/CreateVerticalPosts` — post section from nested `MetalExtrusionMaker1`
(`axis 1`, sizes from `PostSize*`) → `polyextrude1`; braces from `MetalExtrusionMaker2/3` whose sizes are
**ratios of the post's** (`width = ch("../MetalExtrusionMaker1/width")*0.98`, `height *0.5`, then `*0.9`)
→ extruded, rotated, knifed at the post and ground, groups `MainAngle`/`LargeAngle`/`SmallAngle` →
`EdgeBev1/2` + `polybevel` → `RoofSignVerticalPosts`. `CreateFooters`: grids → `polyextrude4` →
`polybevel1` → `RoofSignFooter`; bolts from `HardwareMaker1` (`FinalScale 0.5`) copied per footing.
`copy1` (copyxform, `ncy = number_of_posts`, `tx = sign_length/ncy`) → `transform8 tx -$CEX`.
`CreateHorizontalSupports`: `vertical_line` (`sign_post_height - .5`) → `resample1` (`number_of_supports
+ 1` segs) → `xform20` (`sy = vertical_spread` about `$YMIN`) → `delete_first_and_last_point`
(`pattern "0, npoints-1"`) = support heights (B5); `horizontal_line1` (`sign_length + PostSizeWidth +
overhang_amount`) swept with `MetalExtrusionMaker1` profile → `copytopoints1` onto the height points →
`xform11 tz -$ZMAX` (in front of posts) → `xform_final_tweak` (`horiz_supp_trans_tweak`) →
`RoofSignHorizonatlSupports` (sic).
Sign: `InjestSignShapes` merges `../../../SignShapes/OUT`; `SignShapes/switch1 input 0` → only
`Shape_001` (127 nodes: grid + circle boolean casing, inset/extrude, neon `polywire` on carved edges or bulbs
copied on a resampled curve, `CasingLightStyle`). `CreateArrows`, `Circular_01`, `InsetTopBottom` are
unreachable.
Text (`add_text`): `CreateFonts` — three `font` SOPs → extrude → `uvproject`/`uvtransform` → `divide` →
`TOP/MIDDLE/BOTTOM_LINE_OUT` → root `matchsize1` **fits the text block to the measured
`@name=RoofSignHorizonatlSupports` bounds** (B1) → `merge1` with the structure minus neon/bulbs
(`delete2`).
Root: `switch_ADD_TEXT` → `fuse1` → `attribdelete1` → `groupdelete1` → `normal1` (33) → `xform1`
(`-$CEX`, `-$YMIN`, `-$ZMAX`: grounded, back at z=0, B6) → `MaterialStyle` → `RoofSignOut` → `output0`.

## 4. Hard-surface technique
A7 nested MetalExtrusionMaker for every steel member (x4) with **child sizes as ratios of the parent
member** (good B7); D1 angle-group bevels; A5-like neon (`polywire` on carved casing edges); bulbs copied on
a resampled curve; text by Font SOP + extrude.

## 5. How it stays procedural / findings
Counts and spacings are parm-driven (B5), heights are fractions (`start_height` 0.75), text is fitted by
`matchsize` to measured supports. Live FAILs: **H1 x4 `.gdelta` on `uvtransform` (v1) nodes**
(`CreateFonts/uvtransform1..3`, `CreateHorizontalSupports/uvtransform1`) — interactive UV moves baked into
nodes; real but low impact (UV placement only); replace with `uvtransform::2.0` parms. R9 x2 (above) —
**real bug**. R3 `Shape_001/circle2 rad[0]=1` — part-literal radius on the casing circle (review). R2
(dead) `CurveTypes/add*` — the Square-Tube-style mixed literal/expression profiles of the old SignMaker,
unwired. R8 (dead) stored COP raster. R1 (16): typed offsets in braces/footings (`- .5` in
`vertical_line`), mostly small absolutes beside ratios (B7 inconsistency). R7 (10): index picks on locally
built geometry. `horiz_supp_trans_tweak` invites hand placement through the interface (inference: a
fix-up for cases the derivation gets wrong).

## 6. Output contract
`s@name`: `RoofSignVerticalPosts`, `RoofSignHorizonatlSupports` (typo is now API — `delete1`, `matchsize`
and `unreal_material` key on it), `RoofSignFooter`, `SignFront`, `SignBack`, `SignFrame`, `SignNeon`,
`LightbulbEnd`, `LightbulbEmit`, `HW_Bolt`, `HW_Nut`, `HW_Washer` (from HardwareMaker), arrow parts named
`$OS` (dead). Unreal: `Metal_Galvanized_02` for `HW_*`, supports, posts, `SignFrame`; `Concrete_01` for
`RoofSignFooter`; `Emit_VertexColors` for `SignNeon`, `SignBack`, `SignFront`, `LightbulbEmit`;
**`LightbulbEnd` and text zones get none**. Principled `material1` is empty (group "" / path ""). Groups
deleted, `id` deleted, vertex normals.

## 7. Idioms
**Child member sizes as ratios of the parent member's nested-HDA parms** · **resample N+1 then delete
ends = N evenly spaced supports** · **`matchsize` text to a measured part** · **ground + back-to-z0 final
xform** · **switch of sign-shape library subnets** (C2).

## 8. Weak spots
Instance-name dependency for profile types; dead SignMaker residue (CurveTypes, Parts, ImageProcessing, 10
unused shaders); three unreachable sign shapes; typo zone name baked into consumers; `sign_length/ncy`
spacing leaves the end posts inset by half a bay (inference from the expression).

## 9. Cross-tool contract
(a) Nested `AB::MetalExtrusionMaker::2.0` x4 (`CreateHorizontalSupports/MetalExtrusionMaker1`:
`ext_type`, `width/height/thick` from `HorizSupports*`; `CreateVerticalPosts/MetalExtrusionMaker1`:
`ext_type`, `axis 1`, `PostSize*`; `MetalExtrusionMaker2/3`: ratios of the previous), and
`AB::HardwareMaker::2.0` x1 (`FinalScale 0.5`). (b) Consumes `HW_Bolt`/`HW_Nut`/`HW_Washer` names from
HardwareMaker (in the Unreal list) and its own `@name=RoofSignHorizonatlSupports`,
`@name=LightbulbEnd/LightbulbEmit/SignNeon`. (c) Emits the zones above; not nested by any group-C
assembler (CityGenerator/SingleBlockGenerator nest no sign tools other than StreetSign — see those studies).

## 10. Lessons for building in Jordan's style
- Drive nested member sizes as ratios of a parent member — keep; never reach the HDA's own parms through
  `../../../../InstanceName/` (use `../../../Parm` relative to the asset root).
- A zone name is API the moment a consumer keys on it — fix typos before release, with a rename map.
- Prefer exposing a derived offset as a ratio over an exposed free "tweak" vector.
