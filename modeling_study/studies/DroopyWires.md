# Study: AB::DroopyWires::1.0

Source `Sops/Modeling/AB.DroopyWires.1.0.hda` (153 nodes, flat root of 136). Description
`networks/DroopyWires.md`; check `networks/DroopyWires.check.md` (0 FAIL, 8 REVIEW). Pass 2, group D.

## 1. What it makes
Bundles of sagging cables strung between two surfaces — two parm-sized grids (default, `WireCreationStyle 1`,
2 × 1 m each, `Length` 6 m apart) or two user objects (`objpath1/2`). `NumberOfWires` (20) endpoints are
scattered on each side and paired; each wire droops by a random amount and gets a random thickness (0.04–0.2)
and type. Optional Vellum hair simulation for a physical hang.

## 2. Construction
- **Anchor surfaces:** `grid1`/`grid2` sized by `BaseSizeLeft/Right`, placed ±`Length*0.5` in Z
  (`transform11`, `transform15 = -ch("../transform11/tz")`, mirrored with `ry 180`, A6-like) → `GridOut1/2`;
  the right grid is shrunk 0.95 (`transform1`) and the left copies that scale (`transform2`) so wires do not
  start on grid edges. `switch3`/`switch4` pick object-merge, grid, or shrunk grid by `WireCreationStyle`.
- **Pairing:** `scatter1`/`scatter2` (`npts = NumberOfWires`, seed 0); side 2 shuffled by `sort1` (seed 122);
  `attribvop3` imports the partner point **by point number** from input 1 into `P2X/P2Y/P2Z`;
  `attribcreate5 DroopAmount = fit01(rand($PT), DrropAmount)` → `ScattersOut`.
- **Wire curve (per point, `foreach_begin4`):** the point plus a copy moved to `P2` → `add1` joins them →
  `resample5` (2 segs, so a middle point) → `measure1` perimeter → NURBS → `resample7` (100 segs). Two sag
  methods: `transform13` drops the middle point by `DroopAmount` before NURBS conversion (default), or
  `softtransform2` around a 0.01 bounding-sphere group at the centroid with radius `perimeter*.48`
  (`UseSoftTransform`) — the soft radius is **proportional to span** (B7 as ratio). `attribcreate6` random
  `WireThickness` → `CurvesOut`.
- **Optional sim:** `vellumhair2` (hair constraints, `pingroup last_pts` from `grouprange2`, thickness from the
  first point's `WireThickness`, stiffness per point from an `attribvop1` ramp along `uvcoords`) →
  `vellumsolver2` (substeps/niter/smoothiter/collisionsiter promoted) → `vellumpostprocess1` → cleaned →
  `SimulationOut`; `switch5` by `SimOn`.
- **Wire geometry (per curve, `foreachCreateWireGeo`):** `circle2` (radius `WireThickness*0.4`, 24 divs typed)
  swept along the curve (`sweep2`, A1); random `WireType = abs(rint(rand($PT)*4-1))` selects how many profile
  columns get a small inset ridge (`grouprange1` `selecttotal1 = divs*WireType`, `polyextrude1` 0.01/0.01 →
  `TubeExtrusions`); `carve1` + `skin1/skin2` with flattened copies at ±0.08 make end caps (inferred: plug ends).
  Debug colours (`color2..5`) are overwritten by `attribwrangle2` (`Ramp_Color` by `rand(@id*Seed_RampColor)`).
- **Tail:** `attribpromote Cd` → keep only `P` → `normal2` → name `Wires` → `switch7` (pack, **constant 0**) →
  optional grid visualisation (`VisualizeGrids2`) → `output0`.

## 3. Placement, proportions, randomness
Endpoints come from scatter on measured surfaces; sag and soft radius are proportional to the span (perimeter);
thickness, droop and type are random per wire. Seeds are typed and hidden: scatter `seed 0`, sort `pointseed
122`, `rand($PT)`/`rand($PR)` with no seed parm — the user cannot reroll the layout except by changing counts.
Pairing relies on scatter point order (`importpoint` by ptnum after a seeded sort) — deterministic, but every
change of `NumberOfWires` reshuffles every wire.

## 4. Procedural? (checker judged)
- **R6 `vellumsolver2 wind = ch("windy")` keyframed (3 segments) — real but contained**: animated wind inside a
  modeling tool, only live with `SimOn`. With `SimOn` the wire shape depends on the current frame;
  `timeshift1` ($F+100) exists but is unwired, so nothing pins the sim to a settled frame (inferred risk).
- R7 `transform13 group 1` — **acceptable**: the middle point of a 2-segment resample always has index 1.
  R7 `delete5/6 group 0` — acceptable (first prim of a fixed carve).
- R1 `transform1 s 0.95` — acceptable ratio (inset); R1 `transform3 tz 0.08` — real absolute cap offset.
- Dead: the whole `foreach_begin3` demo chain (`line2/3`, `softtransform1`, `polywire1`, `attribcreate4`)
  is not reachable; `attribcreate7` bypassed.

## 5. Interface
Flat, label-sectioned (F): mode, `MaterialStyle` (**dead** — no material node), `resetcookpass`, `PackGeo`
(**dead** — `switch7 input` is typed 0), Wire Creation block, Size block (`DrropAmount` typo, ranges as vector2),
Simulation block gated by `hidewhen SimOn`, `WireRampColor`. Also dead: `divs` (only `circle2 divs 24` typed is
used) and `input` "Select Input" (read nowhere). 

## 6. Cross-tool contract
- **Consumes:** no wired inputs; Two Objects mode object-merges `chsop("../objpath1/2")` (any surface prims).
- **Emits:** prim `s@name` `Wires` only; vertex `Cd`, vertex `N`, `uv` from the sweep; point attribs other than
  `P` stripped (`attribdelete3 "* ^P"`), prim `WireThickness perimeter` deleted; no groups (`groupdelete2 *` on the
  sim path). Not packed (despite `PackGeo`). No material / MaterialStyle output.

## 7. Lessons for building a new tool in Jordan's style
1. Sag a wire by moving the middle point of a 2-segment line and converting to NURBS — a three-node catenary
   approximation with the droop as data (`DroopAmount` per point).
2. Scale soft-falloff radii from measured length (`perimeter*.48`), not typed distances.
3. Expose seeds; `rand($PT)` without a seed parm is randomness the user cannot control.
4. If a sim is offered inside a modeling tool, cache or freeze it at a fixed frame and never keyframe inside the HDA.
