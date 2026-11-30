# Study: AB::CeramicPotGenerator::1.0

Source `Sops/SetDressing/AB.CeramicPotGenerator.1.0.hda`, 71 nodes, flat at root. Description
`networks/CeramicPotGenerator.md`; check `networks/CeramicPotGenerator.check.md`: FAIL 19 (live 19),
REVIEW 4 (live 4). Pass 2, group C.

## 1. What it makes
Four fixed ceramic pot variants laid out on a 1 m grid, each split into inside and outside surfaces. Not a
generator: the **parameter interface is empty** and every variant is a hand edit of one drawn profile. The
profile coordinates are all multiples of 0.0254 (`-0.2286`, `-0.254`, `-0.2794`, `-0.381` ...) — drawn on an
**inch grid** — giving a pot about 0.76 m across (max radius 0.381 = 15 in) and 0.69 m tall (27 in).

## 2. Interface
None (DialogScript empty). No inputs read.

## 3. Order of construction
`curve1` (NURBS Curve SOP, typed coords, plus a saved `curve1.data`) is the master half-section. Variant 1:
`revolve1` (360°, 10 divs, Y axis) → `convert1` → `group1` (edge group by **literal edge list**
`p566-526 p86-126-...`) → `uvflatten1` (SCP, `seamgroup group1`) → `uvlayout3`. Variants 2–4: `edit2`,
`edit4`, `edit5` (hand-moved points of `curve1`, stored `.gdelta`) → `revolve2..4` → same chain with
`group2..4` (the same literal edge list) → `uvlayout4..6` → `uvtransform1..3` (UV offset `1 0`, `0 1`,
`1 1`: each pot gets its own UV tile).
Each variant is then split by **primitive number**: `blast1/2` `1680-2399`, `blast3/4` `2000-2399`,
`blast5/6` `1677 2040-2399`, `blast7/8` `0-39 2000-2399` (negate on/off pairs) → groups
`inside_vs_N` / `outside_vs_N` (C4 `opname`) → merge → `transform1..3` (`t -1 0 0`, `-1 0 1`, `0 0 1`)
→ `reverse` → `normal` (cusp 60) → `groupdelete group*` → `VS_OUT_01..04` nulls → `merge1` → `name1`
→ `CERAMICS` null → `output0`.

## 4. Hard-surface technique
Profile → `revolve` is the right lathe method for pottery (a turned-part cousin of A2 section stacking).
Seams by edge list and inside/outside by prim range are the opposite of D4's normal-direction seams.

## 5. How it stays procedural
It does not; every class of finding is real:
- **H2/R2 `curve1`**: hand-drawn profile with stored data. For a fixed hero shape this is content (an
  acceptable *source*), but as a generator it should be parm-driven (A4 points from parms).
- **H1 `edit2/4/5`**: variants made by dragging profile points. Real — variants should come from parms
  (neck radius, belly height, lip) on one profile.
- **H3 `group1..4`**: seams as a literal edge list on revolve topology; correct only while `divs 10` and the
  curve point count never change. Real — seams can be derived (profile point groups → revolve, or
  `uvflatten` with a seam from the revolve's start column).
- **H3 `blast1..8`**: inside vs outside by prim range. Real — derive from the profile (group the inner
  profile points before revolve, or normal·radial-direction test).
- **R1 `transform1..3`**: typed 1 m layout grid — acceptable for a preview sheet, but it is in the output.

## 6. Output contract
`name1` uses `namefromgroupmask *` with `group1 inside_vs_1` / `name1 inside_vs_1`: inference — each prim
gets `s@name` from its surviving group, i.e. **`inside_vs_1..4`, `outside_vs_1..4`** (groups `group*` were
deleted earlier, these were not). Those names are variant-specific, not standard zones (`CeramicInside`/
`CeramicOutside` would be). `uv` in a 2 x 2 tile layout; vertex normals; no material; not packed.

## 7. Idioms
**Lathe a half-profile with `revolve`** · **per-variant UV tile offset (`uvtransform t 1 0` / `0 1` / `1 1`)**
· **`VS_OUT_NN` per-variant nulls merged to one output** · **name from group mask**.

## 8. Weak spots
Inch-grid hand profile; hand-edited variants; literal seams and literal inside/outside splits; layout
transforms in the output; no interface; zone names encode the variant number.

## 9. Cross-tool contract
(a) No nested HDAs. (b) No inputs. (c) Emits four pots in one mesh with (inferred) `s@name`
`inside_vs_1..4` / `outside_vs_1..4`, `uv` tiles. A consumer wanting one pot would have to split by name
— no variant attribute or index parm.

## 10. Lessons for a new tool in Jordan's style
- A turned object is profile + revolve: build the profile from parms (A4 / ProfileVEX) and expose
  proportions; make variants presets, not edits.
- Derive inside/outside from profile groups carried through `revolve`, not prim ranges.
- One variant per cook with a `Variant`/`Seed` parm; layout belongs to the scene, not the tool.
- Name zones by material role (`s@name` vocabulary), not by variant number.
