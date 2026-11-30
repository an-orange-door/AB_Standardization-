# Study (short): AB::RadialPointSort::1.0 ("Radial Point Sort")

Source `Sops/Utilities/AB.RadialPointSort.1.0.hda` (13 nodes). Network `networks/RadialPointSort.md`; check clean.
Pass 2, group D.

**What it does.** Reorders the points of input 0 by angle around their centroid: `fuse1` ← `(0)` →
`extractcentroid1` (pieces, centre of mass) → `attribvop1` computes `P − centroid` and `atan(y, x)` into
`f@radial_sort` (the `atan` VOP's inputs are wired from the offset vector's components — which two axes is not
readable from the extract) → `sort1` by attribute → display. Useful before building polygons or curves from
unordered rings of points (e.g. a footprint from scattered corners — inferred use).

**Procedural?** Clean, fully derived (no typed values besides fuse defaults).

**Interface.** **No promoted parameters**: plane/axis choice, direction (CW/CCW), start angle and the fuse distance
are internal. A `Plane` menu and `Reverse` toggle would make it a usable utility.

**Contract.** Consumes points (any; one centroid per piece). Emits the same points re-ordered, with point
`f@radial_sort` (angle in radians). No `s@name`. Not nested in the extracted set.
