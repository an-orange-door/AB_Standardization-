# Study: AB::MailBoxGenerator::2.0

Source `Sops/CityProps/AB.MailBoxGenerator.2.0.hda`, 93 nodes, no nested HDAs, not nested by other tools.
Description `networks/MailBoxGenerator.md`; check `networks/MailBoxGenerator.check.md`: FAIL 0, REVIEW 13
(all live), INFO 3. City-prop template (see TrashCanGenerator). Root `ZoneNames` is a 2026-11-30
release-prep addition, not Jordan's.

## 1. What it makes
A street collection mailbox (USPS-style blue box by inference from the sloped top and splayed legs; no
standard cited): body 0.51 W x 0.97 H, depth = `mbox_box_width*.75`, top sloped by raising two box points
0.3 m, a recessed mail slot (opening 0.73-0.97 m high, half-width 0.36), legs, and a two-colour graphic
on three faces. Subnet `mail_box` holding `MBOX_BASE_OUT` (body), `create_legs`, `create_graphics`,
`subnet2` (graphic attach points), `create_light_map`, `mats`; root null `MAIL_BOX_OUT`.

## 2. Interface
Template toggles (`tool_mode_on` dead - no reference) then sizes. Names reveal copy lineage:
`trsh_box_depth2` "Opening Bottom Height" and `trsh_box_depth3` "Opening Top Height" (trash-can prefix,
"depth" name for a height), `mboc_graph_color1` (typo), `color6`. All other parms are read.

## 3. Order of construction
Body: `box1` → `transform3` (**points `7 6` raised `ty 0.3`** - the sloped top) → `transform1`
(`-$YMIN`) → `knife2`/`knife1` at x = ±`mbox_opening_width` (knife1 mirrors knife2 by reference) →
`knife3`/`knife4` at the opening heights → face groups `x1 x2 z1 y1` (C4) → `MBOX_BASE_OUT`. Slot:
`object_merge ../MBOX_BASE_OUT` → `polyextrude1` on **prim `20`** (the slot face) by `-inset_1_depth` →
inset `slot_inset` → `-inset_2_depth`. Legs (`create_legs`): bottom face (`y1`, minus prim `2`) halved by
knives at x=0, each half scaled `sx 1.5` about its outer edge (`p = $XMIN`/`$XMAX`), knifed at z ±0.8 and
extruded 0.4. Graphic (`create_graphics`): `grid1` 0.2 x 1 → `polybevel1` on points `2 3` (round, 24
div) → `rz 45` → knife + mirror → second copy at `tx 0.45759744942188263` → extruded 0.01 → centred and
scaled 0.5. Attach points (`subnet2`): body faces `x1 x2 z1` below the opening, cut by `knife5` whose
every parm is a **channel reference to `../../knife3`** (comment "Referenced from knife3"), each face set
→ `facet` → `normal` → `scale 0` about centroid → three points → `copytopoints1`. Then the template tail:
UVs, optional layout/lightmap, normal 22, `groupdelete *`, `SP_mailbox`, `material1`.

## 4. Hard-surface technique
Box + point move for the slope, knives as edge loops, extrude cascade for the slot; graphic as a bevelled
2D shape extruded (an A3 cousin without normalise/fit). No edge bevels on the body.

## 5. How it stays procedural
No hand-edit nodes, but several index picks and absolutes:
- **R7 `transform3` points `7 6`** - acceptable: Box SOP point order is fixed; but the 0.3 m rise is
  absolute (does not follow `mbox_box_height`).
- **R7 `polyextrude1` group `20`** - real, bounded fragility (as ElectricBox `delete7`): valid while all
  four knives cut the box.
- **R7 `create_graphics/polybevel1` points `2 3`** and **`create_legs/delete2` prim `2`** - acceptable
  (fixed Grid/box topology).
- **R1 `subnet2/transform4..6 scale 0`** - false positives (collapse-to-point idiom, B4).
- **R1 `create_legs/transform4/5 sx 1.5`, `create_graphics/transform6 scale 0.5`** - acceptable ratios
  (B7). **R1 `create_graphics/transform5 tx 0.45759744942188263`** - real: a dragged absolute offset
  between the two graphic halves; **`rz 45`** acceptable.
- Not flagged: `create_graphics/polybevel1.offset = ch("../grid1/sizex")0000000000000003` - a malformed
  expression (a pasted `0.30000000000000003` fused onto a `ch()`); as extracted it is not valid HScript
  (real bug unless the evaluator tolerates it - not cooked). `create_legs` knives at z ±0.8 lie outside
  the default 0.38 m body depth; whether legs survive depends on which side each knife keeps (not
  verifiable offline).

## 6. Output contract
`ZoneNames`: `SP_mailbox` → `s@name = "MailBoxBody"` (one zone, all prims). `shop_materialpath
../mats/SP_mailbox`; `Cd` (body, graphic 1, graphic 2); `uv`, optional `uv1`; vertex N cusp 22.

## 7. Idioms
**Parm-linked twin node** (`subnet2/knife5` channel-references every parm of `knife3`, so the attach
region follows the slot cut) - candidate new C-pattern "reference, don't copy, a cutting node" ·
**mirror by referenced origin** (`-ch("../knife2/originx")`) · **scale about own edge**
(`p = $XMIN`/`$XMAX`) for splayed legs · **face-centre attach points** (as TrashCan) · template tail.

## 8. Weak spots
- Index picks after knives (`20`), absolute slope/leg/graphic offsets, malformed bevel expression.
- Copy-lineage names (`trsh_box_depth2/3`, `mbox_` reused by ElectricBox's dead `mbox_leg_height`).
- One zone; graphic colour exists only as `Cd`.

## 9. Cross-tool contract
(a) Nested: none. (b) Consumes internally: `x1 x2 z1 y1`, `extrudeFront`, `graphic`, `SP_mailbox`; node
path `../MBOX_BASE_OUT` and `../../knife3/*`. (c) Emits `s@name "MailBoxBody"`, group `SP_mailbox` and
`graphic` is deleted by `groupdelete1 *` before output; `shop_materialpath`, `Cd`.

## 10. Lessons for a new tool in Jordan's style
- When a second cut must match a first, channel-reference the whole node (as `knife5` → `knife3`).
- Express the slope rise and leg sizes as ratios of the body, not 0.3/0.4/0.8.
- Name parms for what they are (`OpeningBottomHeight`), not for the tool they were copied from.
- Validate expression parms after pasting values; a fused literal breaks silently in the file.
