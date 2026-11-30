# Study: AB::WoodPlankGenerator::1.0 ("AB Wood Planks", file `AB.WoodPlankGenerator.1.0.1.0.hda`)

Source `Sops/Modeling/AB.WoodPlankGenerator.1.0.1.0.hda` (44 nodes). Description
`networks/WoodPlankGenerator.md`; check `networks/WoodPlankGenerator.check.md` (2 FAIL live, 2 REVIEW). Pass 2,
group D.

## 1. What it makes
A deck / boardwalk surface of side-by-side planks with irregular widths: default 100 m long run
(`TotalLength`), planks 12 m long (`TotalWidth`), 0.2 m thick (`PlankHeight`), edges rounded 0.018 m
(`offset4`), each plank a random colour from a 10-key ramp. The naming in the network (`foreach_WoodPier`)
suggests it was built for the WoodenPierGenerator decking (inference).

## 2. Construction
- **Plank layout from a jittered line (candidate pattern "noise-spaced breakpoints"):** `line5` (NURBS,
  `dist = TotalLength`, 100 points, order 11) → `uvtexture3` → `convert4` → `attribvop8` adds `aanoise`
  (`freq`, `offset`, `amp`, `rough` promoted) **to X only** (`vectofloat` → `add` → `floattovec`), so points
  slide along the line and gaps become uneven → `carve1` at all breakpoints splits it into 99 segments →
  `primitive1` scales each about its centroid by 0.934 (the gap, a ratio, B7) → `fuse2`.
- **Section:** `polyextrude1` turns each segment into a quad strip of length `TotalWidth`
  (`translate 0 6 0` typed) → `blast2` deletes prim `65` → `edit1` shortens/moves prim `64` →
  `polyextrude2` thickness `PlankHeight` (A3-style flat extrude) → `fuse1` → `connectivity3`.
- **Per plank:** `foreach_WoodPier` → `polybevel1` all edges (`offset4`, round, 1 div) (D1 without angle
  selection) → `asign_instance_id` writes `i@id` and point `colorid` from the loop iteration →
  `attribwrangle1` `Wood_Slats` ramp by `rand(colorid*Seed_Wood_Slats)`.
- **Tail:** optional `divide1` brick (`AddVisions`, sic) → `normal4` (cusp 33) → `uvunwrap1` → `Cd` to vertex
  → `uvlayout1` → `switch2` by `UVStyle`: Normal keeps `uv`; "Unity" copies `uv`→`uv1`; "Unreal" copies
  `uv`→`uv2` → `attribdelete1` (`bld_id colorid`, `class id`).

## 3. Placement, proportions, randomness
Plank count is fixed at 99 by `line5 points 100` — not a parm; widths are therefore `TotalLength/99` ± noise.
Gap is proportional (0.934). The extrusion offset `translate 0 6 0` equals half the default `TotalWidth` and
does not follow it (inferred: wrong centring for any other width). Noise `offset` acts as a layout seed;
colour has its own seed.

## 4. Procedural? (checker judged)
- **H1 `/edit1` — real, live.** The gdelta is empty (4 bytes) but the Edit SOP carries a manual transform on
  prim `64` (`t -0.0326`, `s 0.9738` about `p 66.52 0 -3`) — a hand-trimmed plank at an absolute position.
- **R7 `/blast2 group 65` — real, live**: deletes one plank by number. Both depend on the 100-point line and the
  default length; change `TotalLength` and the wrong plank is trimmed (inferred: these fixed one bad plank in
  a specific scene).
- Typed `translate 0 6 0` (not flagged; polyextrude translate is outside R1) — real.

## 5. Interface
12 parms flat: `UVStyle` (Normal/Unity/Unreal — a UV-channel switch, not the MaterialStyle contract),
`TotalLength` (range 0–10 vs default 100), `TotalWidth` (range −1–1 vs default 12), `PlankHeight`,
`Seed_Wood_Slats`, `Wood_Slats`, noise `freq`/`offset`/`amp`/`rough`, `offset4` (bevel "Distance"),
`AddVisions`. Missing: plank count or nominal plank width, gap.

## 6. Cross-tool contract
- **Consumes:** nothing.
- **Emits:** polygon planks with vertex `Cd`, `uv` (+ `uv1` or `uv2` copy by `UVStyle`), vertex `N`; `id`,
  `class`, `colorid`, `bld_id` deleted. **No `s@name`, no material.** Not nested by any extracted tool.

## 7. Lessons for building a new tool in Jordan's style
1. Irregular spacing from one noise on a line's breakpoints, then `carve` + per-segment scale for the gap — a
   compact layout idiom worth naming.
2. Per-piece `iteration` → `colorid` → ramp colour is his standard variation recipe (also Barbwire, Pipe).
3. Never fix one bad piece with Blast-by-number + Edit; expose count/width or clamp the noise instead.
4. Offsets that "centre" a part must be expressions of the size parm (`TotalWidth*0.5`).
