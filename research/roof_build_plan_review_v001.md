# Roof Build Plan v001: adversarial review

**Reviewed:** `roof_build_plan_v001.md` and `roof_reference_v001.py` (neither was edited). **Date:** 2026-11-30.
**Evidence script:** `roof_build_plan_review_v001.py` in this folder (Python 3.11, standard library). Run it to
reproduce every number below. Houdini was not run.

## Verdict: BUILD WITH CONDITIONS

S1 to S3 (classification, flat roof with parapet and decks, terrace regions) can start now. They do not touch
`polyexpand2d`, and every gate number they use is correct (I re-derived 25 of them independently). Do not start
S4 or later, and do not treat the rectilinear closed form as an oracle or a fallback, until conditions 1 to 6 are met.

**Conditions**
1. **Restrict the closed form (§4.3) to uniform weights.** With some edges at weight 0 it gives wrong roofs
   (finding 1). Change the plan's text "handles zero-weight edges by leaving them out of the minimum [derived]".
   Either limit it to the cases that were checked (gable or shed edges whose two ends are both convex corners), or
   drop it as the S5 oracle.
2. **Choose the S8 target again, or rescope S8 for SkyscraperGenerator as it really is** (finding 2). That means
   four `switch_RoofStyle` copies to patch, three non-rectilinear plan shapes, one style with no Output node, and no
   published outline that has not been resampled. DowntownBuilding already publishes that outline as
   `BuildingTrimLineOut`.
3. **Finish the S9 consumer list and its gate** (finding 3). Add ApartmentRow's `delete18` → `RoofPlaneTrans`
   → `bbox(D_YMAX)` prop placement and its three `unreal_material` groups. Add CityGenerator's `HR_/MR_/LR_Roof`
   and Futuristic's `Roofs`. Add a position check to the gate.
4. **Specify how the terrace deck is built and how mixed collinear runs are handled** before the S3 gate
   (finding 4).
5. **Exempt vertical faces from the "delete faces with plan area < QuantiseStep²" step** (finding 5). Fix the U5
   offset formula (finding 6).
6. **In S0, test coincidence tolerance together with ε** (finding 7). Replace the reference's check that cannot
   fail (finding 8).

---

## Findings, ranked by the cost of being wrong

### 1. The closed form is wrong once some edges have weight 0. CONFIRMED

**Claim** (Summary point 3, repeated in §4.3): "It reproduces every height in August's L-plan table exactly,
handles holes, and handles zero-weight edges by leaving them out of the minimum [derived]." Also, from §4.3: "A
stationary edge contributes nothing to the erosion, so it drops out of the minimum."

**Why it fails.** The "erosion by a square" argument holds only when **every** edge moves at the same speed. A
weight-0 edge does not erode at all, so the wavefront is no longer an erosion and the argument no longer applies.
Removing the edge from the minimum lets a moving segment's L∞ "corner" term (`max(perp, beyond-the-end)`) reach
round a reflex corner, or behind the segment itself.

I built an exact kinetic straight-skeleton simulator (section C of the script: per-edge line speeds, edge-collapse
and split/merge events, arrival time by bisection). It reproduces the August L everywhere, to 6e-12. Against it:

| Case (the plan's L, pitch 30°) | Point | Simulated t | Plan's closed form t | Height error |
|---|---|---|---|---|
| Edge_04 (16,20)→(32,20) at w = 0 (vertical edge at the reflex vertex) | (12, 18) | 12.0 | 4.0 | **4.62 m** |
| same | (10, 19.9) | 10.0 | 6.0 | 2.31 m |
| Edge_03 (16,44)→(16,20) at w = 0 (`roof_gable = 1` on a wing side) | (15.36, 20.62) | ≈15.4 | ≈0.7 | **8.5 m** |

The (10, 19.9) case is also proved without the simulator (script D1). Before t = 8 no event occurs, and the true
wavefront is just the polygon of offset lines, `(t,t)(32−t,t)(32−t,20)(16−t,20)(16−t,44−t)(t,44−t)`. I checked
that it is simple at t = 1, 3, 6 and 7.99, and it still **contains** (10, 19.9) at t = 6, 7 and 7.99. The closed
form says that point was reached at t = 6.

**Shed** (§4.4: "weight 0 on every edge except the eave"), on the L with the eave on Edge_05 (x = 32). At
(14, 43) the closed form gives t = 23. The only moving plane gives t = 18. So the vertex lies on **no** source plane
(D2), and the plan's own S4/S5 gates ("every vertex on its source-edge plane" and "vertices = L∞ oracle") cannot
both pass. With the eave on the inner Edge_04, the wing is behind the only moving edge and is never swept, yet the
closed form still returns t = 20 there (D2b).

**What I could not break.** Every weighted case in the plan's own gate set agrees with the simulator to 6e-12:
RECT gable, RECT shed, L cross-gable, U gabled legs, T cross-gable, and a shed on the L with the eave on z = 0
(script C2). Their weight-0 edges all have convex corners at both ends. That is why the reference passed.

**Consequence.** S5 runs ahead with a wrong oracle. A correct `polyexpand2d` result on any plan with a gable or
shed edge at a reflex corner fails the gate. Worse, if S0 promotes the closed form to the primary path, wrong roofs
ship: a surface wrapped round a reflex corner or lying on no edge's plane, with errors of metres.
`GableRule = 1` (from the attribute) and `ShedEave` (any edge index) make these inputs reachable from the UI.

### 2. S8 integration target: SkyscraperGenerator is not the tool the plan describes. CONFIRMED (structure); consequence PLAUSIBLE

**Claim** (S8): "Append `RoofStyle` 3 'Tiered (Roof Tool)'; build the tier stack from the existing
`inset`/`dist2`/`inset2`/`dist3` parms; leave 0–2 untouched. Feed the **un-resampled** outline."

**What the network and the study show:**
- `RoofStyle` is read by **four** switch copies:
  `/Skyscraper_0{1,2,3,4}/ProcessBuilding/ProcessFloors/Process(_)Roof/switch_RoofStyle`, each with
  `input = ch("../../../../../RoofStyle")` and only three inputs (`networks/SkyscraperGenerator.md` lines 1930,
  3017, 4521, 7009). Appending menu entry 3 without wiring input 3 into all four gives a menu longer than its switch
  (grammar trap T5). The plan never mentions the four copies (grammar T19, study §4).
- Style 02 has **no Output node** (study §4, T2). Its roof bypasses naming, Unreal materials and UVs.
- Only Style 01 is rectilinear. 02 is a rectangle plus side towers, 03 has bowed NURBS walls, 04 is an ellipse
  (`circle1`) (study §1). So for three of the four styles there is neither the closed form nor a rectilinear
  region difference. The S8 gate covers none of this.
- The only outline that has not been resampled is Style 01's hand-drawn unit-square `curve1` (study R2), inside
  `CreateFootprint` and not published. The plan does not name a node.
- Skyscraper renames `RoofPlane` to `BuildingRoof` (study §2, `CreateBuilding_LR`). So RooftopProcessor already
  produces nothing on it, and the S8 regression item "RooftopProcessor (reads its output names)" tests nothing.

**The plan missed something that already exists.** DowntownBuilding publishes exactly the outline the plan says
the roof needs, `BuildingTrimLineOut` (grammar J7). On curve input it is the raw input `IN` (`/BaseFromCurve/
CreateNUp1 ← IN`, network l.5513). On the square footprint it is `add9`, a 4-point closed rectangle
`BuildingWidth × BuildingDepth`, converted to an **order-2 NURBS curve** (`convert1 totype nurbCurve orderu 2`,
l.4445–4453). It needs a Convert back to polygon, plus the winding normalisation the plan already has. But it is
there, and it is pre-module.

**Consequence.** S8 as written either takes two days for one style while three styles silently show the wrong roof
when entry 3 is picked, or it grows into the four-copy refactor that the Skyscraper study already lists as its own
job.

### 3. S9 zone migration misses consumers, and its gate cannot see the failure. CONFIRMED

**Claim** (S9): "`RoofPlane`, `BuildingRoof` → `Roof`; `RoofParapet` → `Parapet`; RooftopProcessor's `delete1`
reads `Roof`. Gate: zone histograms differ only by the renames; ZoneAudit reports 0 non-canonical roof names." §2.9
lists the consumers as RooftopProcessor and `UE_MAT_Roof` (Downtown/Destruction) plus Skyscraper.

**Missed** (all from `networks/ApartmentRow.md`):
- `/ProcessRoofs/CreateFlatRoof/delete18` keeps `@name=RoofPlane` → `RoofPlaneTrans` → `transform8 t = bbox("../
  RoofPlaneTrans", D_YMAX)` (l.3596–3606). That is the height at which the nested StairwayTops / RoofVent / Skylight
  are placed. After a rename the bbox is empty, so the props drop to Y = 0.
- `unreal_material`, `unreal_material1` and `unreal_material2` groups `@name=RoofParapet`, `@name=RoofPlane` and
  `"@name=RoofPlane @name=RoofParapet"`, plus `color3` (l.3355–3379).
- CityGenerator's `HR_/MR_/LR_Roof` and `HR_/MR_Parapet`, and Futuristic's `Roofs`. The plan's own §1.1 counts
  six spellings, but S9 migrates two. The gate "0 non-canonical roof names" then fails, or the scope grows unseen.

**Consequence.** The S9 gate compares zone histograms, so ApartmentRow's rooftop props falling to ground level
leave every histogram unchanged and the gate passes. Add a bbox-per-zone or prop-position check.

### 4. Terraces on an L podium make a case the plan refuses, and the terrace deck has no algorithm. CONFIRMED

**Claim** (§3.2): "Collinear neighbours with different weights are an error (refuse with a message)." Also
`DissolveCollinear` is on by default (§2.4). The §5.1 deck is the "region inset by `ParapetThickness` on
Perimeter/Party edges only, 0 on Abutment edges".

**Counter-example**, run through the reference's own `region_difference` (script E1). Take the plan's L podium and
let its wing rise as the tower. The region is the 32 × 20 main block, and its back edge comes out as
`(0,20)→(16,20) Abutment` followed by `(16,20)→(32,20) Perimeter`: **collinear, with different classes, at
(16, 20)**. An upper tier whose wall carries on a podium wall happens whenever the podium has a reflex corner.
DowntownBuilding's `FootprinL` is an L.

What then happens:
- With `SkirtOnAbutment` (weights cot θ against 0), §3.2 refuses the input.
- If OutlineClassify dissolves collinear vertices before the class is read, the Perimeter/Abutment boundary is
  deleted, and a parapet is built against the tower wall (or none along the street).
- The deck (inset t on Perimeter, 0 on Abutment) cannot be built by intersecting offset lines at that vertex,
  because the two lines are parallel. It needs a jog. The reference has **no** per-edge inset at all. Its
  `mitred_inset()` is uniform only and raises `ZeroDivisionError` on any collinear vertex (E2). The S3 gate values
  510.36, 80.7912 and 125.5968 are typed formulas for a centred rectangle and two strips (reference lines 592 and
  626). They are correct (I re-derived them) but nothing computes them.
- In Houdini, a polyextrude inset is uniform, and `polyexpand2d` cannot give 0: *"Non-positive values are ignored
  and treated as having a value of 1"* (doc, below). So S3 silently depends either on S0's ε answer (U7) or on an
  unwritten VEX inset. The plan names neither.

### 5. The canonicalisation step deletes the gable walls that S5 then measures. CONFIRMED (the plan contradicts itself)

§4.4 A snaps the ε-sliver onto the edge line to form the `GableWall` triangle, which is vertical and has zero plan
area. §4.6: "Canonicalisation, the last step of every AB::Roof cook: … delete faces with plan area <
`QuantiseStep²`". The S5 gate then expects "gable wall 9.237604 each". As written, the last step deletes what the
gate measures. The same applies to vertical Abutment/Flashing faces if they are emitted in that stream. Exempt
vertical faces, or measure the area in 3D.

### 6. The U5 fallback offset is in the wrong units. CONFIRMED

U5 fallback: "Run at `offset` = 1.01 × (bbox diagonal × max weight)". The weight is plan distance per unit of
height, so the height needed to finish the skeleton is about (plan half-span) / w = half-span · tan θ. Multiplying
by the weight goes the wrong way as the pitch steepens (script G):

| Outline | Pitch | Plan's offset | Ridge height that must be reached |
|---|---|---|---|
| square 10 × 10 | 60° | 8.247 | 8.660, **too short** |
| RECT 12 × 8 | 63° | 7.422 | 7.850, **too short** |
| RECT 12 × 8 | 70° | 5.302 | 10.990, **too short** |

Steep Victorian and Gothic roofs (≥ 60°) would be cut off below the ridge. Use `1.01 × diag / w_min` (positive
weights only).

### 7. ε gables against the coincidence tolerance after normalising to a unit bbox. PLAUSIBLE

§4.2 normalises each region to a unit bbox. The one library instance stores `coincidencetol = 0.003` (§4.1; whether
that is the default is unknown). On RECT 12 × 8 normalised, the ridge is at plan t ≈ 0.333, so an ε = 1e-3 gable
sliver is about 3.3e-4 wide. That is **9× smaller** than 0.003, and the doc says points within this distance *"in
the 2D projection"* are treated *"as coincident"*. The S0 ε-sweep (1e-1…1e-5) does not vary the tolerance with it,
so it can blame ε for a failure that is really the tolerance. On an unnormalised 100 m Skyscraper footprint,
0.003 normalised is 0.3 m, which would merge parapet-scale features.

### 8. The reference is weaker than the plan says. CONFIRMED

- **A check that cannot catch what it claims to.** Reference line 470: `check(sorted(...) == [(16.0, 44.0),
  (32.0, 0.0)] or len(ge) == 2, "L: exactly the two wing-end edges ...")`. The first disjunct is **False** (the
  actual start points are `[(0.0, 44.0), (32.0, 20.0)]`), so it passes only through `len(ge) == 2`, as does the
  next check. Which two edges are found is never asserted (script F1). The plan's statement that each check is
  "able to fail" does not hold for this one's stated purpose. The edges found, [2, 5], happen to be the right ones.
- **Most gate values are printed, not checked.** Of the 66 rows in the expected-values table, about 50 come
  from a typed formula passed to `add()` and are asserted nowhere. That covers every face_count and valley_count
  (literals "one per edge" / "one per reflex vertex"), the whole of the mansard, gambrel, overhang and skirt values,
  RING deck/abutment (`32.0` is a literal), the courtyard front/back ridge, and the QUAD apex. The plan marks them
  [derived] "checked by roof_reference_v001.py". I re-derived 25 of them independently and all agree (below), so the
  numbers are right. But the S5 failure above slipped through exactly because "derived" meant "evaluated by the
  formula under test".
- `check(area2(P) < 0, "canon() must yield house winding")` holds by construction. It fails only on a zero-area
  input.

### 9. Sequencing: the terrace product sits behind four stages it does not need. CONFIRMED (dependency reading)

- **S0 first is harmless but not needed by S1–S3.** S1 (classification), S2 (flat roof and decks) and S3 (region
  difference) use no `polyexpand2d`, unless S3's deck inset does (finding 4, unspecified). Nothing in S1–S3 reads
  U1–U11.
- **Smaller first deliverable, not offered.** S1 + S2 + S3 + a flat-only S8 already give Jordan setback terraces
  with parapets on a real building. As ordered, a terrace appears on a building only after S4 (hip), S5 (gables),
  S6 (bands plus a catalog CSV not yet written) and S7 (RoofTrim, waiting on the WM moulding catalog). That is
  about 7 to 10 of the plan's own "days", none of which flat terraces need.
- **Speculative stages:** S6 (catalog rows `roof_typology.csv` that do not exist; the skirt-mansard is ill-posed
  past the first band, see finding 11); S7 (depends on a moulding catalog that has not been delivered); the
  non-rectilinear half of S5 (rests entirely on S0's ε answer); S9 (waits on Jordan's ruling).
- **Tier-stack contract.** §2.3 defines it, but nothing produces it (grammar J3: "no setbacks anywhere"), and Q8
  asks whether someone else is designing it. S3 can only be tested on synthetic stacks until S8. The risk table
  admits this ("agree attribute names before S3"), so this is noted, not a new problem.

### 10. Cost has never been measured. PLAUSIBLE

"Four nested cooks per roof — Low"; "none of the four is heavy"; "O(n²) cut lines, about 600 for a 30-vertex
outline: acceptable in one VEX detail wrangle". None of these was timed. About 650 cut lines give an arrangement
with O(10⁵) vertices in the bbox, all built in VEX with no native arrangement node. CityGenerator builds roofs per
lot for hundreds of lots. The stage lengths ("a day or two") have no source either. S8's gate should include a
cook-time line for a 100-building block.

### 11. Skirt round a setback with a thin front strip: the oracle reaches through the tower. PLAUSIBLE, low

Podium 30 × 20, tower 10..20 × 1..7 (a 1 m front strip). With `SkirtOnAbutment`, the closed form gives
t(15, 7.5) = 7.5, reached from the z = 0 eave **through** the tower; the back eave would give 12.5. Which is right
depends on how two adjacent parallel edges of different weight are resolved once the front reaches the tower's
corners. My simulator stops there because the case is ill-posed, and polyexpand2d's ε handling will pick one
answer. The plan does not say which it wants. It does not matter for the 3 m band tested (run 1.09 m), but it
matters for any deep skirt or ledge wash beside a thin tower.

---

## Item by item against the brief

**1. Re-derived gate values** (pitch 30° unless stated; the cases are from the reference: RECT 12 × 8;
L (0,0)(32,0)(32,20)(16,20)(16,44)(0,44); U 30 × 20 with a 10 × 12 notch; T bar 24 × 8 with stem 8 × 18;
QUAD (0,0)(14,0)(12,9)(1,7); parapet t = 0.3; podium 30 × 20 with a centred 10 × 6 tower). Every one was computed
by a **different method** from the reference's, and every one **agrees**:

| Value | Plan | My method | Mine |
|---|---|---|---|
| RECT hip ridge | 2.309401 | grid max of min edge distance | 2.309401 |
| RECT hip roof area | 110.851252 | four explicit 3D facets, cross products | 110.851252 |
| RECT gable wall | 9.237604 | 3D triangle | 9.237604 |
| Decks RECT / L / U / T | 84.36 / 978.76 / 443.16 / 306.36 | raster of 0.1 m cells with L∞ clearance ≥ 0.3 (exact on this lattice) | identical |
| QUAD deck | 88.426122 | big box clipped by 4 shifted half-planes | 88.426122 |
| QUAD apex | 2.410153 at (8.79599, 4.17451) | Chebyshev centre by edge triples | identical |
| Mansard 70°/3 m + 20° | run 1.091911, ridge 4.058458, area 174.514214 | 8 explicit 3D facets | identical |
| Gambrel (demi-octagon) | (1.171573, 2.828427), 4.0, 146.950438 | 3D profile facets | identical |
| RING region / perimeter / abutment | 540 / 100 / 32 | 1 m cell raster, edge counting (not the loop tracer) | 540 / 100 / 32 |
| RING decks, skirt | 510.36; 435.578006 / 305.309487 | direct arithmetic | identical |
| STRIP10 / 15 decks | 80.7912 / 125.5968 | direct | identical |
| L ridges, L roof area | 5.773503 / 4.618802; 1182.413351 | August's six independent faces (§1.7) | identical |

**2. The closed form, compared with the "min over tilted planes" trap.** It is a **different** construction, and
for uniform weights it is **right**. The naive one takes the signed distance to each edge's infinite *line*. The
plan's takes the L∞ distance to each edge's *segment*, `max(perpendicular distance, distance past the segment's
end)`. That bounds each edge's reach, which is why it cannot dip below grade. For orthogonal polygons the straight
skeleton equals the L∞ Voronoi diagram, a known result: Eder, Held and Palfrader state it, citing Aichholzer et al.
([arXiv 1905.08691](https://arxiv.org/pdf/1905.08691)). The plan re-derives it without citing it.

Measured: the closed form matches August's face-by-face L at all 14,578 random points (max difference 0). Against
my kinetic simulator it agrees to ≤ 6e-12 on an L with unequal arms (40 × 10 main, 6 m wing), a U with arms
narrower than its base (4 m arms, 14 m base), an unequal T (bar 10, stem 6), a 30 × 20 rectangle with an
off-centre hole (all edges moving), a 2 m notch narrower than the half-span, and an off-centre 3 m notch. **NOT A
PROBLEM for uniform weights.** It fails for {0, w} (finding 1).

**3. `polyexpand2d` claims, checked against the H22 doc**
([sidefx.com/docs/houdini/nodes/sop/polyexpand2d.html](https://www.sidefx.com/docs/houdini/nodes/sop/polyexpand2d.html),
fetched 2026-11-30). Every item the plan lists as confirmed [read] **is on the page**:
- the "computes the straight skeleton" / triangulation of the input and its convex hull sentence;
- connected polylines (*"must be connected with fused points"*);
- Output: curves or surfaces;
- the Divisions sentence;
- the four Side Determination modes, including *"A nested separation of the plane into outsides and insides"*;
- Inside/Outside Scale as a vertex, point or primitive attribute;
- *"Non-positive values are ignored and treated as having a value of 1"*: **documented, verbatim**;
- *"The value will be averaged across any adjacent collinear edges"*: **documented, verbatim**;
- Edge Distance (vertex) and Edge Speed (primitive, *"1 when no local Inside Scale or Outside Scale attributes are
  used"*), both for surfaces only;
- the roof tip ("raise the roof", *"roof-like geometry"*, divide by edge speed);
- the coincidence and parallelism tolerances, Skeleton Failure, and the scale-sensitivity warning.

The page says **nothing about holes**. The plan correctly marks "the one for holes" as inferred (U8). One thing on
the page that the plan does not use: *if only one of Inside/Outside Scale is set, it is used for both sides.* That
bears on S7, because an outside offset with the inside scale set to ε·cot θ gives a near-zero rake overhang;
`RakeOverhang` needs its own attribute. No internal parameter names appear on the page, as the plan says. **NOT A
PROBLEM.** The one slip is that the plan says August "left this open", but August itself quoted "non-positive values
are ignored" (§4.2) and still listed `w = 0` as a gable (§1.6). The plan's correction is right; the framing is not.

**4. Sequencing.** See finding 9 (S0 is not a dependency of S1–S3, except the unspecified deck inset), finding 2
(S8 does not account for the four copied styles or the missing Output node), and the tier-stack note in finding 9.

**5. Consistency with how the tools work.**
- **Trim line.** The plan never mentions it. In DowntownBuilding, `BuildingTrimLineOut` **is** the outline before
  resampling (finding 2). SkyscraperGenerator publishes no such line.
- **Zone renames.** See finding 3.
- **Winding: NOT A PROBLEM.** For the plan's worked rectangle `(0,0)→(0,8)→(12,8)→(12,0)` the (x, z) shoelace is
  −192, and mapped to the Top view (+X right, +Z down the screen) it runs counter-clockwise. The right-hand Newell
  normal is +Y, so under Houdini's clockwise-front convention the face normal points **down (−Y)**, matching the
  live DowntownBuilding measurement.
- **Outward normal: NOT A PROBLEM.** Edge_01 has d = (0, 1) in (x, z), so (−d.z, 0, d.x) = (−1, 0, 0), which is −X
  for the wall at x = 0. The reference also checks every edge midpoint of the corpus by point-in-polygon. Both agree
  with `footprint_classify.vex` l.354.
- The plan cites grammar **v002**. v003 (the same day) adds J7 (the trim line), T19 (copied styles drift) and T21
  (unconditional Reverse nodes). The plan's canonical winding is T21's planned fix, which is good. Its S8 ignores
  T19.

**6. Scope.** See finding 9.

**7. Unsourced or contradictory.** Finding 10 (costs and durations). Finding 1: the "[derived]" mark on the
zero-weight claim borrows authority from a check that only ever ran on edges with convex corners at both ends.
"About 600 cut lines" is roughly right (I count about 650 for 15 distinct x and z coordinates) but untested as a
cost. No other contradiction with August beyond the framing noted in item 3.

---

## What I tried and could not break
- **Every gate value I re-derived (25)**: all agree, to the printed precision.
- **The L∞ closed form with uniform weights**, on six harder rectilinear plans including a hole and narrow notches,
  against an independent kinetic skeleton: agrees to 6e-12.
- **The plan's own weighted test cases** (RECT gable and shed, L cross-gable, U gabled legs, T cross-gable, L shed
  from z = 0): agree.
- **The documented `polyexpand2d` behaviours**: all confirmed on the live page.
- **Winding, outward normal and start-vertex conventions**: consistent with the live fact and with
  `footprint_classify.vex`.
- **Reinvention**: H22 has no native roof SOP. Labs Straight Skeleton 2D is a centre-line tool ("the central curve
  (straight skeleton) for 2D input shapes", no heights), and Labs is off the output path by house rule. A web search
  found only community roof threads. Building on `polyexpand2d` is the right base.

## Limits of this review
I did not run Houdini, so nothing about the node's real ε, tolerance or face-attribute behaviour (U1–U11) is
tested here. My simulator stops on adjacent parallel edges with different weights (ill-posed), so finding 11 is
argued, not simulated. Finding 7 depends on the real default of `coincidencetol`, which nobody has read.
