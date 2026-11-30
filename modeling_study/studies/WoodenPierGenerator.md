# Study: AB::WoodenPierGenerator::1.0

Source `Sops/SetDressing/AB.WoodenPierGenerator.1.0.hda`, 75 nodes (50 at root, two attribute VOPs).
Description `networks/WoodenPierGenerator.md`; check `networks/WoodenPierGenerator.check.md`: FAIL 2
(live 2), REVIEW 7 (live 7). Pass 2, group C.

## 1. What it makes
A long timber pier: a 100 m plank deck (`line5 dist 100`, 100 points → ~100 planks, each extruded 6 m wide
and 0.2 m thick) on two rows of round piles (`tube1` r 0.5 m, h 6 m, banded with a coloured ring), the whole
rotated ~90° and moved ~73 m. Not parametric in shape: the interface is three colours only.

## 2. Interface
`PostColor`, `BandColor`, `Pier_Clor` (sic — typo in the parm name, read by `color7` as
`ch("../Pier_Clorr")`). Nothing dimensional, no counts, no seed, no material/UV block. All geometry is typed
in nodes.

## 3. Order of construction
Deck: `line5` (NURBS, X, 100 m, 100 pts) → `uvtexture3` → `convert4` → `attribvop8` (aanoise `amp 119`
added to P.x only — `floattovec1` rebuilds P from noisy x, original y, z: plank-spacing jitter) → `carve1`
(`allubreakpoints on`, one prim per segment) → `primitive1` (scale 0.934 about `$CE*`, plank gaps) →
`fuse2` → `polyextrude1` (translate `0 6 0` = 6 m plank length; `dist 11.04` is inert because
`xformfront on` — inference) → **`blast2` deletes prim `65`** → **`edit1` moves/scales prim `64`** (stored
`.gdelta`) → `polyextrude2` (0.2 thick) → per-piece `polybevel1` (0.018) in a for-each → `divide1` →
`normal4` → `maskbyfeature1` (AO → `Cd`) → `color7`.
Piles: `tube1` → `BottomDelete` (normal −Y prims) → `delete1` → `EdgeBev1` (88–91°, D1) → `polybevel2`
(0.032) → `transform2 ty = -$YMIN` (B6) → knives at `height-.3` and `height-.6` (`ch("../tube1/height")`)
cut a 0.3 m band → `polyextrude3` (0.03) = band (`band` group, `color8`); remainder = `post` group
(`color9`) → `merge6` → `transform3` (`ty -$CEY`) → `transform7` (`ty -2.1`) → `uvtexture4` →
`attribvop9` (noise on P, amplitude = luminance of a ramp over uv) → `copy1` (copyxform, 8 copies,
`tx 14.281`) → `copy2` (one copy, `tz -6.1`).
Assembly: `merge4` → `uvunwrap3` → **`transform10`** (`t 3.55 -0.198 9.89`, `ry 89.89`, odd pivot and
`prexform_t`) → `attribpromote3` → `attribdelete8` (`class`) → **`transform1`** (`t -0.618 0 72.99`) →
`output0`.

## 4. Hard-surface technique
Deck = **segment-and-shrink** (same recipe as SmallBridgeGenerator: carve at all breakpoints → primitive
scale about centroid → extrude), here with noise jitter on the skeleton first. Band on the pile = **knife
pair + extrude** (same as HayBaleGenerator), knife heights derived from `tube1/height` (B1-style channel
reference to a sibling node). AO baked into `Cd` with `maskbyfeature` for a vertex-colour look.

## 5. How it stays procedural
- **H1 live `edit1`** (+ `.gdelta`, + R7 `group 64`): one plank hand-moved/scaled — a deliberate "broken
  plank" detail done by hand. Real defect: any change to deck length/point count re-targets prim 64.
- **R7 live `blast2 group 65`**: a missing plank chosen by number. Real defect (same reason); should be a
  seeded random selection.
- **R1 `transform10`, `transform1`** (16-digit values, `ry 89.891`): scene placement baked into the tool
  output — real problem; a generator should output at origin (B6).
- **R1 `copy1 tx 14.281`, `copy2 tz -6.1`, `transform7 ty -2.1`**: pile spacing/row gap typed, not derived
  from deck length or plank length (8 x 14.281 = 114 m of piles under a 100 m deck — inference that they no
  longer match). Real, lower severity.

## 6. Output contract
Unpacked mesh, vertex `Cd` (AO-multiplied colour), `uv`; groups `post`, `band`, `BottomDelete`... not
deleted (no `groupdelete` in the asset); `class` prim attrib removed. **No `s@name`, no material.**

## 7. Idioms
**Segment-and-shrink boards** · **noise jitter of a skeleton before segmenting** · **knife-pair band** ·
**knife height by `ch()` to a sibling's parm** · **AO → Cd via maskbyfeature** · **copyxform for rows**.

## 8. Weak spots
Hand-edited plank, index-blasted plank, baked scene transforms, typed pile grid, colour-only interface,
parm typo `Pier_Clor`. Inference: this is a scene asset wrapped as an HDA, not a generator.

## 9. Cross-tool contract
(a) No nested HDAs. (b) No inputs consumed. (c) Emits unnamed mesh with `Cd`, `uv`, groups `post`/`band`;
nothing for downstream to key on. Not nested by group-C tools.

## 10. Lessons for a new tool in Jordan's style
- Take the deck path as an input curve (or `Length` parm) and derive pile spacing as `Length / (N-1)`
  (B5 count+1 on a line) so piles always land under the deck.
- Replace `edit1`/`blast2` with seeded random selection (`attribrandomize` / `@id` mod) for missing and
  displaced boards.
- Never ship scene placement transforms inside a generator; ground and centre at the end (B6).
- Share the board recipe with SmallBridgeGenerator as one sub-network (candidate nested library part).
