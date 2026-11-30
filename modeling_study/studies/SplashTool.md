# Study (short): AB::SplashTool::1.0 ("AB Splash Tool") — VFX

Source `Sops/VFX/AB.SplashTool.1.0.hda` (49 nodes). Network `networks/SplashTool.md`; check clean (one INFO
object-merge note only). Pass 2, group D. **Authorship:** listed by the lead as mostly another author's; the DOP layout is
the stock FLIP shelf pattern (`flipobject1`, `flipsolver1`, `gassurfacetension1`, a `fill_holes` SOP solver with
`stamps("..", "DOPNET", ...)` paths) — inference from structure.

**What it does.** A FLIP splash: a 0.5 sphere at `ty 1` (`sphere1`, fluid source) falls with gravity `-5` onto a
noised collider sphere (`sphere2` at `ty 2.3338…` — viewport-precision value — `mountain1` height 0.494) →
`dopnet1` (FLIP with surface tension, `fill_holes` point-cloud VOP, static collider) → `relax1` → bounding
`group2` deletes points inside a region → `particlefluidsurface2` (voxel 0.5, `particlesep` from the FLIP object)
→ `output0`. Promoted: `particlesep`, `radiusscale`, `gridscale`, `initvel`, `velocity` (0 10 5),
`minimumsubsteps`, `substeps` — the FLIP object/solver parms one-to-one.

**Procedural?** No hand edits. Simulation → frame-dependent. Typed: source/collider positions and sizes, gravity
−5 (not −9.81), mesh voxel size 0.5. No inputs: the tool cannot splash user geometry.

**Contract.** Consumes nothing (both spheres internal). Emits a polygon fluid surface per frame; no `s@name`.

**Style note.** Shelf-generated simulation scaffolding wrapped as an HDA; not modeling-grammar material.
