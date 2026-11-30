# Study: AB::AntennaGenerator::3.0 (file 1.0)

Source `Sops/BuildingProps/AB.AntennaGenerator.1.0.hda` — operator `AB::AntennaGenerator::3.0`, label "AB Antenna
Generator". 24 nodes, no nested HDAs. Description `networks/AntennaGenerator.md`; check
`networks/AntennaGenerator.check.md`: **FAIL 6 (all live)**, REVIEW 1.

## 1. What it makes
One rooftop antenna mast with a glowing tip (aircraft-warning-light style, inferred from group name
`AntenaeGlow`). Single part subnet `RoofAntenna_01` → `RoofAntennaOut_01` null (C1, the `_01` suffix suggests
more variants were planned; only one exists). Dimensions are typed: base `tube1` radius 0.5 × radscale 0.5 =
0.25 m, height 4 m, 12 columns, open (`cap off`); successive edge-ring extrusions add 0.5 m, 2 m, 0.5 m, 1 m
and a 0.4 m glow band → total ≈ 8.4 m (inferred by summing `dist`/`translate y`; not cooked).

## 2. Interface
Same 7-parm boilerplate as AirConCondeser: `MaterialStyle` (Principled/Unreal/Unity), `PropTypeToolMode`,
`ToolModeOn`, `uv_layout_on`, `light_map_uvs`, `vis_uvs`, `use_color`. Only `vis_uvs` (`/vis_uv`) and
`use_color` (`/switch3`) are read. **Five dead parms**; no height/radius/segment parms.

## 3. Order of construction
`tube1` (open) → `transform1 ty -$YMIN` (B6) → `polyextrude1` (top ring, dist 0.5, inset 0.2, scale 0.5 —
taper) → `polyextrude2` (translate y 2) → `polyextrude3` (y 0.5, scale 0.5/1/0.5 — second taper) →
`polyextrude4` (y 1) → `polyextrude5` (dist 0.4, side group `AntenaeGlow`) → `polyfill1` (closes the top ring,
`patch` group) → split: `delete1` (remove glow+patch → `RoofAntennaMetal` group) and `delete2` (keep
glow+patch → `groupdelete1 *` → `RoofAntennaGlow` group) → `merge1` → `uvunwrap1` → `normal1` (vertex, cusp 33).
This is **box-modelling by successive extrudes of an edge ring** — not in v001's construction patterns
(contrast A1/A2: Jordan's later tools would sweep a profile or skin a section stack).

## 4. Hard-surface technique
Edge-ring extrude with `xformfront` translate/scale per step to taper the mast; polyfill cap; zone split by
the extrude's own side group (good idiom: **let the generating node name the zone's faces**). No bevel; UVs
by `uvunwrap` only; vertex normals cusp 33 (D3).

## 5. How it stays procedural
- **H3 ×6 (`polyextrude1..5`, `polyfill1` group strings like `p25-24 p26-25 …`) — real problem.** These are
  viewport edge selections of the top boundary ring after each extrude. They hold only because topology is
  frozen (12 cols, fixed order). Changing `tube1 cols` would select the wrong edges. Procedural fix:
  `groupcreate` unshared/boundary edges filtered by `@P.y` max (or the extrude's `outputfront` group), or
  rebuild as a section stack + skin (A2) / profile sweep.
- R7 `polyfill1 groups = 0` — consequence of the same hand selection; same verdict.
No typed transforms flagged; every dimension is an absolute literal (0.5, 2, 0.5, 1, 0.4) — R-class in spirit.

## 6. Output contract
No `s@name`. Emits **primitive groups** `RoofAntennaMetal` and `RoofAntennaGlow` (named by opname, C4) — the
only material handle. `AntenaeGlow` (misspelt) and `patch` groups survive on the metal side as empty groups
(inferred: `delete1` removes the prims, not the groups). UVs present (`uvunwrap1`), vertex normals.

## 7. Idioms
**Zone group from the extrude's side-group output** · **opname-named zone groups** · `ty=-$YMIN` ground ·
split → group → merge to tag zones.

## 8. Weak spots
- 6 live H3 FAILs — the clearest hand-selection case in group A.
- Fixed dimensions; dead boilerplate parms; MaterialStyle not wired; no `s@name`.

## 9. Cross-tool contract
(a) Nested HDAs: none. (b) Consumes: own groups `AntenaeGlow`, `patch`. (c) Emits: groups
`RoofAntennaMetal`, `RoofAntennaGlow`; no `s@name`, no attach points. A consumer wanting the light zone must
read the group, not `@name` (inconsistent with E).

## 10. Lessons for a new tool in Jordan's style
- Never select extrude rings in the viewport; take the previous extrude's front group or a bbox/normal group.
- A tapered mast is a section stack (A2): circles at parm-driven heights and radii, then `skin`.
- Convert `RoofAntennaGlow`/`Metal` groups into `s@name` zones (e.g. `AntennaMetal`, `LightEmissive`) — check
  the zone standard before choosing names.
