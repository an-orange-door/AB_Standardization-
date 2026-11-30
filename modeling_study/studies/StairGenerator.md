# Study: AB::StairGenerator::1.0

Source `Sops/BuildingProps/AB.StairGenerator.1.0.hda`, label "AB Stair Generator". 320 nodes. Nested
**`AOD::connect_and_partition::1.0` ×3**. Description `networks/StairGenerator.md`; check
`networks/StairGenerator.check.md`: FAIL 13, REVIEW 47 — **all marked dead by the checker, wrongly** (§5).

## 1. What it makes
An exterior stone/gothic stair with balustrade: `numStair` (10) steps, `stairWidth` 2 m, landing
`stairBaseLength` 2 m, posts, a moulded handrail on carved baluster bases, optional Unreal collision
(`collOn`) and lightmap UVs (`lMapsOn`). Root `switch1` by `stairType` (C2): `ASSEMBLE_OUT1` straight single,
`ASSEMBLE_OUT2` straight multi (adds left/right/back flights by `addLeft/addRight/addBack`), `ASSEMBLE_OUT3`
spiral. Parts (C1, upper-case nulls): `STAIR_LANDING_BASE`, `STAIR_COLL_OUT`, `STAIR_LANDING_TOP`,
`BANNISTER_OUT`, `STAIR_TREAD`, `MAIN_POST` → `STAIR_OUT`.

## 2. Interface
Seven parms + folder "Multi Stair Options" (camelCase: `stairType`, `stairBaseLength`, `numStair`,
`stairWidth`, `collOn`, `lMapsOn`, `addLeft/Right/Back`) — a third naming style (F). No MaterialStyle, UV
layout or pack toggles; several internal switches are constant (`switch_ADD_BOTTOM_LANDING = 1`,
`switch_ADD_TOP_LANDING = 1`, `switch_UV_LAYOUT_ON = 0`, `stair_tread_001/switch1 = 0` (tread bevel off),
`create_stair_tread/switch1 = 0` (pack off)) — features without parms.

## 3. Order of construction
1. **The step unit is the collider:** `create_colliders/box1` (`stairWidth` × **0.2** × **0.4**, typed rise/run)
   → `STAIR_BASE_OUT` → `copy1 ncy numStair, t = (0, bbox YSIZE, −bbox ZSIZE)` with copy groups
   `collision_geo_ucx_box*` (Unreal UCX naming). **Every other flight copy (treads, baluster bases) steps by
   `bbox("…/STAIR_BASE_OUT", D_YSIZE/ZSIZE)`** — one measured master step (B1).
2. Tread: `stair_tread_001/subnet1/curve1` (typed nosing profile `0.05,0 … 0.4,0.2`) → `transform8` →
   **`edit9` (Edit SOP, point 4 moved +0.05)** → extrude `-stairWidth` → `copy2` per step (groups
   `stairTreads0..N`) → `copyPt` picks the last tread by expression (`stairTreads\`(chs("../../copy2/ncy")-1)\``) →
   top faces → collapse to point → `attatchPtStairLast` (B4).
3. Balustrade: `bannister_detail_01/file2` **reads `$JOB/bgeo/arch/gothic/stairs/bannister_details/
   GT_bannister_detail_001_LR_v002.bgeo.sc`** (with a stashed `file2.data`) — a baked, externally modelled
   baluster base; a parked `rop_geometry` in the same subnet wrote that file from its own `OUT` (bake-and-reload).
   Points `bot_banPts "259 369"`, `top_banPTs "0 2"` are picked by number on it → copied per step →
   `create_attatchPts` (first bottom point, last top point by `(numStair-1)` expression) → handrail
   `curve2` (typed moulding profile, NURBS) copied to those points → `skin1` → `copy5 tx = -stairWidth`
   (second rail) → `BANN_BOUND`, `BANN_BOUND_RIGHT`.
4. Landing: `box2` sized `bbox(BANN_BOUND).x + .5`, collider height, `stairBaseLength`; posts copied onto
   collapsed corner points of `BANN_BOUND_RIGHT` (prim `5` by number) mirrored, partitioned by
   `AOD::connect_and_partition` (`groupName mainPost` → groups `mainPost0`, `mainPost1`) → shifted by
   `bbox(MAIN_POST_IN).x*0.5`.
5. Assembly (`assemble_straight_stair`): copy landing onto `attatchPtStairLast`, collapse its far face →
   `landing_attach` point; multi: copy flights onto `landing_attach`, `PT1..3` centroids, mirror;
   circular: `copy3 ty 0.2, ry 7.7` (typed). Root merges pick the assembly by **`objpath1 =
   ../ASSEMBLE_OUT\`opdigits(".")\``** — each `object_mergeN` loads `ASSEMBLE_OUTN` (candidate idiom "merge path
   from own node number").
6. Root: collision on/off by `collision_geo_ucx*` groups, `groupdelete` of named helper groups, normals,
   optional lightmap `uv1`.

## 4. Hard-surface technique
Typed 2D profiles (tread nosing, handrail) extruded/skinned; baked baluster geometry; copy-per-step by
measured step; collision proxies named for Unreal (`collision_geo_ucx_box*`, cf. LadderGenerator
`collision_geo_simple_box_*`).

## 5. How it stays procedural
- **Checker false negative (important):** the root merges use `` ../ASSEMBLE_OUT`opdigits(".")` ``; the
  reachability pass does not evaluate the backtick, so **every finding is tagged dead although the whole
  asset is live**. The real live defect count is ~13 FAIL.
- **H5 ×3 `AOD::connect_and_partition` — real and live** (`create_landing_base`, `create_posts` always;
  `assemble_multi_stair` for type 1). Non-AB namespace → release blocker.
- **H1 `stair_tread_001/subnet1/edit9` — real and live**: the tread profile is hand-tweaked.
- **H2 `file2.data` + `$JOB` File SOP — real**: geometry from outside the asset (and `$JOB` is not an approved
  root); the HDA breaks without that cache.
- H3 `bannister_detail_01/subnet1|2` blasts/bridge by number (`0-3`, `9 11 13 15`, `p3-7 p5-1`) — real, on the
  baked geometry; `create_landing_top/blast3/4 "0-3"` — real.
- R7 `bot_banPts "259 369"` — **real** (point numbers of an imported mesh); `create_landing_base/delete1/2
  group 5` (bound face) — acceptable; `copytopoints targetgroup attatchPtStairLast` — good (named).
- R1 `copy3 0.2/7.7` (spiral) and R3 `box1 0.2/0.4` — real: rise/run/turn are typed; `scale 0` — false positive.

## 6. Output contract
**No `s@name`.** Surviving groups: `stairTreads`, `stair_landing_base`, `main_post_top`, `main_post_bottom`,
`landing_attach`, `collision_geo_ucx_box*` (when `collOn`) — the root deletes `"mainStairRail0 mainStairRail1
attatchPtStairLast attatchPtsBase bot_banPts top_banPTs"` and `seam1` only. `Cd` and detail attribs deleted;
`uv`, optional `uv1`; normals cusp 33.

## 7. Idioms
**One measured master step drives every flight** · **last-copy group by expression** · **attach point from the
last tread** · **merge path from `opdigits`** · **Unreal UCX collision groups** · **bake-and-reload detail**.

## 8. Weak spots
AOD dependency; Edit SOP; external `$JOB` cache; numbered picks on imported mesh; typed rise/run/turn; no
zones; constant switches hiding features; checker blind to the whole tool.

## 9. Cross-tool contract
(a) Nested `AOD::connect_and_partition` ×3 — drives `groupName` = `mainPost` / `collision_geo_ucx_box` (×2 sites).
(b) **Consumes AOD-produced groups** `mainPost0`, `mainPost1`; own groups `attatchPtStairLast`, `landing_attach`,
`attatchPtsBase`, `main_post`, `stair_landing_base`, `stairTreads*`, `collision_geo_ucx*`, `bot_banPts`,
`top_banPTs`. (c) Emits the groups above (no `s@name`); collision geometry grouped `collision_geo_ucx_box*` for an
Unreal UCX import; no external attach points.

## 10. Lessons for a new tool in Jordan's style
- Define one master step (rise, run, width as parms) and step every element by its bbox — Jordan already does
  the second half.
- Pick "the last copy" with an expression on `ncy` (done here) — never a literal index.
- Replace AOD helpers with stock nodes (`connectivity` + `partition`) before release.
- Keep baked details as library assets loaded by `$ASSETBASH`, or rebuild them procedurally.
