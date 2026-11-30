# Study (short): AB::PointBlends::1.0 ("AB Point Blends") — motion graphics

Source `Sops/MotionGraphics/AB.PointBlends.1.0.hda` (60 nodes). Network `networks/PointBlends.md`; check 8 REVIEW
(all R9, all real). Pass 2, group D.

**What it does.** Morphs a point cloud between two shapes: two object merges → `vdbfrompolygons3/4` → `scatter1/2`
(same count) → blue/red `Cd` → `vopsop_blends` mixes `P` and `Cd` of input 1 into input 0 by `blend`, plus
`aanoise` (freq 0.7) scaled by `noise_m` → optional per-axis rotations (`vopsop_rotate_x/y/z`, Rodrigues rotate by
degrees) → `switch1` (**constant 1**) → `POINTS_OUT` (display flag; no `output0`).

**Procedural? — broken interface.** **The HDA has no promoted parameters**, yet eight parms read
`ch("../../…")`: `num_points`, `blend`, `noise_mult`, `rotsx/y/z`, `object_merge1_numobj`,
`object_merge2_numobj` (R9: "climbs above the asset root"). The network was evidently built as a subnet whose
parent held those spare parms and was then wrapped as an HDA without moving them (inference from the paths; same
`createDigitalAsset`-does-not-promote trap noted in memory). Inside any scene the values resolve against the
container of the asset or evaluate 0 — e.g. `scatter1 npts = 0`. Not usable as shipped.

**Contract.** Consumes nothing wired; the object merges' paths and counts are driven from above the asset (not
determinable offline). Emits points with `Cd`, `blend`, `noise_m`; no `s@name`.

**Fix.** Promote `NumPoints`, `Blend`, `NoiseMult`, `Rot` (vector), and replace the object merges with inputs 0/1;
re-point every `../../` to `../`.
