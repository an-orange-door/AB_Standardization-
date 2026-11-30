# Study: AB::PanelGenerator::2.0 ("AB Panel Maker")

Source `Sops/Panels/AB.PanelGenerator.2.0.hda` (20 nodes). Description `networks/PanelGenerator.md`; check
`networks/PanelGenerator.check.md` (0 FAIL, 0 REVIEW). Pass 2, group D. **Authorship:** listed by the lead as
mostly another author's work; the network reads like a recursive-subdivision tutorial (see 7).

## 1. What it makes
Sci-fi / greeble panelling: `ncy` (3) copies of a 10 × 10 m grid laid out by a Copy SOP, each recursively
sliced into random rectangles (7 rounds), every rectangle inset 0.01 and extruded 0.2.

## 2. Construction
- **Base:** `grid1` (`zx`, 10 × 10, rows/cols 2 — one quad) → `copy1` (`copyxform`) whose `ncy`, `xOrd`, `t`,
  `s`, `scale`, `newgroupprefix`, `copyattrib` are **the Copy SOP's own parms promoted 1:1** (default
  `t = 11 0 0`) → `OUT_01` → `object_merge1`.
- **Recursive split (VEX + loops):** `compile_begin1` → `foreach_begin1` (**feedback**, `iterations 7` typed)
  → `foreach_begin2` (per piece) → `set_clip_pos_and_direction` (prim wrangle): bbox of the piece, a clip
  centre from `onoise(@P + seed + iteration + @Frame)` fitted into the bbox, and a coin flip
  `x_or_z = floor(rand(@primnum+riter+seed_x_or_z)*2)`, written as detail attribs → `clip1` (dir Z) / `clip2`
  (dir X) with origin `detail(-1,"clipcenter",…)` (spare-input references) → `switch1` by `x_or_z` →
  `compile_end1`.
- **Relief:** per piece `polyextrude1` (inset 0.01) → `polyextrude2` (front only, 0.2) → `foreach_end3`
  (display flag; there is no `output0`).

Grammar fit: none of A1–A7 directly; the recursive feedback-clip is a candidate pattern ("recursive bbox
subdivision") but it is this other author's idiom, not Jordan's.

## 3. Placement, proportions, randomness
Split positions are noise in the piece's own bbox (proportional); seeds `seedx`, `seedz`, `seed_x_or_z`
promoted. **`@Frame` is added to the noise input**, so the panel layout changes every frame — geometry is
time-dependent in a modeling tool (real defect; the checker has no rule for `@Frame`/`$F` in modeling code).
Inset/extrude depths and the 7 iterations are absolute and typed.

## 4. Procedural? (checker judged)
Clean by the rules (only I1). Not caught: the `@Frame` dependence; typed `iterations 7`, `inset 0.01`, `dist 0.2`,
grid `10 10`; no `output0` (output = display flag on `foreach_end3`). Splits are clipped half-spaces, so the
result is always rectangles — no hand edits.

## 5. Interface
10 parms: the promoted Copy SOP block (`ncy`, `xOrd`, `t`, `s`, `scale`, `newgroupprefix`, `copyattrib`) — stock
lowercase names and a 6-item transform-order menu that no AB tool uses elsewhere — plus three seeds. Missing:
panel size, recursion depth, inset, depth. Labels are stock ("Output Group Prefix", "Copy Number Attribute").

## 6. Cross-tool contract
- **Consumes:** nothing (no `(0)` input).
- **Emits:** polygons; groups `extrudeFront` (from `polyextrude1 outputfrontgrp`), prim attribs `min`/`max`
  (vectors written by the wrangle per piece, not deleted), detail `clipcenter`/`x_or_z` inside the loop.
  **No `s@name`, no UVs, no normals, no material.** Not nested by any extracted tool.

## 7. Style notes (other author)
Markers that differ from Jordan's grammar: whole stock-node parm blocks promoted instead of designed parms;
detail-attribute + `spare_input` communication between wrangle and clip; compile blocks; no `*Out` part nulls
(one `OUT_01`); no output contract (no name/UV/normal tail); time used as a noise offset. Keep out of the grammar.
If Jordan adopts the idea, rebuild it with designed parms (`PanelSize`, `Depth`, `Iterations`, `Seed`) and his
tail (`s@name`, normals, UVs, MaterialStyle).
