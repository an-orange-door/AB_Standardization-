# Study (short): VDB Booleans 1.0 (`AB::VDBooleans::1.0` — sic, in `AB.VDBBooleans.1.0.hda`)

Source `Sops/Volume/AB.VDBBooleans.1.0.hda` (15 nodes). Network `networks/VDBBooleans.md`; check clean. Pass 2,
group D. The operator name is **`VDBooleans`** (one B) while the file is `VDBBooleans` — a type/file mismatch.

**What it does.** A demo of iterative SDF subtraction: `torus1` → `vdbfrompolygons1` (0.01) is the feedback
start; 100 spheres (`scatter1` on the torus, seed 0, `pscale` random 0.1–2 by `attribrandomize1`, legacy `copy`
of a 0.1 prim sphere) are, one piece per iteration (`foreach_begin2`), converted to SDF (`vdbfrompolygons2`, 0.1,
using the torus VDB as reference) and subtracted (`vdbcombine1 sdfdifference`) from the running result
(`block_begin1` feedback) → `vdbsmooth1` → `convertvdb1` → `remesh1` (display; no `output0`). Produces a pitted,
eroded torus.

**Procedural? / interface.** No hand edits, but **no promoted parameters and no inputs** — the source (torus),
cutter count/size/seed and voxel sizes are internal. As a tool it needs input 0 (target), input 1 (cutters),
operation menu (union/difference/intersection), voxel size, smoothing. Per-piece feedback subtraction is slower than
one `vdbcombine` of the merged cutters (inferred: equivalent result for difference).

**Contract.** Consumes nothing. Emits a remeshed polygon surface; no attributes of note; no `s@name`.
