# Study: AB::PlantOnsFuturistic::2.0 (a baked model library — content, not a generator)

Source `Sops/PlantOns/AB.PlantOnsFuturistic.2.0.hda`, 138 nodes (27 subnets, 24 `file` + 24 `stash` pairs).
Description `networks/PlantOnsFuturistic.md` (6.3 MB, almost all stash payload); check
`networks/PlantOnsFuturistic.check.md`: FAIL 74 (H2 47, H5 3, H6 24), INFO 24. Pass 2, group C.
Per the lead's brief, the locked/stashed geometry is **deliberate content** and is judged as such below.

## 1. What it makes
A picker over a library of hand-modelled futuristic "plant-on" kitbash pieces (facade ornaments): one
`Architectural/ArchitecturalParts_001` sheet, four `ArchitecuralSkin_00N` (sic), one `ArchitecturalRoofs`
piece, and eighteen `Vertical/FUT_VerticalPlantsOns_0001..0018`. The stash header decodes to `artist
jorda`, `Houdini 19.5.368`, `date 2023-09-01 12:55:14` — Jordan's own models, stashed in one session.

## 2. Interface
`PlantOnType` (Architectural / Vertical / Side Mounted / Round), `ViewAndAlign` toggle, `PlantOnSwitch`
(1–18, hidden when `ViewAndAlign` is on). **Menu entries that do nothing:** root `switch1` has two inputs,
so "Side Mounted" and "Round" clamp to Vertical (inference from Switch semantics).
`Architectural/switch1 input = 0` is a typed constant — Skins and Roofs are unreachable, and
`PlantOnSwitch` does not apply to the Architectural type.

## 3. Order of construction
Each library item is a subnet: `file` (path on `Z:/BGEO/...`, `index = $FF-ch("f1")`, itself locked with
`.data`) → `stash` (the payload) → [Architectural: `attribdelete id`; Skins: `normal` cusp 33; Vertical:
`transform20` with `s = ch("sy")  1/$SIZEY  ch("sy")` = **normalise every piece to 1 m tall, uniform
scale**] → `output0`. Vertical: `switchGeoChoice` (`input = PlantOnSwitch - 1`) picks one;
`merge1` of all 18 → `labs::align_and_distribute` (offset 0.3) gives a contact-sheet view behind
`switch_ViewAndAlign`. Architectural parts/skins have the same align-and-distribute view switch.

## 4. Technique
None procedural: the pieces are modelled elsewhere and frozen. The only modelling rule in the tool is the
**unit-height normalisation** (`1/$SIZEY`) so consumers can scale a piece into a slot — an A3-style
"normalise" step applied to library content (candidate pattern "normalise library pieces to unit size").

## 5. Findings judged as content
- **H2 x47 (stash + locked `file` data)** — content by design; acceptable. Note that each piece is stored
  **twice** (locked `file1.data` and the `stash` payload), doubling HDA size for no gain.
- **H6 x24 `Z:/BGEO/Urban/...` and `Z:/BGEO/KitBashing/...`** — **inert at cook**: the `file` nodes only
  feed a `stash`, which outputs its stored geometry, and the file nodes are locked too. They matter only if
  someone re-stashes; still a portability smell (`Z:` is not an AB variable).
- **H5 x3 `labs::align_and_distribute`** — real release blocker but only on the preview path
  (`ViewAndAlign`); replace with a stock layout (inference: a for-each with `bbox` offsets would do).
- `index = $FF-ch("f1")` on every file node is the File SOP's stock expression — not a finding.

## 6. Output contract
Whatever the stashed geometry carries (not decoded beyond headers). The tool adds no `s@name`, no groups,
no material, no pivot/attach convention beyond unit height and the piece's own origin. Not packed.

## 7. Idioms
**Library-as-subnets + Switch by index** · **contact-sheet preview toggle** · **normalise piece to unit
height** · **stash for frozen content**.

## 8. Weak spots
Two dead menu types; unreachable Skins/Roofs; double storage; no zone names, so these pieces cannot take
`MaterialStyle` or the zone standard; consumers (ArchitecturalPlantOns, buildings) have no attach-point
data to snap them.

## 9. Cross-tool contract
(a) Nests `labs::align_and_distribute` x3 (preview only). (b) Consumes nothing. (c) Emits one stashed
piece at unit height (Vertical) or native size (Architectural parts sheet). Which building tools nest it
was not determined in this pass (none of the 20 group-C tools nests it — nested-type lists checked).

## 10. Lessons for a model-library HDA in Jordan's style
- Store each piece once (stash or embedded `.bgeo.sc` section), never also as a locked File SOP.
- Stamp `s@name` zones and an attach frame (point with `N`/`up` at the mounting face) on every piece at
  library-build time, so placers can use B4 attach points.
- Expose all stored categories through the switch; drop menu entries that have no branch.
- Keep the unit-height normalisation and record the native size as a detail attribute.
