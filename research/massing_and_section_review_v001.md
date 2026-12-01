# Adversarial review — `massing_and_section_v001.md` + precedents JSON + check script

**Reviewer:** skeptic (agent) · **Date:** 2026-11-30 · **Files under review (not edited):**
`U:/AB_Standardization/research/massing_and_section_v001.md`, `massing_precedents_v001.json`, `massing_check_v001.py`.
**Companion script:** `U:/AB_Standardization/research/massing_review_v001.py` (stdlib only; reads the JSON, does not
import the author’s script). Every **[R#]** below is a section of its output. Primary sources were re-fetched
2026-11-30: LPC reports LP-2000, 0992, 1273, 1935, 1745, 1049, 1664, 1277, 1446, 0878 (s-media.nyc.gov), the 1916
Resolution PDF (nyc.gov), Flatiron NRHP 79001603, Ferriss *Metropolis of Tomorrow* (archive.org djvu text),
ZR 23-413 (zr.planning.nyc.gov), Wikipedia wikitext for Flatiron, Empire State, Willis.

---

## Verdict: NOT YET

The **tier stack** itself (footprint + floor range per tier, floor types as an independent list, `CROWN` handing
over to the roof operators) survives. What does not survive is the part the document says “matters more than the
operators themselves”: **amendment 1 (footprints as cells on the building’s own bay grid) and amendment 2 (replace
`ModuleWidth` with an ordered per-wall module sequence; a setback removes elements from the ends of the list).**
Those are what a tool design would follow from, and they would force a rewrite of the footprint, module-division,
face-role and corner stages that Jordan considers sound. Re-read against the primary sources, the evidence for
them is thin (2 clean supporting buildings out of 28), contradicted inside the corpus (Empire State, Woolworth,
Barclay-Vesey, American Radiator, Seagram), and in one case points the other way: **Woolworth’s published tower
dimensions are reproduced exactly by equal window modules plus fixed corner zones — the existing mechanics.**

Corrections needed before building on it (in order of consequence):
1. Withdraw “no counter-example in the corpus” and the per-wall-sequence mandate; re-state claim A as what the
   sources support (claim A row and finding 3), and decide the module question against the equal-module reading in finding 1.
2. Fix the Empire State worked program: LP-2000 says the massing is **symmetrical**; the §6.2 program is asymmetric,
   and the source describes strips being **regrouped** at setbacks, not removed from the ends of a list.
3. Delete “setbacks fall in two bands … none between”; the document’s own D10 table has 7 of 30 values in the gap.
4. Restate the census from content (2 / 12 / 7 / 7, not 2 / 18 / 3 / 5) and stop claiming the script validates the
   JSON in section E or that “Willis reproduces against the JSON tier table”.
5. Re-mark the JSON fields whose provenance is laundered (list in finding 6).
6. Downgrade “base and top are fixed storey counts” from finding to design choice (n = 5, trend runs the other way).
7. If a grid is kept, say where the fixed corner pieces go (finding 8) — this is the one decision that decides
   whether the existing module mechanics survive.

## Claims A–G at a glance

| Claim | Result |
|---|---|
| A. Setbacks remove whole bays; no counter-example | **Does not hold.** 2 buildings support it cleanly, 4 contradict it from their own LPC text, 19 are silent. “Bays **or windows**” makes it unfalsifiable. |
| B. Bays unequal ⇒ module must be an ordered list per wall | **Does not hold as argued.** Parity proves nothing (asymmetric removal of equal bays also does it, and the document uses exactly that in §6.2); Woolworth fits equal modules exactly; ESB is regrouping. Unequal *groupings* are real; an ordered per-wall width list is not the only, or the best-supported, reading. |
| C. Orthogonal footprints = unions of cells on the building’s bay grid | **Holds only with a caveat,** in a restricted form (uniform bay per axis, corner pieces outside the grid lines). As stated it is either empty (any rectilinear plan is a union of cells on its own arrangement grid) or false (Barclay-Vesey needs two frames), and it silently requires changing J1, J2, J4, J8. |
| D. Setbacks in two bands, none in 0.40–0.75; first-setback median 0.19 | **Does not hold.** 7 of 30 values from 5 of 7 buildings lie in the “empty” gap — in the document’s own table. Median moves 0.17–0.31 with source choice. |
| E. Base and top are fixed counts (1–6), not proportions | **Does not hold as a finding** (n = 5; base count *rises* with height, Spearman +0.72; capital 1 → 7). Acceptable as a design choice. |
| F. 1916 envelope = one plane through the street centre line; dormer rule = ZR 23-413 | **Holds with caveats.** Plane: exact for 50 ≤ W ≤ 100 only, and §9(b) corners and §9(e) neighbour averaging (not mentioned by the author) break it. Dormer: same *formula* (60 %, −1 %/ft), not the same rule and not word for word. |
| G. Ferriss’s four stages are a literal algorithm | **Holds with a caveat.** Stage order and quotes are right. Every criterion and threshold in the pseudocode is the document’s, not Ferriss’s; stage 4 is “remove”, not “merge”. |

---
## Findings, ranked by cost of being wrong

### 1. The module-sequence mandate rests on evidence that fits equal modules better — CONFIRMED

**Claim** (Summary amendment 2, §4.4): “Woolworth loses one window per side bay, but its plan shrinks 7.5 ft per side
against an average window module of 12 ft … So the tools’ `ModuleWidth` … has to become an ordered per-edge list.”

**Why it fails.** LP-1273 p.16: “Above the 30th story rises the tower, 84′ X 86′ at its base; setbacks on all sides
at the 45th floor reduce its dimensions to 69′ X 71′ … The windows of the 30th to the 45th stories are arranged as
bays of 2-3-2 on all four sides of the tower; above they are arranged 1-3-1.” Seven windows become five on every face.
Solve `a = 2c + 7w`, `b = 2c + 5w` **[R4]**:

| Face | w (window module) | corner zones (both) | check |
|---|---|---|---|
| 84 → 69 | 7.50 ft | 31.50 ft | 31.5 + 5 × 7.5 = 69 ✓ |
| 86 → 71 | 7.50 ft | 33.50 ft | 33.5 + 5 × 7.5 = 71 ✓ |

Both faces are reproduced **exactly** by one equal module and a fixed corner zone — which is precisely J1 + J2 of
grammar v003 (“fixed-size corner pieces + wall runs … equal modules”). The “12 ft average” divides the corner
piers into the module; it is not a module. The document’s inference (“the windows and piers that remain are not the
ones that left”) does not follow. Only the 50th-floor step (71 → 61, 10 ft = 1.33 modules) fails, and WP says the
plan is octagonal there, so that step is unresolved either way.

The Empire State “parity” argument is invalid on its own terms (claim B): 7 → 6 is produced by removing one equal bay
from **one** side, and the document itself resolves it that way (§3.0 “one column dropped from one side, which is
legal”; §6.2 `short_face_one_side: 1`). Parity cannot then be evidence that bays are unequal. What LP-2000 actually
describes is regrouping (finding 2), which a per-wall *width* list with end-removal does not model either.

**Consequence.** §7.6 step 2 makes “GRID representation + module sequences in the wall tools … the enabling change”.
Acting on it rewrites J2 (resample at a maximum width) for evidence that, read correctly, supports keeping it. A
reading the document never considers fits every case it cites: **an equal window module per face + fixed corner
zones + a per-tier grouping pattern (S/P/T strips, 2-3-2) as a STYLE overlay** — Woolworth exactly; the ESB
72nd-floor step as two whole windows per side (finding 2); Equitable as 17 windows grouped 2-2-2-5-2-2-2 (finding 10).
This is an alternative to test with the plans in §10, not a proven answer — but it is at least as well supported, and
it keeps the mechanics Jordan wants kept.

### 2. The Empire State worked example contradicts its own source — CONFIRMED

**Claim** (§6.2, §3.0): tiers 73–85 are “7 → 6 (asymmetric / composite)” then “6 → 5”, i.e. one bay off one side, then
one off the other.

**Why it fails.** LP-2000 pp.15–16, the paragraph straight after the bay counts the document quotes: “the nine bays
from the 30th floor up are divided into three sections of three bays each: a central section enframed by two
projecting side sections; the central section rises unbroken to the 85th floor, while the flanking projecting
sections rise to a shallow setback at the 72nd floor and another at the 81st. **The various setbacks produce a
symmetrical massing**.” The 7 → 6 → 5 on the E/W faces is the N **and** S flanks stepping back together. On the
strips: “On the east and west facades, all windows are arranged in paired vertical strips, with these exceptions: …
the outer bay on either side from the 72nd to the 81st floor likewise consists of a single vertical window strip”.
So floors 31–72 read P P P P P P P (14 windows) and 73–81 read S P P P P S (10 windows): **two whole windows removed
per side, symmetrically, and the survivors regrouped.** The 6-element sequence is not a contiguous sub-list of the
7-element one.

On the N/S faces the same report says the side groups “rising from the sixth floor to a shallow setback at the 25th …
are symmetrically arranged with a central paired-window strip bay in the center flanked on either side by two single
window strips; these bays above the 25th floor setback to the 30th floor are **rearranged** as two paired vertical
strips and a triple strip”; and above the 30th, where the face goes from 11 to 9 bays, the flanks keep three bays each
and the **central** section goes from five to three. Both contradict §4.4 item 2 (“remove k elements from the start
and m from the end of the sequence”). The strip-by-strip text (outer 2 + next 5 + central 5 + next 5 + outer 2 = 19)
only matches the stated “fifteen bays” if a pair of single strips counts as one bay: LPC “bays” are not a stable
unit, so they cannot be used as module counts without the plans (§10 item 1).

**Consequence.** ESB is the flagship regression case (§5: “plus ESB by bay count”). A generator tuned to the §6.2
program produces an asymmetric tower, and a facade rule (“trim the ends of the list”) that the building does not follow.

### 3. “No counter-example in the corpus” is false; clean support is 2 of 28 — CONFIRMED

**Claim** (§4.4 Finding 1): “Every setback described in facade units is a whole number of bays or windows. There is no
counter-example in the corpus.”

**Count of buildings whose read source speaks to it:**

| Building | Source passage (re-read) | Verdict |
|---|---|---|
| Daily News | LP-1049 p.10: “one major setback, two bays deep”, “ten-bay setback”, “one-bay deep setbacks at the seventh and thirteenth floors”; and Hitchcock and Johnson, quoted p.14: “The setbacks, each the width of a bay” | **supports** |
| 30 Rock | LP-1446: east face “six central bays rise sheer half-way up to a one-bay deep setback … a two-bay wide portion, recessed two bays deep … outer three-bay wide portion, recessed five bays deep” | **supports, east face only**; the N/S elevator setbacks are not stated in bays |
| Empire State | LP-2000, finding 2 | **mixed**: 15 → 11 → 9 and 9 → 7 consistent; 7 → 6 → 5 is a symmetric step with regrouping |
| Equitable | LP-1935: “The seventh bay, containing five window openings above the sixth story, is created by the link between the wings” | a **court**, not a setback; one bay, but a 5-window bay among 2-window bays |
| Willis | WP (cited-2): tubes terminate | true by structure (75 ft tubes); not a facade statement |
| Woolworth | LP-1273: three bays kept, side bays 2 → 1 window, plan −7.5 ft per side | **counter**: the setback cuts *through* the side bay, which survives narrower |
| Barclay-Vesey | LP-1745: tower “appears to have been rotated atop the parallelogram-shaped base” | **counter (geometric)**: an orthogonal tower cannot be parallel to both pairs of faces of a parallelogram, so on at least one pair the setback is a wedge, not a whole number of base bays |
| American Radiator | LP-0878: “Above the fifteenth story the sides are indented at the corners to create small recessed bays in which windows are located. The corners at the front of the building are beveled” | **counter**: the step *creates* bays and bevels the corner (this also refutes §3.4 “chamfer — no cited case in this corpus”) |
| Seagram | §4.4 row “whole blocks on the 27′-9″ grid” vs the document’s own §2.5: slab 5.23 × 3.42 bays; bustle 3.24 × 3.06; wings 7.21 × 3.24 **[R7]** | **counter or unresolved**; the document contradicts itself |
| other 19 | Chrysler, Flatiron, Wainwright, Guaranty, Lever, Hancock, Eastern Columbia, Bullock’s Wilshire, Tribune, Carbide & Carbon, LA City Hall, dumbbell, Chicago courtyard, Haussmann, London, Turning Torso, Habitat 67, Petronas, 56 Leonard | **silent** |

The hedge “bays **or windows**” makes the claim unable to fail: windows are discrete, so any setback removes an integer
number of them. Out-of-corpus candidates (Chrysler crown, One Wall Street, 570 Lexington, 20 Exchange Place) were
**not** checked; four in-corpus counter-examples from the author’s own sources are enough.

**Consequence.** The tool would hard-code a universal (“a setback is a cell drop”) that its evidence does not carry;
parallelogram lots, bevelled corners and narrowed bays would land on the POLY fallback that §3.0 treats as exceptional.

### 4. “Two bands, nothing in between” is refuted by the document’s own table — CONFIRMED

**Claim** (§4.3): “The setbacks cluster in two bands … 0.05–0.40 … and 0.75–1.0 … The long gap between the bands,
0.40–0.75, is the tower shaft … The right prior is ‘envelope steps low, crown steps high, nothing in between’.”

**Why it fails.** The §4.3 table itself (check D10, inputs typed in the script, not read from the JSON) **[R2]**:

| Building | values inside (0.40, 0.75) |
|---|---|
| Chrysler | 0.403 (31/77) |
| Barclay-Vesey | 0.531 (17/32) — the tower’s start |
| American Radiator | 0.522, 0.739 |
| Woolworth | 0.545 |
| Willis | 0.463, 0.611 |

**7 of 30 values from 5 of 7 buildings.** Restricting to the five 1916-New-York buildings still leaves 4 in the gap;
dropping ESB + Chrysler leaves 6. Sample: 7 buildings, mixed regimes (pre-1916 Woolworth, 1974 Chicago Willis).

The 0.19 median is also fragile. LP-0992 says the first setback is at the 16th (“through the first setback at the
sixteenth story”), not the 4th the script uses; LP-0878 says the tower “rises up fifteen stories before it begins a
series of setbacks” (script: 4, from WP); the JSON uses 60 floors for Woolworth, D10 uses 55. Median first setback:
0.194 as published → 0.208 → 0.312 → 0.312 as each source choice is switched to the primary; 0.174 / 0.312 when
Willis + Woolworth or ESB + Chrysler are dropped. (The document is consistent that these are fractions of the top
**floor number**, not of height; a paraphrase as “of height” would be a further error.)

**Consequence.** A generator prior that forbids setbacks between 0.40 and 0.75 cannot make Barclay-Vesey, Woolworth,
Willis or American Radiator — four of the regression set.

### 5. The census is declared, not counted; validation is overstated — CONFIRMED

**Claim** (§5, Summary): “2 full, 18 partial, 3 floors-only, 5 height-only. The script counts these; nothing is
inflated.” and §5 “Willis already does [reproduce the tier dimensions] (check E1)”; §6.4 “section E1 reproduces every
tier’s bbox and cell count against the JSON tier table”.

**Why it fails.**
- The script counts the **declared** `data_level` field (line 125). Its consistency test accepts a declared
  `partial` whose content is floors-only (line 116) and accepts any non-`full` level for a building with **no tiers at
  all** (line 64). Counted from content **[R1]**: **2 full / 12 partial / 7 floors-only / 7 with no tiers.** Seven of
  28 declarations do not match content: Daily News, Flatiron, Eastern Columbia, Haussmann, Turning Torso (declared
  partial, no dimensioned tier), Habitat 67 (declared *partial* with zero tiers), Petronas (declared floors-only with
  zero tiers and no floor count).
- Of the 2 “full”: Willis is WP-only (cited-2); Seagram’s tier areas are WP “as planned” rectangles summed with overlaps
  not deducted (JSON note) and irreconcilable with LP-1664’s “fifty-two percent of the entire site”. **No building in
  the corpus has primary-sourced full tier data.**
- Section E never opens the JSON. Willis’s expected bboxes are literals in the script (lines 490–493). The “parity
  against the corpus” of §7.5 item 1 is not implemented for any building.
- The E invariants cannot fail: on 2,000 random pinch-free cell unions both “convex − reflex = 4 per loop” and
  “shortest wall ≥ 1 module” hold every time **[R9]**. They prove the boundary tracer, not the buildings. The claimed
  pinch rejection (§3.5 “the interpreter rejects it”) is not implemented: cells (0,0)+(1,1) are traced as 2 loops with
  7 convex corners.
- B1 compares the slope table typed into the script with `2m`, also typed (it checks transcription only — I verified
  the transcription against the 1916 page text; it is right). Of 154 PASS lines, 120 are section A, mostly
  contiguity and floor-range checks on a table the author built contiguous; the only height-sum check (Lever) uses a
  12 ft storey the JSON applies to every tier by assumption.

What the script does do well: C2 (closed-form offset vs direct line intersection) is a real test, and every number it
prints that I re-derived matches (21 of 21, **[R12]**). It reproduces the 0 FAIL / 7 WARN claim exactly.

**Consequence.** The document’s confidence language (“the script proves”, “nothing is inflated”, “Willis already does”)
will be read as validation that does not exist. The regression set in §5 has effectively one secondary-sourced
building with complete tiers.

### 6. Provenance laundering in the JSON — CONFIRMED

**Claim** (§0, §5): each tier carries `source` and `confidence`; “Dimensions are only filled where read”; §9.2 “60 ft
kept as [cited-2] but flagged; not used to derive widths”.

**Why it fails.** One mark per tier cannot express a tier whose fields come from different sources, and in practice the
primary-source mark wins:

| JSON tier | Field and its real source | Marked as |
|---|---|---|
| Empire State 1–5 | 425 × 200 (the building’s own `lot.src`: “WP citing Reynolds / NYT 1929”, cited-2) | LP2000, cited |
| Empire State 6–21 | `OFFSET(uniform, 60ft)` — WP citing Reynolds p.290 | LP2000, cited |
| 30 Rock 3–33 | 103 × 327 — WP citing Kayden/MAS (the tier’s own note says so) | LP1446, cited |
| Lever 3–21 | length 180, 40 ft off 54th St — WP | LP1277, cited |
| Lever, all tiers | `floor_to_floor: 12` — WP, applied to every tier as an assumption (JSON note) | LP1277, cited |
| Wainwright 1–10 | 127.5 × 114 — WP (`lot.src`) | NRHP_WAIN, cited |

And the 60 ft is used: it is the input of the §6.2 worked program (`"ft": 60`). It is also wrong in a way the
document’s own D1 test misses. LP-2000 p.11: the plan “centered on a prototypical plan for the 30th floor, at which
point the tower legally began to rise with a zoning-mandated floor-area of one-quarter the lot size”. With 60 ft on
all sides the floor-6 plate is 305 × 80 = 24,400 sf (0.29 of the lot), and the 26–30 tier (11 × 7 of 15 × 9 bays)
comes out at ~13,900 sf = 0.16 of the lot, not 0.25. A quarter-lot plate at the 30th needs a floor-6 plate of
~37,000 sf (~0.44 of the lot) **[R5]**. The 60 ft cannot be uniform, whatever the bay widths.

**Consequence.** A generator regression against these rows tests Wikipedia while reporting LPC confidence; the ESB
program builds a floor-6 plate roughly a third too small (if bays are equal per face).

### 7. “Base and top are fixed counts, not proportions” is not supported by n = 5 — CONFIRMED

**Claim** (§4.2): “the base and capital are fixed storey counts (1–6), not proportions … base fraction runs 0.20 → 0.06
from 10 to 86 storeys.”

**Why it fails.** **[R3]** The five rows are 10, 13, 21, 38, 86 storeys with bases 2, 1, 5, 6, 5 and capitals 1, 1, 4, 7, 6.
A fixed count predicts no relation with height; the base count rises with height (Spearman +0.72) and so does the
capital (+0.87, range 1–7, not “fixed”). The fraction series is not monotonic (Flatiron 0.24 > Wainwright 0.20); drop
Wainwright and ESB and the remaining fractions are 0.08 / 0.24 / 0.16 — nothing. The counts are also the author’s
readings (Equitable 6:25:7 from ornament bands; ESB capital = executive floors + observatory; Guaranty re-read to a
one-storey base against “the common reading”). Five points cannot separate “fixed count” from “fixed fraction”.

**Consequence.** Low if `base_floors`/`top_floors` are exposed as integers as a **design choice**; misleading if the
catalog defaults (“4–6 and 2–7 for Deco”) are presented as measured.

### 8. Claim C against grammar v003 §J: the grid does not drop into the existing mechanics — CONFIRMED (arithmetic) / PLAUSIBLE (network changes)

**Claim** (§3.0, §7.2): each tier “goes to the existing wall/module/opening mechanics”, “for a regular facade … nothing
breaks”.

**Why it fails.** J1 builds footprints as **fixed-size corner pieces + wall runs**; J2 **resamples each run at a
maximum width into equal modules**. If the corner pieces sit inside the bay grid, a whole-bay setback changes the
module width on the shortened wall **[R10]** (6 m bays, 1 m corners: 7 bays → 5.714 m modules, 5 → 5.600, 3 → 5.333),
so window columns stop aligning with the tier below — the visual promise of “whole bays” is lost. What would have to
change, exactly:
- **J1**: the footprint source becomes a traced cell region (any rectilinear loop, with reflex corners and holes) instead
  of chained Add-SOP runs; and the corner pieces must be placed **outside** the grid lines (plan = grid + corner zones)
  or counted as grid elements. The document never says which.
- **J2**: unchanged only if every face has one bay width and the max width equals it (or resample-by-count with n = bays
  is used). Unequal per-wall sequences replace `resample` with explicit breakpoints — a rewrite of the stage.
- **J4**: face roles come from exact-axis normals (`x1 x2 y1 y2 z1 z2`, front = +Z). Willis floors 67–90 have 12 walls,
  three per direction; per-wall sequences need per-wall identity, which J4 does not provide (and the classifier that
  would, BuildingFootprintGenerator’s, is “unfinished and nothing consumes it”). Non-axis faces (Barclay-Vesey base,
  Flatiron) fall outside J4 entirely (grammar T18).
- **J8**: corners are convex projecting piers/quoins only. Willis needs 2 and 4 reflex corners per tier; American Radiator
  needs bevels.
- **J3**: every band uses the same outline and the GF band sits at the bottom; upper tiers have no ground floor, and floor
  types cross tier boundaries (ESB `mid` 6–80 spans five tiers).

**Consequence.** Under the restricted form (one bay width per axis, corner zones outside the grid) J2 and J5–J7 can stay;
J1, J3, J4 and J8 still change. Under the document’s form (unequal ordered sequences) J2 changes as well. That is a
redesign of the stages Jordan has called sound, and the document presents it as plumbing.

### 9. Two buildings expressed in the schema: where it needs fields it does not have — CONFIRMED (by attempt)

**Chrysler** (LP-0992), written as a §6.1 program:
```
lot: "about half a block" — dimensions not read → the program cannot be instantiated at all
[1,4]   LOT
[5,16]  CARVE(edge=E, depth=?), CARVE(edge=W, depth=?)   # LPC: courts "extending to the face of the tower"
        OFFSET(N,S, ?)                                  # "rises in a series of setbacks" — floors/depths not given
[17,24] OFFSET(N,S, ?)   [25,27] OFFSET(N,S, ?)   [28,31] OFFSET(?)
[31]    CORNER(project, all_convex, a≈15 ft?)          # "corners … extended outward and crowned by … radiator caps"
[32,59] shaft; module sequence [corner band | 3 strips | corner band]
[60,77] CROWN — terraced radial arches, 18 occupied floors
```
Breaks: (a) a court depth defined as “to the face of the tower” references another tier’s edge; `CARVE` takes only
`edge, at, width, depth` — no cross-tier reference (Barclay-Vesey’s courts “in front of the tower” need the same).
(b) The 31st-floor corner extension is ornament, but `project` is defined as added floor area with a soffit and a
monotonicity exemption — wrong class; there is no ornamental-projection field. (c) The crown holds 18 of 77 floors
(23 %); `CROWN`/`INSERT` has no floor plates, and as a tier its arched, inclined walls are outside the vertical-wall
contract. Woolworth’s pyramid (JSON floors 54–60, observation gallery “above the 55th”) has the same problem.

**30 Rockefeller Plaza** (LP-1446): the east face is 6 central bays at the lot line, 2-bay portions recessed 2 bays,
and “an outer three-bay wide portion, recessed five bays deep, rises only a dozen stories, with still more pronounced
setbacks in its upper levels, creating a low, chunky mass between the tower and the two-story high base.” So for
floors 3 to ~14 the plan includes low masses beyond the slab: 16 bays across the east face below, 10 above. The JSON
tier “3–33: 103 × 327” cannot be right for floors 3–~14 unless 16 bays fit in 103 ft (6.4 ft per bay) — PLAUSIBLE
error. The schema can write it (two `CARVE`s per side at bay positions, then a `CELLS` drop at “a dozen stories”), but
needs the N/S bay widths (not read), a floor for “a dozen”, and the elevator-driven N/S setbacks, for which LP-1446
gives no floors or depths and the schema has no field (§8.5 admits this). Also, the schema has **one** top-level
`grid` with one `frame`; Barclay-Vesey (parallelogram base, orthogonal tower) needs two frames, so the GRID path
fails there and the whole building drops to POLY.

**TAPER on a non-convex plan.** §3.2 says TAPER “is” the lifted weighted skeleton and that under it “vertex types are
preserved. Edges shrink linearly”. On an L plan **[R11]** the two inner edges (one convex end, one reflex end) keep
their length at every inset, and the arm-end walls vanish at d = 20 (an edge event mid-taper). An edge between two
reflex vertices (the back of a U court) lengthens. So the statement is true only for convex plans; on U/H/L plans the
taper changes topology part-way up, producing walls that end at a point — outside J3’s “same outline per band” and the
vertical-wall contract. Cost is low today (Hancock is convex) but the claim is general as written.

### 10. Equitable court width rests on the equal-bay assumption the document rejects — CONFIRMED (text) / PLAUSIBLE (value)

§3.3 and D3: “Court width 1 bay of 7 (≈24 ft, Equitable)”, from 168/7. LP-1935: each wing is “three brick-faced bays of
paired windows”; the link bay contains “five window openings”. With a uniform window, the court bay is
168 × 5/17 ≈ **49 ft**, not 24 **[R6]**. Either way, 24 ft uses equal bays — the assumption claim B says is false.

### 11. Smaller misreadings of the primary sources — CONFIRMED

- **Lever “side core”** (§3.1 precondition: “D′ ≥ L + c for a side core (Lever: 53 = 27.5 + 25.5)”). LP-1277: “The
  elevator and service core for the tower is located at the rear of the slab at the western edge” — at the end of the
  slab, not along its side. The 25.5 ft “core” is a remainder invented to fit. (The 30 Rock “103 = 2 × 27.5 + 48” is the
  same circular move: the core is defined as what is left.)
- **30 Rock setbacks “driven by elevator banks”** (Summary). LP-1446: the elevator setbacks are on the north and south;
  “the setbacks are pure romance on its east facade where their primary function is to dramatize the soaring 850 foot
  tapered shaft.” The bay-counted setbacks the document uses for claim A are exactly the non-elevator ones.
- **Flatiron footprint.** WP gives the 197.5 / 214.5 / 86 ft figures for the **site** (citing LPC 1989 p.296) and, in
  the same article, “each of the stories above ground level measures 190 ft on Broadway, 173 ft on Fifth Avenue, and 87
  ft on 22nd Street” (Landau and Condit). The document uses the site as the floor plate (JSON tier 1: “fills the
  triangular lot”) and does not record the conflict; 24.5 ft on Fifth Avenue is not a rounding difference.
- **Willis top tier.** WP states 12,283 sf for floors 91–108; the document’s §2.8 table and the JSON say “—” / null.
- **Chrysler first setback.** D10 uses floor 4; LP-0992 calls the 16th “the first setback” (floor 5 is where the light
  courts start).
- **ESB average storey.** 1224 / 101 = 12.12 ft divides by the 102 “floors” that include the mast, which the document
  itself excludes from the tier table (86 real floors). On real floors (86th-floor observatory ≈ 1,050 ft, WP) it is
  ≈ 12.35 ft. Small, but the same building is counted two ways.
- **Daily News tiers vs statistics.** The south-face setbacks at the 7th, 13th and 27th that D10 uses fall inside the
  JSON tiers 1–9 and 10–33; the tier table cannot represent the setbacks the statistics are computed from.

### 12. Claim F — the 1916 plane and the dormer rule — holds with caveats — CONFIRMED

**Plane.** The 1916 text (§8, read from the PDF text layer where legible) gives 2, 2½, 3, 4, 5 ft per ft of setback
for the 1, 1¼, 1½, 2, 2½-times districts; §8(d): “for each one foot that the building or a portion of it sets back from
the street line four feet shall be added to the height limit”. Wall *mW* plus slope *2m* does pass through (−W/2, 0):
the algebra is right and LP-1745 note 12 says it in words (verbatim match). But:
- with the §9(a) clamp, the plane passes through the street centre line only for 50 ≤ W ≤ 100 ft; on a 40 ft street it
  meets grade 25 ft out (beyond the centre line), on a 150 ft street 50 ft out (short of it). The pseudocode handles
  this (W_e clamped); the headline sentence does not;
- §9(b) makes the narrower street of a corner lot use the wider street’s rule, so that plane is not through its own
  centre line;
- **§9(e), which the document does not mention**, raises the permitted street-wall height by the average excess height
  of existing buildings within 50 ft of either end or directly opposite. The envelope therefore depends on the
  neighbours, which a lot-only weighted skeleton cannot see.

**Dormer.** ZR 23-413 (last amended 12/5/2024), paragraph 2: dormers “shall be allowed as a permitted obstruction”
where “the aggregate width of all dormers at the maximum base height does not exceed 60 percent of the width of the
street wall”, decreasing “by one percent” per foot — **or**, alternatively, 40 percent with no decrease; and where
tower rules are used, dormers rise only to 75 percent of the tower height. 1916 §9(c): “a dormer, elevator bulkhead or
other structure … not greater than 60 per cent. of the length of such street frontage … decreased by … one per cent. …
for every foot such level is above such height limit.” Same 60 % / −1 %·ft formula; different scope (any structure,
anywhere above the 1916 limit vs dormers in a required front setback), different datum (sloping height limit vs
maximum base height), plus the 40 % alternative and tower cap today. “The same dormer rule, 108 years apart” overstates
it; “word for word” would be false.

### 13. Claim G — Ferriss — holds with a caveat — CONFIRMED

Ferriss pp.72–78 (archive.org text): stage order and every quotation in §1.4 match. He also says the architect “is not …
permitting himself any prevision of his final form … he proposes to modify it step by step … and to abide by whatever
result is finally reached” — which genuinely supports a procedural reading. But the pseudocode’s criteria are the
document’s: stage 2 “dist(p, exterior) > L” (Ferriss: “cut out such portions … as would admit natural light”, no rule);
stage 3 “the largest stepped solid inside the envelope” (Ferriss: “translating them into the rectangular forms”); stage
4a “merge any step narrower than one structural bay” (Ferriss: “remove those steps which do not conform to the usual
simple steel grill” — remove, and by conformity, not width); the 1,000 ft cap is “tentatively” chosen “with
consideration … for the financial aspects”. And the result “still awaits articulation at the hands of the individual
designer”. “An algorithm whose order is Ferriss’s and whose parameters are ours” is accurate; “literally an algorithm”
is not.

---

## Checked and found correct (NOT A PROBLEM)

- **The Flatiron NRHP numbers.** The nomination text reads “measures 85 feet on the south, 200 feet on Fifth Avenue and
  300 feet along the Broadway facade”; 85 + 200 = 285 < 300, so it does violate the triangle inequality **[R8]**. The
  WP site figures (86 / 197.5 / 214.5) are a consistent right triangle (hypotenuse 215.4). Right as stated (the footprint
  conflict in finding 11 is separate).
- **ESB “60 ft on all sides”** is exactly what WP says (“The setback above the 5th story is 60 ft deep on all sides”,
  citing Reynolds p.290), and 305/15 = 20.3, 80/9 = 8.9 are right. The *inference* is weak (bays may differ by face);
  the stronger refutation is finding 6.
- **Verbatim quotations** re-read in the primary sources and found exact (modulo OCR): LP-2000 bay counts and Lamb
  passage; LP-1049 setback passages; LP-1446 “from two to five bays”, “27-1/2 foot”, “42 … ten”; LP-1273 tower
  dimensions and 2-3-2 / 1-3-1; LP-1935 “seventh bay … five window openings”; LP-1745 note 12 and the massing paragraph;
  LP-1277 “25 percent”; LP-1664 27′-9″ / 4′-7.5″, “100 feet back”, “fifty-two percent”; 1916 §§8(a)–(e), 9(c), 9(d)
  including the four-inch narrowness credit; Ferriss stages 1–4; WP Willis tube terminations.
- **The 25 %-of-ground-floor misstatement** is real: the WP Empire State footnote says “25% that of the ground level’s area”.
- **21 derived numbers** re-computed independently, all match **[R12]**: 1961 FAR 18 / plaza 0.30 / 45 storeys / FAR-10
  0.333; Chicago 264 and 144 ft; coverages Lever 0.248, Barclay-Vesey 0.241, 30 Rock 0.251; Haussmann 5.40 m; ESB 12.12,
  Willis 12.65, Chrysler 11.83 ft; Flatiron 215.4 ft and 23.5°; 2× plane 75.96°; Ferriss ridge 520 ft; ESB 20.3 / 8.9 ft;
  Willis excess 1,375 sf; Woolworth 7.5 ft.
- **The check script** runs as claimed: 0 FAIL, 7 WARN, 154 PASS; C2 is a genuine closed-form-vs-direct test.
- **Daily News** is genuine support for whole-bay setbacks (and the strongest single source for claim A).

## What I tried and could not break

- Attempted to refute the 1916 §8 ratio table and the centre-line algebra by reading the 1916 text: could not; it is
  right inside the clamp (caveats in finding 12).
- Attempted to refute the Flatiron triangle-inequality catch with the NRHP text: could not; the nomination says it.
- Attempted to find an arithmetic error in the 21 derived numbers above: none.
- Attempted to break the tier-stack idea itself (floors + footprint per tier, floor types as an independent list): every
  building in the corpus that has data fits it, including Hancock’s use bands and Barclay-Vesey’s mechanical floor at a
  tier break. The failures are in the footprint representation and module model, not in the stack.
- Attempted to refute the Willis grid program against WP: the cell drops and the 150 × 75 top tier match the WP text.

## Not checked

Out-of-corpus counter-example candidates (Chrysler crown transition in detail, One Wall Street, 570 Lexington, 20 Exchange
Place); the roof report’s `polyexpand2d` per-edge-weight claim (Houdini not opened); Chicago 1923 and Paris texts.
