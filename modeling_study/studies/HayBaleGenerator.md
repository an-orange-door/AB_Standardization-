# Study: AB::HayBaleGenerator::1.0

Source `Sops/SetDressing/AB.HayBaleGenerator.1.0.hda`, 57 nodes (34 at root, 3 attribute VOPs, local
`mats` matnet). Description `networks/HayBaleGenerator.md`; check `networks/HayBaleGenerator.check.md`:
**FAIL 0, REVIEW 0** — the only clean tool in group C. Pass 2, group C.

## 1. What it makes
One rectangular (square) hay bale, 2 x 0.75 x 1 m (`box1 size 2 0.75 1`, typed — not a parm), rounded and
noise-displaced, with one metal strap band around its middle. Single part, no variants, no inputs read.

## 2. Interface
Eight parms, all surface look, none dimensional: `HayRamp` (colour ramp), noise `flow` 0.598, `freq`
1.3 x3, `offset` -1.5 x3, `rough` 0.045, `flowrate` 1, `advect` 0, and `color` "Metal Strap Color"
(0.2 grey). The noise parms are channel-referenced by `attribvop1` (`ch("../freq1")`, `ch("../offset1")`,
`ch("../rough")` ...), the ramp by `attribvop3` (`ch("../HayRamp")`, `HayRamp1pos` ...), strap colour by
`color2` (`ch("../colorr")`). No size, strap count, strap width or seed parms.

## 3. Order of construction
`box1` (poly, divrate 4) → `subdivide1` (OpenSubdiv CC, 4 iterations) → `group1` edge group by dihedral
88–91° (D1) → `color1` black / `color9` red on `group1` → `attribblur1` (Cd, 7 iterations) = **an
edge-proximity mask in Cd** → `uvtexture1` → `attribvop2` (Cd x ramp over uv) → `attribvop1` (P += flow
noise, amplitude input fed from Cd via `vectofloat1` — inference from port wiring: displacement weighted by
the edge mask) → `polybevel1` (`group1`, offset 0.48, round, 3 div).
Strap by **knife slicing**: `knife1` (below x = 0.03) and `knife4` (above x = -0.03 via
`-ch("../knife1/originx")`) isolate a 0.06 m central band → `polyextrude1` (dist 0.01) → `groupdelete2` →
`HayBaleStrap` group → `color2`. The bale body is the complement: `knife2`→`knife7` (x > 0.03) merged with
`knife6` (x < -0.03) → `groupdelete1` → `HayBale` group → `attribvop3` (Cd = `HayRamp`).
Finish: `merge1` → `uvunwrap1` → `uvlayout1` → `attribpromote1` (Cd point→vertex) → `attribcopy1`
(`uv` → `uv1`) → `normal1` (cusp 33) → `attribdelete1` (detail `*`) → `material1` by group → `null1` →
`output0`.

## 4. Hard-surface technique
- **Candidate new pattern "band by knife pair + extrude"**: a strap/collar/trim band is cut out of the body
  with two knives whose origins are linked by expression (one typed half-width, the other `-ch(...)`), then
  the band is extruded outward. Symmetric by construction; width is one number.
- **Candidate new pattern "edge mask by group → Cd → blur, reused as weight"**: the D1 angle group is turned
  into a soft mask that drives both colour and displacement.
- D1 bevel (`polybevel1` on `group1`) after subdivision; whether any 88–91° edges remain after 4 CC
  iterations is not verifiable offline (inference: few or none — the subdivide already rounds the box).

## 5. How it stays procedural
No hand edits, no index picks, no frozen geometry. Weakness is not hand editing but hard-coding: size, band
half-width `0.03`, extrude `0.01`, bevel `0.48` are typed absolutes; nothing scales with the box because the
box itself is not a parm (B7 violated by absence of a driving size).

## 6. Output contract
Groups **`HayBale`** and **`HayBaleStrap`** (named by `opname(".")`, C4) are the zone carriers — **no
`s@name`**. Materials only Principled: `material1` assigns `../mats/hay` and `../mats/metal` by group (no
`MaterialStyle`, no `unreal_material`). Vertex `Cd`, `uv` and `uv1` (a copy of `uv`, not a lightmap
layout), vertex normals cusp 33, detail attribs deleted. Not packed.

## 7. Idioms
**Group named after its node used as material zone** · **knife-pair band** · **angle group → Cd → blur
mask** · **noise displacement weighted by a mask** · **`uv` copied to `uv1`**.

## 8. Weak spots
- No `s@name`; zone identity lives only in groups, which the library standard does not use as API.
- `uv1` is a copy of `uv`, not a lightmap unwrap — misleading for Unreal (inference about intent).
- No size/strap-count parms; real bales come in two-string 0.36 x 0.46 x 0.9 m and large-square sizes
  (outside fact, not in the tool) — the typed 2 x 0.75 x 1 m matches neither (inference).

## 9. Cross-tool contract
(a) Nests no AB/AOD HDAs. (b) Consumes nothing (no inputs). (c) Emits groups `HayBale`, `HayBaleStrap`,
`shop_materialpath` `../mats/hay` / `../mats/metal` (paths inside the HDA — they resolve only inside it),
`Cd`, `uv`, `uv1`. Not nested by other group-C tools.

## 10. Lessons for a new tool in Jordan's style
- The knife-pair band is a clean, parm-light way to make straps, collars and trim — keep it, but drive the
  half-width as a ratio of the body size.
- Promote the box size to parms (and strap count via a for-loop of knife pairs) before calling it done.
- Stamp `s@name` (`HayBale`, `HayBaleStrap`) alongside the groups and add the `MaterialStyle` switch.
