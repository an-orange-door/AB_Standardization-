# Study: AB::CrystalGenerator::1.0

Source `Sops/Natural/AB.CrystalGenerator.1.0.hda` (188 nodes, root 126). Description
`networks/CrystalGenerator.md`; check `networks/CrystalGenerator.check.md` (29 FAIL, **all in dead branches**;
16 REVIEW, 2 live). Pass 2, group D. Nested once by FlowerGenerator (`/flower_01/create_petals/CrystalGenerator1`).

## 1. What it makes
A single faceted crystal/gem for Unreal Nanite, exported ×100 (centimetres). Live recipe: a stretched platonic
solid is Voronoi-fractured into 10 shards, each shard is bevelled, volumised, noised and remeshed, and **only
the shard named `crystal2` is kept**. The interface advertises a multi-crystal cluster tool (`NumofCrystals`,
noise, `scale_min/max`, `color_ramp`, glTF `filePath`) that the live network does not implement.

## 2. Construction (live path, traced from `output0`)
`platonic1` (type 4) → `transform5 s 3 1 1.4` → `vdbfrompolygons2` fog → `scatter3` 10 pts (seed 0) →
`voronoifracture1` → `transformbyattrib1` → `explodedview1` (1.571) → `sort1` → `BevPts1` (every 5th point,
`grouprange`) → for-each piece: recentre (`transform6`) → for-each piece: `polybevel2` on `BevPts1`
(0.158 round) → `fuse5` → `polybevel3` chamfer 0.004 → `vdbfrompolygons3` fog 0.01 → `volumevop1` (noise) →
`vdbsmooth1` (**bypassed**) → `convertvdb2` (adaptivity 2) → `reverse1` → `remesh1` → `normal9` (cusp 22) →
UVs + colour VOP (`attribvop6`) → `switch1` (**constant 1**) → name `crystal`@id per piece → `delete4` keep
**`@name=crystal2`** → `uvlayout4` → `uv`→`uv1`, `uv2` projection → point `unreal_nanite_enabled 1`,
`unreal_nanite_position_precision 1`, `unreal_nanite_percent_triangles 0.5` → `Cd` to vertex →
`transform10 scale 100` → `output0`.

Grammar fit: B6 centring; D3 normals; VDB round-trip as in RockMaker. Candidate pattern: **"fracture a
primitive, pick a shard"** — but here the pick is a typed literal.

## 3. Placement, proportions, randomness
Shape variation would come from scatter/fracture seeds — all typed (`scatter3 seed 0`, `npts 10`), as are the
stretch (`3 1 1.4`), bevels (0.158, 0.004) and the chosen shard (`crystal2`). **No promoted parm is read on the
live path** (grep of `ch("../…")` finds only `color_ramp*`, used by `attribvop_create_color` on the dead
`FINAL_OUT` branch). The tool currently always outputs the same crystal.

## 4. Procedural? (checker judged)
- **29 FAIL, all dead**: the hand-modelled prototype `subnet11` (`tube1` + 8 Edit SOPs with gdeltas up to
  452 bytes + 4 PolySplits + literal extrude groups `p0-1-2-3-4-5-0`, `p5-4`, `p25-4`, `p28-27`) feeds only
  `fuse1 → polybevel1 → divide5/2 → boolean1 → … → fuse2`, which is unwired; root `/edit1` (group 605) and the
  two Labs nodes are on the dead `INPUT_OUT`/occlusion branch. Real hand edits, but parked (C5).
- Live REVIEW: **R1 `transform5 s 3 1 1.4`** (typed proportions — real) and **R1 `transform10 scale 100`**
  (m→cm conversion for Unreal — acceptable if documented, but it breaks the library's metres rule).
- Not flagged but real: `delete4 @name=crystal2` (a literal pick by name, the H3 idea in another form);
  constant switches (`switch1 = 1`, `switch2 = 1`, `switch3 = 0`, `switch4 = 0`) hiding whole branches.
- **Stash:** the lead's note mentions a bypassed Stash SOP whose data was cleared; **no `stash` node exists in
  this extraction** (node census and node list have none). The only bypassed SOP on the root is `vdbsmooth1`.
  Either the stash was removed before this working-tree version or it is elsewhere — not determinable here.
- `filePath` menu script runs `opmenu -l -a rop_gltf1 file`, but there is **no `rop_gltf1` node** in the asset.

## 5. Interface
16 parms: `NumofCrystals`, Noise block (`freq`, `offset`, `amp`, `rough`, `maxoctave`, `flow`, `flowrate`,
`advect`), `scale_min`/`scale_max` (vector4), `color_ramp`, `filePath` ($HIP/Crystal_001.glb). **All are dead on
the live path** (see 3). FlowerGenerator overrides `color_ramp1c/2c`, which therefore has no effect.

## 6. Cross-tool contract
- **Consumes:** nothing on the live path (`INPUT_OUT` reads `../OUT_TO_BOOL`, a node that does not exist; dead).
- **Emits:** one mesh, ×100 scale, prim `s@name = "crystal2"` (from `attribcreate2` `crystal`@id; FlowerGenerator
  receives this), vertex `Cd`, `uv`, `uv1`, `uv2`, vertex `N`; **point** attributes `unreal_nanite_enabled`,
  `unreal_nanite_position_precision`, `unreal_nanite_percent_triangles` (Houdini Engine reads these as
  prim/detail in its docs — class choice is inferred to be wrong; not verifiable offline).
- **Nested:** none live (two `labs::` nodes on dead branches).

## 7. Lessons for building a new tool in Jordan's style
1. The C5 habit in its clearest form: a hand-modelled crystal (`subnet11`) parked beside a procedural rebuild.
   For release, delete the prototype; the checker's dead-branch tagging is what makes this visible.
2. Before promoting a parm, wire it — this interface is entirely decorative.
3. Do unit conversion (×100) at the export boundary (ExportPack / Engine side), not inside a modeling tool.
4. Replace "keep `crystal2`" with a `Seed`/`ShardIndex` parm and expose the fracture count.
