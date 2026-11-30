# Study: AB::AwningGenerator::2.0

Source `Sops/BuildingProps/AB.AwningGenerator.2.0.hda`, label "Awning Generator". 127 nodes, no nested HDAs.
Description `networks/AwningGenerator.md`; check `networks/AwningGenerator.check.md`: FAIL 0, REVIEW 7
(live 4), INFO 3.

## 1. What it makes
A shop-front awning, default 3 m wide (`AwningWidth`, 0.2–4), 2 m deep (`AwningDepth`), 1 m tall
(`AwningHeight`, 0.1–2). Root switch `switch4` by `AwningStyle` (C2): input 0 `Style_01` (Traditional — sloped
cloth canopy with scalloped valance and optional two-colour stripes) / input 1 `Style_02` (Modern — a metal
wedge with front and side overhangs). Both styles pull a shared root-level part, the triangular angle
supports, via `AngledSupportsIn` (`../../AngledSupportsOut`, C1).

## 2. Interface
Standard-ish block: `MaterialStyle` (Principled/Unreal/Unity/**MaterialX** — a fourth variant of the E menu),
`uv_layout_on`, `lightmaps_on`, `vis_uv`, `use_color` (snake_case). Then `AwningStyle`, Traditional-only parms
gated by `hidewhen { AwningStyle != 0 }` (`LowerDecorationShape`, `LowerDecorationAmount` 13 [2–16],
`AddColoredStripes`, `AddStructure`), Modern-only (`top_thinckness` [sic], `top_overhang`, **`dist`** — a parm
literally named `dist` labelled "Top Side Overhang"), colours.
Dead / misleading:
- `AwningStyle` entry 2 "Entry Way": `switch4` has only two inputs, so it silently shows Modern (a Switch
  clamps to the last input). **Menu entry that does nothing.**
- `MaterialStyle`, `lightmaps_on`, `vis_uv`, `use_color`: no node reads them.
- `ClothColor`: only read by `Style_02/color2` on `@name=AwningCloth`, which Style_02 never creates → dead.
  Style_01's no-stripe colour is a typed `color8 0.075 0.1875 0.3`.
- `MetalColor`: read in Style_02 (`color1`); Style_01 uses typed grey `color7 0.2`.

## 3. Order of construction
**Supports (root):** `add2` triangle (pt1 = depth, pt2 = height, closed) → `polyextrude1` inset 0.078 →
`polyextrude2` dist 0.05 → `polyextrude3/4` inset 0.02 + −0.01 (a recessed panel) → `transform2 -$XMAX` →
`transform6 tx = AwningWidth*0.995` copy merged with the original (A6 without the ry 180) → centre
(`-$CEX`, `-$ZMIN`, B6) → `groupdelete1 *` → `uvunwrap1` → name `AngleSupports` → `AngledSupportsOut`.
**Style_01:** `line1` (dist `AwningWidth`, points `LowerDecorationAmount`) → `delete1` keep points `0 1` →
`SizeOut`: one scallop spacing, **measured** — `copy1.t = bbox("../SizeOut", D_XSIZE)`, `ncy = points−1`,
and each scallop's `circle*.scale = ch("../copy1/tx")*0.5` (B1). `switch4` by `LowerDecorationShape` picks
`circle1/2/3`, the same open 180° arc with `divs` 12/2/3 = round / diamond / inset (**candidate pattern
"shape menu = divisions of one primitive"**). `grouprange1` alternates scallops; `color3/4` paint them red/green.
For-each piece: `transform3` (sy 0 about `$YMAX` → a straight top edge), `transform10 ty −0.1` → `skin1`
= valance strip (`Decorations`), `transform4` (+height, +depth) → `skin2` = sloped canopy (A2 used on open
curves). After the loop: `delete4` drops Decorations → convert → `polyextrude2` translate y −2.3 → `knife1`
above y=0 → delete +Z faces (`group1`) — inferred: drops and trims the side cheeks; 2.3 exceeds the
`AwningHeight` max of 2, so a typed overshoot sized to the parm range. Then `ry 180`, centre,
`attribpromote1 Cd` → `groupexpression1 "@Cd.r > .9"` → two colour branches (`color5`/`color6` by
`StripeColor1/2`) — **the stripe selection is carried through the skins in `Cd` and recovered after**
(candidate pattern "encode a selection in an attribute before a topology change"). `polyextrude1` 0.002
cloth thickness → `uvunwrap1` → `AwningCloth` → merge supports (`AddStructure`) → normal → optional
`uvlayout1` → `transform9 -$CEY`.
**Style_02:** `add2` triangle → `polyextrude5 dist AwningWidth` → normal-groups `y1 x1 z1` → delete them →
`polyextrude6` (`top_thinckness`, translate y 0.1 typed) → `z2` → `polyextrude7` (`top_overhang`) → `x2 x3` →
`polyextrude8` (`dist`) → `z3` → `polyextrude9` 0.435 typed → `knife1` z=0 → centre → `AwningUpperMetal`
→ supports → normal → uvlayout → colour → `material` (two `@name=` groups → `../../mats/AWN_*`).

## 4. Hard-surface technique
Profile (triangle Add SOP) → extrude (A3/A4 hybrid); skinning two copies of a curve for cloth (A2); extrude
faces chosen by normal groups (C4); knife as a trim plane. No bevels; per-part `uvunwrap`; vertex normals
cusp 33/22.

## 5. How it stays procedural
No FAIL. Live REVIEW, judged:
- R1 `Style_01/transform3 sy=0` — **checker false positive**: a flatten-to-plane about `$YMAX`, not a
  placement number (same family as the scale-0 collapse idiom).
- R1 `transform10 ty −0.1` — **real, mild**: valance depth is absolute; should be a parm or ratio of height.
- R1 `Style_01/transform8`, `Style_02/transform8 ty −0.001` — acceptable z-fight nudge (absolute epsilon).
- R7 `Style_01/delete1 "0 1"` [checker says dead] — **false positive on both counts**: it IS live (read via
  `bbox()`/`centroid()` expressions, which the reachability pass doesn't follow), and points 0/1 of a Line
  SOP are deterministic.
Unflagged typed values: `polyextrude2 translate −2.3`, `Style_02/polyextrude9 0.435`, `polyextrude6
translate 0.1`. `carve1`, `carve2` have **no input** → `skin3/skin4/merge6` chain is dead; `Style_02/bound1`
unwired.

## 6. Output contract
`s@name` stamped by `attribcreate` (type `index`): **`AngleSupports`** (root `attribcreate1`),
**`AwningCloth`** (`Style_01/attribcreate1`), **`AwningUpperMetal`** (`Style_02/attribcreate1`). Groups deleted
(`groupdelete *`); detail attribs deleted only on the uvlayout branch. `Cd` kept (stripes). Material bound
by `shop_materialpath` only in Style_02; no Unreal branch.

## 7. Idioms
**Measured spacing (bbox of a 2-point line) drives copy and radius** · **shape menu as divisions of one arc**
· **flatten-to-plane (s 0 about $YMAX) then skin** · **selection carried in Cd through topology change** ·
**overshoot-then-knife** · **part named by attribcreate then `@name=` material groups**.

## 8. Weak spots
Dead menu entry "Entry Way"; four dead interface parms; `ClothColor` dead; parm named `dist`; typed −2.3 /
0.435 / 0.1; dead carve/skin3/skin4/bound1 nodes; zone names `AngleSupports` vs canonical? (no `Awning*`
entry known in the zone standard — inferred unbound).

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes by name: `@name=AngleSupports`, `@name=AwningCloth` (`Style_02/color1/2`),
`@name=AngleSupports`, `@name=AwningUpperMetal` (`Style_02/material`); groups `Decorations`, `group1`,
`grouprange1`, `y1 z1 x1 x2 x3 z2 z3`, `extrudeBack`/`extrudeFront`. (c) Emits `s@name` `AngleSupports`,
`AwningCloth`, `AwningUpperMetal`; point/prim `Cd`; no attach points, no pack.

## 10. Lessons for a new tool in Jordan's style
- Derive repeat spacing from a measured sample segment (`bbox` of a 2-point line), then size the motif from it.
- A shape menu can be one primitive with different `divs` — cheap variants, same topology contract.
- When a selection must survive skin/convert, carry it in an attribute and re-group by expression.
- Every menu entry must map to a switch input; every colour parm must reach a Color SOP in every style.
