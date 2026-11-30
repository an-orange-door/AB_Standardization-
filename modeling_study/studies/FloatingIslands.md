# Study: AB::FloatingIslands::1.0

Source `Sops/Natural/AB.FloatingIslands.1.0.hda` (171 nodes, root 30). Description
`networks/FloatingIslands.md`; check `networks/FloatingIslands.check.md` (1 FAIL — interface default). Pass 2,
group D.

## 1. What it makes
A fantasy floating rock island (inverted-cone mass of fused blobs) with optional grass blades on its upward
faces; High Res and Low Res versions and disk caching. Built with a staged UI: `view_mode` Construct/Final, and
in Construct a `view_style` strip (Initial, High Res, Low Res, grass density visualisation). The default output
path `D:/projects/014_MS_dragon_drive/...` shows it came out of a client project (inference from the path).

## 2. Construction
- **Initial layout (candidate pattern "blob cloud in a box → VDB"):** `box4` (`size`, `t` parms) →
  `vdbfrompolygons4` fog → `scatter4` (`densityscale`, seed 0) → `attribrandomize1 pscale` in `sz_range`
  (seed 4181 typed) → `attribvop1` multiplies `pscale` by `pscale_mult_ramp` over the box's projected `uv`
  (so blobs shrink toward the tip) → `copytopoints4` of `inputGeo` (a unit box, optional subdivide — constant
  switch 0) → `INITIAL_SHAPE_OUT`.
- **High Res** `create_HR`: `vdbfrompolygons5` (`voxelsize`) → `convertvdb3` (fuses the blob cloud) →
  `subdivide5` (`iterations2`) → three ramp-weighted noise VOPs, each driven by its own `uv` ramp:
  `init_noise` (aanoise × `noise_ramp`), `2nd_noise` (mix of two aanoise, bias 0.407 typed), optional
  `noise_varonoi` (pworley + voronoise mix, `geo_noise_switch`) → `normal6` → `HR_MASTER_OUT`.
- **Low Res** `create_lr`: optional legacy `remesh3` (`remesh_on`) → `polyreduce1` (`percentage`) → `uvunwrap1` →
  optional `uvlayout2` → `normal4` (`cuspangle`) → `FL_01_LR_OUT`.
- **Grass** `create_grass` (on the LR mesh): density from a `densityRamp` over `uv`, or groups by normal
  direction (`grass_grps` with `dir`/`angle`; `y_parts` reads `../grass_grps/dir*`) chosen by `parm2`
  "Density Type" → `density` = `$CR` → `scatter1` (`npts`, density attrib, seed 0) → `copytopoints1` of a
  `dist`-long NURBS `line1` → arclength UVs → `attribvop5` (flow-noise bend by `noise_ramp3`, `width` from
  `width_ramp` fitted to `destmin/destmax`, colour from `color_ramp` or random) → `polywire1 radius = $WIDTH`.
- **Output:** `switch10` by `view_mode` between the Construct viewer (`switch3`) and `FINAL` (= `switch8`
  **constant 1 → LR** plus grass when `add_grass`) → `OUT` (display flag; no `output0`). A `geo_outs` ropnet
  holds three Geometry ROPs (`hr_out`, `lr_out`, `lr_grass`) triggered by `execute`, `execute2`, `execute3`.

## 3. Placement, proportions, randomness
Shape is driven by the initial box and ramps over its projected `uv` (taper from top to tip); all ramps are
promoted. Seeds: scatter seeds typed 0, pscale seed 4181 typed — only noise `offset*` parms act as user seeds.
`size`/`t` defaults (`1.21459 5.2051 1.02791`, `0.107293 2.10255 0.0139558`) carry viewport precision — values
dragged by hand and saved as defaults (inference).

## 4. Procedural? (checker judged)
- **H6 `sopoutput2` default `D:/projects/014_MS_dragon_drive/.../fl_island_HR.bgeo.sc` — real**: absolute client
  path, and it is the **LR** output pointing at a file named `HR` (would overwrite the HR cache).
- `switch8 input = 1` (Final is always Low Res; there is no HR-final option); `inputGeo/switch2 input = 0`.
- Grass `scatter1 seed 0`, `relaxiterations 1` typed.
- No Edit SOPs or literal component groups.

## 5. Interface
~60 parms in folders (Initial Layout, High Res Options › Primary/Secondary/Varonoi Noise, Low Res Options,
Plants › Grass › Ramps, Output), with buttonstrips and `hidewhen` staging — the most elaborate UI in this group.
Hygiene: typos ("Inital", "Primarey", "Varonoi"), anonymous names (`parm2`, `parm3`, `freq4..6`, `destmin`),
`add_plants` button has no visible callback target. `parm3` "Random Color" is consumed in the colour VOP switch
(inferred from `attribvop5/switch1`).

## 6. Cross-tool contract
- **Consumes:** nothing.
- **Emits:** polygon island (vertex `N`, `uv`) + optional polywire grass (point `Cd`, `width` deleted with
  `density` by `attribdelete1`). **No `s@name`, no material.** Files via the internal ROPs.

## 7. Lessons for building a new tool in Jordan's style
1. Silhouette from a scattered blob cloud whose sizes follow a ramp over a reference box — art-directable with
   three parms, organic after VDB fusing.
2. Ramps over normalised `uv` as the universal "where" control (taper, noise amplitude, grass density).
3. Staged viewer (`view_mode`/`view_style`) is helpful; but Final should offer HR and LR, and file defaults must
   use `$JOB`/`$HIP`.
