# Study: AB::ModuleAssembler::1.0 — the missing link: a footprint → GF/MF/TF facade assembler (orphaned)

Source `Sops/Modules/AB.ModuleAssembler.1.0.hda`, label "AB Module Assembler", 93 nodes, flat (no subnets),
no nested HDAs. Description `networks/ModuleAssembler.md`; check `networks/ModuleAssembler.check.md`:
FAIL 0, REVIEW 4 (R1 ×3 `scale 0` = collapse idiom, false positive; R2 `add1` typed footprint), INFO 3.
Pass 3, group F.

## 1. What it is
The only tool in `Sops/Modules` that is a **generator, not a library**: it takes module geometry and a
footprint and wraps a building. It is the contract the libraries were presumably meant to satisfy
(inference) — and no library or building nests it.

## 2. Inputs (the module contract it expects)
- **Input 0 (`IN`)** = all modules in one stream, selected by **group prefix**: `delete1 GF*` → `GF_IN`,
  `delete2 MF*` → `MF_IN`, `delete7 TF*` → `TF_IN` (ground / mid / top floor).
- **Input 2 (`INPUT_1`)** = optional footprint curve; input 1 is unused. If empty, `switch4 input =
  npoints("../INPUT_1/") != 0` falls back to `add1`, a typed **120 × 145 m** rectangle (`pt1 120 0 0`,
  `pt2 = ch("pt1x") 0 145`) — C8 input-or-default.
- Module expectations (from how it measures them): each tier is recentred `t = -$CEX -$CEY 0`
  (`transform1/3/8`, z untouched → module back face assumed at z = 0); module **width** =
  `bbox("../IN", D_XSIZE)` of the **whole input** (so all tiers must share one width); tier **height** =
  `bbox(GF_IN|MF_IN|TF_IN, D_YSIZE)`.

## 3. Construction (B1, B4, E1-like copy)
1. Footprint → `resample` at the module width → `color` black; corner spheres (`sphere1/2` rad 0.5 copied to
   the footprint points) → `group1/2` bounding-object point group → red (`color2/4`).
2. For each tier: `polyextrude` the footprint up by the tier height (MF: `dist = bbox(MF_IN, D_YSIZE)*10`,
   `divs 10` → **ten mid floors, typed**) → `attribpromote Cd` max → drop caps (`extrudeFront`) →
   `partition` by colour (`color_<r>_<g>_<b>`, G "colour as class id") → `facet` unique → `normal` cusp 33.
3. Black (non-corner) faces: collapse each to its centre (`transform2/4/7 scale 0` about `$CE*`, B4) →
   `copytopoints` the tier module onto each point (oriented by the face `N` — inferred) inside a for-each.
   Red (corner) faces are kept as plain wall quads (`delete6/8/11` → `attribdelete Cd`).
4. Stack: MF at `ty = bbox("../GF_AssembleOut", D_YSIZE)` (`transform5`), TF at `bbox("../MF_AssembleOut",
   D_YMAX)` (`transform6`) — B2 stacking by measured bbox. `merge1` → `normal4` cusp 22 → `output0`.

## 4. Fragility
Clean against the checker. Real issues: mid-floor count 10 and corner radius 0.5 typed; module width from the
whole input (a wider TF silently changes the GF spacing); if the footprint length is not a multiple of the
width, `resample` leaves a short last face that still receives a full module (inferred overlap); corners are
blank quads (no corner module); `switch1` (constant `input 1`, unwired) is clutter (C5).

## 5. Interface
**No promoted parameters.** Floor count, corner treatment, module width override and seed are all
candidates. Group-prefix input (`GF*/MF*/TF*`) is its API.

## 6. Output contract
Merged facade polygons with vertex normals; whatever `name`/groups the modules carried pass through
(copytopoints `idattrib = name`). No packing, no per-instance id.

## 7. Release view / 8. Lessons
- This is the right shape for kit-bashing: modules in by group, footprint in by curve, measured stacking. It
  needs: floor count parm, per-face variant choice (F5 random index → module variant), corner modules,
  remainder handling, and packed instances with `s@name` passed through.
- Of the libraries, only the Classical family emits `GF/MF/TF`-style tier groups (`GF`, `MF`, `TF` in
  ModulesClassical 002; `gf*/mf*/tf*` in the ArtDeco master) — none delivers them as separate, normalised,
  equal-width pieces, so none can feed this tool unmodified (inferred from §2 expectations).

## 9. Cross-tool contract
(a) none. (b) consumes input groups `GF*`, `MF*`, `TF*`; module bbox. (c) emits one facade.
(d) **Orphaned, confirmed**: Grep of every `networks/*.md` for `ModuleAssembler` finds only this tool's own
files.
