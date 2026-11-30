# Study: AB::ExportPack::1.0 (pipeline utility — campaign-built, 2026-08)

Source `Sops/Utilities/AB.ExportPack.1.0.hda` (6 nodes). Description `networks/ExportPack.md`; check clean.
Pass 2, group D. **Campaign-built** (August 2026 with an assistant).

## 1. What it does
Packs an asset for engine export at a chosen granularity and checks the packing contract (attributes carried,
instancing prototype sharing). Encodes the memory lesson "packed prims → Unreal ISM: sharing is by object
identity, not content" (`houdini-packed-primitives-instancing`).

## 2. Construction
`PackOutput` (`pack`: `packbyname = granularity > 0`, `nameattribute = name_attribute`, `packedfragments`,
`transfer_attributes`, `createpath off`) → `PromotePayload` (`attribpromote` point→prim, method first, names from
`payload_pattern`) → `SwitchPromote` → `CheckContract` (Python) → `OUT`.
`CheckContract`: error if `transfer_attributes` is empty; warning if packed prims carry no prim attributes;
in Per-Element mode, warning when packed prims reference more than one `geometryid` ("Unreal will emit N separate
meshes, not an ISM").

## 3. Placement / proportions / randomness
Not applicable.

## 4. Procedural? / fragility
- **`SwitchPromote input = 0` is typed** — the `promote_payload` toggle (default on) is not wired to it, so
  `PromotePayload` never runs; `promote_payload` and `payload_pattern` are dead parms. Real bug, not flagged by the
  checker (no rule for an unwired toggle beside a constant switch). Even if wired, it promotes *after* packing,
  when the per-instance point attributes are no longer on the packed prims' points (inferred ordering issue).
- "Per Material Zone" and "Per Element" both pack by the same `name_attribute` (default `name`), so "zone"
  granularity is by `s@name`, not by the governed `ab_zone`.
- "Spare"/"Standard label1..4" folder fingerprint.

## 5. Interface
`granularity` (whole / zone / element), `name_attribute` (disabled for whole), `transfer_attributes` (`*`, help:
"NEVER leave this empty"), `packed_fragments` (off for engines), `promote_payload`, `payload_pattern`
(`unreal_per_instance_custom_data* unreal_num_custom_floats`). Long, specific help text.

## 6. Cross-tool contract
- **Consumes:** prim string attribute `name_attribute` (default `s@name`); optional point payload attributes.
- **Emits:** packed geometry prims carrying the transferred prim attributes; no `path` intrinsic attribute
  (`createpath off`). Validates rather than fixes.

## 7. Lessons
1. Put the instancing contract into a check node with an explicit message — turns tribal knowledge into a red node.
2. Wire every toggle to its switch; a constant switch next to a promoted toggle is a silent dead parm (candidate
   checker rule: parm referenced by nothing while a same-purpose switch has a literal `input`).
