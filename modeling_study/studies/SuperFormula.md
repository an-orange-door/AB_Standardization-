# Study (short): AB::SuperFormula::1.0 ("AB Super Formula")

Source `Sops/Modeling/AB.SuperFormula.1.0.hda` (3 nodes). Network `networks/SuperFormula.md`; check clean. Pass 2,
group D.

**What it does.** A single Detail wrangle (`attribwrangle1`, fed by an unwired `super_form` null) that writes Gielis
superformula points: 50 nested rings (`o` from 0 to 0.5 step 0.01, `a += o`, `b += o + 0.1`) of 10 000 points each
(`segments` typed), polar → cartesian in XY, `m = 3` typed, `n1/n2/n3` from the three parms. Self-contained VEX;
**points only** — no polygons are created (`addpoint` only), so the output is a 500 000-point cloud.

**Procedural?** Clean and fully parametric in its exponents, but `m` (symmetry, the most expressive superformula
term), `a`, `b`, `segments` and the ring loop are typed in the code. Note `phi` keeps accumulating across rings
(never reset), which works because `cos/sin` are periodic (inferred harmless).

**Interface.** `n1` (1), `n2` (10), `n3` (10); ranges 0–1 though defaults are 10. Missing: `m`, ring count,
resolution, `a`/`b`, an option to output connected curves.

**Contract.** Consumes nothing. Emits points (`P` only). No `s@name`. Not nested.

**Lesson.** A one-wrangle generator is fine for maths shapes; expose every coefficient and emit primitives
(`addprim` polyline per ring) so downstream sweeps/extrudes can use it.
