# Study: AB::Object/WallDestructionSystem::1.0 ("AB Walls & Gates", Obj-level VFX)

Source `Obj/VFX/AB.WallDestructionSystem.1.0.hda` (96 nodes). Description `networks/WallDestructionSystem.md`;
check `networks/WallDestructionSystem.check.md` (3 FAIL live, one node; 8 REVIEW). Pass 2, group D.
An object-level scene rig wrapping a nested `AB::LowWalls::1.1`, a Voronoi pre-fracture, a Bullet RBD DOP network,
an animated breaker sphere and static colliders. **It has no promoted parameters** — only the stock object
Transform and Subnet folders.

## 1. What it makes
A low wall with posts that gets smashed by a keyframed sphere: the wall is fractured, glued, simulated, and
re-imported as broken pieces (`wall_broken`) beside intact parts (`wall`, `post`), scaled ×100 for export.

## 2. Construction
- `WallSystem` (geo): `LowWalls1` (`AB::LowWalls::1.1`, all defaults) → `WallOut` (output 0) and `POST_OUT_rbd`
  (output 1); a `CONTROL` null with spares `wallLength 10`, `uv_layout_switch on`, `post_size 1 3 1` (C6; only
  `uv_layout_switch` is read, by `wall_fracture/switch1`).
- `wall_fracture`: `subdivide1` (4 iterations) → bounding group → `density` attrib + `attribnoise1` (attribute name
  typed `densIty` — mismatched case, so the noise writes a new attribute and `density` stays constant; inferred) →
  `scatter1` 200 pts (density, seed 0) → `voronoifracture1` → inside faces blue `Cd`, `uvunwrap3` on `inside`,
  optional `uvlayout3` → `normal2` → `OUT_fracture`.
- `RBD` (geo): `rest1` → `setup_packed_prims` (assemble, pack) → `dopimport1` from `../../AutoDopNetwork`
  (`dopobjscreatedby(.../rbd)`) → `unpack1`; constraints: `connectadjacentpieces1` (pieces, radius 0.2) →
  `constraint_name Glue` → `add_dop_object_name_prefix` → `CONSTRAINTS`. Output: intact wall (`wall` group),
  broken pieces (`wall_broken`, UV offset `t 2 0 0`), posts (`post`), `uvlayout1` + `uvtransform2 t 1 0 0` (UDIM-
  style tile offsets per zone), `transform1 scale 100` (**template flag**) → `output0`.
- `RBDStatic`: posts → `transform1 t 12.34 0 -6.77` → `edit1` (prims `12-17` moved/scaled by hand) → collision
  VDB. `Breaker`: sphere → `transform1` **keyframed** `t` (2 segments each), scale 2 → collision VDB +
  `filecache`. `AutoDopNetwork` (Bullet), `groundplane_object1..3` (two rotated walls as colliders, typed
  positions).

## 3. Placement, proportions, randomness
Wall dimensions come from LowWalls defaults (no overrides); collider positions and breaker path are hand-placed
(typed transforms and keys). Fracture seed 0 and 200 points typed.

## 4. Procedural? (checker judged)
- **H1/H3 `/RBDStatic/edit1` (group `12-17`, 789-byte gdelta) — real, live**: a hand edit on the static collider
  derived from the posts, tied to LowWalls' topology.
- **R6 `/Breaker/transform1` keyframed `tx/ty/tz` — acceptable for a VFX rig** (the impact is choreographed), but
  should be exposed as start/end parms.
- R1 `RBDStatic/transform1` typed offset, `groundplane_object2/3` typed positions — real (scene layout baked in).
- R1 `/RBD/transform1 scale 100` — m→cm for an engine, on a template-flagged node.
- R4 `doppath` strings `/obj/AutoDopNetwork/...` — absolute, on dead branches; they assume the asset sits at
  `/obj` with that name (inferred to break when the HDA is renamed).
- Typo `densIty` in `attribnoise1` (inferred no-op noise).

## 5. Interface
**None designed** — the HDA exposes only stock object parms. Everything that should be a control (wall length, post
size, fracture count, glue strength, breaker path/speed, collider placement) is internal (some as `CONTROL`
spares that nothing reads).

## 6. Cross-tool contract
- **Nested:** `AB::LowWalls::1.1` (no overrides; uses outputs 0 = wall, 1 = posts).
- **Consumes from LowWalls:** prim groups `post*` on output 1 (`delete1 post*`), Voronoi `inside` group created
  internally.
- **Emits:** `RBD/output0`: unpacked simulated pieces with prim groups `wall`, `wall_broken`, `post`, vertex `Cd`,
  `uv` (tile-offset by zone), ×100 scale; animated. No `s@name` (deleted: `attribdelete1 primdel name`).

## 7. Lessons for building a new tool in Jordan's style
1. Re-use a library generator (LowWalls) inside the destruction rig rather than modelling a wall — A7 at the
   object level.
2. Zone-by-UV-tile (`uvtransform t 1/2 0 0`) is a quick way to give fracture interiors their own texture space.
3. A rig HDA still needs an interface: promote the CONTROL spares and the breaker path; no Edit SOPs on colliders.
