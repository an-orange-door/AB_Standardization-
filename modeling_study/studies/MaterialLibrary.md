# Study: AB::MaterialLibrary::1.0 (pipeline utility — campaign-built, 2026-08)

Source `Sops/Utilities/AB.MaterialLibrary.1.0.hda` (4 nodes). Description `networks/MaterialLibrary.md`; check
`networks/MaterialLibrary.check.md` (1 FAIL — interface default). Pass 2, group D. **Campaign-built** (August
2026, with an assistant); records the target contract, not Jordan's modeling habits.

## 1. What it does
Two jobs: (a) a **Build Shaders** button creates one Principled shader per bound zone inside the asset's own
`Shaders` matnet from the CC0 (PolyHaven-derived) texture set; (b) the cook assigns
`shop_materialpath` per prim from `s@ab_zone` to those internal shaders. A Houdini-side preview of the zone
materials.

## 2. Construction
- `Shaders` (matnet inside the HDA) — populated by the `build` button callback (Python in the DialogScript):
  reads `bindings_file`, optional `rebuild` wipes children, for each zone with a `material` value builds
  `AB_<zone>` (non `[A-Za-z0-9_]` → `_`), finds `<texture_root>/<material>/Images/<material>_BaseColor_4k.png`,
  `_Rough_4k.png`, `_nor_gl_4k.png` or `_NormalDX_4k.png`, sets textures on `principledshader::2.0`, comments the
  node with zone/material/source/licence, `layoutChildren()`, status-bar summary.
- `AssignMaterials` (Python SOP, input `(0)`) → `OUT`: maps each prim's `ab_zone` to `AB_<zone>` with two bulk
  array calls (`primStringAttribValues` / `setPrimStringAttribValues`), warns on missing shaders or missing
  `ab_zone` ("Run AB::MaterialBinding upstream").

## 3. Placement / proportions / randomness
Not applicable. Deterministic.

## 4. Procedural? / fragility
- **H6 `texture_root` default `U:/Textures/PolyHaven_Derived` — real**: an absolute site path as a default; should
  be `$AB_TEX`/`$AB_TEXTURES` (the help text already suggests it).
- The callback uses `matnet.layoutChildren()` — auto-layout inside the asset (Jordan's network convention says
  never auto-layout; acceptable for generated shader nodes, but noted).
- Shaders are built by a button, so the HDA's cook depends on a prior manual click — state is stored in the
  hip/HDA instance rather than derived at cook time (a "button-built state" pattern; inferred to be deliberate
  because shader creation cannot happen in a SOP cook).
- Parms live in a folder called **"Spare"** beside a "Standard" folder holding `label1..4` subnet input labels —
  the fingerprint of an HDA made from a subnet with spare parms (memory: `createDigitalAsset` does not promote
  the interface). Same in EngineAttributes and ExportPack.

## 5. Interface
`bindings_file`, `texture_root`, `zone_attrib` (`ab_zone`), `rebuild`, `build` button; plus the four stock
`label1..4` strings. snake_case.

## 6. Cross-tool contract
- **Consumes:** prim `s@ab_zone` (from MaterialBinding); bindings JSON key **`material`** per zone (the PolyHaven
  material id). Note the asymmetry: MaterialBinding reads backend keys `houdini/unreal/usd` from the same
  entries; MaterialLibrary reads `material`.
- **Emits:** prim `s@shop_materialpath` = absolute path of an `AB_<zone>` shader inside this HDA instance (path
  depends on where the node sits — inferred to break if the geometry is cached and the node moved).

## 7. Lessons
1. Bulk attribute writes (`setPrimStringAttribValues`) instead of per-prim Python loops — documented in the code
   with the measured reason.
2. Record source and licence on every generated material (CC0 policy is enforced by data, not by hand).
3. Put environment variables, not drive letters, in file-parm defaults.
