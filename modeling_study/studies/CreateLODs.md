# Study (short): AB::CreateLODs::2.0 ("AB Lod")

Source `Sops/Utilities/AB.CreateLODs.2.0.hda` (47 nodes, flat). Network `networks/CreateLODs.md`; check clean (I1
only). Pass 2, group D.

**What it does.** Builds an LOD chain from input 0 and offers per-LOD export ROPs: `null1` ← `(0)` → four parallel
`polyreduce` at **50 %, 25 %, 12.5 %, 6.25 %** of the input (`polyreduce1..4`) plus `polyreduce5` = 50 % of
`polyreduce4` (3.125 %) → each `uvunwrap` (0.1) → `uvlayout` → detail `coverage numnonpacked` deleted → `normal`
(cusp 180 or 120) → nulls `MR_01`, `LR_01..LR_03` (inferred from the object merges) → per LOD a `rop_geometry`
(`_MR_01`, `_LR_01`, `_LR_02`, `_001_LR_03`, `_001_LR_04`) and a `rop_fbx` `*_BAKE` writing `$JOB/bgeo/$OS.fbx`
(FBX into a `bgeo` folder).

**Procedural? / fragility.** No hand edits; reduction ratios typed (halving series — a proportional idea, but not a
parm). **No `output0`**: the display flag is on `object_merge5` (= `LR_03`), so the node's output in a network is one
fixed LOD. `object_name` is the only promoted parm and is **read by nothing** (grep finds only its DialogScript
line); ROPs have `execute 0` and no promoted buttons, so exports must be pressed inside the asset. The extracted
ROP list mislabels levels (`_001_LR_04` writes `LR_03`'s merge — `object_merge5 objpath1 = ../LR_03`). The checker
marks the ROPs dead (false-dead; ROPs are sinks).

**Contract.** Consumes any polygon mesh. Emits (display) one reduced mesh with fresh `uv` and vertex `N`; files per
LOD when ROPs are run. No naming/group convention for LODs (contrast RocksArched `LOD0..4` groups).

**Lesson.** One LOD tool should replace the per-tool LOD chains (RocksArched, FloatingIslands) — with a `LODCount`,
`Ratio`, named outputs (`output0..n`) or `LODn` groups, and promoted export buttons.
