# Procedural Roof — Build Plan v001

**Author:** roof-architect (agent) · **Date:** 2026-11-30 · **Status:** PLAN, for approval stage by stage. Nothing
has been built. Houdini was not run.
**Builds on (not redone here):** `roof_typology_and_math.md` (August 2026: four operators, `w = cot θ`, codes),
`footprint_plan.md` (classification layer, winding convention), `modeling_study/grammar/modeling_grammar_v002.md`
(how Jordan builds tools), the studies in `modeling_study/studies/`, and `vex/footprint_classify.vex` (the
classification code that already exists).
**Companion script:** `roof_reference_v001.py` (Python 3.11, standard library only). Every number in the
expected-values table (§7) is printed by it; `--json OUT.json` writes the file the Houdini gates read.

### Confidence marks (same discipline as August, one mark added)

| Mark | Meaning |
|---|---|
| **[read]** | Read this session from a named source: the live SideFX H22 docs, a network/study file, or code. |
| **[cited]** | Carried from `roof_typology_and_math.md`, where the primary source is listed. Not re-fetched. |
| **[derived]** | Follows from geometry and is checked by `roof_reference_v001.py`. Re-run it. |
| **[inferred]** | My reading of evidence; plausible, not proven. Each one names the gate that settles it. |
| **[unverified]** | Recalled or assumed. Must be checked before it drives geometry. |

---

## Summary

**Recommendation: four small tools, not one big one.** One of them is the shared classification layer that
footprints, roofs and the floor-plan work all need, so it is built once.

| Tool (proposed name) | Job | Ships at stage |
|---|---|---|
| `AB::OutlineClassify::1.0` | Any closed outline (with holes) → one polyline per edge + per-vertex angle/convexity + per-edge length/direction/outward normal/role. Conventions copied from `footprint_classify.vex`. | S1 |
| `AB::RoofRegions::1.0` | A **tier stack** (footprint + top height per tier) → roof regions = lower footprint minus upper footprints, each edge classified `Perimeter` or `Abutment` (wall of the tier above). The top roof is the special case with no tier above. | S3 |
| `AB::Roof::1.0` | Region → roof surfaces by the **SKELETON** operator (weighted straight skeleton, banded section): flat + parapet, hip, gable, shed, mansard, gambrel, skirt-mansard round a setback. Emits roof faces, classified roof edges, and **decks for the dressing tool**. | S2, S4–S6 |
| `AB::RoofTrim::1.0` | Classified roof edges → swept profiles (coping, cornice, fascia, ridge/hip caps, flashing) from the moulding work. All of STYLE lives here. | S7 |

INSERT (dormers, bulkheads, tanks) stays with the existing prop tools and the dressing tool. SWEEP (sawtooth,
monitor) is left out of v001: IndustrialBuildings already does it by section-skin.

**Five things this plan found that change the design.**

1. **`polyexpand2d` cannot make a gable natively.** The H22 doc says of the Inside Scale attribute: *"Non-positive
   values are ignored and treated as having a value of 1."* [read] So weight 0 (a vertical gable end) is
   impossible in one pass. August left this open; it is now closed. The plan uses a small weight ε and a snap (§4.4)
   on general footprints, and an exact closed form on rectilinear ones (point 3).
2. **Height has a documented formula.** The doc tip: translating the output along the plane normal by Edge
   Distance *"will result in roof-like geometry"*, and with local scales you divide by Edge Speed first [read].
   With Inside Scale = `cot θ_e` and Offset read as a **height**, `Y = edgedist / edgespeed` [derived from the read
   tip]. The plan still recomputes Y from the face's own plane (§4.2), because the doc does not say whether
   `edgedist` is perpendicular to the edge's line or Euclidean to the segment.
3. **On rectilinear plans the straight-skeleton roof has a closed form, so it needs no event queue and no
   tie-breaking.** Inward offset of an orthogonal polygon equals erosion by an axis-aligned square, so the
   arrival time at a point is its **L∞ distance to the moving boundary segments**: `Y = tan θ · min_e d∞(p, e)`.
   It reproduces every height in August's L-plan table exactly, handles holes, and handles zero-weight edges by
   leaving them out of the minimum [derived]. That makes it (a) the test oracle for every rectilinear case and
   (b) a deterministic fallback if `polyexpand2d` fails the probe. City footprints are mostly rectilinear,
   and August showed they are exactly where ties are the normal case.
4. **Collinear edges are averaged by the node.** Inside Scale *"will be averaged across any adjacent collinear
   edges"* [read]. Every building tool resamples its outline into module segments (DowntownBuilding,
   ApartmentRow; studies). The roof must take the outline **before** module resampling, or dissolve collinear
   vertices first. Otherwise a gable/hip boundary in the middle of a straight wall is silently averaged away.
5. **Correction to August.** `polyexpand2d` *is* used once in the library: `CommercialSignGenerator 4.8
   /CommercialSigns/subnet1/SideMountedSigns/create_neon/polyexpand2d1` (offset 0.02, curves, for neon tubes)
   [read: `networks/CommercialSignGenerator.md` line 1069; `polyexpand_scan.log`]. It is never used for a roof.
   That instance is also where the node's internal parameter names below were read from.

**Current state in one line.** 10 building tools make roofs. Besides six one-off methods (two gables, a section
skin, a multi-extrude crown, a barrel vault, a pool-tile roof), there are **14 inline copies of one flat-roof recipe** (polyfill → inset → push down = parapet), each with typed dimensions. The roof surface has
**six spellings** (`RoofPlane`, `BuildingRoof`, `Roof`, `Roofs`, `HR_/MR_/LR_Roof`, group `RT_roof`). There are
**three gable implementations**, all rectangle-only with a fixed ridge axis. There are **no hips**, and **one
setback mechanism** (Skyscraper "Multi-Extrude", which makes no terraces) (§1).

### Stage list (each a day or two; each has a gate; build in order)

| # | Builds | Gate: the measured test that must pass (values from §7) | Risk if skipped |
|---|---|---|---|
| **S0** | `polyexpand2d` probe (hython script, no HDA) | Answers U1–U11 (§4.1) in a table; ε-weight convergence; 100-cook topology hash identical | Every later stage rests on guesses |
| **S1** | `AB::OutlineClassify` | Matches the Python reference on 8 outlines: edge order, angles ±1e-6, convex flags exact, normals point out, angle sum (n−2)·180; rejects the 6 malformed inputs of `test_footprint_classify.py` | Roof and footprint diverge |
| **S2** | `AB::Roof` Flat + parapet + **decks** on one outline | Deck area RECT 84.36, L 978.76, U 443.16, T 306.36, QUAD 88.426122 (t = 0.3); L inner corner mitred; zones only `Roof`, `Parapet`; ZoneAudit clean | — (first useful product) |
| **S3** | `AB::RoofRegions` (tier stack → regions) | RING 540 m², 1 hole, perimeter 100, abutment 32; STRIP10 91.44 (3 perimeter + 1 abutment); STRIP15 137.16; PINCH 600; checkerboard → 2 × 100; terrace decks 510.36 / 80.7912 / 125.5968; output identical under input reorder/rewind | Setback towers impossible |
| **S4** | Hip (uniform pitch) via `polyexpand2d` | Area parity Σ area·cos θ = A (1e-6 rel); every vertex on its source-edge plane (1e-4 m); ridge Y per table; faces = edges; valleys = reflex count; rectilinear vertices = L∞ oracle (1e-4 m); hash stable over 100 cooks and ±1e-4 perturbation | Roofs pop or crack on L/T/U |
| **S5** | Per-edge weights: gable, shed, cross-gable, per-edge pitch | RECT gable ridge 2.309401 over 12.0, gable wall 9.237604 each; shed high wall 4.618802; auto gable ends = 2 (L), 2 (U), 3 (T); parity still A/cos θ | No gables |
| **S6** | Bands: mansard, gambrel, deck-mansard, **skirt-mansard round a setback**; catalog row read | Mansard curb 3.0, run 1.091911, ridge 4.058458, area 174.514214; gambrel break (1.171573, 2.828427), ridge 4.0, area 146.950438; skirt run 1.091911, deck 435.578006, skirt area 305.309487 | No Second Empire / Dutch Colonial |
| **S7** | Eave overhang + `AB::RoofTrim` | Eave Y −0.288675 at o = 0.5; area 135.099963; **style invariance**: roof-surface bbox and slope histogram identical across every trim style | Style changes dimensions |
| **S8** | Integration into ONE building tool, behind an **appended** menu entry, default unchanged | Default-parm cook identical before/after (bbox, prim count per zone, area per zone, sorted point hash) | Breaks a shipping tool |
| **S9** | Zone migration (`RoofPlane`/`BuildingRoof`→`Roof`, `RoofParapet`→`Parapet`) + RooftopProcessor input | Only after Jordan rules; cook every building + RooftopProcessor before/after; ZoneAudit reports 0 non-canonical roof names | RooftopProcessor silently empties |

S0 is a probe, not a product. **S2 is the first stage useful on its own.** It replaces the 14 copies with one
tool that works on any outline, including the L inner corner the old sphere method gets wrong
(`footprint_plan.md` §3).

---

## 1. Current state — how each tool makes its roof today

Sources: the studies (`modeling_study/studies/<Tool>.md`) and network files (`networks/<Tool>.md`), read
2026-11-30 [read]. Nothing cooked. Studies existed for every building generator named in the brief by the time
this section was written.

**DowntownBuilding 3.6** (and **DestructionBuilding 1.0**, a near-copy ruled out of scope by Jordan).
`/Classical/ProcessRoofs`: the generated footprint is filled by `polyfill1`, or the curve-input path takes the
`RF_roof` cap (chosen by `switch_MASTER_INPUT`, which re-reads `../../../switch4/input`). Then `polyextrude1 inset
0.5` → `polyextrude2 dist -1`, both typed, give a 0.5 m × 1 m parapet. Zones `RoofPlane`, `RoofParapet`.
Roof-prop points come from inset 3 → `divide` brick 3 × 5 → `magic` → `SubDiv = int(rand($PT)*3)` → area classes
written into **`s@name`** (`small/medium/large`) → output 1. That is a second copy of RooftopProcessor's recipe.
The parapet *band* of the facade is `TF_top` (`TopHeight`), with `TF_Cornice` from `FancyCurves` `CurveStyle 3`.
SimpleModern has no roof. **Hard-wired:** flat only; parapet size, roof inset and divide sizes typed; every floor
extrudes the same `BLD_FOOTPRINT_IN`, so **no setbacks are possible** (study §6.2).

**ApartmentRow 1.2.** `/ProcessRoofs` → `switch8` by `RoofStyle` (ordinal: 0 Flat, 1 Peaked).
`CreateFlatRoof` is the same polyfill/inset 0.5/extrude −1 recipe → `RoofPlane`, `RoofParapet`, with
StairwayTops ×1, RoofVent ×2 and Skylight ×1 nested inside it. `CreatePeakedRoof`: `grid2` sized from the parms
**`BuildingWidth+.1 × BuildingDepth+.1`** (not measured), points `"1 4"` raised by `PeakHeight` (`transform10`),
the outline `ray`ed onto it, then `skin` → a gable. Gable ends become `Walls`, slopes `Roof`. **Hard-wired:**
rectangle only, ridge axis fixed, pitch implicit (`atan(PeakHeight / (D/2))`). The cornice depth reference climbs
one level too far (T4, study §4).

**VictorianHouses 1.1** (a fork of ApartmentRow). `CreateBldBase/Top_ModBase` (108 nodes): the top band is
extruded `PeakHeight` (`polyextrude8`), and the `TopPoints` group is scaled `sx 0` about `($CEX,$YMAX,$CEZ)`. That
collapses the ridge, a gable along Z by the B10 idiom. The front gable `FrontExtrudeGroup` is extruded a typed
`dist 4` while the bay is `BayWallDepth 3`, so they misalign. `/ProcessRoofs` thickens `LeftRoof RightRoof` by a
typed 0.2 → `Roof`, `RoofTrim`, `Underside`. `RoofStyle`, `AddCornice` parms are **dead** (no readers).
**Hard-wired:** one front-gable form.

**IndustrialBuildings 2.1.** A section profile in XY (`ClearStoryBase/add1`, Peaked
`create_peaked_base/subnet1/add_create_front_elevation_shape`) is skinned along depth. Roof spans are partitioned
by colour into groups `roof`, `lower_roof`, `roof_upper`. `RoofMain` adds `roof_thick` + `roof_overhang`; Loft has
a typed parapet 0.444 / −0.5. **No `s@name` at all** (904 unnamed prims, zone standard). This *is* the SWEEP
operator, already in Jordan's own idiom, which is why SWEEP is left out of v001.

**SkyscraperGenerator 2.1.** `RoofStyle` ordinal 0 Flat, 1 Multi-Extrude, 2 Barrel Vault, through
`Process_Roof/switch_RoofStyle`. `CreateRoofExtrudes`: `polyext_Inset1 inset=inset` → `polyext_Height1
dist=dist2` → `polyext_Inset2 inset=inset2` → `polyextrude4 dist=dist3` (front group `RoofTopPlane`). This is
**the library's only tier mechanism**: a two-step crown with no terrace decks, no parapets on the steps and no
abutment. `CreateBarrelVault` sizes lines from `bbox("../ROOF_PLANE_IN")` with typed `transform2 sx 2.9` and point
groups `"1 2"`. `CreateGuardRail` gives posts + rails. Zones `BuildingRoof` (`attribcreate string1`), `GuardRail`.
Its footprint can come from the nested `BuildingFootprintGenerator 1.0` (parked).

**FuturisticBuildings 2.2.** FT 01 `Building_001`: `polyextrude1` front group `RoofPlane` → `polyextrude8
inset 2` → `polyextrude9 dist -1` → opname attribcreates `Parapet`, `RoofPlane`. FT 02: faces with area 100–1000 →
inset **14.4** / −1 (typed) → divide brick 10 m (the `RoofModuleSize` parm is dead) → `Roofs`.

**RetailBuildings 3.2.** `/CreateRoof`: `polyfill1` → `roof_plane` (normal +Y) → `polyextrude5 inset =
-ch("../../CeateBuildingFacadeTop/polyextrude4/dist")` (measures the parapet: good) → `polyextrude6 dist -0.5` →
**groups** `roofTop`, `roof_sides` (no roof `s@name`).

**ResortGenerator 3.0.** `/CreateModules/Roof/create_roof_pool`: a slab box, knives at ±25 % → 3 × 3 tiles, the
centre tile a pool (inset 1, sunk −1 / −4). `selectRoofTiles basegroup "1 3 6"` is a **literal tile list (H3
FAIL)**. A clubhouse sits on a bound face. Groups `RT_roof`, `RT_PoolWater`. The only rooftop-*use* program in the
library.

**CityGenerator 2.5.** **Seven** `CreateRoof` subnets (HR ×5, one per size class, plus MR and LR):
`polyfill1` → `RoofPlane` group → `polyextrude1 inset 1` → `polyextrude2 dist = -prim(foreach, "RoofDepth")` (a
per-lot random depth from `AR_RoofDepth_*`) → `HR_Roof`, `HR_Parapet`, `HR_GuardRail` (carve + sweep). Names are
LOD-prefixed.

**RooftopProcessor 1.0** (consumer, 0 parms). `delete1 @name=RoofPlane` keeps the roof field → inset 3 → brick
3 × 5 → area classes → antennas / water tanks. **A building whose roof is not named `RoofPlane` yields nothing.**
That is why the zone rename is its own stage (S9).

**Roof-related props** (all nested *onto* roofs, none make a roof): StairwayTops (box room; its own roof slope by
moving a bbox point group, B10; zones `RoofTop`, `RoofSides`, `RoofInside`), RoofVent, RooftopMechanicals (Labs node
on the output path, T13), SkylightGenerator (a gable ridge-lantern from a 5-point expression profile: the
cleanest model of "profile by expression"), WaterTankGenerator (cone closed by a scale-0 section), DomeGenerator
(section stack + skin, normalised then scaled), LowWalls (a coping profile mirrored and swept: the
parapet-coping precedent, but `attribdelete *` wipes its zones). FancyCurves is the TRIM profile source (Cornice =
A4 point chain; Mid Floor Trim the cleanest). MetalExtrusionMaker gives guard-rail and gutter sections.

### 1.1 What that adds up to (measured from the paths above)

| Fact | Count | Where |
|---|---|---|
| Inline copies of "polyfill → inset → extrude down = parapet" | **14** | Downtown 1, Destruction 1, ApartmentRow 1, Futuristic 2, Retail 1, Industrial Loft 1, CityGenerator 7 |
| Different typed parapet sizes among them | 6+ | 0.5×1, 2×1, 14.4×1, (facade)×0.5, 0.444×0.5, 1×random |
| Spellings of the roof-surface zone | 6 | `RoofPlane`, `BuildingRoof`, `Roof`, `Roofs`, `HR_/MR_/LR_Roof`, group `RT_roof` |
| Spellings of the parapet zone | 4 | `RoofParapet`, `Parapet`, `HR_Parapet`, `MR_Parapet` |
| Gable implementations | 3 | grid+ray+skin (Apt), ridge-collapse `sx 0` (Vic), section skin (Industrial) — all rectangle, fixed axis |
| Hip roofs / setback terraces / roofs on L, U, T plans | **0 / 0 / 0** | — |
| Copies of the roof-prop zoning recipe | 3 | Downtown, Destruction, RooftopProcessor (+ an ApartmentRow variant) |

The disease is the one `footprint_plan.md` found for walls: **the roof is enumerated per tool instead of derived
from the outline.**

---

## 2. Architecture: four tools and their contracts

### 2.1 Why several tools and not one

- **Different consumers.** The dressing tool wants decks without roof surfaces. RoofTrim wants edges without
  faces. The footprint tool wants classification without roofs. The floor-plan work wants the skeleton for
  corridors (`building_plans.md`: "one implementation, three consumers") [read]. One monolith would expose none of
  these.
- **Different change rates.** Trim styles will multiply (STYLE axis); regions and skeleton must not move once
  verified. Separate HDAs mean a new coping style never forces a re-cook audit of the skeleton.
- **Each is testable alone.** That is the grammar's C11 "multiple outputs as products, each a contract" taken one
  level up.
- **Against:** four nested cooks per roof. Mitigation: none of the four is heavy, and the building tool can merge
  RoofRegions into Roof later if profiling says so. That is open question Q1.

### 2.2 Data flow

```
 building tool (tier stack: footprint polygons + i@tier, f@tier_top)
        │
        ▼
 AB::RoofRegions ──out0 RegionEdges (polylines, classified)──►  AB::Roof ──out0 RoofSurfaces (zones)──► building merge
        │            out1 RegionFaces (flat polygons)             │   ├─out1 RoofEdges (classified) ──► AB::RoofTrim ──► building merge
        │                                                         │   └─out2 RoofDecks ───────────────► dressing tool (WFC; not designed here)
        └── uses AB::OutlineClassify internally (and so does AB::Roof when fed a bare outline: C8 input-or-default)
```

All four live in `Sops/BuildingHelpers`, metres, no Labs nodes, deterministic, shipped locked.

### 2.3 Tier stack — the input contract (proposed; Q8)

One closed planar polygon per tier footprint. Plan read from (x, z); its Y is ignored.

| Attribute | Class / type | Meaning |
|---|---|---|
| `tier` | prim int | 0 = lowest. Several polygons may share a tier (two towers on one podium). **Required.** |
| `tier_top` | prim float | Y of this tier's roof plane (top of structure). **Required.** |
| `tier_base` | prim float | Y of this tier's floor. Optional; used only for checks. |
| `edge_role` | **vertex** string | Role of the edge that *starts* at this vertex: `Street`, `Party`, `Rear`, `Courtyard`, `Exterior` (default). |
| `roof_pitch` | vertex float | Per-edge pitch override, degrees; < 0 = inherit. |
| `roof_gable` | vertex int | 1 = force gable (w = 0), 0 = force hip, −1 = auto (default). |

Per-edge data rides on **vertices** because a Houdini polygon has no per-edge class. OutlineClassify must move a
vertex value to the other endpoint when it reverses winding: edge (i→i+1) becomes (i+1→i). This is a named test in
S1.

**Region rule.** `region(k) = F_k − ∪_{j>k} F_j` in plan, at `Y = tier_top(k)`. An upper tier that overhangs its
lower one (cantilever) raises a warning and is out of scope (§8.3).

### 2.4 `AB::OutlineClassify::1.0`

**In:** 0 = closed polygons. Outer loops and hole loops may be separate prims; holes are recognised by
containment, not by order.
**Out 0:** one 2-point polyline per edge, house winding, start vertex nearest the bbox minimum. Point and prim
attributes per §3. Detail `outline_area` (signed, negative = house winding), `edge_count`, `loop_count`.
**Parms:** `QuantiseStep` (m, default 1e-4), `DissolveCollinear` (toggle, default on), `CollinearAngle` (deg,
default 0.01), `FrontDirection` (vector, default +Z: Jordan's convention that the front faces +Z, as in
`footprint_classify.vex`), `DeriveStreetFromFront` (toggle, default off).
**Errors** (as `footprint_classify.vex` §A, reused verbatim): open outline, non-planar, self-intersecting,
duplicate consecutive points.

### 2.5 `AB::RoofRegions::1.0`

**In:** 0 = tier stack (§2.3).
**Out 0 `RegionEdges`:** 2-point polylines, interior on the right (house winding: outer loops negative, holes
positive), with every §3 attribute plus:

| Attribute | Class / type | Values |
|---|---|---|
| `region_id` | prim int | Deterministic: by tier, then by the outer loop's canonical start vertex (x, then z) |
| `tier`, `roof_y` | prim int / float | Copied from the tier |
| `loop_id`, `loop_is_hole` | prim int | 0 = outer; 1.. = holes, ordered by their start vertex |
| `region_edge` | prim string | `Perimeter` (on F_k's outline) · `Abutment` (against a wall of a tier above) |
| `src_edge` | prim int | Perimeter: index of the F_k edge it lies on; Abutment: index on the upper tier's outline |
| `abut_tier` | prim int | The tier whose wall this is; −1 for Perimeter |

**Out 1 `RegionFaces`:** the flat region polygons at `roof_y` (holes bridged or split into convex pieces; each
piece carries `region_id`), prim `region_area` (whole region), `hole_count`. This is data, not a zone: no `s@name`.
**Parms:** `QuantiseStep`, `MinRegionWidth` (m; narrower regions are tagged `i@is_ledge = 1`, see §5.4).

### 2.6 `AB::Roof::1.0`

**In:** 0 = `RegionEdges`, or any closed outline (C8: run OutlineClassify, all edges `Perimeter`, `roof_y` = the
outline's Y). 1 (optional) = a section profile curve in (run, rise), which overrides the band list. This is the
point where the moulding grammar enters (August §4.1).
**Parms (the TYPOLOGY axis: everything here sets dimensions):**

| Parm | Type | Notes |
|---|---|---|
| `RoofForm` | ordinal menu, **append-only** | v001 order: 0 Flat · 1 Hip · 2 Gable · 3 Shed · 4 Mansard · 5 Gambrel. Later forms are appended (Jerkinhead, HipWithGablet, Saltbox, Butterfly…). Never reorder. |
| `Pitch` | float, degrees | Default 30. Clamped by the covering row (IRC R905 minimum slopes [cited]) once the catalog lands (S6). |
| `GableRule` | ordinal | 0 Auto wing ends (§4.4) · 1 From `roof_gable` attribute · 2 Shortest pair (rectangles) |
| `ShedEave` | int | Edge index of the low side; 0 = auto (the longest `Street` edge, else the longest edge) |
| `BreakHeight`, `LowerPitch`, `UpperPitch` | float | Mansard / custom gambrel. `UpperPitch = 0` gives a flat deck on top |
| `GambrelConstruction` | ordinal | 0 Demi-octagon (4-arc) · 1 Five-arc · 2 Custom (August §2.3) |
| `Overhang`, `RakeOverhang` | float, m | Eave / gable-rake overhang |
| `ParapetHeight`, `ParapetThickness` | float, m | Flat roofs and terraces; written onto edges as attributes |
| `ParapetEdges` | ordinal | 0 All perimeter · 1 Street only · 2 None (guard rail instead) |
| `SkirtOnAbutment` | toggle | Terraces: pitched skirt instead of a flat deck (§5.2) |
| `MinTerraceDepth` | float, m | Below this a region becomes a ledge (§5.4) |
| `DeckSlope` | float, rise:12 | 0 default; ¼ for the code minimum drainage slope (IBC low-slope [cited, section attribution UNVERIFIED]) |
| `GableEpsilon` | float | Default 1e-3; the probe (S0) sets the real default |
| `QuantiseStep` | float, m | 1e-4 |

**Out 0 `RoofSurfaces`:** polygons. Prim `s@name` (zone; §2.8), `region_id`, `src_edge` (generating edge),
`band` (0 = lowest), `pitch_deg`, `roof_form` (string).
**Out 1 `RoofEdges`:** 2-point polylines (merged collinear runs). Prim `s@roof_edge` ∈ {`Eave`, `Rake`, `Ridge`,
`Hip`, `Valley`, `Curb` (band break line), `Abutment`, `Parapet`, `Ledge`}, `region_id`, `src_edge`,
`edge_length`, `edge_out` (vector, for edges on the outline), `pitch_a`, `pitch_b` (the two adjacent face pitches;
RoofTrim needs them for the general hip backing bevel, August §1.8), `parapet_height`, `parapet_thickness`,
`overhang`.
**Out 2 `RoofDecks`:** the dressing contract (§2.7).

### 2.7 `RoofDecks` — what the roof hands to the dressing tool

The dressing tool (WFC, researched separately) is **not** designed here. This is only what it receives.

**Deck faces** (prim group `Deck`): one or more planar polygons per walkable or flat area, at the finished deck
level.

| Attribute | Type | Meaning |
|---|---|---|
| `region_id`, `tier` | int | Link back to RoofRegions |
| `tier_above` | int | −1 = top roof; otherwise the tier whose wall bounds it → `is_terrace` |
| `is_terrace`, `is_ledge` | int | Setback terrace / too narrow to use (§5.4) |
| `deck_y` | float | Finished deck level (roof_y, or curb height for a deck-topped mansard) |
| `usable_area` | float | Plan area inside parapets and upstands (the S2/S3 gate numbers) |
| `deck_axis` | vector | Direction of the longest `Perimeter` edge, so a grid can be aligned to the building, not the world |
| `max_clearance` | float | Largest inscribed half-width; for rectilinear decks, max L∞ clearance (§4.3). Lets the dresser reject a 4 × 4 m bulkhead on a 3 m terrace without trying it |
| `roof_form` | string | `Flat`, `MansardDeck`, `Terrace` |

**Deck boundary** (prim group `DeckEdge`, 2-point polylines): `s@deck_edge` ∈ {`Parapet`, `Abutment`, `Open`
(guard rail / no parapet), `PartyWall`, `Curb` (deck meets a sloped band)}, `s@edge_role`
(`Street`/`Party`/`Rear`/`Courtyard`/`Exterior`), `edge_out` (outward from the deck), `edge_height` (parapet top
or wall height above the deck), `edge_length`, `region_id`.
**Detail:** `roof_contract_version = 1`, `deck_area_total`.

**Why distances by role and not one "distance to parapet".** The three cities measure rooftop setbacks from
different lines. NYC: bulkheads and tanks ≥ 10 ft **from the street wall** (ZR 23-412). LA: 5 ft **from the roof
perimeter** (LAMC 12.21.1 B.3). SF: an area budget plus 20 % in the **front 10 ft** (§ 260(b)(1)) [all cited]. So
the dresser needs to compute distance to `deck_edge == Parapet && edge_role == Street` separately from distance
to any perimeter. Publishing the classified edges lets it compute any of these with `xyzdist`. One precomputed
field would bake in one city's rule.

### 2.8 Zone names (`s@name`) — proposals needing Jordan's ruling (Q3–Q5)

Established and used as is: **`Roof`**, **`Parapet`**, `Walls`, `Railing` (zone standard, 2026-08-13 [read]).

| Proposed | For | Note |
|---|---|---|
| `Roof` for flat decks too | Membrane / covering surfaces of any slope | One name per concept: a deck *is* a roof covering |
| `Terrace` | Walkable setback deck surface (pavers) | Only if Jordan wants it separate from `Roof`; it is a different material in reality |
| `GableWall` **or** reuse `Walls` | Gable-end triangles, mansard steep faces read as wall | Victorian folds `UpperPeakWalls` into `Walls`; reuse is the conservative choice |
| `Coping` | Parapet cap | RoofTrim |
| `Fascia`, `Soffit` | Eave board / underside | `Soffit` would retire Victorian's `Underside` (synonym) |
| `RidgeCap` | Ridge and hip caps | RoofTrim |
| `Flashing` | Upstand at `Abutment` edges | RoofTrim |
| `Gutter` | Eave gutter | RoofTrim, optional |
| `Cornice` | Already exists as `TF_Cornice` in buildings | Keep the building's name; do not invent a second |

Data-only outputs (`RegionEdges`, `RoofEdges`, `RoofDecks`) carry **no `s@name`**: they are not geometry for
shading. They use their own attributes, so ZoneAudit's "never empty" rule does not apply to them. They must not be
merged into a building's render output.

### 2.9 How it nests without breaking anything

- **No existing tool is touched until S8.** S0–S7 create new HDAs only. Measured: no extracted network nests any
  building generator, and nothing nests RooftopProcessor (studies). So a new BuildingHelpers HDA has **zero**
  consumers to break.
- **S8 integrates into one tool behind an appended menu entry**, e.g. SkyscraperGenerator `RoofStyle` 3 "Tiered
  (Roof Tool)", or a new `RoofForm` menu on DowntownBuilding whose entry 0 is "Legacy". Default parms cook exactly
  as before. Gate: before/after parity.
- **After S8, any change to `AB::Roof` is a nested-behaviour change.** Every building that nests it is cooked
  before and after (house rule). A geometry-changing fix bumps the type version (`::1.1` or `::2.0`), so locked
  buildings opt in deliberately rather than drift.
- **The zone rename (S9) is separate**, because it breaks RooftopProcessor (`delete1 @name=RoofPlane`) and the
  Unreal material groups (`UE_MAT_Roof "@name=RoofParapet @name=RoofPlane"` in Downtown/Destruction; Skyscraper's
  `@name=BuildingRoof` paths).

### 2.10 The three axes, applied

| Axis | Lives in | May change |
|---|---|---|
| TYPOLOGY | `AB::Roof` parms + catalog row (`roof_typology.csv`, `roof_covering.csv`, `roof_region.csv`, August §4.4/§4.8) | Pitch, band heights, parapet height/thickness, overhang, which edges are gables |
| STYLE | `AB::RoofTrim` (profiles from FancyCurves / the WM moulding catalog) | Coping/cornice/fascia shapes, ridge cap, trim subdivision. **Never** the roof-surface bbox or slopes (gate S7) |
| VARIATION | Not in v001. Runs **after** the verification tests (August §4.5 trap 3) | Sag, patches, re-covering |

`Mansard`, `Gambrel` and the region rules are TYPOLOGY rows; Second Empire / Dutch Colonial are STYLE presets
that pick trim profiles.

---

## 3. The shared edge-classification layer

**The conventions are not new; they are copied from `vex/footprint_classify.vex`** (written and adversarially
reviewed in August [read]). The roof work must not re-derive them.

- Shoelace on (x, z): `area2 = Σ x_i·z_{i+1} − x_{i+1}·z_i`. **House winding is NEGATIVE**: counter-clockwise
  seen from above in Y-up (Jordan, 2026-08-15). A positive outline is reversed as `[P0] + P[n-1..1]`.
- Start vertex = nearest the bbox minimum (x, z); the first index wins ties (`d < best − EPS`).
- `turn = din.x·dout.z − din.z·dout.x`. **Convex turns negative** under house winding. `|turn| < EPS` is
  **collinear (0)**, never reflex (defect B in the VEX header).
- Edge k runs vertex k → k+1. **Outward normal = (−d.z, 0, d.x)**, inward = (d.z, 0, −d.x). This holds for every
  loop as long as the interior is kept on the same side (outer negative, holes positive). The reference checks it
  by point-in-polygon on both sides of every edge midpoint [derived].
- Worked: a 12 × 8 rectangle at the origin becomes `(0,0)→(0,8)→(12,8)→(12,0)`. **Edge_01 is the west wall**
  (x = 0, running +z, outward −X), and Edge_02 is the +Z (front) wall [derived]. The VEX test's "Rect CW" gives
  `area2 = −12000`: it is already house winding [derived].

### 3.1 Attributes (OutlineClassify output; all metres/degrees)

| Name | Class | Type | Definition |
|---|---|---|---|
| `corner_index` | point | int | 1-based, = vertex k (matches `Corner_k` in the footprint VEX) |
| `corner_angle` | point | float | Interior angle, degrees; 180 for collinear |
| `corner_convex` | point | int | +1 convex, 0 collinear, −1 reflex |
| `corner_turn` | point | float | The signed `turn` value (sign tied to the shoelace, not to intuition) |
| `edge_index` | prim | int | 1-based within its loop, house order (= `wall_index` in the footprint VEX) |
| `loop_id`, `loop_is_hole` | prim | int | 0 = outer |
| `edge_length` | prim | float | |
| `edge_dir` | prim | vector | Unit, Y = 0 |
| `edge_out` | prim | vector | Unit outward normal, Y = 0 |
| `edge_role` | prim | string | From the input vertex attribute, else `Exterior`; `Street` if `DeriveStreetFromFront` and `dot(edge_out, FrontDirection) > cos 45°` |
| `roof_pitch` | prim | float | Degrees; < 0 inherit |
| `roof_weight` | prim | float | `cot(pitch)`; **0 = vertical (gable / abutment)**. Written by AB::Roof, not by the classifier |
| `roof_gable` | prim | int | −1 auto, 0 hip, 1 gable |
| detail `outline_area`, `edge_count`, `loop_count` | detail | float/int | `outline_area` signed, negative |

### 3.2 How per-edge pitch is supplied (precedence, highest first)

1. A per-edge attribute `roof_pitch ≥ 0`, or `roof_gable = 1`, on the input (artist or upstream tool).
2. The form's **edge-weight rule** from the catalog row: `all` (hip), `ends=0` (gable via `GableRule`),
   `eave=1,rest=0` (shed), `abutment=0` (always).
3. The uniform `Pitch` parm.

`roof_weight = cot(pitch)` is then written per edge. **`Abutment` edges are always weight 0**: they are the wall
of the tier above and never generate roof. **Collinear neighbours with different weights are an error**
(refuse with a message). `polyexpand2d` would average them silently [read].

### 3.3 Why the footprint tool should consume this too

`BuildingFootprintGenerator` is **parked** (memory; rollback tag `pre-footprint-rewrite`). Its classification core
is the same maths. Building `OutlineClassify` as its own HDA now means the footprint rewrite, when un-parked, nests
it and adds only the corner-treatment emission (`Corner_k`/`Wall_k`). One classification, three consumers
(footprint, roof, floor plans).

---

## 4. Algorithms

### 4.1 `polyexpand2d` in Houdini 22 — what was confirmed and what was not

**Confirmed [read], live H22.0 doc page (accessed 2026-11-30):**
- It *"computes the straight skeleton of the input"* by triangulating the input and its convex hull. Input is a
  planar graph of **connected** polylines. Overlapping-but-unfused curves are not handled.
- **Output:** *Offset curves* or *Offset surfaces*. **Divisions:** *"Numbers greater than 1 divide the offset
  distance into multiple evenly spaced outlines."*
- **Side Determination:** Vertex Order · Simple Reachability · Alternating Reachability (*"A nested separation of
  the plane into outsides and insides"*: the one for holes) · Alternating With Permeable Shared Edges.
- **Inside / Outside Scale** (vertex, point or primitive attribute): *"Scale the inside offset for each edge by
  the value of this attribute." "Non-positive values are ignored and treated as having a value of 1." "The value
  will be averaged across any adjacent collinear edges."*
- **Edge Distance Attribute** (vertex, surfaces only): the *"distance of each vertex from the original polyline
  that generated it."* **Edge Speed Attribute** (primitive, surfaces only): the *"propagation speed of the
  original polyline that generated it"*, 1 with no local scales.
- Tip: translating the output along the plane normal by edge distance gives *"roof-like geometry"*; with
  non-uniform scales, divide by edge speed first.
- Tolerances: Coincidence (*"Treat points within this distance in the 2D projection as coincident"*), Parallelism
  (radians). Skeleton Failure: error or warn-and-empty. The doc warns that non-uniform scales make the computation
  more sensitive to parallel edges, and that the skeleton is **scale-sensitive**.

**Internal parameter names — read from the library's own instance**
(`CommercialSignGenerator/.../create_neon/polyexpand2d1`, `networks/CommercialSignGenerator.md` l.1071). The
H22 doc page shows no internal names, so these are the names the asset stores:
`group`, `planepossrc` (`"fitplane"`), `planeorigin`, `planedist`, `planenormal`, `output` (`"curves"`), `offset`,
`divs`, `sidedetermination` (`"simplereach"`), `outputinside`, `outputoutside`, `keepinput`, `omitendcaps`,
`localattribssection`, `uselocalinsidescale`, `localinsidescale` (attribute name, stored `offsetscale`),
`uselocaloutsidescale`, `localoutsidescale`, `newg`, `insidegroup`, `outsidegroup`, `doedgedistattrib`,
`edgedistattrib` (`edgedist`), `doedgespeedattrib`, `edgespeedattrib` (`edgespeed`), `coincidencetol` (stored
0.003), `parallelismtol` (stored 0.01), `skeletonfailure` (`"error"`), `cacheskeleton`, `updatenmls`. The
extractor marks this node `consensus(n=1)`, so **which of these values are defaults is unknown** [read].

**Not confirmed — the S0 probe answers each one (do not design past them):**

| # | Question | Status | Plan if the answer is bad |
|---|---|---|---|
| U1 | Menu token for "Offset surfaces" (only `"curves"` seen) | [unverified] | Set by menu index, then read the token back and record it |
| U2 | Tokens for Alternating Reachability etc. | [unverified] | Same |
| U3 | Do output faces **inherit prim attributes** (`edge_index`) from per-edge input polylines? | [unverified] | Recover the source edge geometrically: a face's two vertices with `edgedist ≈ 0` lie on its source edge |
| U4 | Is `edgedist` perpendicular to the edge's **line**, or Euclidean to the **segment**? They differ where a face extends past its edge's slab (acute corners, weighted faces) | [unverified] | Never use edgedist for Y; use the source-edge plane (§4.2) |
| U5 | With `offset` ≥ the last collapse time, does surface output give the **complete** skeleton faces? | [inferred from the "roof-like geometry" tip] | Run at `offset` = 1.01 × (bbox diagonal × max weight) |
| U6 | One closed polygon vs per-edge polylines: same faces? one face per edge? | [unverified] | Use per-edge polylines (needed for U3 anyway) |
| U7 | ε weights (Inside Scale ratio 10³–10⁵): stable? | [unverified]; doc warns of parallel sensitivity [read] | Rectilinear: the closed form (§4.3). General: extend-and-clip (§4.4) |
| U8 | Outer loop + hole loop + Alternating Reachability → inside = the ring? | [inferred from doc wording] | Feed outer and holes with explicit Vertex Order, house winding |
| U9 | Identical topology across 100 cooks, threaded vs single-threaded, two machines? | [unverified] | Canonicalisation (§4.6) makes the *output* identical even if internals are not |
| U10 | Precedence when Inside Scale exists as both point and prim attribute | [unverified] | Write prim only; delete any point copy first |
| U11 | Does `planepossrc = fitplane` flip its normal with winding? | [unverified] | Always set the explicit plane: origin 0, normal (0, 1, 0) |

### 4.2 Hip (uniform pitch) on any region — the core path

1. **Prepare.** OutlineClassify on the region (outer + holes), quantise to `QuantiseStep`, dissolve collinear
   vertices, centre on the origin and normalise to a unit bbox. This is the house "centre to process, restore by
   the transform attribute" idiom (RooftopProcessor, Futuristic). It also answers the doc's scale-sensitivity
   warning.
2. **Per-edge polylines** with prim `offsetscale = roof_weight` (= `cot θ_e`, uniform here).
3. `polyexpand2d`: `output` = surfaces, `outputinside` on, `outputoutside` off, `divs` 1, `sidedetermination` =
   Alternating Reachability (holes), explicit plane (U11), `offset` = H_max, where H_max is a height bigger than
   any collapse (U5), `doedgedistattrib` / `doedgespeedattrib` on, `skeletonfailure` = error.
4. **Source edge per face** (U3 or its geometric fallback).
5. **Height from the plane, not from edgedist.** For face f with source edge e (point a, inward n, weight w_e):
   `Y = (dot(P − a, n)) / w_e`, i.e. `tan θ_e · (distance to e's line)`. This is exact for any skeleton face,
   because every point of e's face lies on e's plane: that is what a skeleton face *is* [derived; August §1.2].
   Cross-check `Y ≈ edgedist / edgespeed`; if it disagrees beyond 1e-4, U4 is "segment" and the plane is right.
6. **Per point**, set Y to the mean of the incident faces' plane values, then fuse at `QuantiseStep`. A plan
   position that is off by δ at a tie gives a crack of ~2δ·tan θ; averaging closes it, at a non-planarity ≤ δ.
7. **Canonicalise** (§4.6), restore the transform, lift by `roof_y`.
8. **Classify skeleton edges** for `RoofEdges`. For an interior edge shared by faces of e and f: step a small
   distance into each face, perpendicular to the edge in plan. If Y drops on both sides it is a local maximum: a
   **Ridge** if `|ΔY| < tol` along it, else a **Hip**. If Y rises on both sides it is a **Valley**. Outline edges:
   `Eave` (w > 0), `Rake` (boundary between a sloped face and a w = 0 face), `Abutment`.

Worked (RECT 12 × 8, 30°): ridge Y = (min(W, D)/2)·tan θ = 4 × 0.577350 = **2.309401**; ridge length |W − D| =
**4**; hip plan length (D/2)√2 = **5.656854**; roof area 96/cos 30° = **110.851252**. Plane of Edge_02 (z = 8, the
front): `Y = −0.577350·z + 4.618802` [derived].

### 4.3 The rectilinear closed form (oracle and fallback)

For an orthogonal region whose moving edges all share one weight w (= cot θ), and whose other edges are
stationary (weight 0):

```
    t(p) = min over MOVING boundary segments s of  d∞(p, s)          Y(p) = t(p) · tan θ
    d∞(p, s) = max( |p⊥ − s⊥| , distance from p∥ to the segment's interval )   (axis-aligned s)
```

**Why it is true** [derived]: mitred inward offset of an orthogonal polygon by t equals its erosion by the square
[−t, t]². Every edge moves in by t, convex corners stay square, and reflex corners move diagonally, all exactly as
the skeleton's wavefront does. Edge and split events are what erosion does anyway. So the arrival time at p is the
largest square around p that fits, which is the L∞ distance to the boundary. A stationary edge contributes nothing
to the erosion, so it drops out of the minimum.

**Checked:** all 8 sample heights of August's L-plan table reproduce exactly (§7, block 2). A grid maximum gives
t = 10 at (10, 10), August's main ridge. The naive min-of-planes trap still gives −10 at (4, 40), as August warned
[derived].

**What it buys:**
- **An oracle** for every rectilinear test (RECT, L, U, T, RING, STRIP): each output vertex must satisfy
  `Y = tan θ · t(p)` to 1e-4 m.
- **A deterministic fallback with no event queue.** The surface is unique even when the skeleton *graph* is
  ambiguous at ties: a T with equal bar and stem widths has a degree-4 node at (12, 4) that an implementation may
  emit as two degree-3 nodes joined by a zero-length edge. The function is the same either way.
  **Fallback mesh:** cut the region by the finite set of break lines where two terms of the minimum can tie. Those
  are x = (xᵢ+xⱼ)/2, z = (zᵢ+zⱼ)/2, x − z = xᵢ − zⱼ, x + z = xᵢ + zⱼ over all outline coordinates, plus the
  coordinate lines. Evaluate Y at every vertex: Y is linear inside each piece, so the mesh is exact. Then merge
  coplanar pieces with the same nearest edge. That this line set is complete (a superset of every tie between two
  terms) is argued, not yet tested [inferred; S4 compares it against the oracle]. O(n²) cut lines, about 600 for a 30-vertex outline: acceptable in
  one VEX detail wrangle.
- **Limits:** only rectilinear outlines and only two weights {0, w}. A saltbox (two non-zero pitches) or a
  non-orthogonal plan needs `polyexpand2d`.

### 4.4 Gables, sheds, cross-gables (per-edge weights)

**Which edges are gable ends — derived, not enumerated.** A gable end is an edge whose **hip face is a
triangle**: under uniform pitch it collapses to a point (edge event) instead of running into a ridge. For a
rectilinear outline: both endpoints convex, and the apex (midpoint + inward·L/2) is inside with t(apex) = L/2.
Results [derived]:

| Outline | Gable-end edges found | Reads as |
|---|---|---|
| RECT 12 × 8 | Edge_01, Edge_03 (the two 8 m ends) | Gable |
| L | the two wing ends: (0,44)→(16,44) and (32,20)→(32,0) | Cross-gable |
| U | the two leg ends on z = 20 | Gabled legs, hipped corners |
| T (8 = 8) | the three wing ends | Cross-gable |
| QUAD | faces of Edge_1 and Edge_3 are triangles | Gabled quad |
| Square 10 × 10 | **all four** (a pyramid) | Needs a tie-break: the pair perpendicular to `RidgeAxis` (default X) |

For non-rectilinear outlines the same rule is read from the S4 hip result: a face with exactly three vertices,
after merging collinear points, is a gable candidate. This is the two-pass "hip, look, set weights, re-run".

**Building it with `polyexpand2d` (weight 0 impossible, §4.1):**
- **A. ε weight + snap (general).** Gable edges get `offsetscale = ε·cot θ` (ε from S0, starting at 1e-3). The
  gable face becomes a near-vertical sliver of plan width ≤ ε·t_max. Its vertices are snapped onto the edge's line
  (moving ≤ ε·cot θ·Y_ridge: 4.0 mm for RECT at ε = 1e-3 and 30° [derived]) and become the `GableWall` triangle. Y still comes
  from the plane (§4.2), so the ridge height is exact.
- **B. Closed form (rectilinear, exact).** Weight 0 means "leave it out of the minimum" (§4.3). The L
  cross-gable keeps ridge t = 10, and the wing's gable apex is t = 8 at the wall [derived].
- **C. Extend-and-clip (fallback for A).** Push each gable edge outward by a large distance along its
  neighbours, hip the extended outline, then clip with the vertical plane through the true edge. Exact, but it
  needs neighbours that meet the gable edge at ≤ 90°; refuse otherwise.

**Shed** = weight 0 on every edge except the eave: one plane `Y = tan θ · distance to the eave line`. RECT with the
eave on a 12 m side: high wall **4.618802** [derived]. **Saltbox** = two non-zero weights (`polyexpand2d` only).
**Butterfly** = negative lift: deferred (Q-list).

**Parity still holds:** a w = 0 face has zero plan area, so Σ(sloped plan) = A and roof area = A/cos θ for gable,
cross-gable and shed (110.851252 for RECT; 1182.413351 for the L) [derived].

### 4.5 Bands: mansard, gambrel, deck-topped mansard (the section profile)

The section in (run, rise) is a moulding profile (August §4.1). v001 implements straight bands only; arcs
(barrel, bell-cast) are later appends.

```
for band b = 0..B-1 with (pitch θ_b, height h_b):
    polyexpand2d on the current outline, offsetscale = cot θ_b (abutment = ε), offset = h_b
        -> surfaces (band b faces, Y = Y_base + plane height)       and
        -> curves at offset h_b = the next outline (may have split or vanished)
    if the outline vanished before h_b: the band collapsed (ridge inside it); stop, no Curb
    Y_base += h_b ; edges of the new outline are Curb edges
last band: the hip (Upper pitch > 0) or a flat deck polygon (Upper pitch = 0 -> RoofDecks, form MansardDeck)
```

Worked, RECT 12 × 8 mansard, 70° to 3 m, then 20° [derived]: lower run = 3/tan 70° = **1.091911**; curb Y **3.0**;
residual 9.816178 × 5.816178; ridge Y = 3 + (5.816178/2)·tan 20° = **4.058458**; roof area = 38.907352/cos 70° +
57.092648/cos 20° = **174.514214**. Deck-topped variant: deck **57.092648** m² at Y = 3.
Gambrel, demi-octagon, gable ends, span 8: break at run R − R/√2 = **1.171573**, Y = R/√2 = **2.828427**, ridge
**4.0**, bands at 67.5° / 22.5°, area **146.950438** [derived; construction from August §2.3].
**Degenerate:** if a band's run exceeds the region's half-width, the band clamps (its ridge forms inside it) and
there is no curb. Gate S6 includes a 12 × 4 rectangle with a 70°/3 m band (run 1.09 < 2: no clamp) and with
h = 6 m (run 2.18 > 2: clamp).

### 4.6 Degenerate cases and how each is made deterministic

| Case | Why it happens | Made deterministic by |
|---|---|---|
| Rectangle / square ends | Simultaneous edge events at one point (degree-4 apex) | Canonicalisation: fuse within `QuantiseStep`, merge faces by `src_edge` |
| Rectilinear L split ties with an edge collapse (t = min(w,h)/2) | Structural: split time 8 = wing-end collapse time 8 [derived] | Same point-independent output: Y from planes, faces merged by source; oracle check |
| T with equal widths | Ridges equal; three events at (12, 4) | As above; topology hash taken after merging |
| Collinear vertices from module resampling | Building outlines are resampled per module | Dissolve before skeleton; refuse mixed weights on collinear runs |
| Zero weights | Node treats ≤ 0 as 1 [read] | ε + snap (A), closed form (B), or extend-and-clip (C) |
| Near-parallel edges in non-rectilinear plans | Long, nearly flat ridges; tolerance-sensitive | Normalise to unit bbox; `parallelismtol` fixed; S0 sweep |
| Pinch vertex in a region (tier touches at a corner) | Non-simple boundary | Region tracer takes the **rightmost turn**: two 100 m² loops, never one figure-8 [derived] |
| Floating-point coordinates (e.g. 20 − 3.048 = 16.951999999999998) | Setbacks in feet | Quantise every input to `QuantiseStep` before any test |
| Vertex order / start / winding of the input | Artist or upstream tool | Canonical winding + start vertex (§3); regions sorted by key |
| Pitch slider changes topology | Weighted skeleton is not stable under weight change (August §1.6) | Not hidden: detail attribute `topology_signature` changes, and the UI shows it |

**Canonicalisation, the last step of every AB::Roof cook:** fuse at `QuantiseStep` → delete faces with plan area
< `QuantiseStep²` → merge (dissolve shared edges) between faces with the same `src_edge` and `band` → sort prims by
(`region_id`, `band`, `src_edge`) and points by rounded position. **Topology hash** = SHA-1 of the sorted
(`src_edge`, `band`, rounded vertex list) per face. S4 requires the identical hash over 100 cooks, threaded and
single-threaded, and under input reorder / rewind / ±1e-4 perturbation.

---

## 5. Roof regions with holes — setback terraces

### 5.1 Flat terrace (the default)

- **Perimeter edges** → parapet: body of `ParapetThickness` × `ParapetHeight`, built by AB::Roof (it consumes deck
  area; Q2), coping by RoofTrim. The NYC default lives in a 6-inch window: BC 1510.8 requires ≥ 42 in on roofs
  < 20 % slope over 22 ft, and ZR 23-411(f) allows ≤ 4 ft [cited]. So `ParapetHeight` ∈ [1.067, 1.219] m for an NYC
  row. SF ≤ 4 ft and exempt; LA counted in height (§ 12.03) [cited]. That goes into `roof_region.csv`, not code.
- **Party edges** → parapet continues as a fire-wall parapet; the height rule is [UNVERIFIED: the IBC fire-wall
  parapet minimum was not looked up].
- **Abutment edges** → no parapet; an upstand (`Flashing`) of `UpstandHeight` (default 0.2 m: art direction; the
  code base-flashing height is [UNVERIFIED, not looked up]).
- **Deck** = region inset by `ParapetThickness` on Perimeter/Party edges only, 0 on Abutment edges.
  RING (30 × 20 podium, 10 × 6 tower centred): region **540**, deck **510.36**, parapet centreline **98.8**,
  abutment **32** [derived].
- **Street-wall setback** (ZR 23-433: ≥ 10 ft wide street, ≥ 15 ft narrow [cited]): tower flush at sides and rear
  gives a strip. STRIP10 region 30 × 3.048 = **91.44**, 3 perimeter edges + 1 abutment, deck (30 − 0.6)(3.048 −
  0.3) = **80.7912**. STRIP15 **137.16** / **125.5968** [derived]. The two sides of the strip are Perimeter: the
  parapet **returns**, which is what real setback terraces do.

### 5.2 Pitched skirt round a setback (mansard terrace)

When `SkirtOnAbutment` is on: Perimeter edges weight cot θ₁, Abutment edges weight 0 (ε). The band runs to
`BreakHeight`; the rest is a deck at the curb height. If the region is too narrow for the band (gap·tan θ₁ <
`BreakHeight`), the skirt runs into the tower wall at Y = gap·tan θ₁ with a Flashing edge and no deck. Hips form at
the region's convex corners and valleys at its reflex corners. This is the Paris / Second Empire setback storey,
and it falls out of the same operator with one weight rule.
RING at 70°, h = 3: run **1.091911**, deck at Y = 3 is **435.578006** m², skirt area **305.309487** [derived].
Oracle: with only Perimeter segments moving, t at the tower's side wall is 10 (the gap) [derived].

### 5.3 Courtyard roof (all edges move, including the hole)

A courtyard building's ring with a hip on every side: RING courtyard hip ridges **2.886751** (sides, 10 m wide)
and **2.020726** (front/back, 7 m deep), 8 faces, area **623.538291** [derived]. Same operator; `region_edge` is
Perimeter on the hole too (an open courtyard, not a tower). This is the courtyard case August §5.9 left
undesigned; the Alternating Reachability mode (U8) is what makes it work.

### 5.4 Narrow strips (ledges) and drainage

- Region narrower than `MinTerraceDepth` (default 1.2 m, art direction) → `is_ledge = 1`. Roof builds a sloped
  wash (a 1-band skirt to the wall, falling outward). Decks are emitted with `is_ledge = 1` so the dresser skips
  them.
- Drainage is out of scope except visible form. Optional in v001: `DeckSlope` (¼:12) as a single plane per deck
  falling to the lowest Perimeter edge. Crickets and scuppers are **INSERT** items for the dressing tool, placed
  from `DeckEdge` (`Parapet` edges facing `Rear` first).

---

## 6. Stages in detail

Every stage leaves the library shippable. Every stage writes a hython test that **can fail**: each assertion
names the defect that trips it (the `test_footprint_classify.py` rule). Expected values come from
`roof_reference_v001.py --json`.

**S0 — Probe `polyexpand2d` (½–1 day).** `probe_polyexpand2d.py` (hython, GUI closed) builds RECT, L, T, QUAD,
RING, an acute triangle (for U4) and the STRIP. It records U1–U11, the ε-sweep (ε = 1e-1…1e-5: ridge Y error, sliver
width, warnings) and 100-cook hashes. **Gate:** the U-table filled in with evidence; a recommended `GableEpsilon`.
If U3, U5 or U7 come back bad, the rectilinear closed form (§4.3) is promoted from fallback to the primary path for
rectilinear outlines before S4. **Artist looks at:** nothing.

**S1 — `AB::OutlineClassify` (1 day).** One detail wrangle, conventions from `footprint_classify.vex`, plus
vertex-attribute transport on reversal. **Gate:** parity with the reference on RECT, L, U, T, QUAD, the
collinear rectangle, the VEX "Rect CW" and an abstract-CCW rectangle (edge order exact; angles ±1e-6; convex
flags exact; outward test; angle sum). Reversal moves `edge_role` to the right edge. The six malformed inputs are
refused. **Regression:** none (new HDA). **Artist:** edge indices drawn as labels on a U — they run CCW from above,
starting at the bbox-min corner.

**S2 — `AB::Roof` Flat + parapet + decks (1–2 days).** **Gate:** deck areas RECT **84.36**, L **978.76**, U
**443.16**, T **306.36**, QUAD **88.426122** (t = 0.3; both the line-intersection and the closed form agree
[derived]); parapet volume = (A − deck)·h; zones only `Roof`, `Parapet`; ZoneAudit: 0 unnamed, 0 non-canonical;
`RoofDecks` carries every §2.7 attribute. **Artist:** the L's inner corner (the case the sphere method gets wrong)
and the QUAD's non-square mitres. This stage alone could replace the 14 inline copies, but replacing them is S8,
not S2.

**S3 — `AB::RoofRegions` + terraces (1–2 days).** **Gate:** the §5.1 numbers; PINCH (tower touching only at the
podium corner) leaves 600; the checkerboard gives two 100 m² regions; shuffle / rewind / rotate the start vertex of
every input and the output hash is identical. **Artist:** a three-tier stack (podium → setback → tower): parapets
return at the strip ends, none against the tower, flashing at its foot.

**S4 — Hip (1–2 days).** **Gate:** V1 area parity; every vertex on its source plane; ridge Y: RECT 2.309401,
L 5.773503 / 4.618802, U 2.886751 / 2.309401, T 2.309401, QUAD apex 2.410153 at plan (8.79599, 4.17451), RING
courtyard 2.886751 / 2.020726; faces = edges; valleys = reflex vertices (L 1, U 2, T 2); L edge census = August's
(2 ridges, 6 hips, 1 valley, 6 eaves) [cited]; L∞ oracle on all rectilinear cases; canonical hash stable. **Artist:**
the L's two ridge heights (correct, not a bug: August §1.7) and the T's single junction.

**S5 — Per-edge weights (1–2 days).** **Gate:** §4.4 numbers; auto gable ends 2 / 2 / 3 on L / U / T; the square's
tie-break honours `RidgeAxis`; a collinear run with mixed weights is refused; `Rake` edges present exactly on gable
walls. **Artist:** cross-gable L/T, the U's gabled legs, `roof_pitch` override on one wing (the August "match ridge
heights" case: the wing at 7.5:12 = 32.005° brings its ridge to the main ridge [cited §1.7]).

**S6 — Bands + catalog (2 days).** **Gate:** §4.5 and §5.2 numbers and the band-clamp case. `RoofForm` entries
read their row of `config/roof_typology.csv` (section grammar, weight rule, pitch window). Pitch is clamped to the
covering minimum (slate 4:12, asphalt 2:12, standing seam ¼:12; IRC R905 [cited]). **Artist:** mansard storey on a
setback ring; Dutch-Colonial gambrel.

**S7 — Overhang + `AB::RoofTrim` (2 days).** Overhang via the same node, outside offset (`outputoutside`), Y
continuing below the eave [inferred; probe in S0]. **Gate:** RECT o = 0.5: eave Y **−0.288675**, area
**135.099963**, ridge unchanged; **style invariance** (August V6): for every trim style the `RoofSurfaces`
bbox, slope histogram and topology hash are identical — only `RoofTrim` output differs; trims closed at mitres
(no gaps > `QuantiseStep`). Profiles come from FancyCurves Cornice / Mid Floor Trim (the clean styles) until the WM
catalog lands. **Artist:** coping on a parapet return, ridge caps over hips.

**S8 — Integrate into one building (2 days).** Recommended target: **SkyscraperGenerator**. Its `RoofStyle`
"Multi-Extrude" already *is* a two-tier crown, so the gain is visible. Append `RoofStyle` 3 "Tiered (Roof Tool)";
build the tier stack from the existing `inset`/`dist2`/`inset2`/`dist3` parms; leave 0–2 untouched. Feed the
**un-resampled** outline. **Gate:** for `RoofStyle` 0–2 at default and three non-default presets, before/after are
identical (bbox, prim count per zone, area per zone, sorted point-position hash). **Regression set:** the tool
itself; RooftopProcessor (reads its output names); ZoneAudit on the output. No other tool nests a building
(studies). **Artist:** setback crown with terraces vs the old stepped extrude.

**S9 — Zone migration (1 day, after Jordan rules).** `RoofPlane`, `BuildingRoof` → `Roof`; `RoofParapet` →
`Parapet`; RooftopProcessor's `delete1` reads `Roof` (and `RoofDecks` later). **Gate:** cook every building tool +
RooftopProcessor before/after; zone histograms differ only by the renames; `UE_MAT_Roof` groups updated in step.

---

## 7. Reference implementation and expected values

`U:/AB_Standardization/research/roof_reference_v001.py`, Python 3.11.9, standard library only. Contents:
classification with the house conventions; the rectilinear L∞ oracle; convex face clipping (Sutherland–Hodgman)
for the non-rectilinear quad; plane equations; the rectilinear region difference (coordinate compression → cells →
directed boundary → rightmost-turn loop tracing → collinear merge → `Perimeter`/`Abutment` with source edge);
mitred inset for decks; the gable-end rule. 38 assertion sites (several run once per case), each able to fail. **Two of my own check defects were
caught on the first run and fixed:** a half-step-offset grid that never sampled the exact ridge line, and picking
edge DE instead of EF for the August simultaneity check. The geometry code was right both times; the checks were
not. Output of the final run, verbatim:

```
==============================================================================
1. Conventions -- the shared classification layer (matches footprint_classify.vex)
==============================================================================
   area2 of footprint_classify's 'Rect CW' (0,0)(0,60)(100,60)(100,0) = -12000
   name   n  reflex  angle-sum  (n-2)*180   all normals outward?
   RECT   4      0    360.000    360.000   True
   L      6      1    720.000    720.000   True
   U      8      2   1080.000   1080.000   True
   T      8      2   1080.000   1080.000   True
   QUAD   4      0    360.000    360.000   True
   QUAD interior angles: 81.870, 108.435, 92.224, 77.471

==============================================================================
2. Oracle cross-check against the August 2026 L-plan table (roof_typology_and_math.md s1.7)
==============================================================================
   ( 4,40)  August  2.00   L-inf oracle  2.00
   ( 8,30)  August  4.00   L-inf oracle  4.00
   (20, 4)  August  2.00   L-inf oracle  2.00
   ( 8,12)  August  4.00   L-inf oracle  4.00
   (10,10)  August  5.00   L-inf oracle  5.00
   (22,10)  August  5.00   L-inf oracle  5.00
   ( 8,36)  August  4.00   L-inf oracle  4.00
   (16,30)  August  0.00   L-inf oracle  0.00
   grid max of t over the L = 10.0000 at (10.0, 10.0)  (August: main ridge t = 10)
   naive min-of-planes at (4,40) = -10.00  (must NOT be used: dips below the eave)

==============================================================================
3. Expected values at pitch 30 deg (tan = 0.577350, 1/cos = 1.154701)
==============================================================================
   RECT plane equations, hip (Y = A*x + B*z + C):
      Edge_01 (0.0, 0.0)->(0.0, 8.0):  A=+0.577350  B=-0.000000  C=-0.000000
      Edge_02 (0.0, 8.0)->(12.0, 8.0):  A=+0.000000  B=-0.577350  C=+4.618802
      Edge_03 (12.0, 8.0)->(12.0, 0.0):  A=-0.577350  B=-0.000000  C=+6.928203
      Edge_04 (12.0, 0.0)->(0.0, 0.0):  A=+0.000000  B=+0.577350  C=-0.000000
   L edges (house order): Edge_01 (0.0, 0.0)->(0.0, 44.0), Edge_02 (0.0, 44.0)->(16.0, 44.0), Edge_03 (16.0, 44.0)->(16.0, 20.0), Edge_04 (16.0, 20.0)->(32.0, 20.0), Edge_05 (32.0, 20.0)->(32.0, 0.0), Edge_06 (32.0, 0.0)->(0.0, 0.0)
   QUAD hip apex/ridge node at (8.79599, 4.17451), t = 4.174507
   QUAD faces (source edge: vertex count, plan area): E1: 3v 13.3421, E2: 4v 31.1780, E3: 3v 19.2435, E4: 4v 36.7364
   QUAD triangular faces (gable candidates by the face rule): [1, 3]

==============================================================================
3b. Flat roof decks: footprint inset by the parapet thickness t = 0.3
==============================================================================
   RECT  A=  96.0000  P= 40.0000  deck(line-intersection)= 84.360000  deck(formula)= 84.360000
   L     A=1024.0000  P=152.0000  deck(line-intersection)=978.760000  deck(formula)=978.760000
   U     A= 480.0000  P=124.0000  deck(line-intersection)=443.160000  deck(formula)=443.160000
   T     A= 336.0000  P=100.0000  deck(line-intersection)=306.360000  deck(formula)=306.360000
   QUAD  A= 100.5000  P= 41.4710  deck(line-intersection)= 88.426122  deck(formula)= 88.426122

==============================================================================
4. Roof regions = lower footprint - upper footprint (rectilinear difference)
==============================================================================
   RING: 1 region(s)
     region 0: area 540.0000  holes 1  perimeter-edge length 100.0000  abutment length 32.0000
       outer: (0.0, 0.0)->(0.0, 20.0) Peri#1  (0.0, 20.0)->(30.0, 20.0) Peri#2  (30.0, 20.0)->(30.0, 0.0) Peri#3  (30.0, 0.0)->(0.0, 0.0) Peri#4
       hole : (10.0, 7.0)->(20.0, 7.0) Abut#0  (20.0, 7.0)->(20.0, 13.0) Abut#0  (20.0, 13.0)->(10.0, 13.0) Abut#0  (10.0, 13.0)->(10.0, 7.0) Abut#0
   STRIP10: 1 region(s)
     region 0: area 91.4400  holes 0  perimeter-edge length 36.0960  abutment length 30.0000
       outer: (0.0, 16.951999999999998)->(0.0, 20.0) Peri#1  (0.0, 20.0)->(30.0, 20.0) Peri#2  (30.0, 20.0)->(30.0, 16.951999999999998) Peri#3  (30.0, 16.951999999999998)->(0.0, 16.951999999999998) Abut#0
   STRIP15: 1 region(s)
     region 0: area 137.1600  holes 0  perimeter-edge length 39.1440  abutment length 30.0000
       outer: (0.0, 15.428)->(0.0, 20.0) Peri#1  (0.0, 20.0)->(30.0, 20.0) Peri#2  (30.0, 20.0)->(30.0, 15.428) Peri#3  (30.0, 15.428)->(0.0, 15.428) Abut#0
   PINCH: 1 region(s)
     region 0: area 600.0000  holes 0  perimeter-edge length 100.0000  abutment length 0.0000
       outer: (0.0, 0.0)->(0.0, 20.0) Peri#1  (0.0, 20.0)->(30.0, 20.0) Peri#2  (30.0, 20.0)->(30.0, 0.0) Peri#3  (30.0, 0.0)->(0.0, 0.0) Peri#4
   PINCH-INTERNAL (two upper blocks on a checkerboard): 2 regions, areas 100.0, 100.0

==============================================================================
5. Expected-values table (the Houdini gates compare against these)
==============================================================================
   case           form          quantity                          value   formula
   RECT           Hip           plan_area                     96.000000   W*D
   RECT           Hip           ridge_Y                        2.309401   (min(W,D)/2)*tan(p)
   RECT           Hip           ridge_length                   4.000000   |W-D|
   RECT           Hip           roof_area                    110.851252   A/cos(p)
   RECT           Hip           face_count                     4.000000   one face per edge
   RECT           Hip           hip_plan_length                5.656854   (D/2)*sqrt2
   RECT           Gable         ridge_Y                        2.309401   (D/2)*tan(p), w=0 on the short edges
   RECT           Gable         ridge_length                  12.000000   W
   RECT           Gable         roof_area                    110.851252   A/cos(p)  (w=0 faces have zero plan area)
   RECT           Gable         gable_wall_area_each           9.237604   D*ridge/2
   RECT           Shed          high_wall_Y                    4.618802   D*tan(p): eave on one long edge, w=0 on the other three
   RECT           Shed          roof_area                    110.851252   A/cos(p)
   RECT           Mansard       lower_run                      1.091911   h1/tan(70)
   RECT           Mansard       curb_Y                         3.000000   h1
   RECT           Mansard       ridge_Y                        4.058458   h1+(D-2r1)/2*tan(20)
   RECT           Mansard       lower_plan_area               38.907352   A-(W-2r1)(D-2r1)
   RECT           Mansard       roof_area                    174.514214   sum band plan/cos(band pitch)
   RECT           MansardDeck   deck_area                     57.092648   flat deck at h1
   RECT           Gambrel       break_run                      1.171573   R - R/sqrt2
   RECT           Gambrel       break_Y                        2.828427   R/sqrt2
   RECT           Gambrel       ridge_Y                        4.000000   R = span/2
   RECT           Gambrel       roof_area                    146.950438   bands at 67.5 / 22.5 deg
   L              Hip           plan_area                   1024.000000   shoelace
   L              Hip           ridge_Y_main                   5.773503   (20/2)*tan(p)
   L              Hip           ridge_Y_wing                   4.618802   (16/2)*tan(p)
   L              Hip           roof_area                   1182.413351   A/cos(p)
   L              Hip           face_count                     6.000000   one per edge
   L              Hip           valley_count                   1.000000   one per reflex vertex
   L              Hip           roof_area_6in12             1144.866804   August: 1144.8668
   L              CrossGable    ridge_Y_main                   5.773503   unchanged by gabling
   L              CrossGable    roof_area                   1182.413351   A/cos(p)
   L              CrossGable    wing_gable_apex_Y              4.618802   (16/2)*tan(p) at the wall
   U              Hip           plan_area                    480.000000   30*20 - 10*12
   U              Hip           ridge_Y_legs                   2.886751   (10/2)*tan(p)
   U              Hip           ridge_Y_base                   2.309401   (8/2)*tan(p)
   U              Hip           roof_area                    554.256258   A/cos(p)
   U              Hip           face_count                     8.000000   one per edge
   U              Hip           valley_count                   2.000000   one per reflex vertex
   T              Hip           plan_area                    336.000000   24*8 + 8*18
   T              Hip           ridge_Y                        2.309401   bar and stem both 8 wide: ONE ridge height
   T              Hip           roof_area                    387.979381   A/cos(p)
   T              Hip           face_count                     8.000000   one per edge
   T              Hip           valley_count                   2.000000   one per reflex vertex
   QUAD           Hip           plan_area                    100.500000   shoelace
   QUAD           Hip           apex_Y                         2.410153   tan(p) * max over skeleton nodes of min line distance
   QUAD           Hip           roof_area                    116.047404   A/cos(p)
   QUAD           Hip           face_count                     4.000000   one per edge
   RECT           FlatParapet   deck_area                     84.360000   A - P t + (convex-reflex) t^2
   L              FlatParapet   deck_area                    978.760000   A - P t + (convex-reflex) t^2
   U              FlatParapet   deck_area                    443.160000   A - P t + (convex-reflex) t^2
   T              FlatParapet   deck_area                    306.360000   A - P t + (convex-reflex) t^2
   QUAD           FlatParapet   deck_area                     88.426122   A - P t + t^2 * sum cot(angle/2)
   RECT           HipOverhang   eave_Y                        -0.288675   -o*tan(p), o = 0.5
   RECT           HipOverhang   roof_area                    135.099963   (W+2o)(D+2o)/cos(p)
   RECT           HipOverhang   ridge_Y                        2.309401   unchanged by the overhang
   RING           FlatTerrace   deck_area                    510.360000   (30-2t)(20-2t)-60, t=parapet thickness
   RING           FlatTerrace   parapet_centreline_len        98.800000   2*((30-t)+(20-t))
   RING           FlatTerrace   abutment_len                  32.000000   tower perimeter
   RING           SkirtMansard  skirt_run                      1.091911   3/tan(70)
   RING           SkirtMansard  deck_area_at_3m              435.578006   (30-2r)(20-2r)-60
   RING           SkirtMansard  skirt_roof_area              305.309487   skirt plan / cos(70)
   RING           CourtyardHip  ridge_Y_sides                  2.886751   (10/2)*tan(p)
   RING           CourtyardHip  ridge_Y_front_back             2.020726   (7/2)*tan(p)
   RING           CourtyardHip  face_count                     8.000000   4 outer + 4 hole edges
   RING           CourtyardHip  roof_area                    623.538291   A/cos(p)
   STRIP10        FlatTerrace   region_area                   91.440000   30*setback
   STRIP10        FlatTerrace   deck_area                     80.791200   (30-2t)(setback-t): parapet on 3 sides, none on the abutment
   STRIP15        FlatTerrace   region_area                  137.160000   30*setback
   STRIP15        FlatTerrace   deck_area                    125.596800   (30-2t)(setback-t): parapet on 3 sides, none on the abutment

==============================================================================
6. Degenerate cases -- facts the plan relies on
==============================================================================
   L: split time of the reflex vertex = 8.0, collapse time of the wing end = 8.0  -> simultaneous: True
   square 10x10: gable candidates by the face rule = [1, 2, 3, 4]  (all four: a pyramid; the gable pair needs a deterministic tie-break)
   T (bar 8 = stem 8): ridge heights equal -> the junction is a degree-4 node at (12,4); polyexpand2d may emit it as two degree-3 nodes joined by a zero-length edge.

ALL CHECKS PASSED
```

Notes on reading it:
- The test pitch is 30° throughout. The L also carries the 6:12 area to tie it to August.
- Mansard/gambrel/skirt numbers are **closed-form band arithmetic** checked for plan-area parity; they do not run a
  skeleton. They are exact for rectangles and rings because their inner offsets are rectangles.
- The QUAD's apex comes from exact half-plane clipping of a convex polygon, not from the L∞ oracle (which applies
  to rectilinear outlines only).
- `--json` writes every value plus the canonical outlines, plane coefficients and region loops. **That file is
  generated by S0, never hand-edited.**

---

## 8. Risks, open questions, and what is left out

### 8.1 Risks (with the stage that retires each)

| Risk | Likelihood | Retired by |
|---|---|---|
| `polyexpand2d` ε-weights unstable on general outlines | Medium (doc warns of parallel sensitivity [read]) | S0 sweep; fallback C (extend-and-clip) |
| Face → source-edge association not exposed (U3) | Medium | Geometric recovery via `edgedist ≈ 0` |
| Topology flicker at ties across machines | Medium | Canonicalisation + plane heights + hash gate |
| Building outlines arrive resampled into modules | **Certain** (Downtown, Apartment) | Dissolve collinear in OutlineClassify; S8 feeds the un-resampled outline |
| Zone rename empties RooftopProcessor | Certain if done casually | S9 only, with before/after cooks |
| Four nested cooks per building per roof | Low | Profile at S8; merge RoofRegions into Roof if needed |
| The tier-stack contract is being designed elsewhere and differs | Medium | Q8: agree attribute names before S3 |

### 8.2 Open questions for Jordan (each answerable in a sentence)

1. **Q1** Four tools (OutlineClassify, RoofRegions, Roof, RoofTrim), or fold RoofRegions into Roof?
2. **Q2** Parapet *body* in `AB::Roof` (my recommendation: it is a dimension and consumes deck area) or in RoofTrim
   with the coping?
3. **Q3** Flat decks and walkable terraces: both `Roof`, or terraces get a new `Terrace` zone?
4. **Q4** Gable-end triangles and mansard steep faces: `Walls` (as Victorian does) or a new `GableWall`?
5. **Q5** Approve the trim zone names `Coping`, `Fascia`, `Soffit` (retiring `Underside`), `RidgeCap`, `Flashing`,
   `Gutter`, or name them yourself?
6. **Q6** Pitch in degrees in the UI, or rise-in-12?
7. **Q7** Flat roofs exactly flat by default, or ¼:12 drainage on?
8. **Q8** Is the tier-stack tool being designed by another agent? Can I fix `tier` / `tier_top` / vertex
   `edge_role` as its contract?
9. **Q9** First integration target: SkyscraperGenerator (its Multi-Extrude is already a two-tier crown) or
   DowntownBuilding?
10. **Q10** Zone migration (`RoofPlane`/`BuildingRoof`/`RoofParapet`) in the same release as S8, or a separate
    release?
11. **Q11** If the probe shows ε-gables are unstable, is a rectilinear-only exact path acceptable for v001, with
    non-rectilinear gables via extend-and-clip?
12. **Q12** Default eave overhang for pitched roofs (0.3 m? 0.5 m?)?
13. **Q13** Should the Skyscraper barrel vault become an arc band in AB::Roof (S6+), or stay where it is?
14. **Q14** Where an upper tier overhangs the tier below (cantilever), skip it with a warning in v001?

### 8.3 Deliberately left out of v001

- **SWEEP** (sawtooth, monitor, folded plate): IndustrialBuildings' section-skin already does it.
- **INSERT** (dormers, bulkheads, tanks, chimneys, skylights): existing props + the dressing tool. Dormers follow
  rooms, which the outline does not know (August §1.9).
- **Dressing / WFC**: only the hand-off (§2.7) is defined.
- **Framing** (rafters, trusses, ridge beams below 3:12): the skeleton is a surface, not a framing plan (August §5.4).
- **VARIATION** (sag, patching, re-covering): after verification, later.
- **Zoning envelopes**: the tier stack is an input; the roof tool does not compute setbacks (August §5.8).
- **Arcs** (barrel, dome, bell-cast), **butterfly**, **saltbox**, **jerkinhead**, **hip-with-gablet**: later
  appends to `RoofForm`; the band mechanism already supports them.
- **Cantilevered upper tiers, sloping sites, curved outlines** beyond resampled polylines.
- **Materials, UVs, LODs** beyond zone names.

### 8.4 What the approach cannot do (August §5 still stands; additions)

- Real roofs are often not straight skeletons (Ren et al. [cited]). Accretion (a 1910 wing on an 1880 house) needs a
  dated massing decomposition upstream.
- **The closed form is rectilinear-only.** A 3° skew in an otherwise orthogonal plan drops it to the
  `polyexpand2d` path, with its tolerance sensitivity. Near-rectilinear outlines could be snapped (an art-direction
  choice, not a default).
- **A pitch slider can pop the topology** under weighting. v001 makes it visible (`topology_signature`), not smooth.
- **Gable detection by "triangle face" is a convention**, not architecture. A long building may want hips on its
  ends anyway; `roof_gable` per edge is the override.

---

## Sources

**Houdini (accessed 2026-11-30)**
- SideFX, *PolyExpand 2D* (Houdini 22.0): https://www.sidefx.com/docs/houdini/nodes/sop/polyexpand2d.html. Every
  [read] quotation in §4.1. No internal parameter names on the page.
- SideFX, *Boolean* (Houdini 22.0): https://www.sidefx.com/docs/houdini/nodes/sop/boolean.html. Treat As
  Solid/Surface; "A inside/outside B" groups. Relevant only if RoofRegions handles non-rectilinear differences
  natively (Boolean of a Surface A against a Solid B, keep "A outside B") [inferred; S3 probe].
- Search for a native H22 straight-skeleton roof SOP found none: only Labs nodes (excluded from the output path by
  house rule) and community HDAs ([Labs Straight Skeleton 2D](https://www.sidefx.com/docs/houdini/nodes/sop/labs--straight_skeleton_2D.html),
  [Fast Straight Skeleton 3D forum thread](https://www.sidefx.com/forum/topic/101499/?page=1),
  [Roof modeling forum thread using polyexpand edgedist](https://www.sidefx.com/forum/topic/50292/)).

**AssetBash internal (read 2026-11-30)**
- `networks/CommercialSignGenerator.md` l.1069–1071 (the one `polyexpand2d` instance and its stored parm names);
  `U:/AB_Standardization/polyexpand_scan.log` (155 tools scanned: polyexpand2d ×1, straightskeleton ×0, polyoffset ×0).
- `vex/footprint_classify.vex`, `test_footprint_classify.py` (conventions and malformed-input list).
- Studies: DowntownBuilding, DestructionBuilding, ApartmentRow, VictorianHouses, IndustrialBuildings,
  SkyscraperGenerator, FuturisticBuildings, RetailBuildings, ResortGenerator, CityGenerator, RooftopProcessor,
  StairwayTops, RooftopMechanicals, SkylightGenerator, WaterTankGenerator, DomeGenerator, LowWalls, FancyCurves,
  MetalExtrusionMaker. Network files grepped for roof nodes: SkyscraperGenerator (`Process_Roof/*`),
  RetailBuildings (`/CreateRoof`), CityGenerator (`CreateBuilding_HR/CreateRoof`), FuturisticBuildings
  (`Building_001`), ResortGenerator (`/CreateModules/Roof`), DestructionBuilding (`/Classical/ProcessRoofs`).
- `research/building_plans.md` (skeleton reuse for corridors), `research/footprint_plan.md`,
  `research/roof_typology_and_math.md` (all [cited] code material: NYC ZR 23-411/412/433, BC 1510.8; SF § 260; LAMC
  12.03, 12.21.1; IRC R905; with its own source list and access dates).
