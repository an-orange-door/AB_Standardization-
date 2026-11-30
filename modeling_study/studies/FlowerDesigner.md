# Study: FlowerDesigner 1.0 (`AOD::flower_designer::1.0` in `AB.FlowerDesigner.1.0.hda`)

Source `Sops/Natural/AB.FlowerDesigner.1.0.hda` (242 nodes, root 156). Description
`networks/FlowerDesigner.md`; check `networks/FlowerDesigner.check.md` (18 FAIL: 16 H5 `kinefx::` + 2 H3).
Pass 2, group D. Operator namespace is the older **`AOD::`**, like ExtendedSweep.

## 1. What it makes
A flower head built by **rigging**: a petal surface is designed from ramps, captured to a small KineFX
skeleton, copied around a stem in a golden-angle spiral, posed by rig wrangles (opening, curl, droop), deformed
with `bonedeform`, and optionally relaxed by a Vellum cloth sim read at a fixed frame. `DevMode` picks the stage:
0 Petals, 1 Flowers, 2 Sim (`switch1` → `output0`).

## 2. Construction
- **Petal surface:** `line6` (32 pts) → `sweep1` ribbon (`width 0.8`, 32 cols) → `AdjustTop` (top-edge shape:
  `chramp("Shape", uv.x) * Amp` masked to the last 10 rows) → `AdjustDepth` (cupping: `ShapeX(uv.x) *
  ShapeZ(uv.y) * Amp`) → `NoiseUniform` (`rough`, `cc_amp`, `freq`, `exp`) → `attribvop5` (`PetalNoiseShape`
  ramp) → `attribvop6` colour from `URamp`/`VRamp` → `normal2` → `groupexpression1 vellumpin` (by `ptrow`).
  Every shape control is a ramp over the petal's own `uv` (A3-like: shape in normalised space).
- **Petal skeleton:** stem `line3` (16 pts) + branch lines `line4`/`line5` copied onto points `4-13` of the stem
  (`copytopoints1/2 targetgroup "4-13"`) → `fuse1` → `rigdoctor2` (`petal_` prefix) → groups `petal_root`
  (`basegroup 0`), `ikctrl` (last point, `chs("../line3/points")-1`).
- **Capture + copy:** `pointvop1` maps petal `uv` onto the skeleton → `captureproximity2` → `characterpack2` →
  `copyPetals` (`ncy 16`, **`ry 137.5`** golden angle, `ty -0.001`) → `copyid = primnum/3` → unpack → bone names
  prefixed `copy_<id>_` (also inside `boneCapture_pCaptPath` by `attribwrangle2/4`) → `IDToMask`
  (`petal_mask = fit(copynum, 0, NumPetals-1, 0, 1)`) — inner-to-outer index as a 0–1 mask.
- **Pose (VEX on `4@localtransform`, self-contained):** `rigattribwrangle3` rotate + ramp-scale by mask;
  `4`/`5` curl along `curveu` lerped between upper/lower shape ramps by mask; `fullbodyik1` with a `rigpose1`
  target on `ikctrl`; `rigattribwrangle6` drops petals by `Distance * mask` → `bonedeform*` →
  `FlowerPetalsToVellumOut`.
- **Sim:** `vellumcloth1` + pin constraints → `vellumsolver1` (zero gravity) → `attribcopy1 P` → `normal3` →
  `timeshift1 frame 80` (settled frame) → `FlowerVellumOut`.
- A second, older sepal rig (`rigdoctor1`, `characterpack1`, `rigattribwrangle1/2`, `Flower_Skeleton`) and a
  feather-tool branch (`curve1` → `feathershapeorg1` → `feathertemplatefromshape1`) sit off the live path
  (checker marks the sepal rig dead; the feather branch is inferred dead).

## 3. Placement, proportions, randomness
Phyllotaxis by golden angle (137.5°) — a proportional constant, not a hand value. Petal count 16 and stem copies
`ncy 8` are typed. Per-petal variation comes from `petal_mask` ramps (deterministic); `attribnoise1` rotation
noise only on the dead sepal rig. No seed parm.

## 4. Procedural? (checker judged)
- **H5 ×16 `kinefx::*` — false positive.** `kinefx::rigattribwrangle`, `rigdoctor`, `characterpack/unpack`,
  `rigpose`, `fullbodyik` are **stock SideFX KineFX SOPs** shipped with Houdini, not a third-party namespace. The
  checker's H5 should whitelist `kinefx::` (and other SideFX built-in namespaces) and keep failing `labs::`.
- **H3 `copytopoints1/2 targetgroup "4-13"` — real but stable**: point range on a fixed 16-point `line3`;
  should be derived (`carve` fraction or group by `curveu`) so changing stem resolution does not break it.
- R7 `petal_root basegroup 0` — acceptable (first point of a fixed line).
- R1 `copyPetals ry 137.5` — false positive in spirit (golden angle).
- **Not flagged:** `curve1` is a Curve 2.0 with a **`savedstashgeo` geometry blob** — a hand-drawn curve stored
  in a parm. The checker's H1/H2 do not look at `curve` `savedstashgeo` (checker gap), though here it is on a
  branch inferred dead.
- Vellum read at a fixed frame (`timeshift1 frame 80`) — the right way to use a sim in a modeling tool
  (contrast DroopyWires).

## 5. Interface
16 parms, flat with labels: `DevMode`, petal ramps (`PetalTopShape`, `PetalDepthX/Z`, `PetalNoiseShape`),
`Amp`/`Amp2` (duplicate label "Amp"), noise (`rough`, `cc_amp`, `freq`, `exp`), `URamp`/`VRamp`. The pose
controls (`NumPetals`, `rotate`, `scale`, `Amount`, `Shape_Upper/Lower`, `Distance`) are **spare parms on the rig
wrangles, not promoted** — the "flower" stage has no UI on the HDA.

## 6. Cross-tool contract
- **Consumes:** nothing.
- **Emits:** petal mesh with point `Cd`, `uv`, `N`, `petal_mask`, `copyid`; bone capture attributes; prim
  `s@name` = `copy_<id>_<joint>` style names on the skeleton (from `CopyIDToName`) — rig names, not material
  zones. Group `vellumpin`. No material.
- Not nested by any extracted tool (FlowerGenerator is a separate, different tool).

## 7. Lessons for building a new tool in Jordan's style
1. Organic parts can be **posed, not modelled**: design one element in normalised `uv` space, capture it to a
   tiny skeleton, copy and pose with rig wrangles driven by an index mask.
2. An index → 0–1 mask (`fit(copynum, 0, N-1, 0, 1)`) plus ramps is the general "vary along a series" tool.
3. Use a sim only through a fixed-frame `timeshift` (or a cache) so the output is static.
4. Promote rig-wrangle spare parms; derive copy targets from curve parameters instead of point ranges.
