# Study: AB::ZoneAudit::1.0 (pipeline utility — campaign-built, 2026-08)

Source `Sops/Utilities/AB.ZoneAudit.1.0.hda` (3 nodes). Description `networks/ZoneAudit.md`; check clean.
Pass 2, group D. **Campaign-built** (August 2026 with an assistant; memory: "ZoneAudit + MaterialBinding shipped").

## 1. What it does
A pass-through audit of `s@name` zones: counts prims per name (recursing into packed/embedded geometry), flags
empty names, non-canonical synonyms, state words in names, and non-PascalCase, and writes a text report to
detail attributes. Geometry is unchanged apart from the two detail attributes.

## 2. Construction
`AuditZones` (Python SOP) → `OUT`. Code: `collect()` walks prims and `getEmbeddedGeometry()` recursively,
counting `name`; a hard-coded `SYNONYMS` dict (12 entries, e.g. `RoofPlane→Roof`, `WindowsLit→WindowGlass`,
`GuardRail→Railing`); `STATE_SUFFIX = Lit, Unlit, On, Off`; PascalCase test = every `_`-separated segment starts
upper-case. Writes detail `s@zone_report` (table) and `i@zone_count`; warnings gated by four toggles read from
the parent HDA.

## 3. Placement / proportions / randomness
Not applicable.

## 4. Procedural? / fragility
- **Second source of truth:** the synonym map is embedded in Python, while MaterialBinding reads
  `config/zone_vocabulary.json` (194 canonical, 13 aliases). The two can drift; ZoneAudit does not use the
  JSON's `ignore_patterns` either, so packing keys like `piece0` are reported as not-PascalCase.
- Reads only `name` (not `ab_zone`), which is right for an audit of tool output.
- Path-style names pass the case test (`Kitchen/ButtonRim` has no `_`), though MaterialBinding will sanitise the
  `/` — the audit does not flag illegal characters (gap).
- Adds detail attributes without checking for existing ones (inferred: re-running on audited geometry relies on
  `addAttrib` tolerating an existing attribute).

## 5. Interface
Four toggles: `warn_empty`, `warn_synonym`, `warn_state`, `warn_case`, with help. No vocabulary-file parm.

## 6. Cross-tool contract
- **Consumes:** prim `s@name` on unpacked and packed input (embedded geometry walked).
- **Emits:** detail `s@zone_report`, `i@zone_count`; node warnings. Geometry otherwise untouched.

## 7. Lessons
1. Audit nodes that only warn are cheap insurance and can sit at the end of every tool during development.
2. Read the same governed JSON as the binding node (one vocabulary, many readers).
3. Add an illegal-character check (`/`, `\`, space) to match what MaterialBinding sanitises.
