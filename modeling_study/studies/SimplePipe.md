# Study: AB::SimplePipe::2.0

Source `Sops/Parts/AB.SimplePipe.2.0.hda`, 47 nodes, one flat network, no nested HDAs, not nested by any
other tool (grep of `networks/*.md`). Description `networks/SimplePipe.md`; check
`networks/SimplePipe.check.md`: FAIL 5 (live 2), REVIEW 1, INFO 3.

## 1. What it makes
A three-segment pipe with two elbows (an S/Z run: segment 1 along -Z, up along +Y, then along Z) and
optional end flanges. Defaults: radius `pipe_rad` 0.1 m, lengths `leng_1..3` 1 m, elbow radii `elb_rad_1/2`
1 m, flange length 1 m, flange scale 2x, flange bevel 0.1. Round or square section (`main_shape`). No
standard (pipe schedule/DN sizes not used). One part; output null `SIMPLE_PIPE_OUT`.

## 2. Interface
13 snake_case parms, no folders, two separators. `main_shape` menu (0 Round, 1 Square) - both entries
work (`switch2`). No standard block (no MaterialStyle, UV layout, name/pack, colour). Only three segments
- the count is fixed by the network, not a parm.

## 3. Order of construction
Skeleton built **segment by segment, each one starting at the measured end of the previous**:
`line1` (`dir 0 0 -1`, `dist = leng_1`) → `delete1` keeps point 1 (its end) → elbow `circle1` (NURBS open
arc 0-90°, `rad = elb_rad_1`) pivoted on its end (`xform1 t = -$XMAX, p = $XMAX`) and moved to
`centroid("../delete1", D_X/Y/Z)` by `xform2` (`r -90 0 -90`) → `delete3` keeps the elbow's last point
(`pattern = npoints("../xform2")-1`) → `line2` (+Y, `leng_2`) placed at `centroid("../delete3")` → same
again for elbow 2 (`circle2`, `divs = ch("../circle1/divs")`) and `line3` (`ry 180`). `merge1` → `join1`
→ `sweep1` with `switch2` (round `circle3` 30 divs, or square = `circle4` with **4 divisions rotated 45°**
by `transform1`) → `uvtexture1` (rowcol) → `reverse2` → `convert1` to polys.
Flanges: `carve1`/`carve2` extract the iso-curves at v=0 and v=1 of the swept NURBS surface (the pipe end
sections) → `delete6/7` keep one curve → copies scaled by `flange_scale` about `$CE*` and pushed out by
`flange_bev` and `flange_len` (`xform8/9`, mirrored `xform10/11` reuse `-ch("../xform8/tz")`) → `skin1/2`
→ rowcol UV → convert → `merge4`; `switch1` (`add_flange`). The flange push is along world Z, valid only
because both pipe ends are Z-aligned by construction (inference from the line directions).

## 4. Hard-surface technique
**A1** skeleton → sweep (line + quarter-arc elbows, exactly Highway `CreateMainTube`'s recipe) and **A2**
section stacking + skin for the flanges, where the section is *carved from the swept surface itself*
rather than re-created. Entire build stays NURBS until the end: UVs by `texture` rowcol on the NURBS
surface, then `convert` to polys - **candidate new pattern "build in NURBS, UV by row/col, convert late"**
(also seen in the pole caps' NURBS circles, PoleGenerator). No bevels, no normals node.

## 5. How it stays procedural
Everything is parm-driven or measured; no hand edits.
- **H4 `delete6/7` pattern `1` (live) - acceptable, fragile.** They pick one of the curves produced by
  `carve` on an in-network surface whose topology the tool itself fixes; not a hand selection. But
  `delete3/4` show the robust form (`npoints(...)-1`).
- **H4 `delete1/2/5` "dead branch" - checker false positive on deadness.** They are not wired to the
  output but are read by `centroid("../delete1"...)` in `xform2/3/5/6`; the checker's reachability does
  not follow expression references. They are live and acceptable (point 1 of a 2-point line is its end).
- **R1 `transform1 rz 45`** - turns the 4-division circle into an axis-aligned square; a constant, fine.
- INFO `xform2 r -90 0 -90`, `xform5 ry -90`, `xform6 ry 180`: orientation constants, fine.
- Copy-paste slip: `delete4.filter` references `../xform2` while its `pattern` uses `../xform5` (harmless:
  `circle2.divs` is tied to `circle1.divs`).

## 6. Output contract
Polygons with `uv`; no `s@name`, no material, no normals, no groups, not grounded or centred. The
consumer names it.

## 7. Idioms
**A1 line + quarter-arc elbow sweep** · **candidate B8 "chain by measured endpoint"**: keep the last
point (`delete` by `npoints()-1`) and move the next segment to its `centroid()` · **pivot on own end**
(`t = -$XMAX`, `p = $XMAX`) · **square section = 4-div circle rotated 45°** · **flange = carve the
end iso-curve, scale about centroid, skin** (A2 variant) · **parm reuse by `ch("../xform8/scale")`** -
downstream nodes read an upstream node's parm instead of the HDA parm.

## 8. Weak spots
- Fixed three-segment topology; no curve input, so it cannot follow a user path (PipesAndEnds/PipeCreator
  do).
- Delete-by-index (`pattern 1`) where `npoints()-1` would self-document.
- No name/material/normal/UV-layout contract - inconsistent with the sign tools' standard block.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes: nothing by name. (c) Emits: `uv` only; no zones, groups or attach
points. Not nested by any tool.

## 10. Lessons for a new tool in Jordan's style
- Build tubes as curve skeleton + swept section; build each segment from the *measured* end of the last.
- Derive flange/cap sections from the swept surface (carve iso-curve) so they always match the tube.
- Prefer `npoints()-1` over literal indices when isolating an end point.
- Add the output standard (name, normals, ground) even to a small part.
