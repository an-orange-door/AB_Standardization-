# Study (short): AB::NoisyGrid::1.0 ("AB Noisy Grid")

Source `Sops/Modeling/AB.NoisyGrid.1.0.hda` (38 nodes). Network `networks/NoisyGrid.md`; check clean. Pass 2,
group D.

**What it does.** A ground patch: a square grid (`size`, `rows`/`cols` 200) displaced by noise whose amplitude falls
to zero at the border, grounded at `-$YMIN` and centred. Built for terrain under props (inferred).

**Construction.** `main_grid` → UVs → **edge-falloff mask** (same idiom as RockClumps): all points black, an interior
bounding group `floor_int` (size = grid size minus one row minus 0.1, typed `.1`) red, `attribblur1` (`iterations`,
`stepsize`) → `noise_mult` from `Cd` → `CreateNoise` VOP: aanoise (`freq`, `offset`, `rough`, `maxoctave`,
`noisetype`) × `noise_mult` × `amp_mult`, optional `abs` (`use_abs`) and `fit` (`old_min..new_max`, `use_fit`)
switched inside the VOP by constants bound to the toggles → displace → `normal1` (`type`, `cuspangle`) →
`transform1` "Center World YMIN" → `output0`.

**Procedural? / dead branch.** No hand edits. **`ground` group and `unity_material` (`ground_mat` from `mat_path`,
default `../Materials/ground.mat`) hang off `transform1` but `output0` is wired to `transform1`, so neither reaches
the output** — `mat_path` is a dead parm and the output has no group or material attribute. `edge_fall_off` is a
toggle on the interface but the mask nodes run unconditionally (grep: `edge_fall_off` appears only in the DialogScript and in two `hidewhen`/`disablewhen` clauses — a dead toggle).

**Interface.** 22 parms flat, snake_case, good `hidewhen` gating (F). `size` second component defaults to
`ch("sizex")` (square by default).

**Contract.** Consumes nothing. Emits a displaced grid with `uv` and normals; `Cd` and `noise_mult` deleted; no
`s@name`.
