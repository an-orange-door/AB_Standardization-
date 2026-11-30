# Study (short): AB::CreateCircuitCurves::2.0 ("AB Circuit Curves")

Source `Sops/Curves/AB.CreateCircuitCurves.2.0.hda` (31 nodes). Network `networks/CreateCircuitCurves.md`; check
clean. Pass 2, group D.

**What it does.** Circuit-board trace curves: parallel tracks following an input curve (or a built-in 200-division
unit circle when the input is empty — `switch4 input = npoints("../INPUT_1/") == 0`, the same demo-fallback idiom
as ChainGenerator/PipeCreator), each cut to a random length and finished with a pad circle at its end, coloured
by a ramp. Motion-graphics/HUD use (category Curves).

**Construction.** Input → NURBS → `sweep1` (`sweep::2.0`) of a `line1` cross-section (`dist`, centred with
`origin = -dist*0.5` — B5) whose points become the parallel tracks (`NumOfCircuits` points, inferred from the line's
`points` parm) → `carve1` extracts the tracks → `attribrandomize1` prim `CarveLength` in `CarveMin..CarveMax` →
per-track for-each: `carve2 domainu2 = prim(CarveLength)` (B3 carve fraction as data) → arclength UVs → poly →
`polyframe1` → `grouprange1 EndPts` (last point) → `circle2` pad sized as a **ratio** of track spacing
(`ch("../line1/dist")/ch("../car…")`, truncated in the extract) → `copytopoints2` onto `EndPts` (`AdEndPointGeo`)
→ `attribvop1` `ColorRamp` along `uv` (`ColorOn`) → `groupdelete EndPts` → `output0`.

**Procedural?** Clean: every count and length is a parm or derived; the per-track random length is stored as an
attribute and consumed by `carve`. Seed of `attribrandomize1` not promoted (inferred default).

**Contract.** Consumes input 0 polyline (optional). Emits open polylines + pad polygons, point `Cd`, `uv`; no
`s@name`. Not nested.

**Idiom.** "Sweep a point-line profile, then carve out the rails" gives N parallel offset curves from one path (same
trick as WiresWithRings' bundle) — worth naming in the grammar.
