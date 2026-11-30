# Study: AB::ButtonPanels::1.1 ("AB Button Panels")

Source `Sops/Modeling/AB.ButtonPanels.1.1.hda` (49 nodes). Description `networks/ButtonPanels.md`; check
`networks/ButtonPanels.check.md` (2 FAIL on one no-op node; 11 REVIEW, 10 of them false positives). Pass 2,
group D.

## 1. What it makes
A small appliance button strip (kitchen/elevator style): a column of rounded-rectangle buttons, each sitting in a
raised metal rim. Real sizes: button cell 0.04 × 0.02 m, rim 7 mm high, button 2.6 mm proud, corner radius 6 mm.
Two zones: `Kitchen/ButtonPlatsic` (sic) and `Kitchen/ButtonRim`.

## 2. Construction
- **Cells:** `grid1` (`size = BaseSizeX, BaseSizeY*ButtonAmountHeight`, **rows 10, cols 2 typed**) → piece
  for-each per face.
- **Per cell (A3 flat-part recipe):** `polyextrude1` inset only (`inset`) → `polybevel3` point fillet on the 2D
  face (`offset` "Round Corners", 12 divs, D2) → `polyextrude2` rim height (`ButtonRimHeight`, front group) →
  `fuse1` → `polyextrude3` inset the front (`ButtonInset`) → `polyextrude4` button height (`ButtonHeight`,
  groups `extrudeFront1`/`extrudeSide1`).
- **Split by extrusion groups:** button = `delete4` keep `extrudeFront1 extrudeSide1` → `EdgeBev2` (edge
  angle) → `polybevel7` (0.0005, 4 div, typed) → `uvflatten1` SCP → name `Kitchen/ButtonPlatsic`;
  rim = the rest (`delete3`) → `EdgeBev1` → `polybevel_` (`ButtonRimBevel`, `ButtonRimDiv`) → `fuse2` →
  `uvflatten2` ABF → `edit1` → name `Kitchen/ButtonRim`. Grammar: D1 (`EdgeBev*` glob, C4 names), D2, D4.
- **Colour:** `i@id` per cell from iteration; `RampColorType` switch: Random (`rand(@id*Seed_RampColor)` into
  `ButtonRampColor1`) or Vertical (`uv1` from a `texture` projection read in `attribvop1` into
  `ButtonRampColor2`); `Cd` promoted point→prim(max)→point so a cell is one flat colour; rim gets
  `MetalRimColor`.
- **Tail:** `uvlayout1` → groups/detail attribs deleted → `normal1` (cusp 33) → `ButtonPanelOut_01` → `output0`.

## 3. Placement, proportions, randomness
Cell layout is the grid; every height/inset is an absolute parm (sensible at this millimetre scale). Seed
`Seed_RampColor = 1` sits on the wrangles, not promoted. **Count bug (inferred):** `grid1 rows 10, cols 2` is
typed, so the strip always has 9 buttons; `ButtonAmountHeight` only stretches the grid height (taller cells).

## 4. Procedural? (checker judged)
- **H1 `/edit1` ×2 — harmless leftover.** Empty 4-byte delta and identity parms (`t 0 0 0`, `s 1 1 1`) on prim
  `116`: the node does nothing. Delete it; it also carries R7 `group 116`.
- **R9 ×10 on `/attribwrangle3` — false positive.** The interface ramp is `ButtonRampColor1`; Houdini names
  ramp instances of a parm ending in a digit with an underscore (`ButtonRampColor1_1pos`), so the references
  resolve (inference from Houdini's multiparm naming rule; the checker does not know it). `attribvop1`'s
  identical `ButtonRampColor2_1pos` references were not flagged — consistent with this.
- Typed: `polybevel7 offset 0.0005, 4 div`, grid `rows/cols`.

## 5. Interface
14 parms flat, PascalCase with older lowercase `inset`/`offset`: sizes, `ButtonAmountHeight` (label typo
"Amoun tHeight"; effectively a height scale), rim/button heights and bevels (`ButtonRimDiv` is an int with a
float range 0.0001–0.1), `RampColorType` (menu label "Vertical Rap"), two button ramps gated by `hidewhen`,
`MetalRimColor`. Missing: button count (rows/cols), seed, button bevel.

## 6. Cross-tool contract
- **Consumes:** nothing.
- **Emits:** prim `s@name` `Kitchen/ButtonPlatsic` and `Kitchen/ButtonRim` — **path-style zone names with a
  category prefix**, unlike every other tool in this group, and with a spelling error that downstream
  `@name=Kitchen/ButtonPlatsic` deletes (`delete1`, `delete6`) depend on. Point `Cd`, `uv`, vertex `N`;
  groups and detail attribs deleted; `id`, `uv1` deleted. No material, no pack.

## 7. Lessons for building a new tool in Jordan's style
1. A whole hard-surface part from one face: inset → fillet the 2D outline → extrude → inset → extrude, then split
   by the extrusion's front/side groups into zones. Clean and fully parm-driven.
2. Edge-angle groups named after their node (`EdgeBev1/2`) and bevels that glob `EdgeBev*` (C4, D1).
3. Promote point colour to prim (max) and back to make per-part flat colours.
4. Expose the grid rows/cols; a count parm that only changes size misleads.
5. Zone names are an API: decide the vocabulary (`Kitchen/...` vs flat PascalCase) and spell it once.
