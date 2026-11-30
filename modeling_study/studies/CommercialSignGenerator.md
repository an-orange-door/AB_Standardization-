# Study: AB::CommercialSignGenerator::4.8

Source `Sops/Signs/AB.CommercialSignGenerator.4.8.hda`, **working-tree copy saved 2026-09-14 (uncommitted;
HEAD is the 2026-08-15 commit `67e52d8`)**. 1,300 nodes, the largest of the seven.
Description `networks/CommercialSignGenerator.md`; check `networks/CommercialSignGenerator.check.md`:
FAIL 50 (**live 2**), REVIEW 88 (live 37).

⚠ **The working-tree file was saved by a NON-COMMERCIAL Houdini session.** Its Contents section is in the
`HouNC` format (every stock DialogScript entry is named `NON_COMMERCIAL_FILE!!!`), `hotl -X` cannot expand
it ("ERROR?? 0 blocks"), and `hotl -B` prints *"WARNING: This library contains non-commercial assets"*. The
committed HEAD version is a normal commercial cpio Contents. Loading the working-tree file into a
commercial session would (to my knowledge of Houdini's NC rules — not tested here) taint that session or
the asset. The extractor now unpacks HouNC itself (`hdaparse.unpack_hounc`), so this study reads the
working-tree version. **Lead/release audit should know before anything commits this file.**

## 1. What it makes
Storefront signage, three modes by `CreateType`: **Sign** (side-mounted blade sign or pole-mounted sign,
`CommercialSignType`; four sign bodies by `SignShapeStyle`: Rectangle-with-Circle, Circle, Chevron,
Rectangular with top/bottom signs), **Neon Text** (font → neon tube), **Arrows**. Text via Font SOP
(`MainTextFont` default "Arial Bold", `SignMainText` "OPEN"), neon radius 0.02, pole height 6 m, pole size
0.25. It is a **lettering + casing** tool, not standard signage (memory: the SignLibrary rollout does not
apply).

## 2. Interface
Flat page with `label` headers per shape style, heavy `hidewhen` gating on `CreateType`/`SignShapeStyle`/
`CommercialSignType`; per-shape parms prefixed (`Sign001*`, `Sign002*`, `CH_*`, `Rec_*`) — the prefix is
the namespace. Many colour parms (face, casing, neon, graphic bands). Unreal material paths exposed as
string parms (`UE_MAT_Neon_02`). Typos survive in names (`NeonSegnents`, `CH_SignHeignt`,
`SignRoundCasinColor`, `CentruCutsOn`) — renaming would break scenes.

## 3. Order of construction
Root: `switch1` by `CreateType` over `CommercialSigns` / `CreateNeonText` / `Arrows` → per-mode colour →
`switch2` (hard 1) → `null1` → UV layout / quickshade / pack switches → `output0`. Shared parts are built
once at root as subnets with `*Out` nulls (`CreatePoles` → `PoleOut` + `PoleAttachPtOut`,
`CreateSideMount` → `SideMountOut`, `SignShapes` per style) and assembled in
`CommercialSigns/AssembleSidemountedSign` and `AssemblePoleMountedSigns`, each followed by Principled/Unreal
material subnets and a `MaterialStyle` switch.
Neon text: `font1` (polys, text/font from parms) → `labs::straight_skeleton_2D` (centre-lines of the
glyphs) → convert/resample → `polypath` → `connectivity` → **`polywire`** (radius `NeonRadius`, `div`
`NeonDiv`) → edge group by angle → `polybevel` (offset = the wire radius) → UV unwrap/layout → `name`
NeonText → materials.

## 4. Hard-surface technique
Casings by `polyextrude` of 2D outlines (67 polyextrudes) with inset (`Sign001CasingInset`) and casing
edge; `knife` (20) and `boolean::2.0` (6) for cut-outs (`CenterCutSize`); neon as **polywire of skeleton
curves**; `carve`/`resample` for curve trimming; `polybevel` with shape/size per part.

## 5. Procedural?
The live network is procedural except **two live FAILs**: `SignShapes/Rectangular/PointBev1` groupcreate
`basegroup "2 4 6"` (point numbers on a generated rectangle — fixed topology, so deterministic, but
breaks if the profile's point order changes) and the **live Labs** `straight_skeleton_2D` (unversioned type
name). The other **48 FAILs are all in dead branches**: `CommercialSigns/subnet1/SideMountedSigns`
(an unwired parking subnet: 5 Edit SOPs with stored `.gdelta`, hand-drawn `curve` SOPs with saved `.data`,
blasts of `82-115 134-201 390-485 534-725`, edge-list dissolves `p0-26`) and
`CreateSideMount/CreateSideBracket_02` (behind `switch1 input 0`: 6 `polysplit`, an Edit SOP, `polybridge`
on edge lists `p8-16-23-12`, bevels on long edge lists). These are **hand-modelled prototypes kept beside
the procedural replacement** (`CreateSideBracket_01` is live and clean) — consistent with Jordan's "99%"
rule: he models by hand to find the form, then rebuilds procedurally and parks the hand version.
Also dead: a COP2 `RoundGraphics` net with stored `.cop2` rasters (R8).

## 6. Output contract
`s@name` per part (e.g. `NeonText`), colour by Color SOPs for preview, `shop_materialpath` /
`unreal_material` by `MaterialStyle`, optional pack.

## 7. Idioms
**Mode switch at root (`CreateType`) over whole sub-assets** · **prefix-namespaced parms per variant** ·
**font → skeleton → polywire neon** · **bevel offset = wire radius** (`ch("../polywire2/radius")`) ·
**hand prototype parked in an unwired subnet / behind a constant switch**.

## 8. Weak spots
- Non-commercial working-tree save (above) — highest priority.
- Live Labs dependency (`straight_skeleton_2D`, unversioned).
- 462 of 1,300 nodes are off the geometry cook path (checker reachability; this count also includes
  material networks, which are referenced by path rather than wired, so it overstates true dead weight).
  The parked hand-modelled subnets are the bulk of the real dead weight and confuse audits.
- `CurveTypes` and `Parts/LightSign_001` identical to HighwaySign's — shared parts copied, not nested.
- Pole recipe duplicated (see `studies/PoleGenerator.md`). `CONTROL` null with `metal_ext_thickness` again.
