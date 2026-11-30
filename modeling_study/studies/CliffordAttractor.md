# Study (short): AB::CliffordAttractor::1.0 ("AB Clifford Attractor") — scatter

Source `Sops/Scatters/AB.CliffordAttractor.1.0.hda` (44 nodes). Network `networks/CliffordAttractor.md`; check clean.
Pass 2, group D. **Authorship:** listed by the lead as mostly another author's; the VOP `while`-loop implementation
of a textbook attractor reads as a tutorial build (inference).

**What it does.** Generates a 3D Clifford-style strange-attractor point cloud: `pointgenerate1` makes 5000 points
(typed), `clifford_attractor` (VOP SOP) iterates each point from the previous point's position inside a `while`
loop of `sin`/`cos` terms using `a..f` (six coefficients; parm `f` is **labelled "b"** — a label copy-paste error),
writing `P` and an `iterations` attribute. Self-contained; deterministic (no seed — the sequence is defined by the
coefficients).

**Procedural?** Clean. Typed: point count 5000; the loop's exit count is a constant inside the VOP (not promoted).

**Interface.** `a`, `b`, `c`, `d`, `e`, `f` (−3…3). Missing: point count, scale, iteration count.

**Contract.** Consumes nothing. Emits points with `P`, `iterations`; no `s@name`. Useful as a scatter source for
copy-to-points (category Scatters). Not nested.
