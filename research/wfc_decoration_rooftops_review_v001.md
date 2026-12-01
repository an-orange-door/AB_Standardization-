# Adversarial review — `wfc_decoration_rooftops_v001.md`

Date: 2026-11-30 · Reviewer stance: refute, not improve · Script: `U:/AB_Standardization/research/wfc_review_v001.py`
(imports `wfc_toy_v001.py` unmodified; stdlib only; `python wfc_review_v001.py [A-F]`). Nothing was run in Houdini.
The files under review were not edited.

## Verdict: FOLLOW WITH CONDITIONS

The direction holds: plan first; do not ship the Labs solver; use grammar/slot rules for facades; use an exact 1D
sampler for storefronts. Part of the evidence offered for it does not hold. The rooftop half of the plan was
built for rectangles that the move to tiered buildings will make the minority. Conditions:

1. **Do not reuse the reachability figures** ("78% → 7%", "85% → 0% of roofs fully reached", "locally legal,
   globally aimless: measured"). They describe this tileset, not WFC: in `pathNoT` exactly one unit is reachable on
   every one of 800 roofs at every size, so the percentage is 1/N by construction (finding 2). The conclusion
   "WFC does not give access" survives only on a different metric (finding 2, B).
2. **Treat the packing baseline as already answered for the fine grid, and skip P1 (fine-grid WFC for
   equipment).** A 40-line rejection packer on the toy's own roofs matched WFC on clearance (0 violations for
   both). It was 9–133× faster (38–133× from 16×12 up), its unit frequencies followed the weights (0.82–1.32 from 16×12 up, against WFC's 0.00–0.21),
   it hit requested counts exactly, and with an access check it reached 100% of units at path width 2 (finding 3).
   P1's own stop rule (section 8.1) is already met against it.
3. **Before building P1b (WFC on the zone graph), put setback rings and strips 3–7 m deep into the test set.** The
   recommended pipeline empties a 4 m ring (finding 1). P1b has no evidence behind it at all: not one zone-graph
   solve was run.
4. **Make the 1.83 m clear path a style parameter, not a rule**, unless the building is 100 ft or under. NYC FC
   504.4 applies only to "rooftops of buildings 100 feet (30 480 mm) or less in height" (finding 4).
5. Fix the toy's equipment-cover metric before quoting it (finding 5).

---

## Findings, ranked by cost of being wrong

### 1. The rooftop recommendation does not transfer to thin setback rings — CONFIRMED

**Claim** (4.3, lines 612–630): "Reserve by rule … the parapet strip; the stair/elevator bulkhead … a clear path …
setbacks from tier edges. … Partition what is left into zones … Place the counted, large items by packing …
Run a tiled WFC on the zone graph for the remainder." Section 6.7 (lines 1120–1121) calls the 1.83 m clear path
and door clearance "the dominant layout features" and puts them "in the reserve-first step". All the evidence is
four rectangles (10×8 to 32×24) and one L (table, lines 446–462).

**Why it fails.** Experiment F builds a 30×22 m outline with a tower in the middle, leaving rings 3–7 m deep
(1 m cells, the toy's own tiles and rules).

| ring depth | free cells across | after the doc's 2-cell path | RooftopProcessor inset 3 m | WFC (parapet both sides) | WFC (tower face = wall, doc 6.2) | packer + 2-wide access |
|---|---|---|---|---|---|---|
| 3 m | 1 | 0 | empty | nothing placed | nothing placed | nothing placed |
| **4 m** | **2** | **0** | **empty** | 0.33 small units/ring, 0 big | 0.63 big + 9.1 small, **18.5% of units reachable at 2 m width** | 2 small units, 0 big |
| 5 m | 3 | 1 | empty | 0.10 big, 9.8 small; 18.9% reachable | 1.30 big; 12.7% reachable | 1.0 big, 29.9 small |
| 6 m | 4 | 2 | empty | 0.87 big; 46.3% reachable | 2.63 big; 17.5% reachable | 6.2 big, 28.3 small |
| 7 m | 5 | 3 | 1 m | 1.47 big | 2.60 big | 8.7 big, 34.9 small |

(30 seeds per row; "free cells across" = depth minus the parapet cell and the tower-face cell; the packer column
is the wall variant.) On a 4 m ring the doc's reserve-first step uses the whole free depth for the path. The
existing RooftopProcessor inset (3 m, study line 15) leaves nothing on any ring under 6 m, so "partition what is
left into zones" has no input. The IMC 304.11 10 ft rule puts every point of a ring under 6.1 m within the guard
zone. RooftopMechanicals' default body is 3 × 6 m (study line 9); with one cell of clearance each side it needs a
ring of at least 7 m. With the tower face as a wall, WFC does place units on a 4 m ring, but they block the only
2 m-wide route (18.5% reachable).

**What the doc says about this.** Section 6.2 has one line on tier edges ("treat as a wall border", lines
989–990) and section 6.3 covers L, U, curved and acute outlines. Nothing addresses strips. The doc already
contains the tool that fits a strip: a ring is a closed 1D run, which is the 4.6 chain sampler's case (exact
counts, no contradictions). It never makes that connection.

**Consequence.** P1/P1b/P2 would be built and tuned on rectangles. At integration with tiered buildings most roof
polygons would come out empty or blocked. The frequency calibration (finding 6) also fails on small polygons.

### 2. The reachability collapse is a property of the tileset and metric, not of WFC — CONFIRMED

**Claim** (summary lines 63–66; section 3 item 4, lines 518–520; 6.5 option 2, line 1035; section 10 item 3,
lines 1300–1301): reachability "fell from 78% on a 10 × 8 roof to 7% on a 32 × 24 roof … Locally legal, globally
aimless … both measured."

**Reproduced.** `python wfc_toy_v001.py` reproduces every row of the section 3 table and both printed roofs
exactly, apart from timings.

**Why it is not a WFC result** (experiment A and an inline check):
- Every serviced unit has exactly **one** service face and the door has one. Walkway pieces have no dead ends.
  In `pathNoT` there are no junction pieces, so every walkway component is a simple chain with two ends. **The
  door can reach at most one unit.** Measured: reached units per roof = 1 on all 200 seeds at each of 10×8,
  16×12, 24×16 and 32×24. The reported 79.4% → 7.1% is 1/1.26 → 1/14: a growing denominator. Any sampler using
  these tiles would give the same numbers.
- In `path`, T and cross pieces are weighted 0.15 and 0.05 against 1.0 for corners. Mean reached units per roof:
  0.97, 0.91, 1.04, 1.06 across the four sizes. With junction weight 3.0, reached units at 32×24 rise from 1.06 to
  3.15 (6.7% → 25.1%). The number is a tuning artefact.
- Deck is not counted as walkable, although the deck *is* the roof surface. Counting deck plus walkway gives
  **100% of units and 100% of roofs reached** at every size. Even at the doc's own path width of 2 cells (8.0
  metric, line 1184), 75–87% of units are reached on the `path` roofs from 16×12 up.
- "Roofs fully reached" includes vacuous roofs: 4.5% of 10×8 and 16×12 `path` roofs have no serviced unit.
- The 10×8 test roof puts the bulkhead door one cell from the parapet (`by = H // 2` on 8 rows). Under the doc's
  own 6 ft door clearance (504.4.6) it is not a legal test roof. No 2-wide route from the door exists there.

**What survives.** On a fair metric (deck is walkable, route at least 2 cells wide), the loose WFC reaches 59–63%
of units and **12.5–39% of roofs** fully (B). So "WFC does not deliver access" is true, but for a different reason
and with different numbers than the doc gives.

**The remedies the brief asked about.** A DeBroglie-style connectivity constraint (articulation-point forcing,
restart only, class `ConnRoof`) does give 100% reachability. It costs a lot:

| roof | first-try contradiction | restarts/seed | unsolved | ms/seed | serviced units/roof (plain → +conn) |
|---|---|---|---|---|---|
| 10×8 | 20% | 0.23 | 0/60 | 2.7 | 1.20 → 0.70 |
| 16×12 | 73% | 2.88 | 0/60 | 83 | 2.70 → 1.23 |
| 24×16 | 95% | 17.65 | 3/60 | 1,973 | 6.52 → 3.07 |
| 24×16 L | — | 7.1 tries | 0/20 | 729 | → 2.45 |
| 32×24 | — | — | **12/12 unsolved in 20 tries** | 8,409 | — |

So the doc's 6.5 option 3 ("usually require[s] backtracking", "too much machinery for a VEX v1") is right, for
this tileset. Merrell's cheaper order-based connectivity constraint is cited by the doc (1.3, lines 228–229). The
TVCG paper says it exists to "eliminate the possibility of isolated loops and create fully connected roads",
which is exactly the toy's failure. It is never tested and is not in the 6.5 list. Reserve-first (option 1) makes
this moot on rectangles.

**Consequence.** The doc's most quotable result is wrong as stated. Quoted elsewhere, it misrepresents WFC. Inside
the doc it overstates how badly the grid approach fails and hides that the real limit is tileset topology (degree-1
terminals, rare junctions).

### 3. The packing baseline was asserted, not measured — and it wins outright — CONFIRMED (in the doc's favour, with a twist)

**Claim** (3 item 8, lines 528–532; 4.5, line 673; 8.0, lines 1193–1195): packing is "the thing WFC must beat";
"I did not code that baseline". It was presented as a test to run, not a result.

**Measured** (experiment E, 200 seeds per row; same roofs, bulkhead, unit sizes, per-object weights, one-cell
deck clearance, E–W banking; the packer's density target was set to WFC's mean cover; both are pure Python):

| roof | method | ms/seed | clearance violations | units reached, 2 m route (units / roofs) | big-unit rate per weight vs 1×1 (RTU Tank Mech MechR) |
|---|---|---|---|---|---|
| 24×16 | WFC loose | 6.67 | 0 | 62.9% / 27.5% | 0.18 0.17 0.09 0.10 |
| 24×16 | pack | **0.12** | 0 | 80.0% / 69.0% | 1.06 1.05 1.11 0.97 |
| 24×16 | pack + access check | 6.89 | 0 | **100% / 100%** | 1.04 1.05 1.12 0.97 |
| 32×24 | WFC loose | 26.66 | 0 | 60.9% / 17.5% | 0.19 0.21 0.13 0.12 |
| 32×24 | pack | **0.20** | 0 | 87.5% / 80.5% | 0.98 0.96 1.00 0.99 |
| 32×24 | pack + access check | 37.40 | 0 | **100% / 100%** | 0.98 0.98 1.01 0.99 |
| 24×16 L | WFC / pack / pack + access | 6.42 / 0.11 / 5.45 | 0 / 0 / 0 | 59.4/24.0 · 80.4/64.5 · 100/100 | 0.15–0.18 vs 0.87–1.02 |

With requested exact counts (1 tank, 2 RTU, 1 Mech, 1 MechR, 6 condensers, 5 vents, 3 skylights, 7 solar on 24×16,
largest first, access enforced) the packer had a mean |count error| of 0.025 per roof, 0 clearance violations,
100% of roofs reachable, at 16 ms per seed.

**The twist.** The doc's recommendation is therefore *too cautious*, not too kind. Every property WFC was meant to
add on a fine grid, the packer delivers too or WFC does not deliver at all. Neighbour patterns (banks, rows) are
the exception, and the doc itself found WFC does not produce them either (3 item 6). What remains for WFC in the
rooftop plan is step 4, the zone-graph solve, and the doc offers no evidence that it adds anything visible.
**PLAUSIBLE:** P1b fails its own stop rule too, unless the adjacency table encodes something a sorted pick by
zone cannot.

### 4. The 6 ft clear path is applied beyond the code's scope — CONFIRMED (text)

**Claim** (6.7, lines 1120–1121): "The 1.83 m clear path and the 1.83 m door clearance are the dominant layout
features on a New York roof and are *global*. They belong in the reserve-first step."

**Primary text** (FDNY Chapter 5, 2022, read in full this session): "504.4 Rooftop access and obstructions. The
rooftops of buildings 100 feet (30 480 mm) or less in height, except rooftops with a slope exceeding 20 degrees …
shall be designed …". The doc states this scope in its heading (line 1077) but drops it in the conclusion.
Setback rooftops count *only within* that scope ("'rooftop' shall include rooftops of building setbacks").

**Consequence.** Tiered buildings with setback terraces are usually above 100 ft, so the code basis for
reserving 1.83 m on every tier mostly does not apply. Applied as a hard rule, it empties every ring under 6 m
(finding 1) with no code reason. It should be a style switch.

### 5. The toy's "equipment cover" counts the fixed bulkhead — CONFIRMED

`run()` adds `sum(1 for t in out if R.name[t][0] not in "WGPX")`, which includes `Bulk_*` cells, over a
denominator that excludes them. The bulkhead adds 9.1 points at 10×8, 2.9 at 16×12, 1.3 at 24×16 and 0.6 at
32×24. The reported 13.2% / 14.0% cover at 10×8 is really about 4–5% placed equipment (5.2% measured for `path`
excluding the bulkhead). The downward trend of cover with size in the section 3 table is partly this artefact.
Low consequence; it matters only if the cover column is used to set P1 targets.

### 6. Multi-cell frequency bias: real, not an artefact — and worse on small polygons — NOT A PROBLEM (extended)

**Claim** (2.3, lines 354–357; 3 item 5): equal-weight 2×2 units appear about 5× less often than 1×1, 3×2 about
11× less.

**Tested** (experiment D, 24×16, 100 seeds). The toy shares a unit's weight across its sub-tiles. That is the
*per-object* convention, so the fair one; the per-cell alternative would favour big units 4–6× by fiat. The bias
persists under all three cell orders: RTU 5.7× rarer with min-entropy, 6.3× with scanline (Merrell's order) and
5.1× with random order. So it is not the entropy heuristic. The mechanism is the weight-30 deck filler being fixed
cell by cell, which fragments free 2×2 windows; a packer never commits empty space and shows no such bias
(finding 3). Calibrating weights (×6.7 RTU, ×7.2 Tank, ×12.8 Mech, ×11.6 MechR, found at 24×16) restores parity at
24×16 and 32×24 (0.95–1.17) but **not on small roofs**: at 10×8, RTU 0.42 and Tank 0.13; at 16×12, 0.59–0.87.
The doc's "none makes weights equal frequencies" (line 482–483) is slightly too strong at one size. Across sizes
it is right, and the size dependence lands exactly on the small ring and terrace polygons of finding 1.

### 7. Houdini / Labs claims — CONFIRMED, one wording overstated, one defect missed

Checked against `sideeffects/SideFXLabs` (branch `Development`, pushed 2026-11-30T19:11Z) via the GitHub API, and
against the solver's Python extracted from `Contents.mime` at three commits.

| claim (doc line) | status | evidence |
|---|---|---|
| `labs::2d_wavefunctioncollapse::1.1`, file `otls/2d_wavefunctioncollapse.1.1.hda`, 1.0 also ships (715) | confirmed | `INDEX__SECTION`: `Operator: labs::2d_wavefunctioncollapse::1.1`, `Label: Labs 2D Wave Function Collapse`, `Inputs: 2 to 2`; 1.0 in `2d_wavefunctioncollapse.hda` |
| `labs::wfc_initialize`, `labs::wfc_sample_paint` (716–717) | confirmed | `Operator: labs::wfc_initialize` (Label "Labs WFC Initialize Grid", inputs 0); `Operator: labs::wfc_sample_paint` (inputs 1–2) |
| doc pages for 20.0 / 21.0 / current (720) | confirmed | HTTP 200 on all nine URLs; current page headed "Houdini 22.0" |
| Python SOP using numpy (741) | confirmed, with precision | The HDA is a subnet (`Python: false` in the index); the solve is an inner `python4` SOP: `import numpy as np`, `from collections import Counter`, `from itertools import chain` |
| overlapping model only, 2D only (729, 753) | confirmed | patterns cut N×N from the sample and compared by overlapping rows/columns; four-neighbour 2D grid only |
| "entropy" = count of patterns, ties by dict order (742–743) | confirmed | `EntropyGrid[...] = len(OutputGrid[...])`; `min(EntropyGrid, key = EntropyGrid.get)` |
| reseed `Seed + attempt * 100`, patterns recomputed per attempt (745–746) | confirmed | `np.random.seed(Seed+solveattempt*100)`, then `CreatePatternsFromInput()` inside the loop |
| silent failure: print only (747–749) | confirmed | `print ("Surpassed max number of contradiction retries.... Aborting")`. The comment above it reads "we will throw an error to tell the user", but no `hou` error or warning is raised |
| TODO "only instantiate once" (750) | confirmed | last line of the code |
| last functional change Feb 2021; later commits only menus (763–767) | **substantively confirmed, wording overstated** | Commits: 2021-02-04 b008c715, 2022-12-12 0634cbde, 2023-02-16 e4b27a9d, 2025-07-27 774be91b. The solver Python is byte-identical before and after 0634cbde and today. But 0634cbde is not a menu change: it re-saves the definition (Contents.mime +627/−632; Houdini version 18.5.468 → 19.0.720), deletes the `OnCreated` analytics script, drops the `Version` section and renames a folder parm (`folder2` → `fd_input`). e4b27a9d also relabels the node. |
| VEX: "recursion will not work" (825) | confirmed | VEX language page: "The functions are in-lined automatically by the compiler, so recursion will not work." The same page adds "To write a recursive algorithm, you should use shader calls instead", which is no help in a SOP wrangle. `dict` maps **strings** to values only. |

**Missed defect (CONFIRMED on the extracted expression; not run in Houdini).** With "Produce Tileable Output" off,
the solver drops propagation to neighbours it thinks wrap around:
`yiswrapping = abs(NeighborCellIndex // OutputGridSize[1] - CellIndex // OutputGridSize[1]) > 1`. The row index
should divide by `OutputGridSize[0]` (the width; `x = CellIndex % OutputGridSize[0]`). Evaluating the shipped
expression: on a 16×10 output grid, 84 of 144 genuine vertical neighbour pairs are treated as wrap-around and not
propagated; at 20×10 and 30×10, **all** of them. Square and tall grids are unaffected. Wide non-tileable outputs
can therefore violate vertical adjacency without any contradiction or message. This strengthens the doc's "do not
rely on it"; it does not change the recommendation.

### 8. The summary credits the current tool with a strength its study denies — CONFIRMED (text)

**Claim** (summary, lines 29–30): the current approach is "already strong on some things WFC is weak on (sizes
that fit, no overlaps)". The RooftopProcessor study, line 35: "Props are **not sized to their zone**". The doc's
own section 0 (line 96) says the same: "no per-zone sizing (zone `Width`/`Depth` are computed, then deleted)".
Grammar v003 J10 also records RooftopProcessor as "unseeded" (`rand($PT)`), while the doc's summary says "seeded
shuffle". Only `sort … seed 0` is seeded. Low consequence, but the comparison "WFC vs what we have" starts from a
flattered baseline.

### 9. Load-bearing items that rest on nothing measured — PLAUSIBLE

- **WFC on the zone graph (4.3 step 4; P1b).** This is the only place WFC survives in the rooftop recommendation,
  and it was never run: no zone graph, no adjacency table, no output. "My expectation is that this variant fits
  AssetBash better" (line 1215) is the whole support. Brick-divide zones have irregular adjacency (offset rows),
  so the directional rules the doc wants ("banks E–W", "rows") need the `i[]@nbrdir` labels of 5.6, which are
  unspecified for a brick pattern.
- **"About 30 lines of VEX"** for the packer (line 1194). Plausible; mine is about 40 lines of Python without the
  access check. Not a risk.
- **Section 4.2 comparison table**, marked "All cells are my judgement" (line 608). It is the basis of 4.3–4.6.
  Finding 3 now backs the packing row with measurement; the WFC rows remain judgement.
- **Concerns that evaporate.** Section 2.1 lists "contradictions from global constraints" as **major** for roofs.
  The plan resolves this by keeping global constraints out of WFC (5.8 item 3), which is sound. But the
  terrace recommendation (4.5) keeps "one path from the door" and "furniture groups" (multi-cell tiles) inside
  the same machinery whose frequency bias (finding 6) is worst on small areas. Terraces are exactly 6 × 10 m-class
  polygons. The doc calls frequency drift tolerable there ("roughly this density is acceptable"); on a 10×8 grid,
  calibrated 2×2 groups still came out at 0.13–0.42 of their target.

---

## Literature and code citations checked

| citation (doc line) | status | what I read |
|---|---|---|
| Gumin licence "MIT", samples excluded (1270) | confirmed | raw `LICENSE`: "MIT License / Copyright (c) 2016 Maxim Gumin … Provided image samples and tiles are not part of WaveFunctionCollapse software." GitHub reports SPDX `NOASSERTION` because of that extra line. |
| Gumin README: NP-hard / "surprisingly rarely", AC-4, Merrell AC-3 generalisation, higher dimensions, Markov analogy (125–141, 190–193, 256) | confirmed | raw README.md |
| Karth & Smith 2017: "non-backtracking, greedy search"; "does not implement local backtracking and instead globally restarts"; MRV "tightest or smallest domain"; "flood fill"; zero conflicts; "rather than the entropy heuristic"; random order "pathological"; Skyline "hundreds of conflicts", "one-minute timeout", "quickly resolved"; "surprisingly subtle"; Caves of Qud footnote 24; O'Leary "1-dimensional WFC sequence" (128–164, 321–323, 336–338, 692–694) | confirmed, all verbatim | PDF text, adamsmith.as |
| Merrell 2021: "two versions of the same algorithm"; created 2005 / paper 2007; "great difficulty … over 20 minutes"; "greatly increases the failure rate"; AC-3/AC-4 "remove the same set of labels"; "Every pair of neighbors is the same"; "By far the slowest part"; Theorems 3.3.4 / 3.3.6; "exponentially more difficult" (195–218, 169–170, 397) | confirmed | PDF text. The same paper also says, under Timing, "The different cell order (lowest entropy vs scanline) has little effect." The doc quotes the failure-rate passage and not this one; both are Merrell's. |
| Merrell & Manocha TVCG: connectivity "by changing the order in which the states are assigned"; large-scale constraints on a volumetric grid (227–231) | confirmed | PDF text; the same passage adds "eliminate the possibility of isolated loops" (see finding 2) |
| DeBroglie constraints table and warnings (281–297) | confirmed | constraints page (BorderConstraint "just a convenience"; Count, Separation, PairSeparation, MaxConsecutive, MirrorX/Y, Symmetry; "hard for the WFC to find a valid solution"); path page ("generally more performance heavy"; Connected "for any given two relevant cells, it is possible to connect them"; Loop; Acyclic) |
| NYC FC 504.4, 504.4.1(1), 504.4.3, 504.4.4, 504.4.4(2), 504.4.5, 504.4.6, 504.4.11.1, 512.2 (1077–1101) | confirmed, numbers and section numbers correct | FDNY `chapter-5-2022.pdf`, full text. 512.2 item 2: encroach "up to 2 feet (610 mm)", never "less than 4 feet (1219 mm)", roofs "25 feet (7620 mm) or less" — as stated. Scope caveat: finding 4. |
| IMC 2021 304.11 guards (1106–1109) | confirmed against code text | ICC 2021 IMC Study Companion sample (4317S21), "Code Text: Guards shall be provided where various components that require service and roof hatch openings are located within 10 feet (3048 mm) of a roof edge … more than 30 inches (762 mm) above … extend not less than 30 inches (762 mm) beyond each end". The CodeNote PDF also has the 42 in (1067 mm) top. |
| IMC 306.5 (1110–1112) | confirmed against the CodeNote | the doc's source; code text itself not obtained (codes.iccsafe.org returns 403) |
| IMC 306.1, 30 in working space (1113) | still unverified | secondary sources only (Indiana DHS interpretation of the 2014 IMC: 30 × 30 in on the control side). The doc already marks it unverified; nothing depends on it. |

---

## What I tried and could not break

- **Reproducibility of the toy.** Re-ran `wfc_toy_v001.py` (Python 3.11.9): every count, rate and both printed
  roofs match section 3; timings within ±20%. Determinism held: seed 7 gives the same hash twice in one process,
  and the same tables across two processes.
- **"A universal filler makes contradictions vanish"** (3 item 2; 5.8 item 1). Tried scanline and random cell
  order, an L outline and ring outlines with parapet or wall tower faces: 0 contradictions and 0 unsolved in
  every loose-tileset run (more than 2,500 roofs). Could not break it.
- **"Weights are not frequencies"** (finding 6). Tried to show it came from the entropy heuristic (no: scanline and
  random orders give the same bias) or from the weight convention (the per-object convention is the fair one).
  Could not break it; extended it to small polygons.
- **"Path constraints need backtracking"** (6.5 option 3). Built the constraint (articulation forcing, restart
  only): 100% reachability, but 95% first-try contradictions at 24×16 and 0 of 12 solved at 32×24. Could not
  break it for this tileset.
- **"Do not depend on Labs"** (5.4). Every factual claim about the solver checked out, and an extra defect turned
  up (finding 7). Could not break it.
- **Clearance by sockets.** An independent checker found 0 clearance violations in every WFC loose output
  (1,000 roofs in B and E) and every packer output.
- **Literature representation.** More than 30 quoted passages across Gumin, Karth & Smith, Merrell ×2, DeBroglie,
  FDNY and ICC (table above). No misquotation found. The only selective reading is Merrell's "cell order has
  little effect" timing remark.
- **Facade (grammar, not WFC) and storefront (exact 1D sampler) recommendations.** Not attacked experimentally;
  no counter-evidence found in the sources read. The 1D argument is standard dynamic programming over a chain and
  is sound as stated.

## How much weight this review carries

Strong where marked CONFIRMED: the numbers come from `wfc_review_v001.py`, which imports the toy unmodified and
reuses its tilesets, roofs and seeds. Weak in the same way the doc is weak: both are pure-Python desk experiments
on invented tilesets. Nothing here measures VEX, Houdini cook time or real AssetBash tools. The packer is mine,
written for this comparison; its access check is a 2×2-block flood fill at 1 m cells, a proxy for the 1.83 m
clear path, not the code's geometry. Experiment C used 60 seeds (12 at 32×24) because each solve takes seconds.

## Reproduce

```
python U:/AB_Standardization/research/wfc_review_v001.py A B   # reachability fairness, ~20 s
python U:/AB_Standardization/research/wfc_review_v001.py C     # connectivity constraint, slow (32x24 row takes hours at 60 seeds)
python U:/AB_Standardization/research/wfc_review_v001.py D E F # frequency bias, packer baseline, rings, ~4 min
```
The 32×24 constraint row in finding 2 came from a reduced run (12 seeds, 20 tries) using the same `ConnRoof` class.
The junction-weight sweep (T/X weight 0.15 / 1.0 / 3.0) and the reached-units-per-roof distribution were inline
runs against the toy. Both are three-line loops over `toy.Roof(...).solve(s)` with `R.wt` edited for the `W*`
tiles with three or more walkway sides.

## Sources read in this review

- SideFX Labs repository, GitHub API and raw files — https://github.com/sideeffects/SideFXLabs (commits b008c715, 0634cbde, e4b27a9d, 774be91b; `otls/*wfc*`, `otls/2d_wavefunctioncollapse*.hda`)
- SideFX docs: https://www.sidefx.com/docs/houdini/nodes/sop/labs--2d_wavefunctioncollapse.html ; https://www.sidefx.com/docs/houdini/vex/lang.html
- Gumin README and LICENSE — https://github.com/mxgmn/WaveFunctionCollapse
- Karth & Smith 2017 — https://adamsmith.as/papers/wfc_is_constraint_solving_in_the_wild.pdf
- Merrell 2021 — https://paulmerrell.org/wp-content/uploads/2021/07/comparison.pdf ; Merrell & Manocha TVCG — https://paulmerrell.org/wp-content/uploads/2021/06/tvcg.pdf
- DeBroglie — https://boristhebrave.github.io/DeBroglie/articles/constraints.html ; https://boristhebrave.github.io/DeBroglie/articles/path_constraints.html
- FDNY Fire Code Chapter 5 (2022) — https://www.nyc.gov/assets/fdny/downloads/pdf/about/chapter-5-2022.pdf
- ICC 2021 IMC Study Companion sample — https://shop.iccsafe.org/media/wysiwyg/material/4317S21-Sample.pdf ; ICC CodeNote — https://www.iccsafe.org/wp-content/uploads/23-22617_PMG_CodeNote_Update_Worker_Safety_FLR_FINAL.pdf
- Indiana DHS, IMC 306.1 interpretation (secondary) — https://secure.in.gov/dhs/files/Section-306.1-Location-of-working-space.pdf
- AssetBash studies: `modeling_study/grammar/modeling_grammar_v003.md` (F, J), `studies/RooftopProcessor.md`, `studies/RooftopMechanicals.md`, `studies/SidewalkProcessor.md`
