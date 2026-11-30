# Study: AB::RockClumps::2.0 ("AB Rock Clumps")

Source `Sops/Modeling/AB.RockClumps.2.0.hda` (91 nodes, flat root of 46). Description `networks/RockClumps.md`;
check `networks/RockClumps.check.md` (1 FAIL live — Labs). Pass 2, group D.

## 1. What it makes
A low dirt/rock mound (default disc radius 1 m × `scale`) plus **scatter points for Unreal foliage instancing**
in its crevices: the mesh carries an `unreal_material`, the points carry `s@unreal_instance` paths to Megascans
plant meshes. A hybrid generator + scatter for Houdini Engine → Unreal.

## 2. Construction
- **Base disc:** `circle1` (100 divs, `scale`) → `divide1` brick 0.2 → `attribvop2` horizontal `aanoise` jitter
  → `reverse3` → `divide2` triangulate → `remesh1` → `uvtexture1`.
- **Edge falloff mask (candidate pattern "blurred boundary mask"):** interior red (`color1`) vs. outline black
  (`divide3 removesh` → `color2`), `attribtransfer1` + `attribblur1` (100 iterations) → a soft 0–1 mask from rim
  to centre.
- **Displace:** `normal1` → `attribvop1`: `NoiseSwitcher` picks aaflownoise (`freq/offset/rough/maxoctave/
  flow/flowrate/advect`), Worley (`WorleyFreq1/WorleyOffset`) × mask × 1.2, or a mix (0.396 typed) → `abs` ×
  `FinalNoiseMult` → `displacenml` along N. Mask keeps the rim at ground level.
- **Ground cut:** `knife2` keep above Y=0 → `color3` → `remesh2` (adaptive, maxsize 0.04 typed) → `uvlayout1`
  → `unreal_material` attribcreate.
- **Crevice scatter:** `measure_curvature1` (**`labs::measure_curvature::3.0`**) → `groupexpression1`
  `KeepPts = @Cd.r < 0.02` → green/red split, `attribtransfer2` + `attribblur2` → `attribvop3` binds `density`
  from Cd green → `scatteralign1` (`seed`, `coverage`, `densityscale`, radii 0.01–0.03) → `attribvop4`
  `pscale *= PscaleMult` → `v@scale = @pscale` → `@orient = quaternion(lookat(@N,{0,0,0},{0,1,0}))`,
  `v@up` → `attribwrangle10` picks `s@unreal_instance` from 9 hard-coded Megascans StaticMesh paths by
  `floor(@rand * len(assets))`, `s@sub_type = "StreetWeeds"` → `attribdelete7` (`Cd tag density N orient up`)
  → `merge2` with the mesh → `output0`.
- Unwired leftovers: `grid1`, `line1` + `foreach_begin1/copytopoints1` (instance preview), empty
  `attribwrangle11`.

## 3. Placement, proportions, randomness
Scatter density is derived from measured curvature (crevices) — B1 applied to scattering. One promoted
`seed` (998) drives `scatteralign`; noise offsets act as shape seeds. Mix weight 0.396, Worley × 1.2, remesh
sizes and scatter radii are typed absolutes.

## 4. Procedural? (checker judged + not flagged)
- **H5 `labs::measure_curvature::3.0` — real release blocker** (Labs dependency on the live path).
- **`@rand` is never authored** in this network (grep finds only the read in `attribwrangle10`), so per the
  known VEX trap it reads 0 and **every point gets `assets[0]`** (`Basket_Grass_00`) — inferred from the
  network, not cooked offline.
- **`orient` is computed then deleted** (`attribdelete7` removes `orient`, `N`, `up`) before output, so the
  instances arrive in Unreal with scale but no rotation (inferred effect).
- Hard-coded content paths: 9 `/Game/Megascans/...` StaticMesh paths and
  `/Game/Prop/Kit_Dirt_A/Material/Kit_Dirt_A` — project-specific, and Megascans content is not
  redistributable (memory `texture-licensing-polyhaven-only`); must not ship as defaults.

## 5. Interface
18 parms, flat with labels: `scale`, Noise block (stock names `freq`, `offset`, `rough`, `maxoctave`, `flow`,
`flowrate`, `advect`, plus `WorleyFreq1`, `WorleyOffset`, `NoiseSwitcher` as a bare int 0–10 instead of a menu,
`FinalNoiseMult`), Scatter block (`seed` "Global Seed", `coverage`, `densityscale`, `PscaleMult`). No
MaterialStyle, no instance-list parm, no LOD/resolution parm.

## 6. Cross-tool contract
- **Consumes:** nothing.
- **Nested:** `labs::measure_curvature::3.0`.
- **Emits:** (a) mesh prims with `s@unreal_material` = `/Script/Engine.Material'/Game/Prop/Kit_Dirt_A/...'`, `uv`,
  point N recomputed by remesh; (b) **unconnected points** with `v@scale`, `f@pscale`, `i@index`,
  `s@unreal_instance`, `s@sub_type = "StreetWeeds"`. No `s@name`. Downstream expectation (inferred): Houdini
  Engine instancer reading `unreal_instance` on points.

## 7. Lessons for building a new tool in Jordan's style
1. Derive scatter density from geometry (curvature → mask → density) instead of painting it.
2. A blurred boundary mask is a cheap, hand-free way to keep displacement off the rim.
3. Engine-facing attributes need a contract check: author `@rand` (or use `rand(@ptnum+seed)`), keep `orient`,
   and read the instance list from a parm/JSON, not a VEX array of project paths.
4. Replace Labs nodes with stock equivalents before release (curvature via `measure` + VEX).
