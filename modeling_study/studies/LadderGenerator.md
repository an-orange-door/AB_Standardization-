# Study: AB::LadderGenerator::2.0

Source `Sops/BuildingProps/AB.LadderGenerator.2.0.hda`, label "AB Ladder Generator". 93 nodes, no nested
HDAs. Nested **by** FireEscapeGenerator (`CreateTopModule/LadderGenerator1`). Description
`networks/LadderGenerator.md`; check `networks/LadderGenerator.check.md`: FAIL 0, REVIEW 3, INFO 3.

## 1. What it makes
Root `switch1` by `LadderStyle` (C2): `Ladder_01` "Metal Simple" — a roof-access wire ladder whose rails rise
`ladder_height` (1 m) + 0.5 m, cross `ladder_depth` (1 m) and hook down over a parapet (`parapet_height` 1 m),
rails `ladder_width` (1 m) apart, wire radius `radius` 0.02; `Ladder_02` "Wood Basic" — a leaning wooden
ladder `LadderHeight` 4.6 m × `LadderWidth` 1.5 m with jittered rungs and optional collision boxes.
Single-part subnets; `Ladder_02` ends in `LadderOut` and is re-read by `object_merge1 ../LadderOut` (C1 inside
one subnet).

## 2. Interface
`LadderStyle`, `CollisionOn` (affects only Wood), metal block gated `hidewhen { LadderStyle != 0 }` (snake_case:
`ladder_height`, `parapet_height`, `ladder_width`, `ladder_depth`, `radius`, `div`, `segs`), wood block
(PascalCase: `LadderHeight`, `LadderWidth`) — two naming styles in one HDA (F). `div` default 12 exceeds its
range max 10. No MaterialStyle/UV/pack block. Wood parms are relayed through `Ladder_02/Control` null (C6).

## 3. Order of construction
**Ladder_01 (metal):** `line1` vertical (`dist = ladder_height`) → `resample1 length 0.4` (typed rung pitch) →
`@N={1,0,0}` → `grouprange1` invert drops the ends → `copytopoints1` the rung `line2` (`dist = ladder_width`).
Rail path: `add1` 4 points — `pt1.y = line1/dist + .5`, `pt2.z = ladder_depth`, `pt3.y = line1/dist −
parapet_height` (**A4 profile by explicit points, each an expression**) → `polybevel1` points `"1 2"` chamfer
0.065 ×5 (D2: round the hook before wiring) → `transform1 tx = line2/dist` copy (A6 by translate) → both sets
`polywire` (radius/div/segs parms; `polywire3` is a **paste-relative reference copy** of `polywire1` — every parm
`ch("../polywire1/...")`) → `boolean1` union → fuse → normals → `ladder` group (`opname`, C4).
**Ladder_02 (wood):** `line1 dist LadderHeight` centred → `resample1 length 0.6` (typed) → `CopyPts1`
(grouprange) → `attribvop1` → for-each piece: `copytopoints1` rung (`box1` `LadderWidth` × 0.2 × 0.1, angle
bevel `EdgeBev1` 0.01 round) → `attribvop2` **aanoise point jitter** (amp 0.076) per rung; rails `box2` 0.1 ×
`LadderHeight` × 0.2, `transform2 tx = LadderWidth*0.5 − .2`, mirrored by `transform3 tx = -ch("../transform2/tx")`
(A6 by negated reference) → `attribvop3` jitter. Then `connectivity` → for-each piece `bound` → group
`collision_geo_simple_box_<iteration>` (from `foreach_begin2_metadata1`) — **collision proxies per piece**,
kept or deleted by `CollisionOn`; per-piece `i@id` from loop metadata → `attribwrangle3` `Cd =
chramp('Ramp_Color', rand(@id*Seed))` (wood tint variation). `ry 180`, ground `-$YMIN -$ZMIN`.

## 4. Hard-surface technique
Wire ladder = polylines → `polywire` → boolean union (clean joints); wood = bevelled boxes with procedural
noise wear. **Candidate new patterns:** "procedural wear by point noise in an attribvop", "per-piece
collision boxes named for the engine (`collision_geo_simple_box_N`)", "per-piece random tint by loop id".

## 5. How it stays procedural
No FAIL. REVIEW, judged: R7 `Ladder_01/polybevel1 "1 2"` — **acceptable**: Add-SOP point order is fixed by
construction (the two hook corners). R3 `box1`, `box2` part-literal sizes — **real, mild**: rung and rail
section (0.2×0.1, 0.1×0.2) are typed, as are rung pitch 0.4 / 0.6, the 0.5 over-reach and the `.2` rail inset.
Everything else is parm- or bbox-driven.

## 6. Output contract
- Metal: **no `s@name`**; primitive group **`ladder`** (FireEscapeGenerator colours by this group).
- Wood: **`s@name` `LadderRung`, `LadderSupports`**; `i@id`, `Cd`; groups `collision_geo_simple_box_*` when
  `CollisionOn`. Groups otherwise deleted. No materials.
Zone standard lists `Ladder`/`LadderMain` as SHADING zones — this tool emits neither (inferred: they come from
another producer).

## 7. Idioms
**Profile by expression points** · **resample by length + drop ends = rung positions** · **paste-relative
reference node** · **mirror by negated reference translate** · **collision proxies per connected piece** ·
**rand(id) → ramp tint**.

## 8. Weak spots
Metal variant unnamed; typed rung pitch; `div` default out of range; mixed parm naming; no material switch.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes only its own groups (`group1`, `CopyPts1`, `EdgeBev1`,
`collision_geo_simple_box*`) and detail `iteration` from for-each metadata. (c) Emits group `ladder` (metal),
`s@name` `LadderRung`/`LadderSupports` (wood), `i@id`, `Cd`, collision groups. **FireEscapeGenerator depends on
the group name `ladder`** (its `color7 group = ladder`) and drives `ladder_height, parapet_height,
ladder_width, ladder_depth, radius, div, segs` — but not `LadderStyle`, so it always gets the metal ladder.

## 10. Lessons for a new tool in Jordan's style
- A climbing path is four expression-driven points plus a point bevel — no curve drawing needed.
- Keep parallel nodes in sync with paste-relative references (or one parm on a Control null).
- Generate engine collision proxies procedurally per piece, behind a toggle.
- Use one naming convention per HDA and stamp `s@name` in every style.
