# Study: AB::WiresWithRings::1.0 (file `AB.WiresWithRings.1.0.1.0.hda`)

Source `Sops/Modeling/AB.WiresWithRings.1.0.1.0.hda` (102 nodes). Description `networks/WiresWithRings.md`;
check `networks/WiresWithRings.check.md` (1 FAIL — false positive; 2 REVIEW — real). Pass 2, group D.

## 1. What it makes
A bundle of `tube_num` (7) hoses twisted around each other (`tube_twist`), laid along a **fixed 292.7 m
line** that sags by a ramp, with optional glowing collar rings clamped around the bundle at intervals. It reads
no input — the path is built in. Stages: path → bundle sweep → per-hose tubes → rings → naming.

## 2. Construction
- **Path:** `line1` (NURBS, `dist 292.7133…`, 200 pts, template flag) → `uvtexture1` (suniform) → `attribvop1`
  pushes P down by a float ramp of `u` (4 keys typed on the VOP) → `MAIN_LAINE_OUT` (sic).
- **Bundle layout (A1 variant):** `circle1` (`rad = main_rad`, `divs = tube_num`) swept with legacy `sweep1`
  (`twist = tube_twist`, skin off) → `skin1` → `carve1` at breakpoints extracts one curve per circle vertex =
  the hose centre-lines, helically twisted. `attribvop2` adds `aanoise` scaled by a colour ramp of `u`
  (freq 0.05) for waviness.
- **Hoses:** `partition1 curve_$PR` → for-each piece → `circle2` (`pipe_rad`, 12 divs) swept (`sweep3`) →
  `skin3` → `convert1` (`divu`/`divv`). Alternative "groupings" path: `resample1` 100 → `sweep2` → `group1`
  selects "`select1` of `select2`" profile copies → `primitive1` scales them 0.4 → `skin2` — i.e. pinched
  bands; `switch2` by `use_grp`.
- **Rings** `HOSE_RINGS`: skins the bundle sections, keeps a range (`delete1 select 6 8`), scales 1.21,
  then a ladder of legacy `polyextrude` with typed offsets/insets (`lt -0.7`, `inset -0.17`, `-0.3`, `-0.07`,
  `lt 0.2/0.4/-0.3`) builds a collar; parts grouped `hose_ring` and `hose_ring_glow` (green `Cd` 0 0.9 0).
- **Tail:** `hose` group → merge rings (`add_rings`) → `name1` (name from group mask `*`) → `groupdelete2 *` →
  `normal1` → `HOSE_SYSTEM_OUT`.

## 3. Placement, proportions, randomness
Hose layout is derived (circle vertices → carve → curves). Everything about scale outside the parms is absolute:
path length 292.7 m, sag ramp, ring extrusions in metres that do not follow `main_rad`/`pipe_rad`. Noise has a
fixed offset (1.5) — no seed.

## 4. Procedural? (checker judged)
- **H1 `/uvtransform1` `.gdelta` — false positive** (4-byte empty delta, expression-driven transform).
- **R9 `/group1 select = ch("../../select1")`, `ch("../../select2")` — real bug.** `group1` sits at the asset
  root, so `../../` climbs out of the HDA; the promoted `select` parm never reaches it. With `use_grp` on
  (the default) the grouping depends on whatever is above the asset (inferred: evaluates 0 0).
- Not flagged but real (checker gap): typed legacy `polyextrude` `lt`/`inset` values and `delete1 select 6 8`
  (a literal every-N pattern) in `HOSE_RINGS`; legacy SOP types are not covered by R1/R7.
- The fixed path is the biggest procedural gap: the tool cannot follow a user curve.

## 5. Interface
9 parms flat, snake_case: `main_rad`, `tube_num`, `tube_twist`, `pipe_rad`, `divu`, `divv`, `use_grp`, `select`
(**dead via R9**), `add_rings`. Missing: path input or length, sag amount, ring spacing/size, noise amount/seed.

## 6. Cross-tool contract
- **Consumes:** nothing.
- **Emits:** polygon hoses + rings; `s@name` from group names (inferred from `name1 namefromgroupmask *`):
  `hose`, `hose_ring`, `hose_ring_glow` — lowercase, outside the PascalCase zone vocabulary; vertex `Cd`
  on rings (promoted), point `Cd` deleted on hoses; `uv` (rowcol / uvunwrap); vertex `N`. No material, no pack.

## 7. Lessons for building a new tool in Jordan's style
1. Bundle layout = sweep a circle of N points with twist, then carve out the per-vertex rails — a neat
   one-sweep way to make N parallel helices. Worth keeping as an idiom.
2. Take the path as an input (with a demo fallback, as PipeCreator does) instead of a typed 292.7 m line.
3. `ch()` references from root nodes go `../`, never `../../` — the checker's R9 catches exactly this.
4. Derive collar sizes from `main_rad`/`pipe_rad`; legacy polyextrude ladders with metre insets do not scale.
