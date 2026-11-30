# Study: AB::EngineAttributes::1.0 (pipeline utility — campaign-built, 2026-08)

Source `Sops/Utilities/AB.EngineAttributes.1.0.hda` (3 nodes). Description `networks/EngineAttributes.md`;
check clean. Pass 2, group D. **Campaign-built** (August 2026 with an assistant).

## 1. What it does
Translates the backend-neutral material/zone attributes into engine-specific attributes for one backend and
strips the other backends' attributes (memory `houdini-usd-export-contract`: `unreal_*` attributes leak into
USD).

## 2. Construction
`WriteEngineAttribs` (Python SOP) → `OUT`. Per `backend`:
- **Unreal (2):** `ab_material` → prim `unreal_material`; `name` → prim `unreal_output_name` (zone names become
  Unreal component names); `nanite` → prim `unreal_nanite_enabled = 1` on every prim; with `strip_foreign`,
  delete prim attribs starting `usd_` / `primvars:`.
- **USD (3):** delete prim attribs starting `unreal_` (warning lists them).
- **Vertex colour / Principled (0, 1):** delete both `unreal_*` and USD-prefixed prim attribs.
- Always: warn with the count of prims whose `ab_material` is empty.

## 3. Placement / proportions / randomness
Not applicable.

## 4. Procedural? / fragility
- Only **prim** attributes are created or stripped; point/vertex/detail `unreal_*` attributes survive (e.g.
  CrystalGenerator's point `unreal_nanite_*`, RockClumps' point `unreal_instance`) — inferred gap for USD export.
- Depends on `ab_material` from MaterialBinding, which the current config never fills (see MaterialBinding
  study) → `unreal_material` stays empty and the "no ab_material" warning fires on every prim (inferred).
- Per-prim Python loops (`setAttribValue`) — the slow form.
- `ensure()` ignores its `kind` argument for non-prim kinds (always prim) — harmless now.
- "Spare" + "Standard label1..4" folder fingerprint (made from a subnet).

## 5. Interface
`backend` (same 4-item menu as MaterialBinding), `material_attrib` (`ab_material`), `output_name_attrib`
(`name`), `nanite`, `strip_foreign`. snake_case, help text on each.

## 6. Cross-tool contract
- **Consumes:** prim `s@ab_material` (MaterialBinding), prim `s@name`.
- **Emits:** prim `s@unreal_material`, `s@unreal_output_name`, `i@unreal_nanite_enabled` (Unreal); removes
  `unreal_*` (USD) or both families (Houdini).
- **Contradiction with older tools:** the modeling tools' own `MaterialStyle` switch writes `unreal_material`
  directly (PipeCreator `unreal_material` placeholder, RockClumps project path); this utility overwrites only
  prims whose `ab_material` is non-empty.

## 7. Lessons
1. One switch per backend at the end of the chain, stripping the other backends — keeps engine attributes out
   of modeling tools.
2. Strip by class too (point/vertex/detail), not only prims.
