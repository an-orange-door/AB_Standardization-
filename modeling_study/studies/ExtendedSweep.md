# Study: ExtendedSweep 2.0 (`AOD::extended_sweep::2.0` inside `AB.ExtendedSweep.2.0.hda`)

Source `Sops/Modeling/AB.ExtendedSweep.2.0.hda` (90 nodes). Description `networks/ExtendedSweep.md`; check
`networks/ExtendedSweep.check.md` (2 FAIL — both false positives, see 4; 2 REVIEW). Pass 2, group D.
**Type-name mismatch:** the DialogScript operator is `AOD::extended_sweep::2.0`; `inventory.md` (from `hotl -B`)
lists `AB::ExtendedSweep::2.0`. Either way, **no extracted network nests it** (grep for `extended_sweep` and
`ExtendedSweep` across `networks/` finds only its own file). It is a component in design, not in current use.

## 1. What it makes
A sweep wrapper: input 0 = cross-section curve(s), input 1 = backbone curve(s). It sweeps **every profile
primitive along every backbone primitive**, adds end caps, arclength UVs, normals, and names the results as
primitive groups. Input 2 is labelled "Reference Points" but nothing inside reads `(2)`.

## 2. Construction
- **Profile prep** (root): `profile` null ← `(0)` → `switch9` (constant 0, bypasses an empty `delete11`) →
  optional **normalise** `xform2` (centre on `-$CE*`, scale `1/max($SIZEX,$SIZEY,$SIZEZ)`) via `switch12`
  (`normalize`) → `PROFILE_CURVE_OUT`. Then open and closed profiles are split by an `isclosed()` filter:
  open ones are `fuse1`d and `join1 loop on` (forced closed), closed ones pass (`delete6`), merged → per-profile
  UVs (`uvtexture1`, `uvtransform4 s = 1/$SIZEY`) → `PROFILE_CURVE_FINAL`.
- **Backbone prep** `subnet1` ← `(1)`: `polyframe1` → NURBS → `texture2` arclength (`s = 1 30 1`);
  `xform4` makes an **up-vector reference curve = backbone translated `ty 1`** (`BBONE_CURVE_OUT`).
- **Main sweep** `create_main_sweep/sweep1` (legacy `sweep`, `skin onpreserve`, `polyout on`, `cycle each`)
  with profile, backbone and the +1 Y reference; angle/noflip/skipcoin/aimatref/scale/roll from parms.
  UV `u` is rescaled by `arclen(backbone)/arclen(profile)` (`uvtransform1`) so texel density matches on both
  axes. Naming: `switch4` by `nameType` — profile's own group name (`temp`), `name + "_" + padzero(3, copy)`
  (`custom_name`), or none.
- **End caps** `create_end_caps/sweep5` (same settings channel-referenced from `sweep1`, skin off) → keep the
  cap prims → `uvunwrap1` → group `<profilegroup>_CAP_` or `<name>_CAP_###`.
- **Iteration** is the legacy **copy-stamp loop**: root `copy_MASTER` (`ncy = nprims(subnet1/path)`, stamps
  `copy`) drives `subnet1/delete3` (`stamp(copy_MASTER, copy, 1)`); `create_main_sweep/copy2`
  (`ncy = nprims(process_sweep_curve/convert1)`) drives `process_sweep_curve/delete4`; `create_end_caps/copy3`
  drives `delete7`. Nested stamping = profile × path.
- Tail: `uvquickshade1` behind `douv` switch → `normal1` (`type/cuspangle/method` promoted) →
  `attribpromote1 uv point→vertex` → `OUT`.

Grammar fit: A1 (curve + profile → sweep) as a reusable operator; C1 (part subnets → `*_OUT` nulls → relative
`object_merge`); C3 (optional normalise/UV display). The copy-stamp loop and legacy `group`/`sweep`/`copy` SOPs
are **not** in grammar v001 — they mark this as an older tool (inference: pre-H16 era, AOD namespace).

## 3. Placement, proportions, randomness
No randomness. Proportions come from inputs; the only typed values are the `ty 1` up-vector offsets
(`xform4`, `create_end_caps/transform5`) and the UV `30` repeat on backbone arclength.

## 4. Procedural? (checker judged)
- **H1 ×2 `.gdelta` on `uvtransform1` / `uvtransform2` — false positive.** Both files are 4 bytes, content
  `[\n]\n` (empty JSON array); the legacy `uvtransform` writes an empty delta. Checker should treat `[]` as empty.
- **R1 `ty=1` ×2 — acceptable**: an up-vector reference offset, not a placement; it fails only if a backbone
  runs parallel to Y (inferred: vertical backbones flip or degenerate).
- `delete2` uses `groupop range` from `nprims(PROFILE_CURVE_FINAL)` — derived, fine.
- Fragility: `sweep5` copies 12 parms from `sweep1` by `ch()`; `stamp()`-driven deletes are slow and
  deprecated in modern Houdini (inference); `noflip`/`angle` defaults are strings `on`/`off` on toggles.

## 5. Interface
One folder `Sweep`: `normalize`, `cluv` (Closed uv — **read by nothing**, dead), `douv`, `angle`, `noflip`,
`skipcoin`, `aimatref` (no reference input is actually used), `scale`, `roll`, `nameType`/`name`, normals
`type`/`cuspangle`/`method`. camel/lowercase names (pre-PascalCase).

## 6. Cross-tool contract
- **Consumes:** input 0 any curve prims (open or closed; open are force-closed); **primitive group names on the
  profile** become output group names (`primgrouplist("../../process_sweep_curve/delete4")`); input 1 curve prims.
- **Emits:** polygon skin + caps; point→vertex `uv`; vertex `N`; prim attrib `closed` deleted on caps
  (`attribdelete1 primdel closed`), group `bev_pts` deleted (expects MetalExtrusion/FancyCurves-style bevel
  groups upstream — inferred); **primitive groups** `<group>` / `<group>_CAP_` or `<name>_###` / `<name>_CAP_###`.
  **No `s@name`** — naming is by group, the pre-standard convention.

## 7. Lessons for building a new tool in Jordan's style
1. Profile × path sweeping with name propagation is a real library need (moulding along footprints); rebuild
   it with a for-each and `s@name` instead of stamp loops and groups.
2. Match UV density along and across the sweep from arclengths — a good derived-value habit (B1 applied to UVs).
3. Remove or wire the "Reference Points" input and `cluv`; an advertised input that does nothing is a contract lie.
4. Decide the namespace (`AOD::` internal vs `AB::` index) before anything nests it.
