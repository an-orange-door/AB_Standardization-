# Study: AB::ModulesSkyscrapers::2.0 — one hand-modelled curtain-wall panel, tiled 5 × 5

Source `Sops/Modules/AB.ModulesSkyscrapers.2.0.hda`, label "Modules Skyscrapers", 56 nodes, no subnets, no
nested HDAs. Description `networks/ModulesSkyscrapers.md`; check `networks/ModulesSkyscrapers.check.md`:
FAIL 46 (H1 30, H3 16), REVIEW 4 (R1 3, R7 1). Pass 3, group F.

## 1. What it is
Not a library: **one panel**. `grid1` (1 × 1 xy, `r 0 180 0`, 3 rows × 5 cols — unit size, centred, facing
−Z as in CyberPunk, inferred) → 18 `polysplit` + 6 `edit` (all with `.gdelta`) → `dissolve1` on a long
literal edge list → `polyextrude1` 0.005 / `polyextrude2` −0.008 / `polyextrude3` −0.005 on literal prims
→ split into **`BK_Metal`** (`color1` red) and **`BK_Glass`** (`color2` green) by `blast8/9 "66-69 134-135"`
(groups named after their node, C4). Then `transform1 t 0 0.5 0` + merge (two panels stacked) →
`copy1` × 5 at `t 0 1 0` → `copy2` × 5 at `t 1 0 0` → `fuse3` = a **sheet of tiled unit panels about
5 × 5 units** (inferred; the 0.5 offset of a 1-unit panel overlaps by half — needs a cook to confirm the
intended pattern).
The same recipe exists, unwired, at the root of ModulesClassical (`subnet1` → `edit7…uvunwrap3`, scale
0.25 tiles, `copy3/4` × 5).

## 2. Construction and technique
Box/poly modelling recorded as nodes (T14) on a 1 m grid — relief depths of 5–8 mm. A bevel branch exists
(`delete1` keep non-glass → `EdgeBev1` 88–91° → `polybevel2` offset 0.0004, 12 div) and a glass clean-up
(`delete2` → `dissolve4` literal edges), merged in `merge4` — but **`output0` reads `fuse3`**, so neither
the bevel nor the glass clean-up is delivered (`merge4` is a dead end; checker marks `dissolve4` dead but
not `polybevel2`).

## 3. Selection and delivery
No parameters. One output: the tiled sheet at `fuse3`. No unit piece is exposed — a consumer gets the whole tiled sheet whether it wants one panel or not. Not packed, not normalised
after tiling (spans x −0.5…4.5, inferred).

## 4. Fragility
All FAIL are the hand-modelling history (H1 polysplit/edit ×30, H3 literal lists ×16). R1 ×3 are the
typed tiling offsets (`ty 0.5`, `ty 1`, `tx 1`) — consistent with the unit grid, so acceptable if the
tiling stays. No paths, no missing types.

## 5. Interface / 6. Output contract
Nothing promoted. Emits groups **`BK_Metal`, `BK_Glass`** (shading-zone candidates — the only Modules
library whose groups are already material roles) and `Cd` red/green (same colour-as-class convention as
CyberPunk and Classical). No `s@name`, no UV.

## 7. Release view
Deliver one unit panel (output 0) and the tiled preview (output 1); convert `BK_Metal`/`BK_Glass` to
`s@name` (`Metal`, `Glass`); either deliver the bevelled version or delete the branch; delete the Classical
duplicate.

## 8. Lessons
- A curtain-wall panel is a mullion grid: A10 (features from isoparms) or A9 (knives from parms) would
  rebuild it with mullion count and depth as parms in about ten nodes.
- Unit-size modules (1 × 1, centred) are the CyberPunk/Skyscraper convention — the opposite of the 10 m
  world-placed bays of the Classical family.

## 9. Cross-tool contract
(a) none. (b) none. (c) one tiled sheet, groups `BK_Metal`, `BK_Glass`, `Cd`. (d) **Not nested by any
building generator** (Grep of all `networks/*.md`); SkyscraperGenerator builds its own facades.
