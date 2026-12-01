# Wave Function Collapse for decoration and rooftop generation — research v001

Date: 2026-11-30 · Scope: AssetBash procedural tools, Houdini 22 · Status: desk research, nothing built in Houdini.
Companion file: `U:/AB_Standardization/research/wfc_toy_v001.py` (a toy experiment, results in section 3).

Evidence tags used on every substantive claim:

| tag | meaning |
|---|---|
| **[read]** | I read the primary text myself in this session (raw file, PDF text, source code, API response). |
| **[read-s]** | Primary page fetched live, but read through the fetch tool's summariser; short quotes may be imperfect. |
| **[secondary]** | A reliable account by someone other than the author of the work. |
| **[toy]** | Measured by my own script in this session. A toy; says nothing about VEX or Houdini speed. |
| **[inferred]** | My reasoning from the sources. Not tested. |
| **[unverified]** | I could not confirm it. Treat as a lead, not a fact. |

---

## Summary (one page)

**What Jordan asked.** "We should look at how we can use Wave Function Collapse for decoration or rooftop
generation."

**Short answer.** WFC is a good *filler* and a poor *planner*. It guarantees that every neighbouring pair of
cells is legal. It guarantees nothing about the whole roof: not how many water tanks there are, not that the
equipment clusters near the core, not that a person can walk from the stair bulkhead to each unit. Those are
the things that make a roof read as designed. The current AssetBash approach (partition the roof into zones,
classify by area, pick with a seeded shuffle) is weak on exactly the things WFC is strong on (neighbour
relationships, border logic, patterns such as banks and rows) and already strong on some things WFC is weak on
(sizes that fit, no overlaps). So the useful result is a hybrid, not a replacement.

**Recommendation per job.**

| job | recommendation | what WFC adds over seeded scatter |
|---|---|---|
| (a) Rooftop equipment layout | **Plan first, fill second.** Reserve the bulkhead, the access path and the parapet strip by rule. Place the few large units by packing into the existing zone partition. Use a small constraint solve (WFC on the *zone graph*, not on a fine grid) only to decide which class goes in which zone and what sits next to what. | Neighbour rules as data: banks of condensers, solar rows, "nothing tall at the parapet", "no two tanks adjacent". Not counts, clustering or access. |
| (b) Facade decoration | **Grammar / slot rules. Not WFC.** A facade is a hierarchy (floors, bays, openings) with strict alignment; split grammars were designed for it. Attach signs, lights, awnings, fire escapes and plant-ons to named slots of the bay grid with exclusion rules. | Very little. Possibly ornament bands and 1D rhythm (see d). |
| (c) Terrace / plaza dressing | **The best fit for WFC of the four.** Small areas, a border that matters (planters at the edge), a fixed door, furniture that comes in groups. Prototype it, and compare against simple packing of pre-made groups. | Coherent groupings and edge treatment from one rule table; fixed tiles blend in. |
| (d) Storefront sequencing along a street wall | **A constrained 1D sequence, solved exactly.** In one dimension the problem is a chain; it can be sampled with no contradictions at all. Call it WFC if you like, but it needs no entropy heuristic and no restarts. | Neighbour rules ("no two of the same type side by side", "entrance next to lobby") plus counts, with a seed. |

**What exists in Houdini today.** SideFX Labs ships three nodes: `Labs 2D Wave Function Collapse (Solver)`,
`Labs WFC Initialize Grid`, `Labs WFC Sample Paint` [read]. The solver is 2D only, overlapping model only, and
is a **Python SOP using numpy** [read: source]. Its last functional change was February 2021; later commits
only reorganise menus [read]. On a failed solve it prints a message and does not raise a node error [read].
It cannot be relied on for AssetBash: wrong model (example-driven overlapping, not socket tiles), no multi-cell
tiles, no path or count constraints, Python, and a third-party node type on the output path is a release defect
by the house rule. It is fine as a reference and for experiments.

**Is a self-contained solver practical?** Yes. A tiled-model WFC is about 150 lines. A single Detail Wrangle
(VEX) is the right home: arrays, loops and dictionaries exist; recursion does not, which rules out the simplest
form of backtracking but not restarts [read-s]. Roofs are small problems (a 30 × 20 m roof at 1 m cells is 600
cells); the literature's trouble starts at tens of thousands of cells. I have **not** measured VEX speed.

**What to prototype first.** P1: a tiled WFC in one Detail Wrangle, written against a *generic neighbour
graph* (so the same solver later runs on a grid, on the zone partition, on a facade bay grid and on a 1D run),
on a rectangular roof with about ten tile types, deterministic by seed, restart on contradiction, with a
**metrics wrangle built at the same time** and a 30-line packing baseline to beat. If P1 cannot beat the
baseline on the metrics in section 8, stop and extend the existing zone approach instead.

**The toy experiment, in one paragraph** [toy]. A 194-line pure-Python tiled WFC with multi-cell units, a
parapet border, a fixed bulkhead and an L-shaped outline. With a "loose" tileset (every unit must be
surrounded by open deck) it never contradicted in 1,000 runs. With walkway tiles added, 1–10% of first attempts
contradicted, and restarts always recovered. But the share of serviced units actually connected to the
bulkhead door by walkway fell from 78% on a 10 × 8 roof to 7% on a 32 × 24 roof, and the share of roofs where
*every* unit was connected fell from 85% to 0%. And a 2 × 2 unit given the same weight as a 1 × 1 vent appeared
about five times less often. Locally legal, globally aimless, and weights are not frequencies: both measured.

**Biggest things I could not verify** (full list in section 11): VEX performance; Oskar Stålberg's talks at
first hand; the 2021 Karth & Smith journal paper (download refused); typical stair/elevator bulkhead
dimensions; condenser and cooling-tower footprints; the exact text of IMC 306 service clearances.

---

## 0. Baseline: what AssetBash does now

Read from the modeling study (grammar v002 sections E, F, G; studies of SidewalkProcessor, RooftopProcessor,
RooftopMechanicals). These are offline readings of extracted networks, not cooks.

**The decorating pattern (grammar F, from SidewalkProcessor)** [read]:
1. Run → candidate points: explode edges, length attribute, threshold by length, shrink about the centroid to
   clear corners, resample at a spacing.
2. Facing: extrude the run upward, read the side normal, `orient = quaternion(lookat(N, 0, up))`.
3. Sparse pick: seeded shuffle plus 1-of-N.
4. Area decoration: big grid minus a boolean of the inputs minus a mask, then scatter.
5. Asset choice as data: a string array indexed by a random attribute → `s@unreal_instance`.

**The rooftop pattern (RooftopProcessor 1.0)** [read]: keep `@name=RoofPlane`; inset 3 m from the parapet;
brick-divide into 3 × 5 m zones; drop the border strip; classify zones by area into small (1–9 m²), medium
(9–39 m²), large (≥ 40 m²); seeded sort and 1-of-7 pick of the smallest zones for antennas; a water tank on
every large zone.

**Known gaps in the baseline** (all from the studies) [read]:
- No parameters at all on RooftopProcessor; every size, threshold, ratio and seed is typed inside.
- Two prop types hard-wired; medium and small zones unused; the library's mechanicals, stair tops, vents,
  skylights, signs and solar panels are not placed.
- No orientation, no exclusion masks, no per-zone sizing (zone `Width`/`Depth` are computed, then deleted).
- A water tank on *every* large zone: no count control.
- Geometry copies, not instance points.
- The random attribute trap (`@rand` read but never written) in SidewalkProcessor.

**What the baseline does not attempt at all** [inferred]: any relationship *between* placed things. Nothing
says "condensers come in banks", "the tank stands near the bulkhead", "keep a path clear", "nothing tall within
3 m of the edge on the street side". That gap is the honest case for looking at constraint methods.

The study's own conclusion is the right starting point: *"partition an area into sized zones and map zone
class → asset (the right model for roofs, plazas and courtyards, where size decides what fits)"* [read].
WFC has to beat that, or slot into it.

---

## 1. What WFC is, precisely

### 1.1 Gumin's WaveFunctionCollapse (2016)

Source: the repository README and licence [read].

- Stated goal: output bitmaps "locally similar" to an input. Two conditions: **(C1)** the output contains only
  N×N pixel patterns present in the input; **(Weak C2)** the distribution of N×N patterns over many outputs
  should be similar to the input's. Typical N is 3 [read].
- The **wave** is an array with one element per output position; each element holds a boolean per pattern
  ("not yet forbidden"). All start true [read].
- Loop: **observe** — find the element with minimal non-zero Shannon entropy and collapse it to one pattern,
  chosen according to the pattern distribution in the input; **propagate** — remove patterns elsewhere that
  are no longer compatible. Finish when everything is observed, or stop when a contradiction appears [read].
- On contradictions the README says: the problem of deciding whether a bitmap admits non-trivial outputs
  satisfying C1 "is NP-hard, so it's impossible to create a fast solution that always finishes. In practice,
  however, the algorithm runs into contradictions surprisingly rarely" [read].
- Gumin's reference code **does not backtrack**. Karth & Smith: "Gumin's algorithm does not implement local
  backtracking and instead globally restarts in the rare case a conflict is reached" [read].
- Propagation: the README says WFC "translates a texture synthesis problem into a constraint satisfaction
  problem" and "currently it uses the AC-4 algorithm" (Mohr & Henderson 1986), citing Mackworth 1977 for
  consistency in networks of relations [read].

**Two models** [read]:

| | overlapping model | simple tiled model |
|---|---|---|
| input | one example bitmap | a list of tiles and which pairs may be adjacent |
| what is constrained | every N×N window of the output must occur in the input | every adjacent pair must be in the allowed list |
| where rules come from | extracted automatically from the example | authored (Gumin adds a tile *symmetry system* so pairs are listed only up to rotation/reflection) |
| Gumin's own description | "relates to the simple tiled model the same way higher order Markov chains relate to order one Markov chains" | "the simplest nontrivial case … propagation phase in this model is just adjacency constraint propagation" |

DeBroglie's documentation gives the practical trade-off: the adjacent (tiled) model is "loose", it "doesn't
constrain the choice of tiles as much as the overlapping model", and suits complex tile relationships or many
extra constraints; the overlapping model is "quite strict" and "typically needs a larger amount of sample input
to get good results" [read-s].

For AssetBash the tiled model is the relevant one: our "tiles" are tools and instance names, not pixels, and
their compatibility is a design decision [inferred].

### 1.2 What it is in constraint-solving terms

Karth & Smith (FDG 2017) [read]:
- "Operationally, WFC implements a non-backtracking, greedy search method."
- Cells are decision variables; the wave is the table of remaining domains.
- Minimum entropy is the classic **minimum remaining values (MRV)** variable-ordering heuristic: "The cell
  with lowest entropy is the variable with the tightest or smallest domain after propagation."
- The value is chosen by weighted random sample from the input's pattern frequencies.
- Propagation "implements arc consistency" like AC-3 and "proceeds via an algorithm recognizable from a
  graphics perspective as a flood fill."
- Their experiments with an answer-set-programming surrogate (Clingo) found zero conflicts on three of Gumin's
  scenarios with *or without* the entropy heuristic, and conclude "the strength of WFC comes from constraint
  propagation … rather than the entropy heuristic." A random cell order, by contrast, was pathological and
  always timed out.

**Arc consistency, AC-3, AC-4.** A value stays in a cell's domain only if each neighbour still has at least
one compatible value. AC-3 keeps a worklist of arcs to recheck; AC-4 keeps support counts and touches only
values that changed, at the price of a start-up cost [read-s: Boris the Brave, "Arc consistency explained"].
Merrell: both "produce the same results meaning they both remove the same set of labels", and AC-4 is faster
here because "every pair of neighbors is the same" so the support pre-computation is cheap [read].
Consequence for us: the choice between them changes speed, not output. A first implementation can use the
simpler AC-3 style worklist [inferred]; my toy does [toy].

**Contradiction and what to do about it.** Three known responses:
1. **Global restart** with a new random stream — Gumin [read]; Bad North ("if the algorithm fails, I just
   restart the entire thing") [secondary: Thompson 2022].
2. **Backtracking** — undo recent choices. DeBroglie has it, off by default; the docs warn it "can be quite
   slow" and "consumes a great deal of memory", "generally only appropriate for generating small arrays"
   [read-s]. Kleineberg's infinite city stores a history and undoes part of it; he reports errors are
   sometimes detected "very late" so many steps must be undone [read-s].
3. **Modifying in blocks** — Merrell's technique, next section.

### 1.3 Ancestry: Merrell's Model Synthesis, and the real differences

Sources: Merrell, "Comparing Model Synthesis and Wave Function Collapse" (28 July 2021) [read];
Merrell & Manocha, "Model Synthesis: A General Procedural Modeling Algorithm" (IEEE TVCG) [read];
Gumin's own README reference list [read]. I did **not** read the 2009 thesis itself; statements about it are
Merrell's own summary [secondary].

What Gumin says he took and changed [read]: "Merrell derives adjacency constraints between tiles from an
example model and generates a new larger model with the AC-3 algorithm. We generalize his approach to work with
NxN overlapping patterns of tiles instead of individual tiles … We introduce the lowest entropy heuristic that
removes the directional bias in generated results, is defined for irregular grids …"

What Merrell says [read]: "It is more appropriate to classify them as two versions of the same algorithm
rather than two different algorithms." Model synthesis "was first created in 2005, but not shared publicly
until a paper published in 2007."

The differences, stated by Merrell [read]:

| | Model Synthesis | WFC |
|---|---|---|
| order of picking cells | sweeps the grid in **scanline order** | picks the **lowest entropy** cell |
| large outputs | **modifies in blocks**: solves the output in smaller pieces rather than all at once | "does not implement" this |
| example-derived rules | adjacency of individual tiles/model pieces from an example | adds **overlapping** N×N patterns ("Gumin introduced the idea of using overlapping image tiles") |
| emphasis | 3D models; examples of 9K–72K voxels | "mostly focused on 2D textures" |

Merrell's measured claim: the two "produce similar results for small outputs", but "WFC has great difficulty
generating some large textures and models. It repeatedly fails. Model synthesis can generate in a few seconds
what WFC fails to generate in over 20 minutes." He attributes this mainly to cell order ("for some large
textures, picking the lowest entropy cell greatly increases the failure rate") and secondarily to blocks
[read]. His Table 1 lists WFC success rates between 0% and 45.9% on 100×100 to 400×400 textures; the row
alignment was lost in my text extraction, so I do not attribute individual numbers to named textures [read,
partially].

On theory he states that for some inputs the all-at-once problem is NP-hard (thesis Theorem 3.3.4) and for
some it "works flawlessly" (Theorem 3.3.6); for the hard ones "the problem gets exponentially more difficult
as the size of the output increases" [secondary: Merrell's summary of his thesis].

Two cautions on reading this [inferred]:
- Merrell is a party to the priority question; the comparison is his own and uses his own implementation.
  Boris the Brave, an independent implementer, says "the basic concepts are identical" and that modifying in
  blocks still "needed fairly generous block restart settings and error handling" in his hands [read-s].
- Karth & Smith found scanline-like ordering *also* conflict-free on their three scenarios [read], which is
  consistent with Merrell's point that order matters less than propagation on easy inputs.

Model Synthesis also carried constraints that WFC users later re-invented [read: TVCG paper]: **dimensional**
constraints (objects of fixed size), **connectivity** constraints (e.g. all roads connected, imposed "by
changing the order in which the states are assigned"), and **large-scale** constraints ("specified on a large
volumetric grid where each voxel records which objects should appear within it", applied "by changing the
probabilities of the states"). The last is exactly "weights by position".

### 1.4 Variants that matter here

**Tiled WFC on irregular grids and graphs.**
- Gumin: the entropy heuristic "is defined for irregular grids"; "Oskar Stalberg programmed a 3d tiled model,
  a 2d tiled model for irregular grids on a sphere" [read].
- Townscaper: the grid starts as hexagons, is split into quads, split again, then relaxed; tiles are corner
  pieces chosen by a marching-cubes style lookup and deformed to fit each irregular quad; failures "fail
  silently" [secondary: Thompson 2022]. Clicks do not place tiles; they edit hidden solidity/colour layers
  that act as constraints ("driven WFC"), and tile choice is deterministic [read-s: Boris, "Editable WFC"].
- Bad North: "over 300 tiles", modelled by hand, with tile edges scanned automatically to find valid
  neighbours; generation starts from water below and sky above; a late "navigability" check, forests where
  units cannot reach; restart on failure; "long, thin" tilesets such as pipes or walls "failed often"
  [secondary: Thompson 2022]. I could not read Stålberg's own talks (videos only).
- DeBroglie: "Topology is the abstraction … to deal with 2d grids, 3d volumes and graphs under the same
  system" [read-s].
- Kim et al., "Graph Based Wave Function Collapse Algorithm for Procedural Content Generation in Games"
  (IEICE Trans. 2020): WFC extended to non-grid content on graphs (Sudoku, map colouring, navigation meshes)
  [secondary: abstract and slides via search; paper not read].

Why this matters to AssetBash: WFC needs only *who is next to whom*. Cells do not have to be equal squares.
The zone partition RooftopProcessor already builds, or a facade's bays × floors, is a perfectly good graph
[inferred].

**3D and multi-layer.** "WFC algorithm in higher dimensions works completely the same way as in dimension 2,
though performance becomes an issue" [read: Gumin]. Kleineberg's city is a 3D tiled model with about 100
hand-made blocks plus generated rotations [read-s]. Rooftop dressing is 2D with heights; I see no need for
3D WFC there [inferred].

**Hierarchical, chunked, infinite.**
- Caves of Qud runs WFC in several passes and adds doors and connections afterwards to ensure connectivity
  [read: Karth & Smith 2017, footnote 24]; it also subdivides the map and runs different settings per area
  [read-s: Boris, tips].
- Kleineberg's first chunked attempt failed: unconstrained neighbours "sometimes left the next chunk with no
  solution"; his verdict on the lazy infinite version was "this limitation makes the WFC approach for infinite
  worlds unsuitable for commercial games" [read-s]. He later adopted Boris's layered-blocks method [read:
  Gumin README].
- Boris, "Infinite Modifying in Blocks": four offset layers of overlapping blocks; deterministic and
  independent of evaluation order; costs about four times the work; "any patterns or special constraints that
  are naturally larger than the size of a block are simply impossible" [read-s].
- Nie et al., "Nested WFC" (arXiv 2308.07307): fixed-size inner solves nested in an outer process, with
  "complete" and "sub-complete" tilesets designed so that no backtracking is needed; also a "weight-brush"
  system [read: abstract and introduction only].
- Alaka & Bidarra, "Hierarchical Semantic WFC" (FDG 2023): tiles arranged in a "consists-of" hierarchy with
  abstract meta-tiles collapsed first [secondary: abstract via search; not read].

None of the infinite machinery is needed for a roof. The hierarchical idea (collapse "mechanical zone /
terrace / solar field" first, then fill each) is relevant [inferred].

**Constraint additions.** From DeBroglie's documentation [read-s]:

| constraint | what it does | relevance to roofs |
|---|---|---|
| `BorderConstraint` | restricts tiles along the output edges; "a convenience" over banning/selecting tiles yourself | parapet ring |
| `FixedTileConstraint` | forces a location to a given tile at initialisation | stair bulkhead, setback edges, pre-placed tank |
| `CountConstraint` | number of a tile at most / at least N | "exactly one tank", "at most two RTUs" |
| `SeparationConstraint`, `PairSeparationConstraint` | keep tiles, or two sets of tiles, apart | spread, keep-away |
| `MaxConsecutiveConstraint` | no more than N in a row along an axis | storefront runs, solar row length |
| `MirrorX/Y`, `SymmetryConstraint` | symmetric output | formal terraces |
| `ConnectedConstraint`, `LoopConstraint`, `AcyclicConstraint` (path constraints) | a valid path between "relevant" tiles; two independent paths; no cycles | maintenance access |

The same page warns that with multiple constraints "it can be hard for the WFC to find a valid solution" and
suggests backtracking; path constraints are "generally more performance heavy" and "usually require
backtracking to get good results" [read-s]. Boris describes the path constraint as one that "looks globally
across the entire generated output", and notes that without it WFC "will often generate a bunch of
disconnected rooms" [read-s].

**Weights by position.** Merrell's large-scale constraints [read]; Gumin's 3D results used "additional
heuristics (height, density, curvature, ...)" [read]; Bad North varies the tile set per level and Caves of Qud
per area [read-s]. In our terms: multiply tile weights by a field, e.g. distance to the bulkhead [inferred].

**Learned or example-derived adjacency.** The overlapping model *is* learning from one example. Karth & Smith
(arXiv 1809.04432) add negative examples: "discriminative models … trained on positive and negative examples",
so an artist can refine the generator "by critique of the generator's previous outputs" [read: abstract and
introduction]. Their 2021 journal paper reportedly goes further (backtracking, heuristics, global constraints,
a VQ-VAE front end) [secondary: Gumin's README description]; I could not obtain it.

---

## 2. Known failure modes, with sources, and which ones matter here

### 2.1 Contradictions grow with output size, tileset awkwardness and constraint tightness

- Size: "As outputs grow, the chances of a contradiction rise"; for plain restarts the odds of completing a
  30 × 30 × 10 area are "tiny" [read-s: Boris]. Merrell's Table 1 shows 0–46% success at 100–400 px on
  particular textures [read, partially]. Nie et al.: "As the size of the generated content increases, the time
  and number of conflicts WFC encounters will also increase" [read].
- Tileset: it depends on the tiles — "some tilesets trivially easy and others NP-complete" [read-s: Boris];
  Bad North's long thin tiles failed often [secondary]; Merrell's two theorems [secondary].
- Added constraints: Karth & Smith added one global rule (every pattern used at least once). On the Skyline
  scenario it caused "hundreds of conflicts", and with restart-only search "it cannot find a solution within
  the one-minute timeout window", while with backtracking it was "quickly resolved by adjusting local choices"
  [read]. Labs' own parameter help says the same in plain words: respecting user constraints "will
  significantly reduce the chance of a successful solve"; larger pattern size will "reduce the chance of a
  successful solve" [read].
- Chunk seams: Kleineberg, above [read-s].

*For roofs:* size is small (hundreds to a few thousand cells), which is the friendly end. The risk is not
size; it is that we will want exactly the global constraints (counts, access) that break restart-only search
[inferred]. My toy agrees on the first half: at most 10% first-try contradictions up to 768 cells, always
recovered by restart [toy].

### 2.2 No global structure

"WFC doesn't have any global structure to it"; large maps "start to look very samey" because it is "a *local*
constraint solver" [read-s: Boris, tips]. Karth & Smith anticipate that game uses will "demand … global
constraints" such as reachability, which Caves of Qud solves with extra passes [read].

*For roofs this is the central problem.* A plausible roof is mostly global structure: one bulkhead; equipment
grouped near the core and the risers; a clear route; a solar field in one block facing one way; a tank on
the highest tier. WFC will happily produce a legal roof with five tanks along the street parapet unless every
one of those intentions is supplied from outside [inferred]. Toy evidence: adjacency rules that *permit*
condenser banks and solar rows produced mostly singletons, and walkways produced closed loops going nowhere
[toy, see the printed samples in section 3].

### 2.3 Tile-frequency bias

Gumin's own condition is "Weak C2": pattern frequencies should be *similar* over many outputs, not guaranteed
in one [read]. Karth & Smith: "The topic of sampling from combinatorial spaces with statistical uniformity
guarantees is surprisingly subtle" [read]. Boris treats weights as a tuning knob (room size "is tuned by
adjusting tile weights") [read-s], not a specification.

*For roofs:* an artist will set "one tank per roof, RTUs 20% of equipment" and expect it to hold. It will not.
In the toy, units with equal nominal weight appeared at rates 5× apart (1 × 1 vs 2 × 2) and 11× apart (1 × 1 vs
3 × 2), because big units need room and their sub-tiles are pruned near everything else [toy]. Counts have to
be enforced another way (fixed tiles placed first, or a count constraint with real backtracking).

### 2.4 Authoring adjacency rules is the real cost

- "WFC is only as good as the tiles you give it to work with"; "easy to set up", but exact results "can be
  very hard" [read-s: Boris].
- Bad North's generation "took about 2 years to develop"; a Townscaper re-skin was estimated at "somewhere in
  the region of 500 tiles" [secondary: Thompson].
- Kleineberg needed per-face connector numbers with flipped/symmetric flags *and* explicit exclusion rules for
  neighbours that "match but look bad together" [read-s].
- Gumin built a symmetry system just to keep the pair lists manageable [read].
- Karth & Smith's "fundamental tension": the more effort the examples take, "the lower the return on
  investment" [read].

*For roofs and facades:* AssetBash tiles are generators with parameters, not fixed meshes. Each "tile" is a
(tool, size class, orientation) triple, and the rule table has to be kept in step with tool versions and zone
names. That is a new published API to maintain [inferred].

### 2.5 Non-determinism unless RNG and iteration order are pinned

- The result depends on the random stream *and* on tie-breaking in the entropy search and the order of
  restarts. Gumin's code adds "random noise to break ties and near-ties" [read: Karth & Smith pseudocode].
- Kleineberg: lazy chunks give "different evaluation orders … different results"; Boris's layered blocks exist
  to fix that [read-s].
- The Labs solver seeds numpy with `Seed + attempt * 100` and uses `np.random.choice` and
  `np.random.randint` [read: source]. Its 2021 commit message says it "should also produce identical results"
  between Python 2 and 3 — a statement of intent, not a guarantee across numpy versions [read; the caveat is
  inferred].
- Editing stability is a separate issue: in a general WFC "a small change can have far reaching effects"; a
  re-run can share "nothing in common with the previous level" [read-s: Boris, "Editable WFC"].

*For AssetBash this matters twice* [inferred]. (1) Same seed must give the same roof on every machine and in
Houdini Engine: use one integer hash for all randomness, derive it from (seed, attempt, step), break ties by
lowest cell index, and never depend on point order from an upstream node that may reorder. (2) Changing one
parameter (say, parapet inset) will reshuffle the whole roof. Seeded scatter has the same weakness, so this is
not a regression, but it is not an improvement either.

### 2.6 Cost

Propagation dominates: "the constraint propagation step is the most computationally expensive part"
[read-s: Kleineberg]; "by far the slowest part of both methods is the propagation step" [read: Merrell].
Allowing rotations multiplies the pattern count ("exponentially more possibilities" in Labs' words) [read].
At roof sizes cost is not the obstacle [inferred]; the toy solved 768 cells with 42 tiles in about 50 ms in
pure Python [toy].

### 2.7 Summary: which problems bite

| failure mode | rooftops | facades |
|---|---|---|
| contradictions from size | minor (small grids) | minor |
| contradictions from global constraints | **major** if counts/access are put inside WFC | major (vertical continuity of fire escapes, one entrance) |
| no global structure | **major** | **major** (alignment, symmetry, hierarchy) |
| frequency bias | **major** for counted items (tank, bulkhead, RTUs) | moderate |
| authoring cost | moderate (about ten classes) | high (many element types × styles) |
| determinism | manageable with discipline | manageable |
| cost | negligible | negligible |

---

## 3. A toy experiment

Script: `U:/AB_Standardization/research/wfc_toy_v001.py` (194 lines, standard library only; listing in
Appendix A). **It is a toy.** The tilesets are invented for the test, not AssetBash tools; the timings are
CPython and say nothing about VEX.

**What it implements.** Simple tiled model; four-neighbour edge sockets; AC-3 style propagation on bitmask
domains; minimum Shannon entropy with a tiny noise term; weighted choice; restart on contradiction with a
derived seed (`seed * 1000 + attempt`), up to 50 attempts; no backtracking.

- **Border:** cells on the edge of the outline are fixed to a parapet tile; parapet may only touch open deck,
  so everything stays at least one cell from the edge.
- **Irregular outline:** an L-shape made by voiding one corner; void cells are fixed to a void tile.
- **Fixed tile:** a 2 × 2 stair bulkhead at a fixed position.
- **Multi-cell units:** each w × h unit is split into w × h sub-tiles joined by private sockets that match only
  their partner (2 × 2 RTU, 3 × 2 and 2 × 3 mechanical unit, 2 × 2 tank). An integrity assertion checks every
  unit is complete in every solved roof.
- **Three tilesets:**
  - `loose` — one deck tile; every outer face of every unit must touch deck (or, for condensers and solar,
    another of the same kind east–west).
  - `path` — adds eleven walkway pieces (straights, corners, T, cross; no dead ends). Condensers, RTUs,
    mechanical units and the tank each have one service face that must meet a walkway; the bulkhead has a door.
  - `pathNoT` — the same without T and cross pieces.
- **Measures:** first-attempt contradiction rate; restarts per seed; unsolved after 50; time; equipment
  coverage; **reachability** — for `path` sets, the share of serviced units whose service face is linked to the
  bulkhead door through connected walkway tiles; unit counts against nominal weights; and a determinism check
  (same seed twice in one process, and the whole run twice in two processes).

**Results** (200 seeds per row) [toy]:

| tileset | outline | grid | tiles | first-try contradiction | restarts / seed | unsolved | ms / seed | equipment cover | units reached | roofs fully reached |
|---|---|---|---|---|---|---|---|---|---|---|
| loose | rect | 10 × 8 | 31 | 0.0% | 0.00 | 0 | 0.4 | 13.2% | 100% | 100% |
| loose | rect | 16 × 12 | 31 | 0.0% | 0.00 | 0 | 1.8 | 11.2% | 100% | 100% |
| loose | rect | 24 × 16 | 31 | 0.0% | 0.00 | 0 | 6.4 | 12.0% | 100% | 100% |
| loose | rect | 32 × 24 | 31 | 0.0% | 0.00 | 0 | 28.5 | 12.7% | 100% | 100% |
| loose | L | 24 × 16 | 31 | 0.0% | 0.00 | 0 | 5.5 | 11.1% | 100% | 100% |
| path | rect | 10 × 8 | 42 | 6.0% | 0.07 | 0 | 0.8 | 14.0% | 78.0% | 85.0% |
| path | rect | 16 × 12 | 42 | 1.0% | 0.01 | 0 | 3.8 | 9.6% | 34.3% | 24.0% |
| path | rect | 24 × 16 | 42 | 2.0% | 0.02 | 0 | 13.6 | 9.5% | 16.6% | 2.0% |
| path | rect | 32 × 24 | 42 | 2.0% | 0.02 | 0 | 48.5 | 9.9% | 6.9% | 0.0% |
| path | L | 24 × 16 | 42 | 1.0% | 0.01 | 0 | 10.1 | 9.0% | 21.3% | 6.5% |
| pathNoT | rect | 10 × 8 | 37 | 6.5% | 0.07 | 0 | 0.8 | 14.0% | 79.4% | 87.0% |
| pathNoT | rect | 16 × 12 | 37 | 9.5% | 0.10 | 0 | 4.3 | 9.8% | 35.1% | 31.5% |
| pathNoT | rect | 24 × 16 | 37 | 9.0% | 0.10 | 0 | 16.8 | 9.3% | 15.4% | 1.5% |
| pathNoT | rect | 32 × 24 | 37 | 10.0% | 0.12 | 0 | 52.2 | 9.1% | 7.1% | 0.0% |
| pathNoT | L | 24 × 16 | 37 | 8.0% | 0.09 | 0 | 12.1 | 8.8% | 20.2% | 5.5% |

"Units reached" for the loose set is 100% by construction (open deck is one connected sea), not an
achievement of the solver. With 200 seeds, a rate near 5% carries a standard error of about ±1.5 points, so
small differences between rows are noise.

**Mean units per 24 × 16 roof against nominal weight** [toy]:

| unit | size | nominal weight | loose | path | pathNoT | loose count per unit weight |
|---|---|---|---|---|---|---|
| Vent | 1 × 1 | 1.0 | 5.13 | 4.77 | 4.68 | 5.1 |
| Skylight | 1 × 1 | 0.7 | 3.46 | 3.13 | 3.21 | 4.9 |
| Condenser | 1 × 1 | 1.2 | 6.26 | 5.40 | 5.88 | 5.2 |
| Solar | 1 × 1 | 1.5 | 7.61 | 7.28 | 7.55 | 5.1 |
| RTU | 2 × 2 | 1.0 | 0.94 | 0.35 | 0.24 | 0.94 |
| Tank | 2 × 2 | 0.5 | 0.44 | 0.14 | 0.12 | 0.88 |
| Mech | 3 × 2 | 0.8 | 0.35 | 0.15 | 0.07 | 0.44 |
| MechR | 2 × 3 | 0.8 | 0.39 | 0.24 | 0.20 | 0.49 |

A unit's weight was shared equally between its sub-tiles, so the nominal chance of *starting* a 2 × 2 RTU at
an open cell equals that of a vent. Other conventions would shift the numbers; none makes weights equal
frequencies.

**Two solved roofs, seed 7** [toy]. Legend: `#` parapet, `.` deck, `+` walkway, `B` bulkhead, `R` RTU,
`M` mechanical unit, `T` tank, `c` condenser, `s` solar, `v` vent, `k` skylight.

```
loose, 24 x 16                      path, 24 x 16
########################            ########################
#......................#            #..++..++..............#
#.............cc.RR....#            #..++..++...k.......RR.#
#.TT.s.c..s......RR....#            #....c..c.........++RR.#
#.TT..s.c..v........k..#            #....++++...c...c++....#
#..............s.c.....#            #.........MM+..c++.v...#
#...........v..........#            #..c......MM++++++..++.#
#..............v.......#            #+++......MM+++..+++++.#
#....v..BB.........s...#            #++c....BB....+RR...s..#
#.....k.BB.k....s.v....#            #.++v...BB....+RR.c..c.#
#......................#            #.......+.........++++.#
#.MM.s......MM...s..c..#            #...s...++++..v..c.k...#
#.MM........MM.s.....s.#            #..v.......+c...c+s....#
#.MM.k..s...MM...s.v...#            #......cc.s++...++...s.#
#......................#            #......++..............#
########################            ########################
```

**What the toy shows, and what it does not.**

1. *Multi-cell units by sub-tiles work.* Every unit was complete in all 3,000 solved roofs (the assertion
   never fired) [toy].
2. *A tileset with a universal filler does not contradict.* 0 of 1,000 in the loose set. Arc consistency
   removes every half-fitting sub-tile before it can be chosen. This matches Merrell's point that some inputs
   are simply easy [toy; the explanation is inferred].
3. *Path-like tiles bring contradictions,* 1–10% of first attempts, a little more without junction pieces.
   Restart always recovered within 50 tries at these sizes. This matches the Bad North report about thin
   tilesets [toy].
4. *Local legality is not access.* Every serviced unit touched a walkway (the sockets force it), yet at
   32 × 24 only 7% of units were on a walkway connected to the door and no roof was fully connected. Many
   walkways are closed 2 × 2 loops. This is "locally plausible, globally aimless" in one number [toy].
5. *Weights are not frequencies.* Per unit of weight, 2 × 2 units appear about 5× less often than 1 × 1 units
   and 3 × 2 units about 11× less; with walkways, RTUs fall to about 14× less [toy].
6. *Rules that permit a pattern do not produce it.* Condensers may bank and solar may form rows; mostly they
   do not. The large units are not near the bulkhead. The "loose" picture is recognisably a random scatter
   with clearances [toy, by inspection].
7. *Deterministic.* Two separate runs produced identical output apart from timings [toy]. That is CPython's
   Mersenne Twister on one machine; it proves the algorithm is deterministic, not that a VEX port will be.
8. *Not shown:* anything about quality against the existing RooftopProcessor, anything about VEX, anything
   about real tools. The loose result could be reproduced by throwing rectangles at the roof and rejecting
   overlaps, with no solver at all — I did not code that baseline, but nothing in the loose rules needs
   propagation [inferred]. **That is the uncomfortable finding: where WFC is safe it adds little, and where it
   adds something it needs outside help.**

---

## 4. Is WFC the right tool for each job?

### 4.1 The alternatives

**Shape / split grammars.** Müller, Wonka, Haegler, Ulmer, Van Gool, "Procedural Modeling of Buildings"
(SIGGRAPH 2006) [read]. CGA shape derives a building top-down: mass model first, then facades. The parts that
matter here:
- *Split* along an axis into sized parts; *Repeat* tiles an element "into as many elements … as there is
  space" and adjusts the element size to fit (`repetitions = Scope.sx / size`).
- *Component split* drops from volumes to faces, edges, vertices, so a rule can address "each face".
- *Context sensitivity*: **occlusion queries** ("tests for intersections between shapes", returning none /
  part / full) and **snap lines**, so that "windows or doors do not intersect with other walls, that doors
  give out on terraces or the street level, that terraces are bounded by railings".
- The paper cites earlier split grammars for facades (Wonka et al. 2003, "Instant Architecture") as the origin
  of the split rule [read: citation only; that paper not read].

A grammar is hierarchical, aligned and count-aware by construction: "one door in the middle bay, windows
repeated either side" is one rule. Its weakness is the mirror image of WFC's: relationships *between siblings
in different branches* need explicit queries [inferred].

AssetBash already works this way without the notation: knife-line frame-and-panel (A9), measure the slot and
fill it (E2), recursive split of lots (G) [read: grammar v002].

**Rule-based scatter with exclusion.** The current approach (section 0). Cheap, predictable, already built.
No neighbour logic.

**Poisson-disk plus rules.** Even spacing with a minimum distance; good for "roughly evenly spread small
things" (vents, weeds, planters). Houdini's scatter with relaxation already gives this behaviour; I did not
research the literature for this note [unverified: standard reference is Bridson 2007, not read here].

**Packing.** Rectangle packing places sized rectangles without overlap, largest first, into a free region,
with clearances added to each rectangle. It handles the one thing WFC handles worst: objects of several sizes
that must fit. RooftopProcessor's brick-divide plus area classes is a crude packing already [read: study].
I did not survey packing algorithms for this note [unverified].

**Layout by optimisation.** The interior-design literature treats layout as minimising a cost. Merrell,
Schkufza, Li, Agrawala, Koltun, "Interactive Furniture Layout Using Interior Design Guidelines" (SIGGRAPH
2011) encodes guidelines as terms of a density function and samples it with a hardware-accelerated Monte Carlo
sampler [secondary: abstract via search]. Yu et al., "Make it Home" (SIGGRAPH 2011) optimises a furniture cost
function by simulated annealing [secondary: abstract fragment via search]. These express exactly the soft,
global preferences WFC cannot (clearance, grouping, alignment, access, distance to a wall). They are iterative
and stochastic; determinism needs a fixed seed and fixed iteration count, and cost is higher [inferred].

**Constraint solvers / answer-set programming.** Smith & Mateas, "Answer Set Programming for Procedural
Content Generation: A Design Space Approach" (IEEE TCIAIG 2011): describe the design space declaratively and
let an off-the-shelf solver generate [secondary: abstract via search]. Karth & Smith expressed WFC itself in
two ASP rules and added a global constraint in one more line [read]. This is the right tool when global
constraints dominate. It is not shippable inside a locked HDA: it needs an external solver (Clingo), which is
a third-party dependency on the output path [inferred]. Useful offline to *test* a rule table.

**A language model writing the layout as data.** LayoutGPT (Feng et al., NeurIPS 2023) has an LLM emit layouts
in a style-sheet-like format and reports performance comparable to human designers on numeric and spatial
correctness for images, and comparable to supervised methods on 3D indoor scenes [read-s: abstract].
Holodeck (Yang et al., CVPR 2024) has GPT-4 produce *spatial relational constraints* which an optimisation
step then satisfies [read-s: abstract]. Note the division of labour in Holodeck: the model proposes
relations, a solver places. For AssetBash a model cannot be inside the tool (not deterministic, not
shippable, not offline). It can be used at design time to draft rule tables or reference layouts that are then
frozen as data and checked by the metrics [inferred].

### 4.2 Comparison

| | sizes that must fit | neighbour relations | counts | global structure (cluster, align, access) | authoring cost | deterministic in a locked HDA | failure mode |
|---|---|---|---|---|---|---|---|
| seeded scatter + exclusion (now) | by zone class | none | weak (1-of-N) | none | low | yes | bland, occasional nonsense |
| packing + rules | **yes** | weak | **yes** | by ordering and scoring | low–medium | yes | can leave awkward gaps |
| split grammar | **yes** | within a rule | **yes** | **yes** (hierarchy, alignment) | medium | yes | rigid; needs rules per style |
| tiled WFC | awkward (multi-cell sub-tiles) | **yes** | **no** | **no** | medium–high (rule table) | yes, with care | contradiction; aimless |
| WFC + fixed tiles + position weights | awkward | **yes** | by pre-placement | partly, supplied from outside | high | yes, with care | as above, less often |
| optimisation (MCMC / annealing) | yes | yes (cost terms) | yes | **yes** | medium (cost terms) | yes if seeded and capped | slow; local minima |
| ASP / CSP solver | yes | yes | yes | yes | medium | **no** (external solver) | time-outs |
| language model | yes | yes | mostly | mostly | low | **no** | unrepeatable; wrong numbers |

All cells are my judgement from the sources above [inferred].

### 4.3 (a) Rooftop equipment layout — recommendation

**Do not make WFC the layout engine. Use a planner, then a small constraint solve on the zone graph.**

1. **Reserve by rule** (deterministic, no randomness needed): the parapet strip; the stair/elevator bulkhead
   at the core; a clear path from the bulkhead door to the perimeter and across the roof; setbacks from tier
   edges. These are the global facts. Section 5.6 gives real dimensions.
2. **Partition what is left into zones** — the existing brick-divide, but aligned to the roof's long axis and
   sized from the equipment classes rather than typed 3 × 5 m.
3. **Place the counted, large items by packing**, largest first, scored by distance to the bulkhead (cluster
   near the core) and by tier (tank on the highest tier). Counts come from parameters or from roof area.
4. **Run a tiled WFC on the zone graph** for the remainder: each zone is a node, zones sharing an edge are
   neighbours, each zone's domain is the set of classes that fit its measured `Width`/`Depth` (a unary
   constraint the partition already provides), and a small adjacency table says what may sit beside what.
   Already-placed items are fixed nodes. A zone graph has tens of nodes, not thousands of cells.
5. **Fill each zone with its generator** (E1/E2: attribute-driven nested cook, measure the slot and fill it),
   emitting points with `unreal_instance`, `orient`, `scale`.

What WFC adds over the current seeded scatter in this scheme: neighbour relations as editable data (banks,
rows, keep-aways, "low things at the edge"), and graceful integration of fixed items. What it does not add,
and must come from steps 1–3: counts, clustering, access.

Why not a fine uniform grid (the classic picture)? Because AssetBash "tiles" are generators that fit a
measured slot, the multi-cell sub-tile machinery solves a problem the zone partition has already solved, and
the toy shows big units are then under-represented and unplaceable by weight [toy]. A fine grid remains the
right thing for *fields* of small items: a solar array with service gaps, pavers, ballast and walkway pads
[inferred].

### 4.4 (b) Facade decoration — recommendation

**Grammar and slot rules. Not WFC.**

- Facade elements are tied to the floor and bay structure: a sign band above the storefront, an awning per
  bay, a light beside each door, a balcony per window in certain columns. That is `split` / `repeat` plus
  attach points, which AssetBash already builds (B4 attach points as data, E2 slot filling) [read].
- The hard constraints are *long-range and vertical*: a fire escape is one connected structure from the second
  floor to the roof, landing at windows, usually one per so many bays; balconies stack in a column; an
  entrance happens once. These are counts and continuity — the constraints section 2.1 says break
  restart-only WFC [inferred].
- Overlap between decorations (a sign across a window, an awning under a fire-escape ladder) is CGA's
  occlusion query [read], and in Houdini a bounding-box test between candidate attachments [inferred].
- Where WFC-like logic helps: rhythm along one axis (alternating window surrounds, A-B-A bays), which is the
  1D case in 4.6, and ornament bands treated as a strip of tiles.

What a generalised decorator needs here is the grammar-F pipeline with *slots* instead of resampled points:
facade → bays × floors with names → candidate slots per element type → filters and exclusion between element
types → asset pick. A priority order with exclusion ("fire escapes claim their column first, then signs, then
lights") is simpler and more controllable than a solver [inferred].

### 4.5 (c) Terrace and plaza dressing — recommendation

**Prototype WFC here; it is the best fit.** Reasons [inferred]:
- Small areas (a terrace of 6 × 10 m is 60 cells at 1 m), so contradictions and cost are negligible.
- The border matters and differs by side: parapet (planters, benches facing in), building wall (door, lights,
  furniture against it), open edge.
- A fixed tile exists (the door), and the main global constraint is one path from the door — small enough to
  reserve by rule first.
- Furniture comes in groups (table with chairs, a row of planters, loungers in pairs). Groups are multi-cell
  tiles, and here pre-made groups are natural.
- No counted mechanical equipment; "roughly this density" is acceptable, so frequency drift hurts less.
- The interchangeable-variant trick applies directly: variant tiles with the same connections "are totally
  interchangeable" and add variety [read-s: Boris] — e.g. three planter generators behind one tile.

The honest competitor is **packing pre-made vignettes** against the edges with a reserved path, which is
simpler and may look the same. The prototype must be judged against that (section 8, P2/P3). The literature's
answer for furniture is cost-based optimisation (Merrell 2011, Yu 2011); worth knowing, heavier than we need.

Plazas are the same problem at larger size with more open space; add position weights (benches near edges and
trees, clear desire lines between entrances) [inferred].

### 4.6 (d) Ground-floor storefront sequencing — recommendation

**A constrained 1D sequence, solved exactly; not grid WFC.**

- Along a street wall the cells are bays in a row. Each bay gets a type (shop A, shop B, entrance, lobby,
  service door, blank, garage). Rules are neighbour rules ("no two identical neighbours", "entrance beside
  lobby", "service door not on the corner") plus counts ("exactly one entrance", "at least one blank per 30 m")
  plus widths that must sum to the frontage.
- A chain of neighbour constraints is the easiest structure there is: sweep once from the far end to compute,
  for each bay and type, whether a legal completion exists (and with what count of each counted type), then
  sample left to right choosing only from types with a legal completion. No contradiction can occur and counts
  are exact [inferred: this is standard dynamic programming over a chain; I did not look for a citation].
- This *is* what WFC does in 1D, minus the parts that exist to cope with 2D. O'Leary's poetry generator was
  a "1-dimensional WFC sequence" with "extra long-distance constraints induced by rhyme, meter" [read: Karth &
  Smith 2017], which is precedent for sequences with long-range rules.
- Widths: let the grammar split the frontage into bays first (`Repeat` semantics: as many as fit, size
  adjusted) [read: Müller 2006], then label the bays with the sequence solver. Variable-width shop units are a
  1D packing problem; solve it before labelling [inferred].

What it adds over seeded choice per bay: no repeated neighbours, guaranteed entrance, guaranteed counts, still
one seed.

---

## 5. WFC in Houdini — verified, not assumed

### 5.1 SideFX Labs: what exists today

All of this was read from the current SideFX documentation pages and from the `sideeffects/SideFXLabs` GitHub
repository (`Development` branch) on 2026-11-30 [read].

**Node names** (documentation titles and internal types):

| documentation title | internal type / file | role |
|---|---|---|
| Labs 2D Wave Function Collapse (Solver) | `labs::2d_wavefunctioncollapse::1.1` (`otls/2d_wavefunctioncollapse.1.1.hda`; a 1.0 definition also ships) | the solver |
| Labs WFC Initialize Grid | `labs::wfc_initialize` (`otls/wfc_initialize.hda`) | builds a sample or output grid with the attributes the solver expects; a multiparm of overrides assigns values to selections (used for constraints on the output grid) |
| Labs WFC Sample Paint | `labs::wfc_sample_paint` (`otls/wfc_sample_paint.hda`) | viewport state to paint values onto the grid from geometry carrying a `name` attribute |

The brief's "WFC Solver" does not exist under that name; the solver is "Labs 2D Wave Function Collapse".
Documentation pages for all three exist for Houdini 20.0, 20.5, 21.0 and the current docs (headed "Houdini
22.0") [read: HTTP 200 on each; I compared only the current page text].

**Inputs.** The solver takes exactly two inputs [read: `Inputs: 2 to 2`]. Per the parameter help: the output
grid is the 1st input, the sample grid the 2nd [read].

**Model.** Overlapping, example-driven. The parameters are "Pattern Search Size" (the N of N×N), "Find
Wrapping Input Patterns", "Allow Rotations", "Respect User Provided Constraints", "Produce Tileable Output",
"Seed", "Use Observed Sample Pattern Frequency", "Number Of Solve Attempts", "Starting Point", plus automatic
or manual sample and output grid sizes [read: docs]. There is no simple tiled (socket) mode.

**Representation** [read: the Python source inside the 1.1 definition]:
- Sample and output are grids of **points**; each point's string attribute `name` is the tile value.
- The solver cuts the sample into N×N patterns of names, counts frequencies, optionally adds four rotations
  (reflection is present only as a commented-out line), and computes allowed pattern adjacencies in four
  directions by comparing overlapping rows and columns for every pair of patterns.
- Output: point attributes `name`, `rotation` and `scaleX` on the output grid.
- User constraints: any output point whose `name` is not the placeholder `WFC_Initialize` is fixed to a
  pattern starting with that name, then propagated, before the main solve.

**Algorithm details that differ from Gumin** [read: source]:
- It is a **Python SOP** (`python4`) importing `numpy`, `collections.Counter`, `itertools.chain`.
- "Entropy" is the *count* of remaining patterns, not Shannon entropy; the lowest is found with
  `min(EntropyGrid, key=EntropyGrid.get)`, so ties go to dictionary order rather than random noise.
- Propagation is a worklist over four neighbours (AC-3 style), with optional wrap-around.
- Contradiction → retry, up to "Number Of Solve Attempts", reseeding numpy with `Seed + attempt * 100`.
  Patterns and adjacencies are recomputed on every attempt.
- If every attempt fails it executes `print("Surpassed max number of contradiction retries.... Aborting")`.
  I see no raised node error or warning; the output grid would be left as it came in [read for the print;
  the consequence is inferred, not run].
- A trailing comment reads "TODO: 1. Allow certain pieces to only instantiate once" — count constraints were
  wanted and not done [read].

**2D or 3D.** 2D only (name, docs, code). The author of the official tutorial wrote: "Ideally the WFC node
could work in 3D but at the moment it is only working in 2D space" [read-s: Simon Verstraete, comments on the
SideFX tutorial, 2020].

**Performance notes.** The documentation is qualitative only: larger pattern size "will also increase solve
time and reduce the chance of a successful solve"; rotations give "a longer time to solve due to exponentially
more possibilities"; tileable output "does increase solve time" [read]. No numbers are published. From the
code: pattern adjacency is an all-pairs Python loop and patterns are deduplicated with `list.index`, so set-up
cost grows with the square of the pattern count [read; the complexity remark is inferred].

**Maintenance.** The repository is active (last push 2026-11-30) [read]. The commit history for the solver's
HDA folder shows: 2021-02-04 "The 2D WFC Solver is now py2 and py3 compatible. It should also produce
identical results between the two"; then 2022-12-12, 2023-02-16 and 2025-07-27, all menu reorganisations
[read: GitHub commits API]. The definition records Houdini version 19.0.720 [read]. So: shipped and
documented through Houdini 22, functionally unchanged for almost six years [inferred from the above].

**Related Labs nodes.** The official tutorial uses "Wang Tiles Sample" and a Wang tiles decoder to turn the
solved grid into geometry choices [read-s].

**Licence.** `LICENSE.md` in the repository: "Copyright (c) 2026 Side Effects Software Inc. All rights
reserved." Redistribution and use in source and binary forms, with or without modification, are permitted
provided that (1) "Redistributions of source code must retain the above copyright notice, this list of
conditions and the following disclaimer" and (2) "The name of Side Effects Software may not be used to endorse
or promote products derived from this software without specific prior written permission", followed by a
warranty disclaimer [read]. See section 9.

### 5.2 SideFX tutorials and talks

- "WFC Dungeon Generator", Simon Verstraete, SideFX tutorials, 15 April 2020, made in Houdini 18, target
  Unreal 4.24. Four parts: WFC nodes and Wang tile sampling; Blueprint references by attribute; walls and
  cliffs; "decorating rooms with a secondary WFC setup" [read-s]. Note the last part: a second WFC pass for
  decoration inside rooms defined by the first. This is the closest SideFX precedent for Jordan's question,
  and it is a two-pass (plan, then fill) design.
- "WaveFunctionCollapse Supercharged with PDG for Level Generation", Paul Ambrosiussen, on the Houdini YouTube
  channel, linked from the solver's help page [read: title and channel via YouTube oEmbed; I could not read
  the talk content].
- The help page also links an "in-depth explanation" at gridbugs.org [read: link only].

### 5.3 Community implementations

| who / where | what | implementation | notes |
|---|---|---|---|
| `chloesun/wfc_houdini` (GitHub) | Gumin's simple tiled model in Houdini, 2D Wang tiles and 3D pipes / arches | environment listed as Houdini 18.0.597 and Python 2.7.15 | no licence shown on the page; 41 stars [read-s] |
| Jin Jin, 80.lv, 22 Feb 2024 | 3D buildings; slots typed by 8 corner bits; per-face IDs for adjacency | "encapsulated within a single Python node" ("it's also feasible to use VEX nodes"); full reset on contradiction; pinned slots for doors; exports `unreal_instance` and `orient` | says it "is not the most optimized" [read-s] |
| Jiayu He (iota11.github.io), 2020 | 3D maze from 5 module shapes | "Houdini & VEX"; describes stepping back to the previous slot on failure | node types and sizes not stated [read-s] |
| `proceduralit/WFC_Hextile` (GitHub) | hexagon-tile WFC as an HDA | language not stated | MIT licence per README [read-s] |
| Carleton University honours project, 2020 | WFC in Houdini for 3D architectural content | — | listing only [unverified] |

Pattern: most public Houdini implementations are Python, 2020-era, and demonstrations rather than maintained
tools. I found no maintained, VEX-only, tiled-model solver with multi-cell tiles or path constraints. Absence
from a web search is weak evidence [inferred].

### 5.4 Can AssetBash depend on Labs here? No.

- Third-party node types on the output path are a release defect by the house rule, and RooftopMechanicals
  already carries one such defect (`labs::measure_curvature`) [read: study].
- Even ignoring the rule, the Labs solver is the wrong model: example-driven overlapping patterns over
  `name` strings, no sockets, no multi-cell tiles, no border/count/path constraints, silent failure, Python.

It remains useful as a quick way to *look at* overlapping-model behaviour on a painted sample.

### 5.5 A self-contained solver: options

| home | verdict | why |
|---|---|---|
| **Single Detail Wrangle (VEX)** | **recommended** | Runs "the code only once" over detail [read: docs]. VEX has arrays and a `dict` type [read-s: VEX language page] and ordinary loops. One node, no dependency, compilable, works in a locked asset. |
| OpenCL SOP | not worth it | The observe step is serial, and roofs are tiny. The docs themselves warn the node "requires that you understand OpenCL" and "It is very easy to write incorrect code using this node" [read-s]. A GPU tiled WFC exists (Bekic, PyOpenCL: "propagates from every node on the grid in parallel") [read: Gumin README], so it is possible, just unjustified at this size [inferred]. |
| Python SOP | design time only | Easiest to write (Labs and most community solvers do it). Acceptable for authoring and analysis tools: building rule tables, checking a tileset over 1,000 seeds, mining an example layout. Not on the output path. Whether Python SOPs behave inside a Houdini Engine session for Unreal I could not confirm [unverified]. |
| For-Each feedback loop, one observation per iteration | avoid | Hundreds to thousands of node cooks per roof. The loop's Stop Condition "is *not* yet supported in compiled blocks" [read-s: looping docs], so early exit and compiling do not combine. |
| SOP Solver | avoid | It is a simulation over frames; a modeling tool that depends on the frame is trap T10 in the grammar ("animation inside a modeling tool") [read: grammar; the application to SOP Solver is inferred]. |

**VEX limits that shape the design** [read-s unless marked]:
- "Recursion will not work" — user functions are inlined. Recursive backtracking is out; an explicit undo
  stack in arrays is possible but is real work. Restart is trivial. Start with restart.
- The wrangle has a "VEX Precision" setting (32-bit, 64-bit or auto) [read]. A bitmask per cell therefore
  holds a different number of tiles depending on that setting. A flat integer array of 0/1 flags
  (`cells × tiles`) is immune to it [inferred].
- A Detail Wrangle is single-threaded for this purpose [inferred]. Fine at these sizes.

**What grid sizes are interactive?** I have **no VEX measurement** and will not invent one. What can be said:
- Sizes of interest: a zone graph has tens of nodes; a terrace about 60 cells; a 30 × 20 m roof at 1 m about
  600; a 60 × 60 m roof about 3,600; at 0.5 m four times that [inferred from section 6].
- The literature's trouble starts far above this: Merrell's failing cases are 10,000–160,000 cells with
  texture tilesets; his 3D examples 9K–72K voxels [read].
- The pure-Python toy solved 768 cells with 42 tiles in about 50 ms, with a naive O(cells) entropy scan per
  step [toy]. I expect compiled VEX to be faster than CPython on integer loops, but that is an expectation
  [unverified]. P1 must measure it.

### 5.6 Data model in Houdini terms

Everything below is a design sketch [inferred]; none of it has been built or cooked.

**Cells are points** (input 0 of the solver wrangle):

| attribute | type | meaning |
|---|---|---|
| `P`, `orient` | — | cell centre and frame (roof axis); passes through to the output |
| `i[]@nbr` | int array | neighbour point numbers, one per direction slot, −1 for none. Grid: 4 slots (N, E, S, W in the roof frame). Zone graph or 1D run: as many as needed. |
| `i[]@nbrdir` | int array | the direction label seen from this cell for each neighbour (lets non-grid graphs say "side", "front", "any") |
| `i@fixed` | int | −1, or the tile id this cell must take (bulkhead, parapet, void, pre-placed tank) |
| `i[]@ban` | int array | tile ids not allowed here (unary constraints: too big for this zone, wrong tier, wrong side) |
| `f[]@wmul` | float array (optional) | per-cell weight multipliers by tile class — "weights by position" (distance to bulkhead, sun side, street side) |
| `f@Width`, `f@Depth` | float | measured cell/zone size for the generator that fills it (E2) |

Cells as points rather than primitives because the output is instance points anyway, and point arrays are the
natural carrier for `unreal_instance`, `orient`, `scale` [inferred]. For a zone graph, each zone polygon is
collapsed to its centroid (the existing idiom) and neighbours come from shared edges.

**Tiles are points too** (input 1, a "tile table" readable in the geometry spreadsheet):

| attribute | meaning |
|---|---|
| `s@name` | tile id string, e.g. `RTU_00`, `Deck`, `Parapet` |
| `s@unit`, `i@ux`, `i@uy`, `i@uw`, `i@ud` | which unit a sub-tile belongs to and its place in it (multi-cell units) |
| `s[]@sock` | socket label per direction slot |
| `f@weight` | base weight |
| `s@instance`, `s@unreal_instance`, `s@tool` | what to place: a Houdini instance path, an Unreal asset path, or the generator to cook |
| `i@rot` | quarter-turns applied relative to the base tile |

**Adjacency** is derived, not typed: a small wrangle expands the socket table into a detail int array
`allow[(dir * T + a) * T + b]` using a socket-compatibility list (pairs of labels that may meet). Sockets are
a far smaller thing to author and review than a T × T matrix; Kleineberg's connector numbers and Gumin's
symmetry system exist for the same reason [read-s; read]. Keep the socket list in a multiparm or a text
parameter; an external file is possible but adds a path dependency inside a locked asset [inferred]. I did not
confirm which VEX or SOP facilities read JSON or CSV directly [unverified]; a Table Import SOP documentation
page exists [read: HTTP 200 only].

**Rotation and reflection.** Generate rotated variants in the tile-table wrangle: rotate the socket array by
k slots and set `i@rot = k`; for mirrored variants swap E/W and mark sockets that are not left-right symmetric
(Kleineberg's "flipped / not flipped / symmetric" flags) [read-s]. Deduplicate variants whose socket arrays
are identical (Gumin's symmetry classes) [read]. For multi-cell units rotate the sub-tile offsets as well. The
solver itself never knows about rotation; it only sees more tiles [inferred]. Rotation count multiplies tile
count; Labs warns of the cost [read].

**The solver wrangle** — structure only, in VEX-flavoured pseudocode. **Not compiled, not run.**

```c
// Detail wrangle. Input 0 = cells, input 1 = tiles. Not compiled; structure only.
int C = npoints(0), T = npoints(1);
int allow[] = detail(1, "allow");            // [(dir*T + a)*T + b] -> 0/1
int ok = 0;
for (int attempt = 0; attempt < chi("max_attempts") && !ok; attempt++) {
    int wave[];  resize(wave, C * T);        // 1 = tile still possible in cell
    // 1. init: all 1; apply i@fixed and i[]@ban per cell
    // 2. propagate from every cell (worklist in an int array used as a stack)
    // 3. loop:
    //      pick the undecided cell with the lowest entropy;
    //        ties -> LOWEST POINT NUMBER (no random tie-break)
    //      choose a tile by cumulative weight (f@weight * f[]@wmul) using
    //        r = hash(seed, attempt, step)          // one integer hash, see 5.7
    //      set the cell to that tile; propagate from it
    //      if any cell has no tile left -> break (contradiction)
    //    ok = 1 when no undecided cell remains
}
// 4. write i@tile per cell (setpointattrib), detail i@wfc_attempts, i@wfc_failed
// 5. on failure: apply the fallback of 5.8 and raise a node warning
```

Downstream, ordinary nodes turn `i@tile` into `s@unreal_instance`, `orient` (cell frame × `rot`), `scale`,
keep one point per unit (the anchor sub-tile) with `Width`/`Depth` of the whole unit, and either emit instance
points or drive nested generators per point (E1) [inferred].

### 5.7 Determinism

Requirements for "same parameters and seed → same roof, on every machine, in Houdini Engine" [inferred]:
1. **One source of randomness**: a pure function of (seed, attempt, step). Never "the next random number",
   whose value depends on how many were drawn before.
2. **No random tie-break** in the entropy search: lowest point number wins. (Gumin adds noise [read]; Labs
   falls back on dictionary order [read]. Either is deterministic on one platform; lowest-index is
   deterministic by definition.)
3. **Stable cell numbering**: number cells from geometry (sort by position in the roof frame) inside the tool,
   not from whatever order an upstream node produced.
4. **Integer arithmetic for the choice**: accumulate weights as integers (e.g. weight × 1000 rounded) so a
   floating-point sum cannot flip a choice between CPU types.
5. **Restart seeds derived, not incremented state**: attempt k uses hash(seed, k).
6. **Record it**: write the attempt count and a checksum of `i@tile` to detail attributes so a regression test
   can compare machines.

Whether VEX's built-in `rand()` returns identical values across platforms and Houdini versions I did not
verify [unverified]. If that cannot be confirmed, a ten-line integer hash written in the wrangle removes the
question, subject to checking VEX integer overflow behaviour at both precisions [unverified].

### 5.8 Handling contradictions without a human

A shipped, locked asset cannot ask anyone. In order [inferred, supported by section 2 and the toy]:

1. **Design the tileset so contradictions are rare or impossible.** Keep a universal filler (open deck) that
   every outward-facing socket accepts. In the toy this gave 0 contradictions in 1,000 roofs [toy]. Avoid
   path-like tiles with no dead-end piece; add the dead-end or junction piece rather than hoping (Boris: if
   tiles are missing "WFC doesn't care. It'll plan around that", but thin connective sets are where failures
   concentrate) [read-s; secondary].
2. **Bounded restarts with derived seeds.** Deterministic. Expose `max_attempts` (Labs exposes "Number Of
   Solve Attempts" [read]). In the toy no seed exhausted 50 attempts, and the mean was at most 0.12 restarts
   per roof [toy].
3. **Keep global constraints out of the solve.** Pre-place counted items and paths as fixed tiles. Karth &
   Smith's Skyline result is the warning [read].
4. **Validate after solving** (flood-fill reachability, count checks) and treat a failed validation like a
   contradiction: restart. Bad North does exactly this [secondary].
5. **Deterministic fallback when attempts run out:** fill every undecided cell with deck, keep fixed tiles,
   set `i@wfc_failed = 1` and raise a node *warning*. An under-dressed roof is acceptable; an error in a
   10,000-building city cook is not. Never fail silently: Townscaper can afford to "fail silently" because a
   person is looking at it [secondary]; a batch tool cannot, and the Labs solver's print-only failure is the
   thing to avoid [read].
6. **Do not implement backtracking in v1.** No recursion in VEX [read-s]; DeBroglie warns of slowness and
   memory [read-s]; Kleineberg found late-detected errors expensive [read-s]. Revisit only if P3 shows restarts
   are not enough.

---

## 6. Fitting WFC to irregular roof polygons

### 6.1 Grid alignment

Options [inferred]:
- **Longest edge.** Take the roof polygon's longest edge as the X axis. Simple, stable for rectilinear roofs,
  matches how mechanical equipment is actually set out (parallel to the parapet).
- **Principal axes** of the polygon (oriented bounding box). Better for irregular outlines; can flip by 90°
  between near-square roofs, which changes the result discontinuously. Break ties by longest edge.
- **Inherit the building's frame.** If tiers come from one building tool, every tier and terrace should share
  the building's axes so equipment lines up between levels. Preferable when available.

RooftopProcessor already has the idiom needed: centre the roof, process in a local frame, restore with the
stored transform [read: study]. Add the rotation.

### 6.2 Masking, border, fixed tiles

- **Mask:** generate the grid over the oriented bounding box and keep cells whose *whole square* lies inside
  the inset polygon. Cells outside are not created (or are fixed to a void tile, as in the toy). Dropping them
  is cleaner: neighbours become −1 and the border logic is "a cell with a missing neighbour" [inferred; the toy
  uses the void-tile form].
- **Parapet / border:** the edge cells are fixed to a parapet tile whose inward socket accepts only deck (or
  low items). This is DeBroglie's `BorderConstraint`, which its docs call a convenience over banning tiles at
  the edges [read-s]. Different sides can use different border tiles (street side, party wall, setback above a
  lower terrace) by tagging the edge from the building.
- **Stair bulkhead, setbacks, pre-placed items:** fixed tiles. "Pre-placed tiles get seamlessly integrated
  into the generation" [read-s: Boris]. The door is a socket on one bulkhead sub-tile.
- **Tier edges where a higher tier rises:** treat as a wall border (things may stand against it) rather than a
  parapet border (things keep away) [inferred].

### 6.3 Non-rectilinear outlines

Three honest options [inferred]:
1. **Staircase the boundary** on the grid and let the parapet tool follow the true polygon. Equipment is
   rectilinear anyway; the leftover slivers are deck. Cheapest; fine for mostly rectilinear, L and U shapes.
2. **WFC on the zone graph** (section 4.3). Zones can be any quads the partition produces; no staircase.
3. **Deform the grid** to the outline as Townscaper does [secondary]. Wrong for mechanical equipment, which
   does not bend; possibly right for paving or planting on a plaza.

For curved or acute-angled roofs, put the rectilinear field in the largest inscribed rectangle(s) and scatter
small items in the remainder.

### 6.4 Multi-cell objects

How the literature handles big tiles:
- **Split into one sub-tile per cell with internal adjacencies that only match each other.** This is what my
  toy does [toy] and what "big tiles" amount to in tile-based generators; Boris lists big tiles as a tip (Bad
  North uses them for beaches, houses and cliffs) and Tessera's authoring page says a four-cube tile "take[s]
  up as much space as 4 regular tiles" and is "seamlessly mixed with the smaller tiles" [read-s]. The Tessera
  page does not describe the internals, so "split into sub-tiles" as *Tessera's* mechanism is [unverified];
  as a technique it is demonstrated by the toy.
- **Dimensional constraints** in Model Synthesis: forbid states that would let an object exceed its fixed
  size [read: TVCG].
- **Pre-place as fixed tiles** (any implementation).
- **Hierarchy:** decide "a mechanical unit goes here" on a coarse grid, then refine [secondary: Alaka &
  Bidarra].

Costs of the sub-tile method [toy; inferred]: tile count grows by w × h per unit and again per rotation (a
2 × 3 unit in two orientations is 12 tiles); big units become rare relative to their weight; and a unit can
only take sizes that are whole cells.

Recommendation: units of 3 × 3 cells and smaller may be sub-tiled; anything larger or counted (tank, large
RTU, cooling tower, bulkhead) is placed first as a fixed block.

### 6.5 Clearance and access path

- **Clearance by sockets:** an outward socket that accepts only deck gives one cell of clearance on that side;
  two cells need a "deck-near-unit" tile that itself only accepts deck beyond. It works and never contradicts
  with a universal filler [toy].
- **Access path, four ways:**
  1. **Reserve first** (recommended): compute the route from the bulkhead door to the required perimeter
     points and across the roof (straight runs in the roof frame, an L if needed), mark those cells fixed
     "path", then solve. Deterministic, cheap, always satisfied [inferred].
  2. **Path tiles inside WFC:** locally consistent, globally disconnected — 7% of units reached at 32 × 24 in
     the toy [toy]. Not acceptable alone.
  3. **A true path constraint** (DeBroglie's `ConnectedConstraint`): a global check after every step, "more
     performance heavy", "usually require[s] backtracking" [read-s]. Too much machinery for a VEX v1.
  4. **Validate and restart:** flood fill after the solve, restart if any unit is unreachable. Cheap to add to
     option 1 as a safety net; hopeless alone at larger sizes (0% of path roofs passed at 32 × 24) [toy].

### 6.6 Orientation constraints (solar)

In the northern hemisphere fixed-tilt arrays face roughly south; rows run east–west with a gap between rows to
limit shading [unverified here: general knowledge, no source read]. In WFC terms: the solar tile has row
sockets east–west and a deck socket north–south (as in the toy), **and the grid for the solar field is aligned
to the sun azimuth, not to the roof**. Since one grid cannot have two alignments, a solar field is its own
region with its own frame — an argument for "regions first, fill second". On many real roofs arrays simply
follow the roof edges for packing efficiency; expose "align to roof / align to south" as a parameter
[inferred].

### 6.7 Real dimensions, and what cell size makes sense

**Equipment footprints.**

| item | footprint (source units) | metres | at 1 m cells | source |
|---|---|---|---|---|
| packaged rooftop unit, 3–5 ton | 74 × 47 × 33 in (L × W × H) | 1.88 × 1.19 × 0.84 | 2 × 2 (snug in 2 × 1.2) | Carrier WeatherMaker 48FC physical data [read-s] |
| packaged rooftop unit, 6 ton | 74 × 47 × 41 in | 1.88 × 1.19 × 1.04 | 2 × 2 | same |
| packaged rooftop unit, 7.5–12.5 ton | 88 × 59 × 41–49 in | 2.24 × 1.50 × 1.04–1.24 | 3 × 2 | same |
| packaged rooftop unit, 15 ton | 115 × 63 × 57 in | 2.92 × 1.60 × 1.45 | 3 × 2 | same |
| packaged rooftop unit, 17.5 ton | 127 × 86 × 49 in | 3.23 × 2.18 × 1.24 | 4 × 3 | same |
| packaged rooftop unit, 20–25 ton | 141 × 86 × 49–57 in | 3.58 × 2.18 × 1.24–1.45 | 4 × 3 | same |
| packaged rooftop unit, 27.5 ton | 157 × 86 × 57 in | 3.99 × 2.18 × 1.45 | 4 × 3 | same |
| wooden water tank, typical domestic | 10–12 ft diameter and height, about 10,000 gal | 3.0–3.7 diameter | 4 × 4 | Holbrook, *Journal of Light Construction*, 2009 [read-s] |
| wooden water tank, large sprinkler reserve | 24 ft diameter × 20 ft high, up to 50,000 gal | 7.3 diameter × 6.1 | 8 × 8 | same |
| VRF outdoor unit | single modules of 6, 8, 10, 12 tons; **dimensions not found** | — | — | Carrier 38VMH page lists capacity only [read-s] |
| cooling tower | BAC Series 3000 spans 171–1,446 tons; **dimensions not found** on the product page | — | — | [read-s] |
| split-system condenser, exhaust fan, elevator overrun, stair bulkhead | **not found** | — | — | [unverified] |
| AssetBash RooftopMechanicals default body | 3 × 2 × 6 m (W × H × L) | — | 3 × 6 | [read: study] |

One manufacturer's range is one data point, not a survey. Weights in the same table run from 482 lb to
2,351 lb [read-s].

**Access and clearance rules.**

*New York City Fire Code (2022), FC 504.4, rooftops of buildings 100 ft or less in height, slope not over
20°* [read: FDNY's published Chapter 5 text]. Confidence: high for the wording, since I read the section;
applicability to any given building is a code question I am not qualified to settle.
- "Obstruction" expressly includes "air conditioning systems … cooling towers … generators … planters, solar
  panels, ventilation system ducts" (504.4).
- **Perimeter access:** for each 12 linear feet of perimeter accessible from the frontage, "a minimum
  clearance of 6 feet (1829 mm) in width and 6 feet (1829 mm) in depth from any obstruction shall be provided
  at the parapet wall" (504.4.1(1)).
- **Landing:** "not less than 6 feet (1829 mm) in any dimension", connected to the clear path (504.4.3).
- **Clear path:** "not less than 6 feet (1829 mm) horizontal width and 9 feet (2743 mm) in height … from the
  front of the building to the rear … from one side of the building to the other for each 100 linear feet …
  of rooftop width and depth" (504.4.4). It must give "reasonable access to bulkhead doors, fire escapes,
  access ladders, cockloft vents, skylights, scuttles", with "to the maximum extent practicable, 3-feet
  (914 mm) clearance on three sides of the skylight or scuttle" (504.4.4(2)).
- **Door and ladder clearances:** "6 feet (1829 mm) in all directions … from each door opening onto a rooftop
  from a dwelling unit, stairway, bulkhead"; "3 feet (914 mm) in all directions … from any fire escape or
  rooftop access ladder" (504.4.6).
- **Edge protection along the path:** railing or barrier "at least 42 inches (1067 mm)" (504.4.5).
- **Setback roofs count:** "'rooftop' shall include rooftops of building setbacks" (504.4), and multi-level
  roofs need a fixed ladder between levels along the path (504.4.4(5)).
- **Solar:** installations "shall not obstruct any rooftop area access to which is required", except that
  panels may cross the clear path if they can be moved aside by one person without tools, and on roofs 25 ft
  or less wide or deep the commissioner may allow permanent obstructions to narrow the path by up to 2 ft,
  never to less than 4 ft (FC 512.2).
- **Roof gardens** must not obstruct perimeter and clear-path access (504.4.11.1).

*International Mechanical Code 2021, via ICC's "CodeNotes: Worker Safety on Roofs and Elevated Structures"*
[read: ICC CodeNotes, an official ICC summary, not the code text itself]. Confidence: medium — an official
paraphrase.
- **Guards (Section 304.11):** required where components that require service "are located within 10 feet
  (3048 mm) of a roof edge" and the edge is more than 30 inches above the level below; the guard extends "not
  less than 30 inches (762 mm) beyond each end" of the component, top "not less than 42 inches (1067 mm)"
  high. An exception allows fall-arrest anchors instead.
- **Access (Section 306.5):** portable ladders only up to 16 ft; beyond that a permanent means of access;
  access "shall not require climbing over obstructions greater than 30 inches (762 mm) in height or walking on
  roofs having a slope greater than 4 units vertical in 12".
- **Service clearance around the unit (Section 306.1, commonly cited as 30 inches)** — not in the CodeNote; I
  could not read the section [unverified].

**What these numbers mean for layout** [inferred]:
- "Keep equipment 3 m (10 ft) from the edge or add a guard rail" is a real rule, and gives an art-directable
  switch: equipment near the edge → generate a handrail segment extending 0.76 m past each end. AssetBash has a
  handrail generator.
- The 1.83 m clear path and the 1.83 m door clearance are the dominant layout features on a New York roof and
  are *global*. They belong in the reserve-first step.
- Skylights and ladders carry 0.91 m clearances.

**Cell size.**

| cell | clear path 1.83 m | 3.05 m edge rule | 0.91 m clearance | 3–5 ton RTU 1.88 × 1.19 | cells on a 30 × 20 m roof | verdict |
|---|---|---|---|---|---|---|
| 0.5 m | 4 cells (2.0 m) | 7 cells (3.5 m) | 2 cells | 4 × 3 (12 sub-tiles) | 2,400 | fine fit, too many sub-tiles |
| 0.9144 m (3 ft) | 2 cells (exact) | 4 cells (3.66 m) | 1 cell (exact) | 3 × 2 | about 720 | matches US code modules exactly |
| **1.0 m** | 2 cells (2.0 m) | 4 cells (4.0 m) or 3 (3.0 m, 5 cm short) | 1 cell | 2 × 2 | 600 | **recommended: house unit is metres; conservative** |
| 1.5 m | 2 cells (3.0 m) | 2 cells (3.0 m) | 1 cell | 2 × 1 | about 270 | coarse; wastes small roofs |
| zone graph | by reserved strips | by reserved strip | by zone inset | zone sized to the unit | tens of nodes | **recommended for equipment** |

RooftopProcessor's typed values (3 m inset, 3 × 5 m bricks) [read] are already close to the 10 ft edge rule
and to a 15–25 ton unit with clearance; they look like they were chosen by eye to the right order of
magnitude. Deriving them from the equipment table instead of typing them is the first improvement, with or
without WFC.

---

## 7. Where the adjacency rules come from

| source | how | for | against |
|---|---|---|---|
| **Hand-authored sockets** | Label each side of each tile; list which labels may meet (Kleineberg's numbered connectors [read-s]; Gumin's symmetry classes [read]) | Small, reviewable, versionable; encodes intent ("needs deck", "service side"); works with generators | Someone has to think; exceptions accumulate ("match but look bad together" [read-s]) |
| Derived from tile geometry | Scan tile borders for matching profiles (Bad North [secondary]) | No table to maintain for mesh tiles | Our tiles are generators with no fixed border; little to scan |
| Derived from an example layout (overlapping or adjacency-from-sample) | Paint one or more good roofs on a grid; extract allowed neighbours or N×N patterns | Artist-friendly; "easier for the entire team to experiment" [read: Karth & Smith on Caves of Qud] | Needs "a larger amount of sample input" [read-s]; multi-cell units and rare items are under-sampled; the example must be a grid of tile ids, which we do not have; larger N raises failure [read] |
| Positive and negative examples | Add counter-examples to prune (Karth & Smith 2018) [read] | Refinement by critique | Research-grade; tooling does not exist here |
| Derived from real rooftops (aerial imagery) | Annotate equipment on orthophotos, snap to a grid, extract adjacency and frequencies | Grounded in reality; would also give counts per roof area and distance-to-core statistics, which are more valuable than adjacency | See below |
| Written by a language model from a description | Ask for a socket table given the unit list and rules | Fast first draft | Must be checked like any hand table; not reproducible; no guarantee of solvability |

**On aerial imagery, honestly.** It is tempting and I recommend against it for a first prototype.
- *Practicality:* it needs manual or model-assisted annotation of equipment footprints, classification of
  what each box is (hard from above), registration to a grid, and enough roofs per building type. The output
  would mostly tell us things we can state as rules in an afternoon (equipment near the core, away from the
  street side, tanks on dunnage near the bulkhead) [inferred].
- *Licensing:* I did not read any imagery provider's terms in this session. Whether commercial map imagery may
  be used to derive datasets, and which public orthoimagery is open, is [unverified] and must be checked
  before any such work.
- *Better use of real roofs:* look at twenty of them and write down counts, sizes and positions as *parameter
  ranges* for the planner. Reference-gathering, not data mining.

**Recommendation for the first prototype: hand-authored sockets**, about ten unit classes and four to six
socket labels (`deck`, `parapet`, `equip`, `bank`, `row`, `service`), kept in a table on the tool, with the
toy's checker ported as a design-time Python tool that runs 1,000 seeds and reports contradiction rate, unit
counts and reachability every time the table changes. A language model may draft variants of the table; the
checker decides.

---

## 8. Prototype plan for Houdini (smallest first)

### 8.0 Before anything: the measuring stick

Build a **metrics wrangle** that takes any set of rooftop instance points (with footprint `Width`/`Depth`,
class, and the roof polygon) and reports the numbers below. Run it first on the *current* RooftopProcessor
output over 200 seeds and a handful of roof shapes. Without this there is no way to say WFC "beat" anything.

| metric | definition | why |
|---|---|---|
| overlap count | pairs of footprints that intersect | must be 0 |
| clearance violations | units closer than the class clearance to another unit; units within the edge distance without a guard | the local rules |
| path width violations | cells of the reserved clear path covered by any footprint | must be 0 |
| access reachability | share of serviced units with a free face connected (through free cells at least path-width wide) to the bulkhead door; and share of roofs at 100% | the global rule; the toy's key number |
| count error | placed minus requested, per counted class | frequency control |
| core clustering | mean distance from mechanical units to the bulkhead, divided by the same for uniformly random positions | under 1 means clustered |
| repetition | share of roofs (over 200 seeds) whose class-layout signature repeats; and, within one roof, the largest group of identical neighbours not allowed to bank | visual repetition |
| edit stability | share of units that keep class and position when one parameter moves by one step | how much a tweak reshuffles |
| coverage | equipment area over usable roof area | density control |
| cook time | median and worst over 200 seeds, solver only and whole tool | cost |
| failure rate | first-try contradictions; restarts per seed; fallbacks used | robustness |

Also build a **packing baseline** in the same harness: reserve path and edge strips, then place the requested
units largest-first at random free positions with clearance, rejecting overlaps. About 30 lines of VEX. This
is the thing WFC must beat.

### 8.1 P1 — tiled WFC on a rectangular roof

- **Build:** the generic-graph solver wrangle of 5.6; a grid builder at 1 m cells in the roof frame; a tile
  table of about ten classes mapped to existing rooftop tools (deck, parapet, vent, skylight, condenser, solar
  panel, antenna, small RTU 2 × 2, mechanical unit 3 × 2 in two rotations, bulkhead fixed); seed parameter;
  restart with derived seeds; deterministic fallback and warning; output as instance points.
- **Proves:** that a self-contained VEX solver is practical in a locked asset; multi-cell sub-tiles work in
  Houdini; determinism (same checksum on two machines and through Houdini Engine); real cook times.
- **Success, against the current tool and the packing baseline:** 0 overlaps and 0 clearance violations
  (baseline should also be 0); first-try contradiction rate under 1% with the loose table; no fallback in
  1,000 seeds; cook time for a 30 × 20 m roof low enough to drag a slider (measure, then set the bar);
  repetition no worse than baseline; neighbour patterns (banks, rows) visibly present.
- **Stop and prefer packing if:** the output is not distinguishable from the packing baseline by eye or by the
  metrics. The toy suggests this is likely with a loose table [toy]. If so, WFC earns its place only through
  P2/P3 features or not at all.

**P1b (same solver, same week): the zone graph.** Feed the solver the existing brick-divide zones as nodes
with shared-edge neighbours and per-zone bans from measured size. Ten to forty nodes. Compare against P1 on
the same metrics. My expectation is that this variant fits AssetBash better than the fine grid [inferred].

### 8.2 P2 — irregular outline, fixed tiles, border

- **Build:** grid masking against L- and U-shaped and setback outlines; border tiles by edge type (parapet,
  wall of a higher tier, street side); fixed bulkhead from the building's core position; pre-placed counted
  items (tank); position weights from distance to the bulkhead.
- **Proves:** the method survives real tier and terrace polygons; fixed tiles and borders integrate without
  raising the failure rate; position weights produce clustering.
- **Success:** contradiction rate unchanged from P1 within noise; count error 0 for pre-placed classes; core
  clustering ratio clearly under 1 and better than baseline; no unit within the edge distance without a guard.
- **Stop if:** clustering needs weights so strong that the result is effectively "place near the core by
  rule" — then do it by rule and drop the weights.
- **Also run on a terrace** (job c): door fixed, planter border, furniture groups as 2 × 2 and 2 × 3 tiles.
  Compare with packing of pre-made groups.

### 8.3 P3 — multi-cell objects and an access-path constraint

- **Build:** reserve-first clear path (door to perimeter landings and across the roof) as fixed cells;
  post-solve flood-fill validation with restart; larger units (4 × 3, 4 × 4) as pre-placed blocks versus as
  sub-tiles, both ways.
- **Proves:** whether access can be guaranteed at acceptable cost; where the sub-tile method stops being
  worthwhile.
- **Success:** access reachability 100% on every seed with at most a few restarts; path width violations 0;
  count error 0; big-unit placement by weight within a stated tolerance or handled by pre-placement.
- **Stop and prefer packing or a grammar if:** reachability needs more than about ten restarts on typical
  roofs, or a true path constraint with backtracking looks necessary. At that point the planner is doing the
  real work and WFC is decoration on top; keep it only for small-item fields.

### 8.4 P4 — facade or storefront sequencing in 1D / 2D

- **Build:** the exact chain sampler of 4.6 as a second, simpler wrangle (bays in a row; neighbour table;
  counts; seed). Then, only as an experiment, the grid solver on a bays × floors facade grid for one
  decoration type.
- **Proves:** that sequencing with counts is contradiction-free and cheap; and, by the 2D experiment, whether
  WFC adds anything on a facade that slot rules do not.
- **Success (1D):** 0 rule violations, exact counts, 0 failures over 10,000 seeds, different seeds give
  different sequences, cook time negligible.
- **Stop (2D):** my prediction is that the 2D facade experiment loses to slot rules on alignment and vertical
  continuity. If the first afternoon confirms that, do not pursue it.

### 8.5 Order of work and the overall stopping rule

1. Metrics wrangle and current-tool baseline numbers (8.0).
2. Packing baseline.
3. P1 and P1b.
4. Decide. Continue to P2/P3 only if P1 or P1b beats the baseline on something a viewer would notice.
5. P4 (1D) is independent and cheap; it can be built at any point and is useful regardless of the rest.

---

## 9. Licences

| thing | licence | verified | what reuse requires |
|---|---|---|---|
| Gumin, `mxgmn/WaveFunctionCollapse` | **MIT**, "Copyright (c) 2016 Maxim Gumin" | [read: LICENSE] | Include the copyright and permission notice in copies or substantial portions. Note the licence's last line: "Provided image samples and tiles are not part of WaveFunctionCollapse software" — the sample tilesets are *not* covered. |
| DeBroglie (Boris the Brave / Adam Newgas) | **MIT**, "Copyright (c) 2018 Adam Newgas" | [read-s: LICENSE.txt] | As MIT. It is C#; useful as a reference design and offline test oracle, not as code inside an HDA. |
| Tessera (Unity asset) | commercial ("commercial Unity asset") | [read: Gumin README wording]; terms not read | Not reusable. |
| Kleineberg, infinite city | MIT ("it's MIT licensed") | [read-s: his article]; LICENSE file not read | Reference only (Unity/C#). |
| SideFX Labs | Labs `LICENSE.md` (BSD-style, two conditions) | [read] | See below. |
| `proceduralit/WFC_Hextile` | MIT per README | [read-s] | Reference only. |
| `chloesun/wfc_houdini` | no licence shown | [read-s] | Treat as all rights reserved; do not copy. |
| The toy script in this folder | written here; implements the published algorithm, copies no code | — | Ours. |

**Shipping something derived from Labs.** The licence permits redistribution "in source and binary forms, with
or without modification" provided source redistributions "retain the above copyright notice, this list of
conditions and the following disclaimer", and SideFX's name is not used to endorse derived products without
written permission [read]. An HDA containing copied or adapted Labs network or script content is source, so
it would have to carry that notice, conditions and disclaimer, and AssetBash marketing could not imply SideFX
endorsement. That is my reading, not legal advice [inferred]. In practice the question does not arise: the
Labs solver is the overlapping model in Python, and what AssetBash needs is a tiled-model solver in VEX,
which is quicker to write fresh than to adapt. **Recommendation: reuse nothing; implement the algorithm from
its published description.** If any text is adapted from Gumin's code, keep the MIT notice with it.

Algorithms themselves (WFC, model synthesis, AC-3) are published methods; I found no licence or patent notice
attached to them in the sources read, but I did not search for patents [unverified].

---

## 10. What this cannot do

1. **Global intent.** WFC cannot, by itself, produce "one tank, near the bulkhead, on the highest tier". Every
   global fact must be supplied as fixed tiles, position weights or a post-check.
2. **Counts.** Weights are not frequencies (toy: 5–14× drift). Exact counts need pre-placement or a count
   constraint with real backtracking.
3. **Guaranteed access from local rules.** Walkway sockets do not make a connected walkway (toy: 7% reached at
   32 × 24).
4. **Arbitrary sizes.** Units must be whole cells. Parametric generators that take any width lose that
   freedom on a grid (not on a zone graph).
5. **Two alignments in one grid.** Roof-aligned equipment and sun-aligned solar need separate regions.
6. **Stability under edits.** Changing one parameter or the outline reshuffles everything, as with seeded
   scatter. Editable WFC exists as a technique but is a project in itself.
7. **Guaranteed termination in general.** The underlying problem is NP-hard for some tilesets; a bounded
   restart count and a fallback are mandatory.
8. **Art direction by example, yet.** Learning from a painted example needs the overlapping model or an
   adjacency extractor, a grid of tile ids to paint on, and enough examples. Not in P1–P4.
9. **Facades.** Hierarchy, alignment and vertical continuity are what a facade is; WFC has none of them.
10. **Reduce authoring.** It moves the work from wiring nodes to maintaining a rule table that must track
    every tool version and zone name. That table becomes a published contract.
11. **Fix the baseline's actual defects.** No parameters, typed sizes, hard-wired props, no orientation, no
    instance output: none of these is addressed by WFC. Fixing them is worth more than any solver.

---

## 11. Could not verify

| item | status |
|---|---|
| Oskar Stålberg's own talks (EPC 2018 "Wave Function Collapse in Bad North"; "Beyond Townscaper", 2021) | Videos only; not read. Everything about Bad North and Townscaper here is from Thompson's 2022 Game Developer article, Boris the Brave's posts and Gumin's README [secondary]. |
| Karth & Smith, "WaveFunctionCollapse: Content Generation via Constraint Solving and Machine Learning" (IEEE Trans. Games, 2022) | Download refused (HTTP 403) from eScholarship; IEEE copy not accessible. Described only via Gumin's README. Their 2017 FDG paper and 2018 arXiv paper were read. |
| Merrell's 2009 thesis and 2007 I3D paper | Not read. Used Merrell's 2021 comparison note and the TVCG journal paper. Theorem numbers are his citations. |
| Merrell's Table 1, row by row | Column alignment lost in text extraction; only the range of success rates is reported. |
| Tessera's internal handling of big tiles | The authoring page does not describe it. |
| Kim et al. graph-based WFC; Alaka & Bidarra hierarchical semantic WFC; Smith & Mateas ASP; Merrell et al. and Yu et al. furniture layout; Wonka et al. 2003 | Known from abstracts or search summaries only. |
| Paul Ambrosiussen's PDG + WFC talk | Title and channel confirmed; content not read. |
| Whether the Labs solver's documentation text differs between Houdini 20.0, 20.5, 21.0 and 22.0 | Pages exist for each; only the current one was read. |
| Labs solver behaviour when run (failure output, speed) | Read from source, not executed. Nothing was run in Houdini. |
| VEX performance of a WFC solver; interactive grid sizes | Not measured. No number is claimed. |
| Cross-platform determinism of VEX `rand()`; VEX integer overflow behaviour | Not checked. |
| Python SOPs inside a Houdini Engine session for Unreal | No authoritative statement found. |
| VEX or SOP facilities for reading JSON/CSV rule tables | Not checked beyond the existence of a Table Import documentation page. |
| IMC 306.1 service-clearance text; IBC guard text; IFC solar pathway sections | Not read. The IMC material is from an ICC CodeNote (official summary), not the code. |
| Typical stair bulkhead and elevator machine-room / overrun dimensions; NYC zoning limits on bulkhead area and height | Searches returned fragments only; no figure is given in this document. |
| Condenser, VRF, cooling-tower and exhaust-fan footprints | Manufacturer pages gave capacities but not dimensions. Only one manufacturer's packaged rooftop unit table was obtained. |
| Solar array orientation and row spacing practice | General knowledge only. |
| Aerial imagery licensing | Not researched. |
| Poisson-disk and rectangle-packing literature | Not researched; cited only as known methods. |
| Whether New York's FC 504.4 has been amended since the 2022 text | Two proposed bills surfaced in search results; status not checked. |
| Patents on WFC or model synthesis | Not searched. |

---

## 12. Sources

Read directly (text or source in hand):
- Maxim Gumin, WaveFunctionCollapse README and LICENSE — https://github.com/mxgmn/WaveFunctionCollapse
- Paul Merrell, "Comparing Model Synthesis and Wave Function Collapse", 28 July 2021 —
  https://paulmerrell.org/wp-content/uploads/2021/07/comparison.pdf
- Paul Merrell and Dinesh Manocha, "Model Synthesis: A General Procedural Modeling Algorithm", IEEE TVCG —
  https://paulmerrell.org/wp-content/uploads/2021/06/tvcg.pdf
- Isaac Karth and Adam M. Smith, "WaveFunctionCollapse is Constraint Solving in the Wild", FDG 2017 —
  https://adamsmith.as/papers/wfc_is_constraint_solving_in_the_wild.pdf
- Isaac Karth and Adam M. Smith, "Addressing the Fundamental Tension of PCGML with Discriminative Learning",
  2018 (abstract and introduction) — https://arxiv.org/abs/1809.04432
- Yuhe Nie et al., "Extend Wave Function Collapse Algorithm to Large-Scale Content Generation", 2023 (abstract
  and introduction) — https://arxiv.org/abs/2308.07307
- Pascal Müller, Peter Wonka, Simon Haegler, Andreas Ulmer, Luc Van Gool, "Procedural Modeling of Buildings",
  SIGGRAPH 2006 — https://peterwonka.net/Publications/pdfs/2006.SG.Mueller.ProceduralModelingOfBuildings.final.pdf
- SideFX documentation: Labs 2D Wave Function Collapse (Solver), Labs WFC Initialize Grid, Labs WFC Sample
  Paint — https://www.sidefx.com/docs/houdini/nodes/sop/labs--2d_wavefunctioncollapse.html ,
  `labs--wfc_initialize.html`, `labs--wfc_sample_paint.html`; Attribute Wrangle —
  https://www.sidefx.com/docs/houdini/nodes/sop/attribwrangle.html
- SideFX Labs repository: `LICENSE.md`, `otls/2d_wavefunctioncollapse.1.1.hda` (Python source, index, version
  file), commit history — https://github.com/sideeffects/SideFXLabs
- New York City Fire Code 2022, Chapter 5 (FC 504.4, FC 512) —
  https://www.nyc.gov/assets/fdny/downloads/pdf/about/chapter-5-2022.pdf
- ICC CodeNotes, "Worker Safety on Roofs and Elevated Structures", based on the 2021 IMC —
  https://www.iccsafe.org/wp-content/uploads/23-22617_PMG_CodeNote_Update_Worker_Safety_FLR_FINAL.pdf
- AssetBash modeling study: `U:/AB_Standardization/modeling_study/grammar/modeling_grammar_v002.md`;
  `studies/SidewalkProcessor.md`, `studies/RooftopProcessor.md`, `studies/RooftopMechanicals.md`

Fetched live, read through the fetch tool's summariser:
- Boris the Brave: "Wave Function Collapse tips and tricks" (2020), "Wave Function Collapse Explained" (2020),
  "Arc Consistency Explained" (2021), "Model Synthesis and Modifying in Blocks" (2021), "Infinite Modifying in
  Blocks" (2021), "Editable WFC" (2022) — https://www.boristhebrave.com/
- DeBroglie documentation (features, constraints, path constraints) and LICENSE —
  https://boristhebrave.github.io/DeBroglie/ , https://github.com/BorisTheBrave/DeBroglie
- Tessera documentation, "Big tiles" — https://www.boristhebrave.com/docs/tessera/6/articles/big_tiles.html
- Marian Kleineberg, "Infinite procedurally generated city with the Wave Function Collapse algorithm" —
  https://marian42.de/article/wfc/
- Tommy Thompson, "How Townscaper Works: A Story Four Games in the Making", Game Developer, 6 April 2022 —
  https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making
- Simon Verstraete, "WFC Dungeon Generator", SideFX tutorials, 15 April 2020 —
  https://www.sidefx.com/tutorials/wfc-dungeon-generator/
- Jin Jin, "Learn to Make Procedural Buildings in Houdini Using Wave Function Collapse Algorithm", 80.lv,
  22 February 2024 —
  https://80.lv/articles/learn-to-make-procedural-buildings-in-houdini-using-wave-function-collapse-algorithm
- Jiayu He, WFC in Houdini write-up — https://iota11.github.io/2020/01/26/waveFunctionCollapse
- https://github.com/chloesun/wfc_houdini ; https://github.com/proceduralit/WFC_Hextile
- SideFX documentation: VEX language reference, OpenCL SOP, looping — https://www.sidefx.com/docs/houdini/
- Feng et al., "LayoutGPT", NeurIPS 2023 — https://arxiv.org/abs/2305.15393
- Yang et al., "Holodeck", CVPR 2024 — https://arxiv.org/abs/2312.09067
- Carrier WeatherMaker 48FC technical specifications —
  https://www.carrier.com/us/en/commercial/packaged-outdoor/48fc/technical-specifications/
- Dave Holbrook, "Watering Manhattan", Journal of Light Construction, 1 September 2009 —
  https://www.jlconline.com/how-to/watering-manhattan_o/

Known from abstracts or search summaries only (see section 11):
- Kim, Hahn, Kim, Kang, "Graph Based Wave Function Collapse Algorithm for Procedural Content Generation in
  Games", IEICE Trans. Inf. & Syst. E103-D(8), 2020
- Alaka and Bidarra, "Hierarchical Semantic Wave Function Collapse", FDG 2023
- Smith and Mateas, "Answer Set Programming for Procedural Content Generation: A Design Space Approach",
  IEEE TCIAIG 3(3), 2011
- Merrell, Schkufza, Li, Agrawala, Koltun, "Interactive Furniture Layout Using Interior Design Guidelines",
  SIGGRAPH 2011 — https://graphics.stanford.edu/projects/furniture/
- Yu et al., "Make it Home: Automatic Optimization of Furniture Arrangement", SIGGRAPH 2011
- Karth and Smith, "WaveFunctionCollapse: Content Generation via Constraint Solving and Machine Learning",
  IEEE Trans. Games 14(3), 2022 — https://escholarship.org/uc/item/3rm1w0mn

---

## Appendix A. The toy script

`U:/AB_Standardization/research/wfc_toy_v001.py`, as run for section 3. Run with `python wfc_toy_v001.py`
(Python 3.11 here; under a minute). A toy: it says nothing about VEX performance.

```python
"""wfc_toy_v001.py -- TOY tiled WFC for a rooftop. Standard library only.

A desk experiment for wfc_decoration_rooftops_v001.md. It measures restart rate, a global
property (walkway reachability) and tile-frequency drift for two hand-written socket tilesets.
It says NOTHING about VEX/Houdini performance and the tilesets are not AssetBash tools.

Model: simple tiled model, 4-neighbour sockets, AC-3 style propagation on bitmask domains,
min-Shannon-entropy observation, weighted choice, restart on contradiction (no backtracking).
Multi-cell units are split into one sub-tile per cell joined by private sockets.
Run:  python wfc_toy_v001.py
"""
import math, random, time, hashlib
from collections import Counter

DIRS = ((0, -1), (1, 0), (0, 1), (-1, 0))            # N E S W ; opposite = (d + 2) % 4
PAIRS = {frozenset(p) for p in (("g", "g"), ("g", "p"), ("g", "e"), ("g", "k"), ("g", "s"),
         ("p", "p"), ("p", "x"), ("x", "x"), ("k", "k"), ("s", "s"), ("w", "w"))}


def match(a, b):                                      # private sockets ("R:h0,0") match themselves only
    return a == b if ":" in a else frozenset((a, b)) in PAIRS


def big(name, w, h, weight, service=None):
    """Sub-tiles of a w x h unit. Outside faces 'e' (needs deck), service=(i, j, d) makes one face 'w'."""
    out = []
    for j in range(h):
        for i in range(w):
            s = ["e"] * 4
            if j > 0: s[0] = "%s:v%d,%d" % (name, i, j - 1)
            if j < h - 1: s[2] = "%s:v%d,%d" % (name, i, j)
            if i > 0: s[3] = "%s:h%d,%d" % (name, i - 1, j)
            if i < w - 1: s[1] = "%s:h%d,%d" % (name, i, j)
            if service and service[:2] == (i, j): s[service[2]] = "w"
            # any sub-tile may be the one that gets observed, so the unit's weight is shared between them
            out.append(("%s_%d%d" % (name, i, j), tuple(s), weight / float(w * h)))
    return out


def tileset(tight):
    """~10 unit types. tight=0 'loose': deck only. 1 'path': walkway tiles, every serviced unit must
    touch a walkway. 2 'pathNoT': the same without T and cross pieces (corridors and corners only)."""
    T = [("P", ("p",) * 4, 1.0), ("X", ("x",) * 4, 1.0), ("G", ("g",) * 4, 30.0)]
    sv = (lambda i, j, d: (i, j, d)) if tight else (lambda i, j, d: None)
    T += [("Vent", ("e",) * 4, 1.0), ("Skylight", ("e",) * 4, 0.7)]
    T += [("Cond", ("e", "k", "w" if tight else "e", "k"), 1.2)]         # condensers bank east-west
    T += [("Solar", ("e", "s", "e", "s"), 1.5)]                           # rows run east-west
    T += big("RTU", 2, 2, 1.0, sv(0, 1, 3)) + big("Mech", 3, 2, 0.8, sv(0, 1, 2))
    T += big("MechR", 2, 3, 0.8, sv(1, 2, 1)) + big("Tank", 2, 2, 0.5, sv(1, 1, 2))
    T += [(n, k, 0.0) for n, k, _ in big("Bulk", 2, 2, 0.0, (0, 1, 2) if tight else None)]   # fixed only
    if tight:                                                             # walkway pieces, no dead ends
        for m in range(16):
            n = bin(m).count("1")
            if n == 2 or (n > 2 and tight == 1):                        # tight == 2: no T or cross pieces
                T.append(("W%d" % m, tuple("w" if m >> d & 1 else "g" for d in range(4)), (0, 0, 1.0, 0.15, 0.05)[n]))
    return T


class Roof:
    def __init__(self, W, H, tight, lshape=False):
        self.W, self.H, self.T = W, H, tileset(tight)
        self.name = [t[0] for t in self.T]
        self.idx = {n: i for i, n in enumerate(self.name)}
        self.wt = [t[2] for t in self.T]
        n = len(self.T)
        self.allow = [[sum(1 << b for b in range(n) if match(self.T[a][1][d], self.T[b][1][(d + 2) % 4]))
                       for a in range(n)] for d in range(4)]
        void = lambda x, y: not (0 <= x < W and 0 <= y < H) or (lshape and x >= W * 0.6 and y < H * 0.4)
        self.init, bit = [], lambda *names: sum(1 << self.idx[k] for k in names)
        free = sum(1 << i for i in range(n) if self.wt[i] > 0 and self.name[i] not in ("P", "X"))
        for y in range(H):
            for x in range(W):
                if void(x, y): self.init.append(bit("X"))                 # outside the outline
                elif any(void(x + i, y + j) for i in (-1, 0, 1) for j in (-1, 0, 1)): self.init.append(bit("P"))
                else: self.init.append(free)                               # border ring = parapet
        bx, by = W // 3, H // 2                                           # fixed stair bulkhead
        for j in range(2):
            for i in range(2): self.init[(by + j) * W + bx + i] = bit("Bulk_%d%d" % (i, j))
        self.memo, self.ent = {}, {}

    def nb(self, c, d):
        x, y = c % self.W + DIRS[d][0], c // self.W + DIRS[d][1]
        return y * self.W + x if 0 <= x < self.W and 0 <= y < self.H else -1

    def propagate(self, dom, stack):
        while stack:
            c = stack.pop()
            for d in range(4):
                n = self.nb(c, d)
                if n < 0: continue
                key = (d, dom[c])
                if key not in self.memo:
                    m, a, i = dom[c], 0, 0
                    while m:
                        if m & 1: a |= self.allow[d][i]
                        m >>= 1; i += 1
                    self.memo[key] = a
                new = dom[n] & self.memo[key]
                if new != dom[n]:
                    if not new: return False                              # contradiction
                    dom[n] = new; stack.append(n)
        return True

    def attempt(self, rng):
        dom = list(self.init)
        if not self.propagate(dom, list(range(len(dom)))): return None
        while True:
            best, bc = 1e9, -1
            for c, m in enumerate(dom):                                   # min Shannon entropy + noise
                if m & (m - 1):
                    if m not in self.ent:
                        ws = [self.wt[i] for i in range(len(self.wt)) if m >> i & 1]
                        s = sum(ws); self.ent[m] = math.log(s) - sum(w * math.log(w) for w in ws) / s
                    e = self.ent[m] + 1e-6 * rng.random()
                    if e < best: best, bc = e, c
            if bc < 0: return [m.bit_length() - 1 for m in dom]
            ids = [i for i in range(len(self.wt)) if dom[bc] >> i & 1]
            dom[bc] = 1 << rng.choices(ids, [self.wt[i] for i in ids])[0]
            if not self.propagate(dom, [bc]): return None

    def solve(self, seed, max_tries=50):
        for k in range(max_tries):                                        # restart = new derived seed
            out = self.attempt(random.Random(seed * 1000 + k))
            if out: return out, k
        return None, max_tries

    def measure(self, out, tight):
        """Returns (unit counts, serviced units, serviced units a walkway/deck path links to the door)."""
        nm, W = [self.name[t] for t in out], self.W
        units = Counter(n.split("_")[0] for n in nm if n.endswith("_00") or n in ("Vent", "Skylight", "Cond", "Solar"))
        for c, n in enumerate(nm):                                        # integrity of multi-cell units
            if n.endswith("_00") and not n.startswith("Bulk"):
                w, h = {"RTU": (2, 2), "Mech": (3, 2), "MechR": (2, 3), "Tank": (2, 2)}[n[:-3]]
                assert all(nm[c + j * W + i] == "%s_%d%d" % (n[:-3], i, j) for j in range(h) for i in range(w))
        door = nm.index("Bulk_01") + W                                    # cell south of the door
        walk = (lambda c: nm[c][0] == "W") if tight else (lambda c: nm[c] == "G")
        seen, todo = set(), [door] if walk(door) else []
        while todo:
            c = todo.pop()
            if c in seen: continue
            seen.add(c)
            for d in range(4):
                n = self.nb(c, d)
                if n >= 0 and walk(n) and (not tight or self.T[out[c]][1][d] == "w"): todo.append(n)
        need = ok = 0
        for c, t in enumerate(out):
            if nm[c][0] in "WGPXB" or nm[c] in ("Vent", "Skylight", "Solar"): continue
            sides = [d for d in range(4) if self.T[t][1][d] == ("w" if tight else "e")]
            if tight and sides:
                need += 1; ok += self.nb(c, sides[0]) in seen
            elif not tight and nm[c].endswith(("_00", "Cond")):
                need += 1; ok += any(self.nb(c, d) in seen for d in sides)
        return units, need, ok


def show(R, out):
    sym = {"G": ".", "P": "#", "X": " ", "Vent": "v", "Skylight": "k", "Cond": "c", "Solar": "s"}
    for y in range(R.H):
        print("      " + "".join(sym.get(R.name[t], "+" if R.name[t][0] == "W" else R.name[t][0])
                                 for t in out[y * R.W:(y + 1) * R.W]))


def run(W, H, tight, lshape, seeds=200):
    R = Roof(W, H, tight, lshape)
    t0, restarts, failed, need, ok, full, cnt, cov, first = time.perf_counter(), 0, 0, 0, 0, 0, Counter(), 0.0, 0
    for s in range(seeds):
        out, k = R.solve(s)
        restarts += k; first += k > 0
        if out is None: failed += 1; continue
        u, n, o = R.measure(out, tight)
        cnt.update(u); need += n; ok += o; full += (n == o)
        cov += sum(1 for t in out if R.name[t][0] not in "WGPX") / float(sum(1 for m in R.init if m & (m - 1)) or 1)
    dt, done = (time.perf_counter() - t0) / seeds * 1000, max(seeds - failed, 1)
    a, b = R.solve(7)[0], R.solve(7)[0]                                   # determinism: same seed twice
    h = hashlib.md5(repr(a).encode()).hexdigest()[:8] if a == b and a else "MISMATCH/none"
    print("%-7s %-4s %2dx%-2d tiles=%2d | first-try contradiction %5.1f%%  restarts/seed %5.2f  unsolved(50 tries) %3d"
          " | %7.1f ms/seed | equip cover %4.1f%% | units reached %5.1f%%  roofs fully reached %5.1f%% | seed7 %s"
          % (("loose", "path", "pathNoT")[tight], "L" if lshape else "rect", W, H, len(R.T),
             100.0 * first / seeds, restarts / float(seeds),
             failed, dt, 100 * cov / done, 100.0 * ok / max(need, 1), 100.0 * full / done, h))
    if (W, H) == (24, 16) and a: show(R, a)
    return cnt, done


if __name__ == "__main__":
    print("TOY RESULTS -- pure Python, 200 seeds per row; not a statement about VEX or Houdini.")
    for tight in (0, 1, 2):
        for (W, H, L) in ((10, 8, False), (16, 12, False), (24, 16, False), (32, 24, False), (24, 16, True)):
            cnt, done = run(W, H, tight, L)
            if (W, H, L) == (24, 16, False):
                tot = float(sum(cnt.values()) - cnt["Bulk"])
                print("      mean units per 24x16 roof: " + "  ".join("%s %.2f" % (k, v / float(done))
                      for k, v in sorted(cnt.items()) if k != "Bulk") + "   (total %.1f)" % (tot / done))
    print("nominal weights: Cond 1.2  Mech 0.8  MechR 0.8  RTU 1.0  Skylight 0.7  Solar 1.5  Tank 0.5  Vent 1.0")
```

The raw output of the run is the table and the two printed roofs in section 3; running the script reproduces it
exactly apart from timings.
