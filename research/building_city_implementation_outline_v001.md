# Implementing the building research in the AssetBash tools — outline v001

2026-12-01. **An outline for Jordan to approve or redirect. Nothing here is built yet.** It turns six research
documents and their skeptic reviews into a build order, using only what the reviews kept.

Sources:
- `roof_typology_and_math.md` (Aug)
- `building_plans.md` (Aug)
- `footprint_plan.md` (Aug)
- `massing_and_section_v001.md` + review
- `architecture_rules_v001.md` + review
- `wfc_decoration_rooftops_v001.md` + review
- `roof_build_plan_v001.md` + review
- `core_typology_and_houses_v002.md`

---

## 0. Ground rules carried over from the reviews

1. **Keep the existing wall mechanics.** Footprint → walls → equal modules no wider than `ModuleWidth` → fixed
   corner pieces → ground / middle / top bands → openings. The two claims that would have forced a rewrite were
   both refuted by the massing review: modules as an ordered per-wall list, and footprints as bay-grid cells.
   Woolworth is reproduced exactly by equal modules plus fixed corners.
2. **Allowed extensions, each with a measured reason:**
   - a per-axis `ModuleWidth` (distribution centres: 3 of 5 end walls are mis-bayed with one width);
   - a module computed from a part (VDL: a 3'-0" casement + 3 in);
   - several roof heights over one footprint (Jacobs, Eames).
3. **Build once, share everywhere.** Outline classification (per-vertex angle and convexity, per-edge length,
   direction, normal and role) serves footprints, massing and roofs. It is stage 1 of everything.
4. **Every stage has a measured gate** (parity, area, Euler/turning-number, ZoneAudit), and existing menus stay
   append-only.
5. **Typology / style / variation stay separate.** Swapping style must leave every tier's bounding box and
   module count byte-identical, so that becomes a test.

---

## 1. Phase A — the shared base (weeks 1–2)

| Step | Builds | Uses research | Gate |
|---|---|---|---|
| A1 | **Winding canonicaliser + `AB::OutlineClassify`**: one polyline per edge, `Wall_NN` / `Corner_NN` with `Corner_i` between `Wall_i` and `Wall_i+1`, convex/reflex as attributes | footprint_plan §2, §6b; roof_build_plan S1 | Matches the Python reference on 8 outlines; angle sum (n−2)·180; rejects the 6 malformed inputs; legacy group names still emitted |
| A2 | **Repoint `BuildingFootprintGenerator`** to A1 and add footprints **U, T, Cross, Courtyard, Chamfered, Angled** (menu appended; entries 0–2 unchanged) | footprint_plan Phases 0–4; massing §3 CARVE / CORNER | Parity on shapes 0–2 against the Phase-0 baseline; the L inner corner treated as reflex |

**Why first:** every later stage reads the classification. Today 277 nodes make three shapes, and the L's
corner is malformed (`footprint_plan.md` §6c).

---

## 2. Phase B — tiers, flat roofs and terraces (weeks 3–5): the first visible win

The reviewed build order. This is the Empire State problem solved for flat-roofed tiers.

| Step | Builds | Uses research | Gate |
|---|---|---|---|
| B1 | `AB::Roof` — **flat + parapet + walkable deck** on one outline | roof_build_plan S2 | Deck areas RECT 84.36 / L 978.76 / U 443.16 / T 306.36 (t = 0.3); zones only `Roof`, `Parapet`; ZoneAudit clean |
| B2 | `AB::RoofRegions` — **tier stack → terrace regions** (lower footprint minus upper), edges classed `Perimeter` / `Abutment` | roof_build_plan S3; massing tier stack | RING 540 m², STRIP 91.44 / 137.16, PINCH 600, checkerboard 2 × 100 |
| B3 | **A hand-authored three-tier building on `DowntownBuilding`**: per-tier footprint (an inset of the tier below) + floor range + floor type, each tier sent through the existing wall mechanics | massing §3 OFFSET; reviews: DowntownBuilding already publishes the un-resampled outline | Each tier's walls valid; terraces = B2 regions; no change to single-tier output (parity) |
| B4 | **Rooftop / terrace dressing by packing**, not WFC: reserve the bulkhead + access path + parapet strip, then pack units sized to their zone. Use a **1D sequencer for thin setback rings** | WFC review | Zero clearance violations; reachability 100 % with an access check; frequencies match weights; works on a 4 m ring |

**The decision Jordan must make before B3** (the open question from the massing review): when a tier's wall
gets a different equalised module width (because the wall is shorter), how do windows line up between tiers?
Three options:
- **(a) Align from the centre:** accept that end bays differ.
- **(b) Lock the module width from the tier below, and let the corner piece absorb the remainder.** This is
  Vitruvius's corner contraction and Mies's narrow panes; `architecture_rules` §1.8 calls it the "slack
  element".
- **(c) Allow misalignment.** Some real setbacks do this: Empire State strips are "rearranged" at setbacks.

**Recommendation: (b)**, with the slack given to the existing corner piece. It needs no new mechanics.

---

## 3. Phase C — pitched roofs (weeks 6–9)

| Step | Builds | Gate |
|---|---|---|
| C0 | `polyexpand2d` probe (hython, no HDA) | Answers U1–U11; ε-weight convergence; 100-cook topology hash stable |
| C1 | Hip, uniform pitch | Σ area·cos θ = A; vertices on edge planes ±1e-4 m; rectilinear cases match the L∞ oracle |
| C2 | Per-edge weights: gable, shed, cross-gable | Ridge/gable values from roof_build_plan §7. **Use the event simulator, not the closed form, as the oracle once gables appear** (the review found 4.6 m and 8.5 m errors) |
| C3 | Bands: mansard, gambrel, skirt-mansard round a setback (the Haussmann comble; NYC dormer band) | Values from §7 |
| C4 | `AB::RoofTrim` — coping, cornice, fascia, ridge caps from the moulding grammar | **Style invariance**: roof bbox and slope histogram identical across trim styles |

**Not first:** integrating into `SkyscraperGenerator`. It has four copied style subnets, one with no Output
node. Do the first integration on `DowntownBuilding`.

---

## 4. Phase D — the facade layer (in parallel with C)

| Step | Builds | Uses research |
|---|---|---|
| D1 | **Bay rhythm as a palindromic string** over bay types (A B B C B B A), plus **slack at both ends** (the reviews say every cited precedent uses two slack elements, not one) | architecture_rules; review corrections |
| D2 | **Floor-type list independent of tiers**: ground / base / mid / top / mechanical / crown / skylobby (Hancock changes use inside one taper; Barclay-Vesey puts a plant floor at a tier break). Base and top counts as integers, not ratios | massing §4.2, §7 |
| D3 | **Facade-composition catalogue keyed by storey count** — Longstreth's eleven types (two-part commercial 2–4 storeys; two-part vertical ≥ 4 with a 1–2 base; three-part with a 1–3 capital) | core_typology v002 §1.8 |
| D4 | **Street / garden facade policies**: a separate opening ratio and infill per face class (the tools already classify z1 front / z2 back) | core_typology §3.6 axis 4 |
| D5 | **Module from a part** (optional input): `ModuleWidth = window unit + mullion/column` | core_typology §3.3 (VDL) |
| D6 | Signs, lights, awnings and fire escapes on **named slots of the bay grid** (grammar, not WFC); storefront runs by the 1D sequencer | WFC study (b), (d) |

---

## 5. Phase E — type presets (catalog rows, not new tools)

A **type record = the governing constraint in units**, read by the existing tools (the CSV + Python-SOP
catalog pattern). The values come from `core_typology_v001.json` / v002 additions; **sourced cells only, and
unsourced cells are flagged in the UI, never silently defaulted**.

| Preset | Inputs that set the size | Tool |
|---|---|---|
| Distribution centre | `depth = k × 60 + n × column depth` (k = 2 cross-dock / 1 rear-load); per-axis modules; clear 32–40 ft; 9 × 10 dock doors | IndustrialBuildings + per-axis module (§0.2) |
| Bowstring warehouse | span; rise 0.134 × span (TECO/Tim-era only); truss bay = side-wall module | IndustrialBuildings (section sweep) |
| Two-part commercial block | 25-ft lot (NYC, sourced); 2–4 storeys; bulkhead 18–30 in | DowntownBuilding + D3 |
| US tract house | 24–25 × 28–32 ft; 50–60 ft lot; entry on the street face | VictorianHouses / a new house preset |
| Dingbat | lot width; tuck-under parking; 2–3 storeys | ApartmentRow |
| Chicago courtyard walk-up | U to the street; 3 storeys + raised basement; courts 20–40 % of site | ApartmentRow + CARVE(U) from A2 |
| Zoning envelopes (NYC 1916 m-districts; NYC contextual; Chicago 1923 volume; LA 150 ft + exempt tower; Paris 1859 comble) | the rule numbers from massing §1 | a solver that **writes a tier program** (Phase F) |

---

## 6. Phase F — generated massing and the city (after B is proven)

1. **Massing program (JSON)** → tiers. The schema is in massing §6, trimmed by the review: tiers + a separate
   floor-type list + a crown attribute. Hand-authored first; this is where an AI writing from a text brief
   plugs in.
2. **Envelope solver** (Ferriss's pipeline): `ENVELOPE` (the roof `SKELETON` at steep weights) → quantise to
   storeys and module → prune tiers whose rentable area after the core is below a threshold. Output = a
   massing program, not geometry, so it goes through the same tested path.
3. **City layer:** lot subdivision → per-lot type preset → massing program → building, with the **Japanese
   road-frontage rule** (≥ 2 m on a ≥ 4 m road; lot line 2 m from the centre of narrower roads) and US plat
   rules as lot-validity checks. Sidewalks and plazas go to `SidewalkProcessor`; roofs to `RooftopProcessor`.

---

## 7. Residential plans (the Ellwood track), when Jordan wants interiors

From `building_plans.md`:
- circulation first;
- servant spaces stacked;
- served spaces hung off them;
- the wet stack continuous;
- egress as the switch: `two_stair` vs `point_access`.

From the architects:
- partitions on module or mid-module (Ellwood CSH 18);
- several ceiling heights per footprint (Jacobs);
- courts as negative cells (Eames, CSH 16/17).

It starts as an **exterior-only** reading (where the windows and the entry go) and does not need full plans.

---

## 8. What the tools cannot do yet (so presets must not pretend)

- Non-vertical walls beyond a planar batter.
- Ramps and split levels.
- Two floor heights side by side in one tier.
- 3D module aggregations (Habitat 67).
- Ornamental crowns (Chrysler; these are `INSERT` catalogue objects).
- Anything whose type record cell is unsourced.

---

## 9. Decisions needed from Jordan

1. **Window alignment across tiers:** option (b) recommended (§2).
2. **Per-axis `ModuleWidth`:** approve as the one structural extension to the wall mechanics.
3. **First integration target:** `DowntownBuilding` (recommended) rather than `SkyscraperGenerator`.
4. **Release scope:** Phases A–B in Release 1's building set, or after it? Release 1 is currently 17 prop and
   door/window tools with no building tools.
