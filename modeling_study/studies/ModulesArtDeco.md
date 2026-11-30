# Study: AB::MModulesArtDeco::2.0 (file ModulesArtDeco 2.0) — one Art-Deco bay built on the Classical master

Source `Sops/Modules/AB.ModulesArtDeco.2.0.hda`; **operator `AB::MModulesArtDeco::2.0`** (double M — the file
name and type name disagree; a parent must use the misspelt type), label "AB Modules Art Deco". 488 nodes
(25 subnets). Description `networks/ModulesArtDeco.md`; check `networks/ModulesArtDeco.check.md`: FAIL 91
(H1 24, H2 5, H3 62), REVIEW 41 (R1 30, R7 9, R2 2), INFO 29; 46 findings in dead branches. Pass 3, group F.

## 1. What it is — the catalogue
Not a catalogue of interchangeable modules: it is **four "AD_BD" building variants**, of which one is
delivered, plus three unwired sketches.

| item | where | what (evidence) | procedural? |
|---|---|---|---|
| `GroundFloorModule`, `MidFloorModule`, `TopFloorModule` | root, unwired (`*_OUT` nulls lead nowhere) | `grid1` 10 × 6 at `t 5 3 0`, `grid2` 10 × 4 at `t 5 12 0`, `grid3` 10 × 10 at `t 5 25 0`, each cut by 6–13 typed `knife` origins | sketch, typed knives, dead |
| `ArtDeco/AD_BD_001` | `switch1` input 0 (live) | Classical master bay + Art-Deco dressing (stepped pilaster cap, medallion, window bays) | mixed |
| `ArtDeco/AD_BD_002..004` | `switch1` inputs 1–3 (dead, `input = 0`) | the same 29-node base without Art-Deco dressing + a 34-node `building_construct` | mixed, dead |

The source of every variant is a **baked file**: `base_construct/subnet3/file3` (and `subnet1/file3` in
002–004) → `$JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc`, locked (`file3.data`). That file is a
**Classical** master module carrying floor-tier groups `gf*`, `mf*`, `tf*` (ground / mid / top floor) and
`pilasters`, `pilasters_corner`, `tf_pilasters` (consumed by `delete1..13`). Widths: the bay is 10 m (inferred
from `transform1 t -10 0 0`, `transform12 t -5 0 0`, `building_construct/copy3 t 10 0 0`); mid floor 4 m
(`copy1 t 0 4 0`).

## 2. Construction (AD_BD_001)
- `base_construct`: master file → split by tier groups (`delete1/2/3` `tf*`/`mf*`/`gf*`) → per tier:
  - GF (`OUT_04`): `subnet4` hand-rebuilds the pilasters (`polybridge`, `dissolve` and `blast` on literal
    point/prim lists — H3) → `normal3` cusp 33.
  - MF (`OUT_05`): **stepped Art-Deco pilaster cap** = hand `curve1` (locked `curve1.data`, 22 stepped
    points from x 7.25 to 7.75) → `polyextrude1` dist −4, divs 16 (A3 profile → extrude); window bay from
    `mf_window_bay_create` (grids with typed sizes `0.875 × 1.95`, `1.75 × 0.75`, mirror, `copy1 t 2.25`)
    and `AD_PO_002_MR_OUT` — an **Art-Deco plant-on rebuilt inline** (name matches ArchitecturalPlantOns
    `AD_PO_001` series); lifted `transform6 t 0 6.5 0`.
  - TF (`OUT_06`): `curve2` profile → `revolve1` 360°/50 divs → `convert` → two knives = **lathed medallion
    half-disc** (A8); `object_merge2 ../WINDOW_COLUM_OUT` → `copy1` 3 × `t 0 4 0`; `blast6 1262-2066`.
  - corners: `wall_module_corner` = the bay rotated `r 0 -90 0` and moved `t -10.5 0 -10.5` (typed).
- `building_construct` (a demo assembler): GF + MF × 3 (`copy1 ncy 3 t 0 4 0`) + TF stacked by
  `bbox("../MF_OUT", D_YMAX)` (B2), × 5 bays (`copy3 t 10 0 0`), corners added, `mirror1 origin 25 0 0`,
  `transform5 -$CEX 0 -$ZMIN` → `mirror2 dir 0 0 1` → `transform6 -$CEX -$YMIN -$CEZ` — a 4-sided tower.

## 3. Selection and delivery
- No parameters. `ArtDeco/switch1 input = 0` (typed) → `ART_DECO_OUT` → root `output0`. One output.
- **T2, twice, decides what is delivered.** `AD_BD_001` has no Output node; its display flag is on
  `base_construct`, so it returns `base_construct`'s display node `WALL_MOD_OUT` (= `merge6` of the three
  tiers) — **a single three-tier bay**, not the assembled building (`building_construct/output0` is not
  reached). In 002–004 the display flag is on `building_construct`, so those variants would return whole
  buildings: the four switch entries are not the same kind of thing.
- Inside, `mf_window_bay_create` has no Output node and its display flag is on `uvunwrap1`, fed by
  `bound1` → `delete1 group 2 keep` — so the bay subnet returns **one face of a bounding box**, not the
  `mf_window_bay` group built beside it (inferred from flags; needs a cook to confirm).
- Not normalised: the bay sits in world space where the master put it (`curve1` at x ≈ 7.5, `-0.6` z),
  only the MF lift and `-$YMIN` on tiers. Not packed. No pivot convention.

## 4. Fragility
- H1/H3 (86): hand modelling inside `subnet4` and `mf_window_bay_create/subnet1` (`edit2..6`) — content
  kept as history (T14). H2: `curve1.data` (T9), four `file3.data` (the master, ×4 copies).
- T2 ×2 (above). T3-like: none missing by name (`AD_PO_002_MR_OUT` exists inside the bay subnet).
- Provenance: **`$JOB/bgeo/arch/clas/CL_basic_module_MASTER_001.bgeo.sc`** ×4 — not an AB variable; the
  checker does not flag `$JOB` (H6 only flags drive letters).
- R1 30: typed placement (`t -10.5 0 -10.5`, `t 0 6.5 0`, `p 5.5 10.5 -0.2`). REVIEW is real here: the
  bay only works at the master's native 10 m width.

## 5. Interface
Nothing promoted. A parent can only take what `output0` returns (the AD_BD_001 bay). To be usable: a menu
over the four variants (and the decision whether a variant is a bay or a building), a tier selector (GF /
MF / TF) or three outputs, and bay width as a parm driving the knives.

## 6. Output contract
- No `s@name` anywhere (no `name`/`attribcreate` node). Selection data are **groups** inherited from the
  master: `gf*`, `mf*`, `tf*`, `pilasters`, `pilasters_corner`, `tf_pilasters`, plus local
  `mf_window_center`, `tf_window_center`, `mf_window_bay`, `wall_module_corner` (C4 `opname`). These are
  piece/tier selectors, not shading zones. No UV on most parts (one `uvunwrap1`), vertex normals cusp 33.

## 7. Release view
Fix the type name (`MModulesArtDeco`), wire Output nodes so the delivered geometry is deliberate, decide
bay vs building, replace the `$JOB` master with one embedded stash (ModulesClassical loads a sibling file from
the same `$JOB/bgeo/arch/clas/` folder, `mf/CL_MF_001_base_master_v001`; no extracted network writes either), stamp `s@name` zones (`Pilaster`, `WallBase`, `Window`, `Ornament`) and keep tier groups as a separate
contract, delete the three unwired sketches.

## 8. Lessons
- Art-Deco here is a **dressing layer on the Classical master**: stepped caps, lathed medallions and
  plant-ons applied to the `gf/mf/tf` tiers. A style = master bay + ornament set is a good kit-bash split.
- Tier groups `gf*/mf*/tf*` are the real contract the building tools could use (same as ModuleAssembler).
- Delivery by display flag (T2) silently changes the product; every library subnet needs an Output node.

## 9. Cross-tool contract
(a) No nested HDAs. (b) Consumes the baked master's groups `gf*`, `mf*`, `tf*`, `pilasters*`,
`tf_pilasters`. (c) Emits one bay (inferred) with the groups in §6; no zones, no attributes beyond `N`.
(d) **Not nested by any building generator** — Grep of all `networks/*.md` for `MModulesArtDeco` /
`ModulesArtDeco` finds only this tool's own files.

## 10. Lessons for the fix
Store the Classical master once (stash) and let ArtDeco and Classical both read it; express Art-Deco as a set of ornaments
placed by tier groups and bbox, so the same dressing works on any bay width.
