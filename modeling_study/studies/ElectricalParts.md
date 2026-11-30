# Study: AB::ElectricalParts::2.0

Source `Sops/Parts/AB.ElectricalParts.2.0.hda` (label "Electrical Parts" - no "AB" prefix), 571 nodes, no
nested HDAs, not nested by any tool. Description `networks/ElectricalParts.md`; check `.check.md`: FAIL 93
(live 68), REVIEW 91, INFO 16. **It is the utility-pole parts set copied out of UtilityPoleGenerator 3.0**
(`/CreateElectricalParts/Bracket_001`, `Bracket_002`, `Streetlight_001`, `ut_pole_strap_001`,
`Transformer_001`, connector subnets): same subnet names and near-identical node counts (Bracket_002 45/45,
Transformer_001 27/27, Streetlight_001 57/54). UtilityPole does not nest this HDA - A7 contradiction.

## 1. What it makes
Pole-top electrical hardware by `PartType`: 0 Bracket (`Brackets/Bracket_001|002` by `BracketType`),
1 Connectors (`Connectors/Connector_001..006` by `ConnectorType2` - insulators, cross-arm connectors),
2 Lights (`Lights/Streetlight_001`, a cobra-head arm+lamp; single-input switch), 3 Transformers
(`Transformers/Transformer_001`, a can transformer: `tube1` radscale 0.274, height 1.5). Root
`switch1` (`PartType`) → `output0`. `ut_pole_strap_001` at root is template-flagged and unwired (dead).
Real-world size: parts are modelled at metre scale (transformer 0.55 m diameter x 1.5 m - plausible for a
pole-mount can, inference) and **not normalised**.

## 2. Interface
Three parms: `PartType` menu (4 entries, all wired), `BracketType` integer `0! 1!`, `ConnectorType2`
integer `0! 7!` - **range allows 6-7 but only six connectors (0-5) exist** (the switch has six inputs). No
size, material or UV parms. Interface naming `ConnectorType2` suggests a removed `ConnectorType`.

## 3. Order of construction
Each part is a self-contained subnet ending in an output; e.g. `Bracket_001`: `box1` (0.15 x 0.3 x 0.05)
→ `polyextrude1` on **prim `2`** with dragged `translate 0 0.065072637051343918 0`, `scale 1 0.3 1` →
`polyextrude2` 0.411 → bevel. `Transformer_001`: `tube1` → `delete2/7` (prim `0`) → extrude/inset
cascade → `name = "Transformer_001"`. `Streetlight_001`: arm from a legacy `curve1` (`.data`) + `edit1`
→ `resample1` → `sweep1` with `circle1` → `skin1` → rowcol UV → convert; lamp head from nested subnets
with Edit SOPs (`subnet1/subnet2/subnet1/edit2..4`); the lens face is selected by a **bounding-box group
with typed numbers** (`extrude1`: `size 0.53046488761901855 0.13094604015350342 1`, `t 3.2275732755661011
...`) → `polyextrude2` → `StreetLightEmit`; groups `StreetLightCase`, `StreetLightArm` → `name1`
(**name from groups**, raw `donamefromgroup "on"`) → colour by `@name=StreetLightArm @name=StreetLightCase`
and `@name=StreetLightEmit`.

## 4. Hard-surface technique
Box/tube poly modelling with extrude cascades on index-picked faces, A1 sweep for the light arm, bevels on
literal edge lists; no angle-group bevels in the brackets/connectors.

## 5. How it stays procedural
Largely hand-modelled; but every part is fixed-size library geometry, so "procedural" here means "does
it rebuild deterministically", which it does.
- **H1 (live 32: Streetlight_001 18, Bracket_002 8, Bracket_001 2, Connector_005 2...)** - real: Edit SOPs
  with deltas and a legacy drawn `curve` arm.
- **H3 (live 38: Streetlight_001 20, Bracket_002 10, Connector_004 8)** - real literal edge/prim lists.
- **R7** prim picks (`polyextrude1 group 2`, `delete group 0`) - acceptable on fixed primitives, fragile
  after booleans/edits.
- **R2** (Connector_004/005, Streetlight_001) - real: Add/curve points typed beside expressions.
- **Dead findings** (Connector_006 parts, `ut_pole_strap_001`, part of Streetlight_001) - the three **R9**
  are all dead: `ut_pole_strap_001/box1.size y = ch("../../../../strap_lngth")` reaches four levels up,
  **outside the HDA**, to a UtilityPole parm - proof of copy-paste extraction.
- Not flagged: `Connectors/Connector_003/transform5` = `-ch("../transform4/rz")9` (fused literal; the
  same node exists in UtilityPole `VerticalConnector_002/transform5`).
- Not flagged: the bounding-box group `extrude1` with typed size/centre is a hand selection in disguise
  (proposal: R-rule for `groupbounding on` with literal, non-expression size/t).

## 6. Output contract
`s@name`: `StreetLightArm`, `StreetLightCase`, `StreetLightEmit` (Streetlight), `Transformer_001`
(Transformer); **brackets and connectors carry no `s@name`** (grep of `string1`/Name nodes finds only
these). `Cd` on the streetlight; `uv` per part; no grounding/normalising contract.

## 7. Idioms
**Parts-library HDA = integer/menu switch over part subnets** (C2) · **name from groups** (as
HardwareMaker) · **colour by `@name=`** · **emit zone as its own name (`StreetLightEmit`)** for an emissive
material.

## 8. Weak spots
- Duplicate of UtilityPole's parts; fixes must be made twice (or the pole should nest this HDA).
- Integer ranges larger than the variant count; no zones on 8 of 10 parts; no size convention.
- Dead references outside the asset (`../../../../strap_lngth`).

## 9. Cross-tool contract
(a) Nested: none. (b) Consumes internally: groups `extrude1`, `extrudeFront`, `extrudeSide`, `group1`,
`StreetLightArm/Case/Emit`; outside reference `../../../../strap_lngth` (dead). (c) Emits
`StreetLightArm`, `StreetLightCase`, `StreetLightEmit`, `Transformer_001`. Note: StreetLightGenerator and
UtilityPoleGenerator use their own copies; the `StreetLightArm`/`StreetLightCase` strings recur in
StreetLightGenerator's material groups (`@name=StreetLightArm @name=StreetLightCase`), so the names are a
shared vocabulary even though the geometry is copied.

## 10. Lessons for a new tool in Jordan's style
- Extract shared parts into one HDA and nest it - do not copy the subnets (UtilityPole should consume this).
- Make menus/ranges match the variant count exactly.
- Every library part should leave with `s@name`, grounded/centred by a stated convention.
- Replace typed bounding-box selections with angle/normal groups or measured bounds.
