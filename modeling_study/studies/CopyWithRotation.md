# Study (short): AB::CopyWithRotation::1.0

Source `Sops/CopyTools/AB.CopyWithRotation.1.0.hda` (25 nodes). Network `networks/CopyWithRotation.md`; check clean.
Pass 2, group D. **Authorship:** listed by the lead as mostly another author's; the network reads as a teaching
example (node comment: "Create orient attribute to orient copies. Quaternions give you rotates and artists like
rotate in degrees…").

**What it does.** Copies a thin `tube2` (prim tube, radius 0.04) onto points carrying an `orient` built from Euler
degrees plus a random offset. Built-in test sources (`grid2` → `scatter2` 1000 pts, `sphere2`, a
`testgeometry_pighead`) selected by `switch2` with **`input = 2` typed** (sphere); input `0` would take a dot from
`grid2`, not the HDA input — so the asset ignores its own input (inferred from `(__dot4) ← grid2`).

**Construction.** `rotate_in_degrees` (attribvop): `random` keyed by point number via `addconst` offsets
(1.001/100.001/10000.001 per axis) × `random_amount` (90 90 90) + `rotate` (`1 0.6 0`), `degtorad` →
`eulertoquat` → bind `orient` → legacy `copytopoints`.

**Procedural? / interface.** No hand edits, but **no promoted parameters at all**: `rotate`, `random_amount` and the
source switch live on internal nodes. To be usable it needs: input 0 wired to the points, `Rotate` (vector,
degrees), `RandomAmount`, `Seed`, and a template input for the copied geometry.

**Contract.** Consumes nothing (by the switch). Emits copied tubes with point `orient` transferred; no `s@name`.

**Style note.** Tutorial demo; not grammar material. The reusable idea — artist-facing Euler degrees converted to
`orient` once — is already standard practice.
