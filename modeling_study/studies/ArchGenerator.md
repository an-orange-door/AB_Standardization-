# Study: AB::ArchGenerator::2.0

Source `Sops/Modeling/AB.ArchGenerator.2.0.hda` (138 nodes, flat root of 115). Description
`networks/ArchGenerator.md`; check `networks/ArchGenerator.check.md` (0 FAIL, 7 REVIEW). Pass 2, group D.

## 1. What it makes
A round-headed arched opening: a moulded **Arch** casing, a **Wall** slab with the arch cut out, and a **Door**
filling the opening; optional hinge hardware (dead, see 4). Fixed real size: the arch skeleton is 4 m wide
(±2 m) and 4.4 m to the crown; the wall is 10 m wide (`transform4 tx -5` mirrored) and 0.5 m thick
(`polyextrude1 dist 0.5`). No size parms — the user can only nudge the shoulder point (`adjPtX`, `adjPtY2`).

## 2. Construction
- **Skeleton (A4 + extension):** `add1` 4 points (crown `0 4.4 0`, shoulder `adjPtX-2, adjPtY2+2.8`, `-2 1 0`,
  `-2 0 0`); `add_A` keeps segment 0-1 and `extend_A` (VOP SOP, `length 0.906` typed) extends the first point
  along the segment direction; joined as NURBS, `resample2 segs = ArchRes`, last point found with `grouprange1`
  and a 3 m `line1` copied onto it (leg), `sort1 byy`, `join2`, `transform3 ty=-$YMIN` (B6) → `SweepCurveOut`.
  This is a **half arch**; the other half comes from mirroring (A6).
- **Arch casing (A1 + A7):** nested `FancyCurves2` (Molding Style 01, `planeSet 0`) → `transform1 ry 180,
  scale 0.614` → `ends1 unroll` → `sweep1` (`sweep::2.0`, `surfaceshape input`) along `SweepCurveOut` →
  `SweepOut` → `knife1` at x=0 → `mirror1` (origin `0 5 0`, keepOriginal) → `fuse1` → `polyfill1` (keeps
  `patch` faces as end caps) → `uvunwrap1`/`divide1` → `uvlayout1` → `normal1` → `Arch` (name).
- **Wall:** `carve1` takes the first 1 % of the sweep's U (its inner edge line), `carve2`, `knife3`, then
  `transform4` flattens a copy to x=-5 (`s 0 1 1`) and `skin1` lofts between them → `carve3`/`transform5 ty 1`/
  `skin2` close the top → `mirror2` → `polyextrude1 0.5` → `clean1` → `uvunwrap2` → `Wall`.
  Candidate idiom: **"wall from opening by skin-to-flattened-copy"** — the cut-out follows the arch exactly
  with no boolean.
- **DoorPlane:** `ARC_CURVE` (half arch) + `mirror5` → `skin3` → `uvunwrap4` → `DoorPlane`.
- **Door:** `line4` sized `bbox(DoorPlaneOut, D_XSIZE)+1` (B1, B5 centred origin `-dist*0.5`), every other
  point grouped (`NoisePts1`) and displaced by `attribvop1` aanoise (`amp 0.673`, `rough 0.48`), extruded up 10
  (`polyextrude9`) and 0.1 thick (`polyextrude5`), then `boolean1 subtract` against the DoorPlane extruded 12
  (`polyextrude4`). Inferred intent: a rough-edged board shape trimmed by the arch; result not verified offline.

## 3. Placement, proportions, randomness
Placement is derived (bbox width for the door line, `-$YMIN`, `-$CEZ` centring on every part, B6). Proportions
are **absolute** (4.4, 2, 2.8, 1, 3, 0.906, 0.614, 5, 0.5, 10, 12) — none scale with a size parm. The door
noise has no seed parm (fixed `aanoise` offset 0 — deterministic but not user-variable).

## 4. Procedural? (checker judged)
- R2 `add1` literal arch points — **real**: the arch dimensions are hand-typed; should be `Width`/`Height`/
  `SpringHeight` parms (A4 with parms).
- R1 `transform1 scale 0.614` — **real**: casing size is a typed magic number, not a parm or ratio of opening.
- R1 `transform4 tx -5, sx 0` — **real** for `tx -5` (wall half-width typed); `sx 0` is a flatten idiom (fine).
- R1 `transform5 ty 1`, R3 `divide1 size[0]=1` — minor.
- R7 `attribcopy_A srcgroup 0`/`destgroup 1` and `polyfill` group `0` — **acceptable**: fixed Add-SOP topology.
- **Dead logic:** `switch5 input = 1` (DoorPlane alternative never shown), `switch3 input = 0` and
  `switch4 input = 1` constant → `HardwareMaker1` hinges never reach the output; `DoorOut1` is unwired.
  `AddDetailedDoor` and `MaterialStyle` are read by nothing (dead parms; no material node exists).
- `extend_A` is a VOP SOP whose `length 0.906` is a spare parm typed in the node, not promoted.

## 5. Interface
10 parms, flat: `MaterialStyle` (Principled/Unreal/Unity — dead), `AddWall`, `AddDoor`, `AddDetailedDoor`
(dead), `adjPtX`, `adjPtY2`, `center_main_width`, `ncy`, `return_len` (all three passed into FancyCurves),
`ArchRes`. Mixed PascalCase/camel/snake. Missing: opening width/height, wall size/thickness, casing scale,
door thickness, noise seed.

## 6. Cross-tool contract
- **Nested:** `AB::FancyCurves::2.0` (driven `ncy`, `center_main_width`, `return_len`; `planeSet 0`);
  `AB::HardwareMaker::2.0` (`HardwareStyle 3`, `HingeSwitch 1`, `FinalScale 1`) — dead.
- **Consumes:** no inputs.
- **Emits:** prim `s@name` = `Arch`, `Wall` (and `DoorPlane` only via the door boolean input) stamped by
  `attribcreate` `string1 = opname(".")` (name-after-node, C4 applied to `s@name`). **The Door has no name**
  (`DoorOut` has no attribcreate). Vertex `N` (cusp 33), `uv` from `uvunwrap`. None of the names are in the
  standard zone vocabulary (inference against memory `ab-zone-name-standard`).

## 7. Lessons for building a new tool in Jordan's style
1. Build half and mirror (A6) — he does it for the skeleton, the casing and the wall.
2. Stamp `s@name` from the node name (`attribcreate string = opname(".")`): the network label is the zone.
3. Derive the wall opening from the same curve that drives the casing so they cannot drift apart.
4. Promote the skeleton numbers; a "generator" whose size is typed into an Add SOP is a single asset.
