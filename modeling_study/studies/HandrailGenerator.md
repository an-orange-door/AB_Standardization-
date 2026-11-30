# Study: AB::HandrailGenerator::3.0

Source `Sops/CityProps/AB.HandrailGenerator.3.0.hda`, 114 nodes in **one flat network** (no subnets), no
nested HDAs, not nested by other tools. Description `networks/HandrailGenerator.md`; check
`networks/HandrailGenerator.check.md`: FAIL 7 (all live), REVIEW 3, INFO 7. An older-generation network:
legacy `copy`, `group`, `point`, `polybevel` (v1), `uvlayout` (v1), display flag on the last node, no
output node.

## 1. What it makes
A tubular pipe handrail (as at stairs and ramps): a horizontal rail `hnd_rl_length` 3 m at
`hnd_rl_height` 1 m, radius `hnd_rl_main_rad2` 0.075, turned down at both ends through elbows
(`main_elbow_rad` 0.25) into two end posts with flared base flanges, plus `hnd_rl_supp_num` (3) interior
posts (radius 0.9 x rail) with their own flanges and a collar where they meet the rail. No standard cited
(ADA/IBC handrail heights 0.86-0.97 m and 32-51 mm grips are not used; the 0.15 m diameter default is
thicker than code - observation).

## 2. Interface
Ten parms, no folders, no template block (no UV/lightmap/colour/material toggles). Names mix `hnd_rl_*`
with generic `divs`, `divs2` and `main_elbow_rad`. All parms are read.

## 3. Order of construction
Three **parameter-geometry nulls** at the top: `MAIN_LINE_OUT` (`line2`, length along -Z),
`HEIGHT_LINE_OUT` (`line1`, height), `MAIN_RAD_OUT` (`circle2`, rail section) - consumed by relative
`object_merge`s (`object_merge7/8`, `object_merge2`, `object_line_02`, `object_circle_main1`), i.e. C1
applied to *driver* geometry inside a flat network. Skeleton: `circle_ELBOWS` (quarter arc, pivot on its
corner `t = -$XMAX -$CEY -$ZMAX`) copied by legacy `copy` onto each end point of the main line
(`delete4/5` split the two points; `point1/2/3` set the copy orientation by `N`); end-of-elbow points
(`delete6/10`, `npoints("../copy5")-1`) receive copies of the height line → `merge8` → `join1` →
`sweep1` with the rail circle → `skin1` (A1). Feet: `delete1` keeps the first swept section (prim 0),
`delete7` the last (`nprims("../sweep1")-1`) → each scaled `1+hnd_rl_base_width` about `$CE*` and
pushed `hnd_rl_base_height` → `skin2/3` (A2 section stack). Interior post: `line3` (`height + elbow
radius`) swept with `circle1` (`rad = circle2/radx * .9`) → bottom section flange the same way
(`xform10/9`, `skin4`); collar from `sphere1` (`rad = circle2/radx + .15`) trimmed by two bounding-box
groups at `tx ±0.4` → edge groups → `polyextrude1` → `polyfill1` → bevel → knife + mirror → `copy9` onto
`line3`. Interior assembly copied by `copy7` onto `resample1` points of the main line (`segs = supp_num-1`)
pulled inward by `xform8 scale 0.71`. Then `merge2` → `group4` (`destroyname group*`) → `xform1`
(`r 90 0 90`, centre) → `xform2` (ground) → `uvlayout1` (display).

## 4. Hard-surface technique
A1 (curve skeleton + swept circle) and A2 (scaled copies of the swept tube's own end section, skinned)
- the same family as SimplePipe and Highway `CreateMainTube`. Edge bevels by angle groups (`group1/2`
min edge angle 66, `edge_bevel_1` max 105) → `polybevel` - D1 with different thresholds than the
88-91° of the sign tools. NURBS skins, UV by `texture` rowcol, normalised with `uvtransform` (`s =
1/$SIZEX 1/$SIZEY`), converted to polys late (the SimplePipe "NURBS then convert" pattern).

## 5. How it stays procedural
Procedural; every count and length is a parm or a measurement.
- **H1 `uvtransform2..5` .gdelta - checker false positive.** Each `.gdelta` is 4 bytes (`[` `]`, an empty
  delta) and every parm is an expression; the UV Transform SOP writes an empty delta file by default.
  Proposal: H1 should ignore empty deltas on non-Edit nodes.
- **H4 `delete1/4/5` pattern `0`** - acceptable: first point of a 2-point line / first section of a sweep;
  `delete7/6/10` already use `nprims()-1`/`npoints()-1` for the other end.
- **R7 `delete8` group `0`, `polyfill1` `0`** - acceptable (fixed sweep/extrude topology).
- **R1 `xform8 scale 0.71`** - a typed ratio (B7): interior posts span 71% of the rail. Acceptable but
  should be a parm (end-post clearance).
- Unflagged absolutes: collar bounding offsets `tx 0.4`, `+.15` sphere radius, `polyextrude1` 0.1,
  bevel offsets 0.02 - they do not scale with the rail radius.
- `fuse3` is unwired (dead).

## 6. Output contract
**No `s@name`, no material, no Cd.** Primitive groups survive as the only part identity:
`main_base_left`, `main_supports`, `main_base_right`, `interior_base`, `interior_supports` (plus residual
`edge_grp_01/02`, `edge_bevel_1`, `extrudeFrontSeam` - inferred, `group4` only destroys `group*`). `uv`
(laid out), vertex N. Grounded and centred.

## 7. Idioms
**Driver geometry published as `*_OUT` nulls inside one network** (lines/circles that carry parm values
as geometry) - candidate C-pattern · **master node + channel-referenced clones** (`convert_MASTER1..4`
and `polybevel2` reference every parm of `convert_MASTER` / `polybevel1`; comment "Referenced from ...")
- candidate C-pattern, also MailBox `knife5` · **elbow = quarter arc pivoted on its corner and copied to
the line's end points** · **feet = swept tube's end section, scaled + pushed + skinned** (A2) ·
**`1 + parm` scale** for flare widths (relative growth).

## 8. Weak spots
- No zones/material/template block; groups are the only part identity.
- Legacy node types (copy, group, point, polybevel v1, uvlayout v1) - would need migration for a 22.x
  standard.
- Absolute collar/bevel offsets; ratio 0.71 hidden in a transform.

## 9. Cross-tool contract
(a) Nested: none. (b) Consumes internally: node paths `../MAIN_LINE_OUT`, `../HEIGHT_LINE_OUT`,
`../MAIN_RAD_OUT`, parms of `../convert_MASTER`, `../polybevel1`, `../circle2/radx`, `../sphere1/radx`;
groups `group5 group6`, `edge_grp_01`, `extrudeFrontSeam`, `edge_bevel_1`. (c) Emits groups
`main_base_left`, `main_supports`, `main_base_right`, `interior_base`, `interior_supports`; `uv`, `N`. No
`s@name`.

## 10. Lessons for a new tool in Jordan's style
- Publish driver curves as named nulls and pull them with relative object merges - one source of truth for
  length/height/section.
- When the same operation repeats, make one MASTER node and channel-reference its clones.
- Derive feet/flanges from the swept tube's own end sections, scaled by `1 + width`.
- Add `s@name` per part group (the group names are already the zone list).
