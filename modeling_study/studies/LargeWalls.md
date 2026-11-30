# Study: AB::LargeWalls::1.0

Source `Sops/BuildingProps/AB.LargeWalls.1.0.hda`, label "AB Walls Large". 217 nodes, no nested HDAs.
Description `networks/LargeWalls.md`; check `networks/LargeWalls.check.md`: **FAIL 70 (H1 29, H2 3, H3 38 —
all live)**, REVIEW 105 (78 are one R9 cluster), INFO 4. **The worst hand-edit count in group A.**

## 1. What it makes
A fixed castle/fortress rampart set piece at large scale (typed offsets of 20–60 m: `CreateWallBase/transform7
tx 60`, `subnet4/transform19 tz −60`; `CreateUpperDetail/transform8 tx 30 ty 28.997`; corbel line at y 30.6).
Three part subnets merged at root: `CreateWallBase` (rampart pieces), `CreateUpperDetail` (tower/battlement
details), `CreateCorbels` → `merge11` → `groupdelete1` (`"group1 connseam1 seam*"`) → `output0`. No `*Out`
nulls at root (C1 not followed at the top level).

## 2. Interface
**No parameters at all** (`DialogScript` defines none). Every dimension, count and position is internal.

## 3. Order of construction
This is a **hand-modelled asset captured as a node history**, not a generator: inside
`CreateWallBase/CreateWallBase/subnet1/subnet4` and `CreateUpperDetail/.../CreateUpperDetails1|2` the chain is
box/grid → `polysplit::2.0` (hand-drawn cuts: `polysplit5/6/7`) → `edit` (`edit5..14`, each with a `.gdelta`
and a numbered selection, e.g. `edit14 group 0-37`, `edit6 "29e2 30e2 … 39e2"`) → `blast` by number (`blast17 "0
2-4"`, `blast21 "3 5-6 8"`, `blast15 "2 4 6 8-14 25 27-33 35 37"`) → `polybridge` between numbered edge loops
(`polybridge2 src p0-11 → dst p107-96`, …) → `polyextrude` on numbered edges (`polyextrude21 "p34-35 p19-30
…"`). Corbels sit on `CreateCorbels/CurveLocked/curve3` — a Curve SOP `coords "20,30.6,1 40,30.6,1"` with a
saved `curve3.data` (H2), `resample` → copies (`copy6/7 tx 20`).
The one procedural idea is in the **UV pipeline**: each piece is a group named in UDIM order
(`rampart_01_1001..1008`, `tower_detail_1007/1010/1011` — `opname` groups, C4) and is shifted into its tile by
`uvtransform` `t = 1,2,3,4,5…` after normalising (`s = 1/$SIZEX, 1/$SIZEY`) and a 0.995 shrink about the
centroid (**candidate pattern "UDIM tile per named piece by uvtransform offset"**). Most of these
uvtransforms are paste-relative references to `uvtransform19`.

## 4. Hard-surface technique
Poly-modelling: split, edit, bridge, extrude, one angle-group bevel (`CreateCorbels/group1` 88–91° →
`polybevel` 0.05). Vertex normals cusp 60.

## 5. How it stays procedural
It does not. Verdicts:
- **H1 ×29 (Edit SOPs with `.gdelta`, PolySplit) — real.** These are the model; nothing can be changed
  without re-doing the edits. Under Jordan's rule this asset is a baked model in HDA form.
- **H3 ×38 (blast/bridge/extrude/edit by number) — real**, and all depend on the H1 topology above.
- **H2 ×3 (`edit13.data`, `CreateUpperDetails2/subnet3.data`, `curve3.data`) — real** frozen payloads.
- **R9 ×78 — real bug class**: `/CreateUpperDetail/uvtransform20`, `/CreateCorbels/uvtransform23/24` reference
  `../../../uvtransform12/*`, which climbs **above the asset root** (paste-relative references copied from
  another scene — inferred). Inside the HDA they resolve to nothing, so every parm evaluates to its default
  (identity transform; `group` empty).
- R1 ×20 (`tx 60`, `tz −20/−60`, `tx 2.152`, copy `tx 20`, corbel `0.4`) — real but moot given H1.

## 6. Output contract
**No `s@name`.** Output carries primitive groups `rampart_01_1001..1008`, `tower_detail_1007`,
`tower_detail_1010`, `tower_detail_1011`, `TopDelete1`(deleted prims) — the UDIM tile number is encoded in the
group name. `uv` laid out across UDIM tiles 1001+; `Cd` from preview colours. No materials, no pack.

## 7. Idioms
**UDIM tile per named piece** (name suffix = tile, `uvtransform t = tile−1001`) · **normalise UVs then shrink
0.995 for padding** · paste-relative reference uvtransforms.

## 8. Weak spots
Everything listed in §5; zero parameters; absolute 20–60 m layout; no `*Out` contract; UDIM numbers encoded in
group names rather than an attribute. Not a candidate for the library in its current form (inference:
a C5 "hand prototype" that became the live asset).

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes its own groups `rampart_01_1001..1004` (delete-keep splits), `TopDelete1`,
`group1`; numbered components everywhere. (c) Emits groups only (list above), `uv` in UDIM space, `Cd`. Nothing a
building tool can bind by `s@name`; no attach points.

## 10. Lessons for a new tool in Jordan's style
- A rampart is a profile swept along a path plus copied crenellations — rebuild it with A1/A3 + copy-to-points,
  then the UDIM idiom can stay.
- Never paste-relative-reference a node outside the asset; `../../../` from a root-level subnet leaves the HDA.
- If a hand model must ship, ship it as a file asset, not as an HDA that looks procedural.
