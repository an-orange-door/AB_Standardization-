# Study: AB::RocksArched::2.0

Source `Sops/Natural/AB.RocksArched.2.0.hda` (101 nodes, flat root). Description `networks/RocksArched.md`;
check `networks/RocksArched.check.md` (0 FAIL, 3 REVIEW). Pass 2, group D.

## 1. What it makes
A natural **rock arch** (sea-stack / desert arch), normalised to 10 m wide, with a five-level LOD chain and an
embedded FBX exporter. `WorkMode` exposes the stages: 0 Arch Curve, 1 High Res, 2 LOD 0, 3 Final Output
(LOD0–4 merged with a material). A production-asset tool more than a library generator.

## 2. Construction
- **Spine:** `circle1` half arc (NURBS, 45 divs, radius 1) → `uvtexture1` → poly → `ArchedSplineNoise`
  (VOP `aanoise` whose amplitude is the `NoiseMult` ramp over the arc's `u` — thicker legs vs crown) →
  `attribrandomize1` `pscale` in `InstanceScaleRange` (1–5, `seed 7769` typed) → `ARCH_CURVE_OUT`.
- **Volume (candidate pattern "spheres on a spine → VDB"):** `copytopoints1` of a 0.04 `sphere1` on every spine
  point (scaled by `pscale`) → `vdbfrompolygons1` (0.005) → `convertvdb1` (union) → `BaseNoisePass` (Worley
  `freq4/offset4` × `input2` + warped multifractal `unifiednoise` `freq5/offset5/oct`) → `vdbfrompolygons2` →
  `convertvdb2` (clean) → centre (`-$CE*`) → `transform2 ty 0.4578` → `attribwrangle1` flatten (same
  relpointbbox ramp wrangle as RockMaker) → `transform3` normalise X to 1 → `transform4 scale 10` →
  `attribblur1` → `fuse1` → `normal1` → `HR_OUT`.
- **LODs:** `polyreduce1` to 20000 polys → `uvunwrap1`/`uvlayout1` (res5) → `attribcopy1 uv→uv1` → groups
  `LOD0`+`lod0` → `polyreduce2..5` (50 % each) with groups `LOD1..4` and `lod1..4`.
- **Output/Export:** `switch1` by `WorkMode` (C2 used as a stage viewer); `subnet1` merges LOD0–4 and assigns
  `/mat/DS_RockArch_01`. Six `rop_fbx` nodes (`_HR`, `_LOD0..4`) write
  `$JOB/fbx/<MasterOutputName>/<MasterOutputName>$OS.fbx`, all triggered by the `execute` button; `file1`
  reads `MasterOutputName` back (unwired).

## 3. Placement, proportions, randomness
Final size is forced to 10 m wide by normalise-and-scale (A3 normalise → fit, absolute target). Thickness
variation is a ramp over arc length; seeds: noise offsets plus a **typed** `attribrandomize` seed 7769 (not
promoted). `ty 0.4578` is a viewport-precision value (inferred: lifted by eye so the legs sit on the flatten
plane).

## 4. Procedural? (checker judged)
- R1 `transform2 ty 0.4578` — **real** (hand-tuned offset; should be `-$YMIN` or derived).
- R1 `transform4 scale 10` — **acceptable but should be a parm** (`ArchWidth`).
- R4 `/subnet1/material1 shop_materialpath1 = /mat/DS_RockArch_01` — **real**: absolute path to a scene material
  outside the asset; breaks in any other scene.
- The six ROPs are marked dead by the checker — **false-dead**: ROPs are sinks fired by the `execute` button,
  not part of the cooked output (checker could treat `rop_*` as roots).
- `attribdelete1 ptdel = P` is meaningless (P cannot be deleted); `polyreduce1 finalcount 20000` typed.

## 5. Interface
17 parms flat: `WorkMode`, `NoiseMult` ramp, noise `freq/offset/rough`, `InstanceScaleRange`, Master noise block
(`freq4`, `offset4`, `input2`, `oct`, `freq5`, `offset5` — stock/anonymous names), `MasterOutputName`
(default `Rock_Arch`), `execute` "Save to Disk". Missing: width/height, seed, LOD count/ratio, material.

## 6. Cross-tool contract
- **Consumes:** nothing.
- **Emits:** by mode — spine points with `pscale`; HR mesh (`N`); LOD0 (`uv`, `uv1`, groups `LOD0`, `lod0`);
  Final = LOD0–4 merged with prim groups `LOD0..4` **and** `lod0..4` and `shop_materialpath`. **No `s@name`.**
  Files: FBX per LOD under `$JOB/fbx/<name>/`. Downstream expectation (inferred): Unreal FBX import with
  `LODn` naming.

## 7. Lessons for building a new tool in Jordan's style
1. Natural masses from **spheres scattered along a spine curve, unioned in VDB, then noised** — controllable
   silhouette from a curve, organic surface from noise.
2. A `WorkMode` switch that exposes each stage is a good authoring aid — keep it, but default to Final.
3. Export ROPs inside an HDA should write under `$HIP`/`$JOB` with the name from a parm, as here; the material
   must be relative or created inside the asset.
4. Pick one LOD group convention (`LOD0` or `lod0`), not both.
