# Study: AB::MaterialBinding::1.0 (pipeline utility — campaign-built, 2026-08)

Source `Sops/Utilities/AB.MaterialBinding.1.0.hda` (3 nodes). Description `networks/MaterialBinding.md`; check
`networks/MaterialBinding.check.md` (clean). Pass 2, group D. **Campaign-built** with an assistant in the
August 2026 standardization campaign (memory `ab-utility-hdas-standardization`): it shows the target pipeline
contract, not Jordan's unaided modeling. Not a modeling tool; no geometry is created or moved.

## 1. What it does
Reads a free-form zone key (`s@name` by default) on input prims, resolves it against the governed vocabulary
JSON, and writes a **separate** governed zone attribute (`s@ab_zone`) plus a backend material target
(`s@ab_material`) from the bindings JSON. It never edits `s@name` (stated in the parm help and the code).

## 2. Construction
`ResolveBindings` (Python SOP, input `(0)`) → `OUT`. The Python, self-contained:
1. **Volume interlock:** if any prim is `Volume`/`VDB`, add an error and do nothing (on a VDB, `s@name` is the
   field name).
2. Load `vocabulary_file` and `bindings_file` (paths expanded with `hou.text.expandString`; parse errors and
   missing files become node errors).
3. `ALIASES`, `IGNORE` (regexes), `CANON` from the vocabulary; `BINDINGS` from the bindings file.
4. Per prim: skip empty; skip names matching an ignore pattern (packing keys, e.g. `^piece\d+$`, `^\d`);
   **sanitise** `/`, `\`, space → `_`; fold aliases; write `ab_zone`; look up `BINDINGS[zone][BACKEND_KEY]` with
   `BACKEND_KEY` = `houdini` (backends 0 Vertex Color and 1 Principled), `unreal` (2), `usd` (3); write
   `ab_material` if found.
5. Report warnings (vocabulary size, skipped, sanitised, alias-folded) and an **error** for unbound zones when
   `strict_unbound` is on.

## 3. Placement / proportions / randomness
Not applicable (attribute processor). Deterministic.

## 4. Procedural? / fragility
No hand edits; no geometry change. Findings:
- **Config/code key mismatch (inferred from reading both, not cooked):** the shipped
  `config/material_bindings.json` (172 bindings) has entry keys `material, family, source, license, maps,
  shader_spec, fill, note` — **no `houdini`, `unreal` or `usd` key in any entry**. The code reads only those
  backend keys, so `ab_material` is never written, and with `strict_unbound` on (default) every zone whose
  entry lacks a `note` raises an error. MaterialLibrary reads the `material` key instead — the two utilities
  use different halves of the same file.
- Menu entry 0 "Vertex Color" behaves exactly like Principled here (both map to `houdini`); nothing writes `Cd`.
- Per-prim Python loop (`setAttribValue` per prim) — the slow form MaterialLibrary's comment warns about
  ("took minutes on a 30k-prim building").

## 5. Interface
Flat, 6 parms with help text (the best-documented interface in this group): `vocabulary_file`
(`$ASSETBASH/config/zone_vocabulary.json`), `bindings_file` (`$ASSETBASH/config/material_bindings.json`),
`backend` (vertexcolor/principled/unreal/usd, default unreal), `source_attrib` (`name`), `zone_attrib`
(`ab_zone`), `strict_unbound`. snake_case names (differs from PascalCase modeling tools). H6-clean (env vars).

## 6. Cross-tool contract
- **Consumes:** prim string attribute named by `source_attrib` (default **`s@name`**); refuses volumes. Upstream
  tools' raw names arrive as-is — e.g. ButtonPanels' `Kitchen/ButtonRim` becomes `Kitchen_ButtonRim`,
  WiresWithRings' lowercase `hose` passes unchanged (no case normalisation).
- **Emits:** prim `s@ab_zone` (canonical/sanitised zone), prim `s@ab_material` (backend target, `$VAR`-expanded).
  `s@name` untouched.
- **Downstream:** `AB::EngineAttributes` (reads `ab_material`), `AB::MaterialLibrary` (reads `ab_zone`).

## 7. Lessons for building a new tool in Jordan's style
1. Keep the free-form packing key (`s@name`) and the governed zone (`s@ab_zone`) separate — a clean contract.
2. Config lives in version-controlled JSON under `$ASSETBASH/config`; tools read it, never embed it.
3. Fail loudly (node error) on an unbound zone instead of shipping a placeholder string — the opposite of the
   older tools' `relative/path/to/shader/...` placeholders (PipeCreator).
4. Test the code against the real config file before shipping; a contract with mismatched keys is silent.
