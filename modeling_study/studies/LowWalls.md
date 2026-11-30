# Study: AB::LowWalls::1.1

Source `Sops/BuildingProps/AB.LowWalls.1.1.hda`, label "AB Walls Low". 282 nodes, no nested HDAs. Description
`networks/LowWalls.md`; check `networks/LowWalls.check.md`: FAIL 5 (live 2), REVIEW 18 (live 14), INFO 10.

## 1. What it makes
A low garden/boundary wall run: wall panels `WallLength` (10 m) long between square posts (`PostWidth` 0.5 ×
`PostHeight` 2.5 × `PostDepth` 0.75 m) with capped tops. Two wall styles by `WallStyle` (root `switch2`, C2):
`CreateWall_001` "Flat Top" (2 m box with an extruded coping) and `CreateWall_002` "Curved Top" (a moulded
coping profile swept along a path whose middle rises/falls by `wallCurveHeight1`). Parts: `CreatePosts`
(`CreatePostBase` → `PostBaseOut`, `CreatePost_001` → `PostOut_001`, `CreatePost_002` → `PostOut_002`) →
`PostsOut`; walls → `OUT_WALL` inside each, `CreateWallOut_001/002` at root; `CreateGate` → `OUT_post` (unused).
**Two outputs:** `output0` = walls + posts; `output1` = `copy1` (post bases only) — display flag is on
`output1`.

## 2. Interface
`WallStyle`, `UVLayoutOn`, `WallLength` (range max 10), `PostWidth`, `PostHeight`, `PostDepth` (labelled "Post
Width" — duplicate label), `wallCurveHeight1` "Center Curve Height" (−2..3). No MaterialStyle/pack.
`CreateWall_002` carries spare parms `wallCurveHeight1` (relayed) and `sideSize 0.961` (typed, not exposed) — a
subnet used as its own Control (C6 variant).

## 3. Order of construction
- Posts: `CreatePostBase/box1` sized by the three post parms → `CreatePost_001` → names via
  `attribcreate` nodes **named `PostBase`, `PostTop` whose `string1` is `` `opname(".") ``** (the node name is
  the zone name — C4 applied to `s@name`).
- Spacing: root `copy1`/`copy3` `ncy 3` (typed count) with `tx = -box2/sizex − box1/sizex` (wall length + post
  width read from the boxes, B1); walls `copy2 tx = -WallLength − PostWidth`. So the run is **always 4 posts /
  2 walls** (inferred from `ncy 3` and `copy2` default count) — `WallLength` changes spacing, not count.
- `CreateWall_001`: `box2` (`WallLength` × 2 × 0.4 typed) → `transform2 tx = $XMIN − post/2` → `topExt2`
  (+Y faces) → `ext_inset6` 0.2 → `sideExt basegroup "9 7"` → `ext_inset7` 0.1 → **`edit1` (Edit SOP,
  `.gdelta`)** → split `main_box`/`topExt2` into `WallLower`/`WallUpperDetail` → `clean`, fuse → bevel branch
  behind constant `switch1 = 0` (bevel never applied).
- `CreateWall_002`: `curve1` — **typed Curve SOP coords in feet-derived metres** (1.09728 = 3.6 ft, 0.1524 =
  6 in, steps of 0.03048 = 0.1 ft) = half a coping profile → `blast1 15-17` → `mirror1` (A6 on a 2D profile) →
  `-$YMAX`. Path: `line1` (`sideSize`) + `line2` (`WallLength − 2*sideSize`, 3 pts) with the middle point raised
  `wallCurveHeight1` → resample → `copytopoints3` profile along it → `skin1` (A1 done as copy + skin) →
  `uvtransform1 s 1 15 1` → end caps `polyfill2` → `WallTop`; wall body by skinning the path's ground-flattened
  copy (`transform5/6 sy 0` about `$YMIN`) → group `wall`.

## 4. Hard-surface technique
Profile mirror + sweep for the coping (A1/A6), extrude-by-normal-group for the flat top, angle bevel prepared but
switched off, UDIM-style offsets (`uvtransform1 group wall1 t 1 0 0` shifts the second wall copy one tile).

## 5. How it stays procedural
- **H1 `CreateWall_001/edit1` — real and live**: an interactive edit sits in the Flat Top chain (WallStyle 0)
  between extrude and zone split; what it moved is only in the `.gdelta`.
- **H3 `CreateWall_002/blast1 "15-17"` — real**: trims points of the typed profile; tied to `curve1`.
- H3 `CreatePost_002/polyextrude1/2` — dead (`CreatePosts/switch1 = 0`).
- R2 `curve1` typed coords — **real**: the profile is data, not parms (acceptable as a "profile asset" if
  documented, but it is in feet-converted literals).
- R7 `sideExt "9 7"`, `copytopoints1/2 targetgroup 1/2`, `transform1 group 1`, `delete5 "0 1"`, `delete6/7`,
  `polyfill1/2 0` — acceptable on Line/carve outputs (fixed order); `sideExt "9 7"` on an extruded box is
  **fragile** (depends on `divrate`).
- R1 `transform5/6 sy 0` — **false positive** (flatten-to-ground idiom); `transform3 ty 2` typed wall height.
- R3 `box2 size expr/2/0.4` — real: wall height and thickness typed (not parms).

## 6. Output contract
Zones are stamped as `s@name` = `PostBase`, `PostTop`, `WallUpperDetail`, `WallLower`, `WallTop` (from opname),
**but root `attribdelete1 primdel = "* copynum"` deletes every primitive attribute — `name` included** (inferred
from the `*` pattern; not cooked). The shipped output therefore has **no `s@name`**; it keeps groups `wall`,
`copyGroup*`, `post*`, `wall*` (copy `newgroups` on) — `groupdelete` is not applied at root. `uv` (UDIM-shifted),
no materials.

## 7. Idioms
**Zone name = attribcreate node name via `opname`** · **half profile + mirror → sweep** · **path with a raised
middle point for an arched top** · **copy offsets read from box sizes** · **UDIM shift per copy group**.

## 8. Weak spots
Live Edit SOP; attribute wipe destroys zones; fixed 4-post count; typed wall height/thickness; dead gate and
post variant; second output with the display flag; duplicate label; imperial literals.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes its own groups `main_box`, `topExt2`, `sideExt`, `patch`, `wall1`,
`mid_point`, copy groups. (c) Emits (effectively) groups `wall`, `wall*`, `post*`, `copyGroup*`, `uv`; `s@name`
intended but wiped. `output1` exposes the post bases separately (inferred use: post placement by a consumer).

## 10. Lessons for a new tool in Jordan's style
- Drive post/panel count from length (`floor(total/WallLength)`) instead of a typed `ncy`.
- Naming the attribcreate node after the zone and using `opname` keeps node and zone in sync — but never
  follow it with `attribdelete primdel *`.
- Store mouldings as parm-driven profiles (A4) rather than typed Curve coords; never leave an Edit SOP live.
