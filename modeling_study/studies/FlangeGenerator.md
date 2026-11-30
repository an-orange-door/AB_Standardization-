# Study: AB::FlangeGenerator::2.0

Source `Sops/Parts/AB.FlangeGenerator.2.0.hda`, 20 nodes, one flat network, no subnets, no nested HDAs.
Description `networks/FlangeGenerator.md`; check `networks/FlangeGenerator.check.md`: FAIL 0, REVIEW 2,
INFO 1. Nested once in the library: `ModulesCyberPunk /WallBase_011/FlangeGenerator1`.

## 1. What it makes
Despite the name, an **L-angle bracket** (structural angle) with an optional triangular gusset ("wedge") in
the inside corner. Default 1 m tall x 1 m wide x 1 m deep, 0.1 m leg thickness (`flange_height`,
`flange_width`, `flange_depth`, `flange_thick`). No real-world standard (no steel-angle table); unit-ish
defaults. One part, no subnet-per-part structure; output null `FLANGE_OUT`.

## 2. Interface
snake_case parms (`flange_*`, `wedge_*`, `add_wedge`, `uv_shade`) sectioned by `label` parms
(`wedge_opt2` "Wedge Option" - mislabelled, it heads the flange dims; `flange_opt`) and one separator. A
"Bevel Options" folder is a **promoted copy of the old `polybevel` interface** (`group` with
`opmenu -l polybevel1 group`, `beveltype` menu flat/lowround/highround/corner, `entitytype`,
`setinset` radio Relative/Absolute, `relinset`, `absinset`, `repetitions`, `updatenmls`). No standard
block: no `MaterialStyle`, no UV layout, no name/pack toggle.
- **Dead parm:** `group` - `polybevel1.group = chs("../polybevel1_group")` points at a parm that does not
  exist (R9); the visible `group` is never read, so the bevel always runs on all edges (`entitytype` edges).

## 3. Order of construction
`add2` (6-point open L profile) → `add3` (closes it, `closedall on`) → `polyextrude1` (`lt z =
flange_depth`) → `xform10` (`tz = -$CEZ`, centre in depth). Gusset: `add4` (5 points, `pt0` copied from
`add2/pt4*` = the inner corner) → `add5` (close) → `polyextrude2` (`wedge_thick`) → `xform11` (`-$CEZ`).
`switch1` (`add_wedge`) picks bracket alone or `merge8`. Then `xform2` (`ty = -$YMAX`, `ry = -90`) hangs
the bracket below the origin → `fuse1` → `polybevel1` → `uvtexture1` (face projection) → optional
`uvquickshade1` by `switch2` (`uv_shade`) → `vertex1` (cusp normals, angle 20) → `FLANGE_OUT`.
Proportions: the L profile is fully parm-chained (`pt3y = ch("pt1y")-ch("../flange_thick")`, `pt4x =
flange_thick`) - pattern **A4** in its pre-VEX form, identical in style to MetalExtrusion 2.0 `add1..9`.

## 4. Hard-surface technique
A4 profile by explicit points → `polyextrude` (A3 without the normalise/fit steps). Bevel on all edges
(`polybevel` v1, `highround` default). UVs by a Texture SOP face projection (not `uvunwrap`/`uvflatten` as
in the sign tools); `uvquickshade` preview as an optional stage (C3). Normals by Vertex SOP cusp 20 (not
the `normal` SOP of D3).

## 5. How it stays procedural
No hand edits; every dimension of the main profile comes from a parm.
- **R2 `add4` pt1x = 0.9, pt3x = 0.5 (real problem).** The gusset's horizontal reach is typed in absolute
  metres while its vertical reach is parm-driven (`wedge_front_height`, `wedge_height`). With
  `flange_width` below ~0.9 the gusset overshoots the bracket leg (inference from the point values). The
  textbook Square-Tube fingerprint (R2/R3) in a 20-node tool.
- **R9 `polybevel1.group` (real bug):** see section 2; promoted parm name mismatch.
- **R1 INFO `xform2 ry -90`:** orientation constant, acceptable.
- Not flagged: `xform1` is **unwired** and holds nonsense expressions (`t x = wedge_front_height`,
  `r x = wedge_height`) - dead scratch node.

## 6. Output contract
Polygons with `uv` (Texture SOP) and vertex `N`; `Cd` only when `uv_shade` is on (quickshade). **No
`s@name`, no material, no groups cleaned, not grounded** (`ty = -$YMAX` puts it below y=0). The consumer
must name it.

## 7. Idioms
**A4 parm-chained Add-SOP profile** (`ch("pt2x")` references between points) · **profile point borrowed
from another Add node** (`add4.pt0 = ch("../add2/pt4x")` - a sub-profile anchored on the parent profile's
point; candidate refinement of A4: "dependent profile anchored by point reference") · **`-$CEZ` centre
after extrude** (B6) · **optional stage via switch** (C3) · **promoted stock-node parm block** (the whole
polybevel interface pasted onto the HDA - candidate new interface pattern, F-section, and an
anti-pattern because the promotion broke).

## 8. Weak spots
- Absolute gusset x-extent (R2) - does not scale with `flange_width`.
- Broken promoted bevel group (R9).
- No name/material/output-standard block; origin convention (hangs below y=0, rotated -90 about Y) is not
  documented and differs from the library's ground-at-`-$YMIN` habit (B6).
- Dead `xform1`; mislabelled `wedge_opt2`.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes by name: nothing (no inputs used, no group/attribute lookups).
(c) Emits: no zone, no groups; `uv` and `N` only. Consumer `ModulesCyberPunk /WallBase_011/FlangeGenerator1`
overrides `flange_height = 0.8`, `flange_depth = 0.7` and must assign its own `s@name` downstream.

## 10. Lessons for a new tool in Jordan's style
- Chain profile points to each other and to parms (A4), and anchor secondary profiles on the primary's
  points - but never leave one coordinate of a family typed (the 0.9/0.5 here).
- If you promote a stock node's interface, keep the parm names identical to the expression references;
  check with R9.
- Even a tiny part tool should end with `s@name` and a ground/centre convention so nesting tools do not
  have to guess.
- Delete scratch nodes (`xform1`) before release.
