# Study: AB::BarbwireGenerator::2.0 ("Barbwire Generator")

Source `Sops/Modeling/AB.BarbwireGenerator.2.0.hda` (63 nodes, flat root of 61). Description
`networks/BarbwireGenerator.md`; check `networks/BarbwireGenerator.check.md` (6 FAIL, all live; 7 REVIEW).
Pass 2, group D. **Authorship:** the lead's author-stamp list names this as mostly another author's work; the
network style agrees (see 7). Do not fold its habits into Jordan's grammar.

## 1. What it makes
Concertina (coiled) barbed wire: a helix wire with a barb (twisted wire knot) copied on every point.
Defaults: 20 m long, 10 loops, 200 points, 1 m coil radius (`spiral2 radius 1 1`), wire section 0.03 m
(`xform3 scale 0.03` on a 2-lobe profile). Optional "Deformed" path bends the coil sideways.

## 2. Construction
- **Path:** `spiral2` (`labs::spiral::1.1`, height `BarbwireLength`, `loops`, `points`) → `transform4 rx 90` →
  `mountain2` (all noise parms promoted: `height`, `elementsize`, `elementscale`, `offset`, `basis`, `fractal`,
  `oct`, `lac`, `rough`) → `transform3 tz=-$CEZ` → `MainCurveOut`. Deformed: `line1` (length
  `bbox(MainCurveOut, D_ZSIZE)`, B1, 6 pts) with points 2 and 4 pushed by `DeformPoint01/02` → `pathdeform2`
  (taper/rotate ramps typed) → `switch1` by `PathShape` (C2).
- **Wire (A1):** profile = two circles side by side (`circle1` + `xform2` at `-radx*2`) scaled 0.03 → `sweep3`
  (`sweep::2.0`) along `CurveOut` → poly, normals 60, `uvunwrap1` into `uv1`, optional layout.
- **Barb:** a **hand-drawn** 25-point NURBS `curve1` → `xform8 scale 1.79` → `edit1` (point 10 moved, 1.8 kB
  gdelta) → legacy `sweep2` of a 0.02-scaled circle along it (the curve is also its own reference) → `edit2`
  (points `240-249` scaled to 0 at a pivot, 2.4 kB gdelta — inferred: pinching the end shut) → arclength UVs →
  `normal1`.
- **Assembly:** `polyframe1` on the path → piece for-each → `copytopoints1` barb on every point →
  `asign_instance_id` writes `i@id` and point `colorid` from the iteration → `partition1` `BW_barb_<colorid>`
  → `Barb_Color` ramp by `rand(colorid*seed)` → groups/attribs cleaned → name `Barbs`. Wire: `connectivity` →
  `partition2 BW_wire<class>` → flat `color` → name `Wire`. Merge → `XformAndCenter` (B6) → `material1`
  (`../mats/BW_barbwire`, packed-colour principled) → `polysoup1` → `pack1` (**bypassed**) → `output0`.

## 3. Placement, proportions, randomness
Barbs land on every path point (count = `points`); barb size and wire gauge are absolute typed scales
(0.03, 0.02, 1.79) that do not follow coil radius (fixed 1). Shape noise is fully exposed (`mountain2`), with
`offset` as its effective seed; colour randomness keyed on loop iteration with `seed_Barb_Color`.

## 4. Procedural? (checker judged)
- **H1 `edit1`, `edit2` — real, live.** The barb is a hand-drawn curve plus two baked Edit SOPs. Acceptable as a
  *stamp* (one barb shape reused everywhere), but it is exactly the hand modelling Jordan's rule designs out;
  it should be a parm-built twist (two helices) or a library part.
- **H3 `edit2 group "240-249"` — real**: tied to the sweep's point count; changing `circle1 divs` breaks it.
- **H5 `labs::spiral::1.1` — real release blocker** (Labs dependency; a VEX helix replaces it in a few lines).
- R2 `curve1`, R1 `xform3/4/8` scales — real (typed sizes). R7 `transform1/2 group 2/4` on a 6-point `line1` —
  acceptable (fixed topology).
- `pack1` bypassed → output is unpacked polysoup despite the pack node.

## 5. Interface
22 parms flat: `PathShape`, `UVLayoutOn`, `BarbwireLength` (range 0–10 but default 20), `loops` (range 0–1,
default 10), `points`, `DeformPoint01/02`, a Noise block (label + 10 mountain parms with stock names
`lac`/`oct`/`rough`), `Barb_Color` ramp + `seed_Barb_Color`, wire `color`. Missing: coil radius, wire gauge,
barb size/spacing.

## 6. Cross-tool contract
- **Consumes:** nothing (no input read).
- **Nested:** `labs::spiral::1.1` only.
- **Emits:** prim `s@name` `Barbs` and `Wire`; point `Cd`; vertex `uv` and `uv1`; material via `shop_materialpath`
  to the internal `/mats/BW_barbwire`; polysoups; all groups deleted; `colorid tangentu class id` deleted.
  No MaterialStyle switch (differs from library E contract).

## 7. Style notes (other author) and lessons
Style markers that differ from Jordan's grammar: `labs::` dependency, Edit SOPs on hand-drawn curves,
float32-printed constants (`0.0299999993`), `updatenmls` overrides on every xform, `partition` with `BW_` rule
strings, typo'd node names (`asign_instance_id`), a `VHDA` section, no `*Out`-per-part subnets.
Lessons that still carry over: path via measured `bbox()` (B1) and `colorid`-per-instance ramp colouring; and a
reminder that a stamped hand-made part should at least be isolated and named as such (C5) so it can be replaced.
