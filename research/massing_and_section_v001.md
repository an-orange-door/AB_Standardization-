# Massing and the Section — how buildings change as they rise

**Author:** architect (agent) · **Date:** 2026-11-30 · **Status:** research report, v001. Nothing built yet.
**Study track:** A2 (massing and the section) + A3 (measured precedents).
**Companion files:**
`massing_precedents_v001.json` (28 precedents as tier tables) ·
`massing_check_v001.py` (re-derives every **[derived]** number below; run it).
**Builds on:** `roof_typology_and_math.md` (four roof operators, `w = cot θ`, NYC/SF/LA zoning) and
`building_plans.md` (lease span §2.2, core §2.3, efficiency §2.4, section-constrains-plan §2.7).
Typology theory and classical/modern facade proportion are in the sibling RULES document; I don't repeat them here.

---

## Summary

**The question.** The building tools take one footprint and a floor range and extrude it. The Empire State
Building is not one footprint. The proposal is to describe a building as a **stack of tiers**. Each tier is a
footprint, a floor range and a floor type, and each one goes to the existing wall/module/opening mechanics.
This report checks whether that holds up, what operations turn one tier into the next, and gives a measured
corpus to test a generator against.

**The answer is yes, with two amendments that matter more than the operators themselves.**

1. **Represent orthogonal footprints as unions of cells on the building's own bay grid, not as free
   polygons.** In every source that states a setback in facade terms, the setback is a **whole number of
   bays or windows**:
   - the Empire State tower drops 9 → 7 → 6 → 5 bays on one pair of faces and 15 → 11 → 9 on the other;
   - the Daily News setbacks are "one-bay deep", "two bays deep" and "ten-bay";
   - 30 Rockefeller Plaza is "recessed … from two to five bays";
   - Woolworth goes from 2-3-2 windows to 1-3-1;
   - the Equitable H-court is exactly one bay of seven;
   - the Willis tubes are 75 ft cells.

   On a grid, every setback, notch, light court and tube termination becomes a **cell drop**. Walls then
   come out as whole modules *by construction*. The check script proves this on its worked examples:
   convex − reflex = 4 per loop, and the shortest wall is ≥ 1 module on every tier. Free polygon offset is
   kept only for non-orthogonal plans such as the Flatiron, tapers and twists. There it provably leaves
   sub-module remainders, which have to go to a corner piece.
2. **A facade module is a *sequence*, not a width.** The Empire State bay counts change parity
   (7 → 6 → 5). No symmetric whole-bay removal can do that, and the LPC report explains why: the window strips
   are "single, paired and triple". Woolworth loses one window per side bay, but its plan shrinks
   7.5 ft per side against an average window module of 12 ft **[derived]**. So the tools' `ModuleWidth`
   (a maximum, per the wall-module memory) has to become an ordered per-edge list such as `[1,2,2,2,3,2,2,2,1]`.
   A setback then removes elements from the ends of that list.

**The operator vocabulary: nine operations.** The derivation is in §3.

| Op | One-line definition | Main roof handover |
|---|---|---|
| `OFFSET` | per-edge inward offset (uniform / per-edge / street-mask; whole bays on a grid) | terrace → `SKELETON w=0` + `TRIM` parapet |
| `TAPER` | `OFFSET` applied per floor at a constant batter | none; the wall *is* a skeleton face, `w = cot θ_wall` |
| `CARVE` | subtract a court/notch rectangle anchored on an edge, or a hole (U, E, H, O) | court floor → flat roof / skylight `INSERT` |
| `CORNER` | chamfer, notch, round or project a convex vertex | small terrace or none |
| `CELLS` | drop/add named grid cells (bundled tube, Daily News zig-zag) | terrace per dropped cell |
| `PLACE` | put a tower rectangle in the lot with an anchor edge and setback (podium + tower, tower in plaza) | podium roof → `SKELETON w=0` |
| `XFORM` | rotate / translate the tier (twist, cantilever, re-align to the grid) | terrace triangles; **soffit** under overhangs |
| `SPLIT / MERGE / BRIDGE` | Boolean structure: one footprint → many, many → one, a link spanning two | bridge roof + soffit |
| `CROWN` | the terminal tier hands over to a roof operator | `SKELETON` / `INSERT` / `TRIM` |

The schemes in §2 are compositions of these:
- wedding cake = `OFFSET`ⁿ + `PLACE`;
- slab = `PLACE` + rare one-sided `OFFSET`s;
- Sullivan's tripartite block = `CARVE(U)` + floor typing, with **no** footprint change at all;
- bundled tube = `CELLS`;
- twist = `XFORM`ⁿ.

Some forms are not expressible:
- Habitat 67, which is a 3D aggregation of boxes, not a tier stack;
- inclined and non-vertical walls other than a constant batter;
- split-level and ramped sections;
- tiers that hold two floor-to-floor heights side by side. The Daily News's "ten southernmost bays have
  smaller floor heights" is exactly this, and it is the cheapest of these four to add.

**The zoning findings that generate massing.**

- **The 1916 New York envelope is one plane, not five tables.** In an *m*-times district the wall rises to
  *m·W* and then gains 2*m* ft per ft of setback (2, 2.5, 3, 4, 5 for *m* = 1 … 2.5, read from §8(a)–(e)). That
  is **a plane through the street centre line**. I derived this and the script checks it for all five
  districts; LP-1745 says the same in words. The whole envelope is therefore a **weighted straight
  skeleton** of the lot. Street edges get `w = 1/(2m)` and lot lines get `w = 0`, with the lot pushed out by
  W/2 on street edges and lifted from grade. **It is the same operator as the roof's `SKELETON`.**
- **The 25 % tower rule also carries a distance test, and secondary sources drop it.** §9(d) requires
  *setback + W/2 ≥ 75 ft*. That is 25 ft from a 100 ft avenue and 45 ft from a 60 ft street. A 4-inch credit
  applies per 1 % that the tower wall is narrower than the lot.
- **§9(c) 1916 and ZR 23-413 2024 are the same dormer rule, 108 years apart.** Both allow 60 % of
  frontage, decreasing 1 % per foot of rise.
- **Ferriss's "four stages" is literally an algorithm** (§1.4): envelope → carve light courts → quantise
  slopes to rectangular steps and cap the tower → prune steps that don't fit the steel grid or are too small
  to rent after elevators and stairs. Stage 3's pruning criterion is the same lease-depth test as
  `building_plans.md` §2.2.
- **Chicago 1923 capped *volume*, New York 1916 only the *envelope*.** Chicago allowed lot area × 216 ft of
  cubage, which is ≈ FAR 18 at 12 ft storeys **[derived]**. It also had a 264 ft cap and allowed towers on
  ≤ 25 % of the lot but holding only **1/6 of the permitted volume**. That last clause, not the setback angle,
  is why Chicago's 1920s towers are slender ornamental lanterns on flat-topped blocks. **Los Angeles** capped
  height at 150 ft / 13 storeys and exempted decorative towers. That produces a third form: a flat block plus
  a clock tower (Eastern Columbia, 264 ft to the clock).
- **1961 New York** replaced the envelope with FAR. A FAR-15 district earns 10 sf of floor area per sf of
  plaza, up to +20 %. So FAR 18 needs a plaza of **30 % of the lot**, and a tower on the permitted **40 %**
  of the lot is **45 storeys** **[derived]**. The tower-in-the-plaza is the arithmetic, not a style.

**Vertical rhythm, measured.**
- Average floor-to-floor across the 1925–1974 office towers with a stated top-floor height clusters at **11.8–12.7 ft (3.6–3.9 m)**
  **[derived from cited heights]**. Lever House states 12 ft.
- A Haussmann storey is 2.92 m.
- Base : shaft : capital ranges from 2:7:1 (Wainwright, the "ideal" 0.2 : 0.7 : 0.1) to 5:75:6 (Empire
  State, 0.06 : 0.87 : 0.07). The base is a **fixed number of storeys** (1–6), not a fraction.
- First setbacks fall at a median **0.19** of the top floor (range 0.05–0.55).

**What surprised me.**
- Two of the most-quoted numbers fail their own arithmetic:
  - the Flatiron NRHP nomination's sides (85 / 200 / 300 ft) violate the triangle inequality;
  - the Empire State's "60 ft setback on all sides" implies bays of 20.3 ft on one face and 8.9 ft on the
    other.

  The script flags both. This is the "claims that check themselves" principle working as intended.
- The Willis top tier in my first draft was rotated 90°. The grid interpreter caught it.
- Setbacks in the Empire State and 30 Rock are driven by **elevator banks dropping off at a constant
  27.5–28 ft lease depth** (LP-2000 quoting Lamb; LP-1446). That makes setback depth a *derived* quantity:
  half the core shrinkage.

**What I could not verify:**
- Chicago Landmarks reports (chicago.gov returns 403), so Tribune Tower and Carbide & Carbon have
  height-only rows.
- SF Planning Code §270 (403; snippet only).
- Original 1879/1901 tenement law text.
- The text of the Paris decrees, and London Building Act 1774 rates (snippet only).
- Per-tier plan dimensions for the Empire State, Chrysler, Daily News and most others.

§9 lists each item and the conflicts the script surfaces. §10 is the USC request list.

**Census:** 28 precedents. **2 full** tier data (Seagram, Willis), **18 partial**, **3 floors-only**,
**5 height-only**. The script counts these; nothing is inflated.

---

## 0. How to read the confidence marks

Same scheme as `roof_typology_and_math.md` §0 and `building_plans.md` §0, plus one split of **[cited]**.
This report leans on encyclopedic compilers more than the roof report did, and the reader should be able to
see where.

| Mark | Meaning |
|---|---|
| **[derived]** | Arithmetic or geometry on stated inputs. Reproduced by `massing_check_v001.py`. Re-run it. |
| **[cited]** | Read by me from a **primary** document fetched live: zoning text, LPC designation report, NRHP/NHL nomination, HABS data pages, the original publication. |
| **[cited-2]** | Read by me live from a **secondary compiler**: Wikipedia (wikitext via the MediaWiki API, with the compiler's own footnote named where given), the CTBUH Skyscraper Center, an architect's project page. Good for a test corpus. Check before shipping as a spec. |
| **[snippet]** | Seen only in a search-engine summary of a page I could not fetch. Second-hand. |
| **[trade]** | Enthusiast or vendor database (e.g. skyscraperpage). Directionally useful, not authoritative. |
| **[UNVERIFIED]** | Recalled or inferred, not read. A placeholder. |

All web sources were accessed **2026-11-30**. Units: feet, because every primary source here is in feet
except Paris. AssetBash stays metric, so the script prints metres where it matters (1 ft = 0.3048 m).

**A note on verbatim quotation.** Every block quote below was transcribed from a page image or text layer I
read in this session. The 1916 Resolution's OCR text layer is badly garbled, so §8 and §9 were read from
rendered page images, not from the OCR. Where I paraphrase, there are no quote marks.

---

## 1. The setback tower and the zoning envelope

### 1.1 The 1916 Building Zone Resolution, as written

Source: *Building Zone Resolution*, adopted 1916-07-25, NYC Board of Estimate and Apportionment, official
PDF hosted by DCP. Articles III (height) and IV (area) read from page images **[cited]**.

**Height districts.** §8 divides the city into "(a) one times districts, (b) one and one-quarter times
districts, (c) one and one-half times districts, (d) two times districts, (e) two and one-half times
districts". Each has the same sentence with two numbers changed. Verbatim, §8(d):

> "In a two times district no building shall be erected to a height in excess of twice the width of the
> street, but for each one foot that the building or a portion of it sets back from the street line four
> feet shall be added to the height limit of such building or such portion thereof."

The five pairs **[cited]**:

| District | Street-wall height | Feet added per foot of setback | Plane angle **[derived]** |
|---|---|---|---|
| 1× | 1.0 W | 2 | 63.43° |
| 1¼× | 1.25 W | 2½ | 68.20° |
| 1½× | 1.5 W | 3 | 71.57° |
| 2× | 2.0 W | 4 | 75.96° |
| 2½× | 2.5 W | 5 | 78.69° |

**§9(a), the street-width clamp**, verbatim:

> "On streets less than 50 feet in width the same height regulations shall be applied as on streets 50 feet
> in width and, except for the purposes of paragraph d of this section, on streets more than 100 feet in
> width the same height regulations shall be applied as on streets 100 feet in width."

Note the carve-out. **The 100 ft cap does not apply to the tower rule.** A tower on a 150 ft boulevard needs
no setback at all under (d) **[derived]**.

**§9(b), corners.** A building on a narrower street within 100 ft of a wider street is governed by the wider
street's rule. A corner building is governed by the wider street for 150 ft along the narrower one
**[cited]**.

**§9(c), the dormer / bulkhead allowance**, verbatim:

> "Above the height limit at any level for any part of a building a dormer, elevator bulkhead or other
> structure may be erected provided its frontage length on any given street be not greater than 60 per
> cent. of the length of such street frontage of such part of the building. Such frontage length of such
> structure at any given level shall be decreased by an amount equal to one per cent. of such street
> frontage of such part of the building for every foot such level is above such height limit."

⭐ **This is the same formula as the current ZR 23-413**: 60 %, minus 1 percentage point per foot. The roof
report recorded that rule (`roof_typology_and_math.md` §3.1.3) without knowing it was 108 years old. The
dormer band `fraction(h) = 0.60 − 0.01·(h − h_limit)` is a 1916 invention that City of Yes kept.

**§9(d), the tower rule**, verbatim:

> "If the area of the building is reduced so that above a given level it covers in the aggregate not more
> than 25 per cent. of the area of the lot, the building above such level shall be excepted from the
> foregoing provisions of this article. Such portion of the building may be erected to any height, provided
> that the distance which it sets back from the street line on each street on which it faces, plus half of
> the width of the street, equals at least 75 feet. But for each one per cent. of the width of the lot on the
> street line that such street wall is less in length than such width of the lot, such wall may be erected
> four inches nearer to the street line."

So the tower test has **three** parts:
- area ≤ 25 % of the lot;
- a **distance** test: setback ≥ 75 − W/2;
- a **narrowness credit**: 4 in nearer per 1 % the tower is narrower than the lot.

Secondary sources, including the Wikipedia footnote shared by the Empire State, Chrysler and 30 Rock
articles, state only the 25 % part. They also misstate it as "25 % of the ground-floor area". The text says
25 % **of the lot**.

| Street width W | Minimum tower setback, 75 − max(W,50)/2 **[derived]** |
|---|---|
| ≤ 50 ft | 50 ft |
| 60 ft (typical Manhattan cross street) | 45 ft |
| 80 ft | 35 ft |
| 100 ft (avenue) | 25 ft |
| 120 ft | 15 ft |
| ≥ 150 ft | 0 ft |

Narrowness credit, worked: a tower wall 40 % of the lot width is 60 percentage points narrower, so it may sit
60 × 4 in = **20 ft** nearer **[derived]**.

**§9(f), cornices and parapets**, verbatim:

> "Nothing in this article shall prevent the projection of a cornice beyond the street wall to an extent not
> exceeding five per cent. of the width of the street, nor more than five feet in any case. Nothing in this
> article shall prevent the erection above the height limit of a parapet wall or cornice solely for ornament
> and without windows extending above such height limit not more than five per cent. of such height limit;
> but such parapet wall or cornice may in any case be at least five and one-half feet high above such height
> limit."

That is a `TRIM` allowance written as a fraction of street width and of height limit **[cited]**. §9(g)
exempts "church spires, belfries, chimney flues or gas holders" **[cited]**. This is the crown exemption that
Los Angeles reinvented (§1.7).

**Area districts (Article IV, §§11–14): the light-court rule.** Every court and yard dimension is written as
**inches of width per foot of height** **[cited]**:

| District | Rear yard | Outer court / side yard | Inner court |
|---|---|---|---|
| A | — | court ≥ 1 in/ft | — |
| B | 2 in/ft (≥10 % of lot depth at lowest level, ≤10 ft needed) | 1 in/ft; outer court also 1½ in/ft of length | — |
| C | 3 in/ft | 1½ in/ft (1 in/ft on lots ≤ 30 ft mean width) | 2 in/ft or equivalent area (§17) |
| D | 4 in/ft | (not read beyond rear yard) | — |

Widths for 120 ft and 300 ft high buildings **[derived]**:

| Rule | at 120 ft | at 300 ft |
|---|---|---|
| A court (1 in/ft) | 10 ft | 25 ft |
| C outer court (1½ in/ft) | 15 ft | 37.5 ft |
| C inner court (2 in/ft) | 20 ft | 50 ft |
| D rear yard (4 in/ft) | 40 ft | 100 ft |

⭐ **This is the daylight rule for `CARVE`**: `court_width ≥ k · height_above_court_floor`, with
k = 1/12 … 1/3. It is a **section** rule, so a court that is legal at 12 storeys is illegal at 30. The
Equitable's H-courts (1915) are cut at constant width through 32 storeys. The law's target, though, was the
building's effect on its *neighbours*: "noon shadow … enveloped six times its own area" and "cut off direct
sunlight from the Broadway fronts of buildings as tall as 21 stories" (LP-1935, quoting Chappell)
**[cited]**. The area-district rules apply the same logic inward, to the building's own courts.

### 1.2 The envelope is a weighted straight skeleton

Put the two halves of §8 together:
- the wall rises to *mW*;
- it then gains 2*m* per foot of setback.

So the envelope plane passes through the point (−W/2, 0) on the far side of the street centreline and through
(0, *mW*) at the street line. Its slope is *mW* / (W/2) = **2m**. That matches all five table values exactly
**[derived; check B1]**. LP-1745 note 12 says the same thing in words **[cited]**: "A line drawn from the
middle of the street through a point at the top of the first setback formed the spatial envelope for the
remainder of the building."

The roof report's identity `w_e = cot θ_e` turns this into an operator:

```
  ENVELOPE_1916(lot, streets, m):
      P0  = lot polygon, with every STREET edge pushed outward by W_e/2
            (W_e clamped to [50,100] for s.8, NOT clamped above 100 for s.9(d))
      w_e = 1/(2m)  on street edges         (cot of the plane angle)
          = 0       on interior lot lines    (no setback required from a neighbour)
      E   = lift( weighted_skeleton(P0, w) )  ∩  prism(lot)
```

That is `SKELETON` from `roof_typology_and_math.md` §4.1, with two changes:
- the weights are near-vertical (`w = 0.1 … 0.5`);
- the base polygon is the lot plus half the street.

**The zoning envelope and the hip roof are the same operator at different weights.** `polyexpand2d` already
exposes per-edge weights ("Inside Scale"). The roof report measured that it is used nowhere in the library.

Barclay-Vesey check: 1½× district, West Street 100 ft wide, so the wall is 150 ft. LP-1745 states exactly
"150 feet for a building in a 1 1/2 district facing onto a street 100 feet in width" **[cited; check B2
PASS]**.

### 1.3 What the envelope does not say

The 1916 law is silent on storey heights, floor plates, bays, lease depth and towers below the 25 % level.
It produces a **continuous pyramid**. Real buildings are **stepped**. The step size is chosen by the
architect from the steel grid, the elevator banks and the rentable depth. The next section is the clearest
statement of that step.

### 1.4 Ferriss's four stages, as an algorithm

Source: Hugh Ferriss, *The Metropolis of Tomorrow* (1929). Section "Evolution of the set-back building",
pp. 72–80, read from the Internet Archive text layer **[cited]**. Ferriss credits "the diagrams which
Architect Harvey Wiley Corbett was formulating" for the first four drawings. Here is each stage and the
operation it performs.

**Stage 1: the legal envelope.** Verbatim:

> "The drawing on the preceding page is, briefly, a representation of the maximum mass which, under the
> Zoning Law, it would be permissible to build over an entire city block. The block is assumed to be two
> hundred by six hundred feet. The building rises vertically on its lot lines only so far as is allowed by
> law (in this case, twice the width of adjoining streets). Above this, it slopes inward at specified
> angles. A tower rises, as is permitted, to an unlimited height, being in area, not over one fourth the
> area of the property."

and: "It must be understood that the mass thus delineated is not an architect's design; it is simply a form
which results from legal specifications."

→ `ENVELOPE_1916(block 200×600, m=2)` ∪ tower prism. Worked example **[derived; check B4]**. Ferriss does not
give street widths, so I **assumed** 60 ft streets on the long faces and 100 ft avenues on the short faces
**[UNVERIFIED assumption]**:
- walls 120 ft on the long faces, 200 ft on the short faces;
- the two long-face planes meet over the block centreline at **520 ft**;
- the tower cap is 30,000 sf;
- the 75-ft rule leaves a 110 × 550 ft zone, so **area governs**: a 110 × 273 ft tower, or any shape of
  30,000 sf inside that zone.

**Stage 2: light courts.** Verbatim:

> "THE FIRST STEP which is taken by the architect is to cut into the mass to admit light into the interior.
> … In contemplating the original mass, it was obvious that it contained great interior volumes which were
> inaccessible to light. He therefore cut out such portions — such "light courts" — as would admit natural
> light throughout."

→ `CARVE` the envelope wherever a point is further than *L* (lease depth) from an exterior face. Ferriss
gives no number. The buildings in this corpus give *L* = 25–28 ft (§2.13).

**Stage 3: quantise and cap.** Verbatim:

> "…such decidedly sloping planes as these are alien to accepted notions of construction and demand
> revision. The architect, therefore, cuts into them again, this time translating them into the rectangular
> forms which will provide more conventional interior spaces and which can be more economically constructed
> in steel. At the same time, he gives consideration to the tower. … the tower is tentatively limited to one
> thousand feet."

→ **quantise the skeleton surface to storey heights (z) and to the steel grid (x, y)**, taking the largest
stepped solid inside the envelope, and cap the tower height. This stage turns a continuous `SKELETON` into a
stack of `OFFSET` tiers.

**Stage 4: prune.** Verbatim:

> "The "steps," because of their multitude and their comparatively small dimensions, would not prove an
> economical venture in steel; clearly, it would be better to remove those steps which do not conform to the
> usual simple steel grill. Also, the uppermost steps are of too small an area to be of use: when the spaces
> necessary for elevators and stairs has been set aside, the remaining rentable area would not justify the
> expense of building."

and of the result: "it may be taken as a practical, basic form for large buildings erected under this type
of Zoning Law."

→ two pruning tests, both mechanical:
- **(a)** merge any step narrower than one structural bay;
- **(b)** delete any tier whose `area − core_area(floor)` is below a threshold.

(b) is the `building_plans.md` §2.3 core-sizing function, used as a gate.

**Then:** "the exterior walls have been penetrated with the necessary window openings". That is the
existing AssetBash wall/opening mechanics.

```
  FERRISS(lot, streets, m, grid, storey_h, L, core(f), min_rentable):
      E  = ENVELOPE_1916(lot, streets, m)  ∪ TOWER_ZONE(lot, 25%, 75ft rule)
      E  = E − { p : dist(p, exterior) > L }                 # stage 2: light courts
      S  = quantise(E, storey_h, grid)  ; cap tower at H_max  # stage 3: steps
      S  = merge_steps_narrower_than(S, grid.bay)             # stage 4a
      S  = drop_tiers_where(area - core(f) < min_rentable)    # stage 4b
      return S                                                 # a tier stack
```

⚠ **Two readings of the stages.** LP-1745 paraphrases them as "1) the maximum allowable bulk …, 2) the
addition of necessary light courts …, 3) the impact of structural limitations, and 4) economic
considerations", and notes that the drawings were also published in *Pencil Points* (1923) **[cited]**.
Ferriss's own captions (pp. 73/75/77/79) count the **envelope** as the first stage and the result after
pruning as the fourth. The LPC's numbering puts structure and economics in separate stages. In Ferriss's
text, steel-grid conformity and rentable area are both reasons for the *same* pruning pass. The algorithm is
the same either way; only the labels differ.

### 1.5 1961: FAR, the plaza bonus, and the tower in the plaza

Source: *Zoning Handbook* (NYC DCP, 1961), pp. 18 and 21, read from page images **[cited]**.

- **Floor Area Ratio became "the principal control"**, replacing the envelope as the bulk control
  **[cited]**. A sky exposure plane survived as a secondary control (diagrams p. 21). The modern version is in
  `roof_typology_and_math.md` §3.1.1.
- **Plaza bonus** ("Additional Square Feet of Floor Area Allowed For Each Square Foot of"):

  | Max FAR allowed in district | Plaza | Plaza-connected open area | Arcade |
  |---|---|---|---|
  | 15 | 10 | 10 | 3 |
  | 10 | 6 | 6 | 3 |
  | 6.0 and 6.5 (commercial only) | 4 | 4 | 2 |

  Footnote: bonuses "can add up to 20 per cent" to the base FAR **[cited]**.
- **Towers**: "If towers are set back specified distances from the street line, they may, in certain
  Districts, rise to any height, provided the Floor Area Ratio is not exceeded. On lots of over 20,000 square
  feet, permitted towers may cover no more than 40 per cent of their lots; but on lots under 20,000 square
  feet, they may cover a greater percentage of the lot — up to 50 per cent for lots of 10,500 square feet or
  less." **[cited]**

**What it did to massing, as arithmetic [derived; check B6]:**

| Quantity | Value |
|---|---|
| Max FAR in a FAR-15 district with full bonus | 18 |
| Plaza needed for the full bonus | **30 %** of lot (3 FAR ÷ 10) |
| Storeys if the tower covers the permitted 40 % | **45** |
| Storeys if it covers 25 % (the 1916 tower fraction) | 72 |
| Plaza fraction for +20 % in FAR-10 / FAR-6 districts | 33 % / 30 % |

So the *tower-in-the-plaza* is not a style. It is what a developer gets by maximising floor area under
three numbers:
- a 30 % plaza;
- a tower plate of at most 40 %;
- an FAR of 18.

Lever House (1952) and Seagram (1958) predate the 1961 resolution and were built under 1916.
- **Lever** used §9(d) alone. LP-1277: "Since the outline of the tower covers only 25 percent of the total lot
  area, it was not required to have setbacks" **[cited]**. Check: slab 53 × 180 ft against a 200 × 192 ft lot
  rectangle gives 0.25 **[derived; D7 PASS]**.
- **Seagram** set the slab 100 ft back from Park Avenue (LP-1664) **[cited]**. LP-1935 states the
  consequence: the 1961 resolution reflected "the post-World War II International Style ideal of the
  tower-in-the-plaza" **[cited]**.

⚠ The **current** ZR 91-23 numbers (10 sf per sf, max FAR 18.0 in C5-3/C5-5/C6-9) appear in a search
snippet. I did not read the current text, so **[snippet]**.

### 1.6 Chicago 1923: volume, not envelope

Source: *Chicago Zoning Ordinance* (1923), §§19–21 and the accompanying diagrams, read from the Internet Archive
scan. Text layer plus page image **[cited]**. ⚠ The diagrams carry the note "THESE DIAGRAMS ARE NOT PART OF THE
CHICAGO ZONING ORDINANCE".

**4th Volume District, §19:**
- "(a) The aggregate volume in cubic feet of all buildings on a lot shall not exceed the area of the lot in
  square feet multiplied by 216 feet". Corner lots in residence/apartment districts get 240 ft **[cited]**.
- "(b) At any street line no building or part thereof shall exceed a height of 198 feet. For each 1 foot that
  a building or portion of it sets back from any street line, such building or such portion thereof may be
  erected 3 feet in height in excess of 198 feet." The cap is 264 ft. The OCR reads "£34", but the diagram
  labels it "264-0' HIGHEST PART OF BUILDING EXCEPT AS PROVIDED FOR IN SECTION 21" **[cited]**.
- (c) Alley rule: 9 ft of height per foot of distance from the alley centre line **[cited]**.

**Towers, §21(d)**, OCR partially garbled, sense clear: above the street-line height limit, a building
covering in the aggregate "not more than 25 per cent of the area of the premises" is excepted from the volume
and height limits. **"The aggregate volume in cubic feet of all such portions of the building shall not exceed
one-sixth of the volume of the building as permitted by this ordinance"**, and towers keep 1 ft from adjacent
premises per 10 ft of height **[cited, OCR quality noted]**.

⚠ **5th Volume District, §20**: a street-line height (OCR "254"; the side-line diagram reads "280 FEET IN 5TH
VOLUME DISTRICT") and a 30° sloping plane. These numbers are **[UNVERIFIED]** pending a clean read.

**Consequences [derived; check B7]:**
- 198 + 3 × 22 = 264. **The 3:1 plane reaches the cap just 22 ft behind the street line.** Chicago's envelope
  is therefore essentially a **flat-topped block at 198–264 ft**, not New York's pyramid.
- Cubage 216 ft × lot area is an **average height of 216 ft**, ≈ **FAR 18 at 12 ft storeys**. It was FAR
  in 1923, 38 years before New York adopted it.
- The tower may hold at most 1/6 of 216 ft-equivalent = **36 ft of average height** over the whole lot. On
  25 % coverage that is ~144 ft of tower above the block. **Chicago's 1920s skyline is ornamental lanterns
  on flat blocks** (Carbide & Carbon, Mather Tower) because the tower *volume* was rationed, not because of the
  setback angle.

**For the generator:** Chicago and New York need different **typologies**:
- `CHI_1923_VolumeBlock`: block to 264, `PLACE` a tower of ≤ 25 % area and ≤ 1/6 volume;
- `NYC_1916_SetbackTower`: `ENVELOPE_1916` → Ferriss.

That they differ is the regional authenticity.

### 1.7 Los Angeles: a height cap and a tower exemption

LA held a 150 ft limit from (variously) 1904/1905, written into the 1911 charter, until it was repealed by
referendum in 1957 **[cited-2, WP; dates disagree among sources]**. WP: "did not permit any new construction
to be taller than 13 stories or 150 ft"; City Hall's 454 ft "was deemed exempt as a public building", and the
Richfield Tower and Eastern Columbia "exceeded the ordinance through a loophole allowing for decorative
towers" **[cited-2]**. Eastern Columbia's clock reaches 264 ft **[cited-2]**.

The NRHP Broadway district nomination calls Eastern Columbia a "14-story concrete structure", while WP says 13
**[cited/cited-2 CONFLICT]**.

150 ft / 13 storeys = **11.5 ft average storey** **[derived]**. That is low, and it pushes LA's downtown
blocks toward the minimum floor-to-floor.

**For the generator:** `LA_pre1957` = one tier capped at 150 ft, plus a `CROWN(INSERT tower)` that is
**exempt from the cap**. This is a third shape, distinct from NYC's pyramid and Chicago's block-plus-lantern.
1916 NYC §9(g) has the same exemption logic for "church spires, belfries…".

### 1.8 Paris, London, San Francisco

**Paris (regulated section).** Read from a secondary encyclopedia (techno-science.net) **[cited-2]** and one
scholarly article (Richard-Bazire 2018, *LHA* 36) **[cited]**. Original decree texts not read.

| Rule | Facade (cornice) height | Roof (comble) envelope |
|---|---|---|
| 1783–84 | < 7.80 m street: 11.70 m · 7.80–9.75: 14.62 m · > 9.75: 17.55 m | under a 45° diagonal |
| 1859 (27 July) | **streets > 20 m: 20 m** | still 45° |
| 1884 (23 July) | < 7.80: 12 m · 7.80–9.74: 15 m · 9.75–20: 18 m · > 20: 20 m | an **arc of a circle**, radius tied to street width (not stated); permits "un étage supplémentaire en retrait de la façade" |
| 1902 (13 Aug) | > 20 m streets may exceed the gabarit "within limits" | "arc d'un huitième de cercle" then "oblique à 45°" |

Richard-Bazire, citing Loyer: 1859 authorised "un cinquième étage carré sur les voies larges de plus de vingt
mètres" **[cited]**. 197 boulevard Saint-Germain (1882) has "cinq étages carrés de 2,92 m" **[cited]**. Her
summary of Hautecœur gives upper storeys from about 3 m down to a 2.60 m minimum **[cited, as her summary]**.
Ground floor + entresol = 20 − 5 × 2.92 = **5.40 m** **[derived]**, which is plausible for a shop plus
mezzanine.

→ A Haussmann block is **one tier plus a `CROWN(SKELETON mansard)`**. The roof profile is the regulated
object, and it maps onto the roof report's band list directly: `wall(20 m) ; slope(45°)` (1859) or
`wall ; arc ; slope(45°)` (1902).

**London (Building Act 1774).** Houses were classed into "rates" by **value and ground-floor area**, not
storeys or section:
- first rate > 900 sf;
- second 500–900;
- third 350–500;
- fourth < 350.

Each rate carried its own wall-thickness and party-wall rules. All of this is **[snippet]**, with sources
disagreeing on the value bands. → The London terrace is a **plan-area typology** whose section is
conventional, not regulated. No tier operator follows from it. It is a row of identical single-tier
footprints with a party-wall rule.

**San Francisco (bulk).** Planning Code §270 / Table 270 caps **plan dimensions above a height**. For bulk
district A, above 40 ft: max length 110 ft, max diagonal 125 ft. B: 50 / 110 / 125. C: 80 / 110 / 125. D: 40 /
110 / 140. E: 65 / 110 / 140. **[snippet only; amlegal returned 403]**. → It is the only rule in the three
cities that **directly constrains a tier's footprint dimensions**. It maps onto an `OFFSET`/`CARVE`
precondition: `bbox_length ≤ Lmax` and `diagonal ≤ Dmax` above *h*. It does not produce an envelope.

### 1.9 Where the cities disagree

| | NYC 1916 | NYC 1961 → today | Chicago 1923 | LA pre-1957 | Paris 1859–1902 | SF §270 |
|---|---|---|---|---|---|---|
| Controls | envelope (plane from street centre) | FAR + bonus; envelope secondary (now contextual base/setback, see roof report §3.1.2) | **volume** + envelope + cap | **height** cap | facade height + roof profile by street width | plan dimensions above a height |
| Tower allowance | ≤25 % lot, 75-ft distance test, any height | ≤40 % lot (≤50 % small lots), FAR-limited | ≤25 % lot **and ≤ 1/6 volume** | decorative towers exempt | — | bulk district caps |
| Generated form | ziggurat + tower | slab/tower in plaza | flat block + lantern | flat block + ornamental tower | uniform cornice + mansard | slender upper tiers |
| Generator op | `SKELETON` envelope → Ferriss | `PLACE` with coverage + FAR solve | cap tier + `PLACE` with volume budget | cap tier + exempt `CROWN` | 1 tier + `CROWN(mansard)` | `OFFSET` precondition |

That table is the regional-authenticity switch. It is **TYPOLOGY**, not style: it changes dimensions.

---

## 2. The compositional schemes for height

Each scheme below gets three things: what it is, the measured evidence, and its **tier signature** (the
operator sequence it compiles to; operators are defined in §3). Typology/style split as in the brief:
**the scheme is TYPOLOGY when it changes dimensions** (where the tiers are and how big they are), and
**STYLE when it only changes articulation** (piers, caps, ornament at a setback).

### 2.1 Sullivan's tripartite program, read rather than remembered

Source: L. H. Sullivan, "The Tall Office Building Artistically Considered", *Lippincott's*, March 1896, read
from the Internet Archive scan **[cited]**. The famous base–shaft–capital is a **five-item program**.
Verbatim:

> "Wanted — 1st, a story below-ground, containing boilers, engines, of various sorts, etc., — in short, the
> plant for power, heating, lighting, etc. 2d, a ground-floor, so called, devoted to stores, banks, or other
> establishments requiring large area, ample spacing, ample light, and great freedom of access. 3d, a second
> story readily accessible by stairways, — this space usually in large subdivisions, with corresponding
> liberality in structural spacing and in expanse of glass and breadth of external openings. 4th, above this
> an indefinite number of stories of offices piled tier upon tier, one tier just like another tier, one
> office just like all the other offices, — an office being similar to a cell in a honey-comb, merely a
> compartment, nothing more. 5th and last, at the top of this pile is placed a space or a story that … is
> purely physiological in its nature, — namely, the attic."

(The scan reads "houey-comb", corrected here.)

Three things in the essay matter for the tools.

1. **It is a floor-type assignment, not a massing operation.** The five items map one-to-one onto
   `floor_type ∈ {mechanical(below), ground, base(2nd), mid, top/mechanical(attic)}`. **The tools already have
   ground/middle/top.** Sullivan's list adds the second-storey "quasi-mercantile" floor and puts plant at
   **both** ends. Today's model has no slot for the second storey, and Sullivan explicitly gives it "liberality
   in structural spacing" (a different bay).
2. **Module follows the office cell.** "the size of this standard office room as naturally predetermines the
   standard structural unit, and, approximately, the size of window-openings" **[cited]**. Bay width is derived
   from the room, which is the same causal direction as `building_plans.md` §2.7.
3. **Sullivan rejects the column analogy as a *cause*.** He lists the column theory ("the true prototype of
   the tall office building is the classical column, consisting of base, shaft, and capital") among the
   theories others hold, then derives the three parts from function: "From this results, naturally,
   spontaneously, unwittingly, a three-part division, — not from any theory, symbol, or fancied logic"
   **[cited]**. Where the function does not change, "the form is not to change". **The repeating mid tier is
   the rule; the base and attic exist because the program changes there.** So the base is defined by the
   number of non-office floors, not by a proportion. The measurements bear this out (§4.2).

**Measured, as built:**
- **Wainwright** (St. Louis, 1891): "The first two floors are faced in brown sandstone … the next seven
  stories rise in continuous red brick piers, those on the corners three times the width of those between the
  windows … The tenth story is a frieze" (NRHP 68000054) **[cited]**. So **2 : 7 : 1**. Plan:
  "U-shaped around court on north side" (HABS MO-1140) **[cited]**. Lot 127.5 × 114 ft, 135 ft high
  **[cited-2]**.
- **Guaranty** (Buffalo, 1896): 13 storeys, 93 × 116 ft, 6 × 7 bays, "rectangular on the first floor and
  U-shaped above allowing for a light well at the rear (south)", piers "divide into double windows for eleven
  stories terminating in an elaborate concave cornice" (NRHP) **[cited]**. Read literally that is
  **1 : 11 : 1**. The common "two-storey base" reading is not in the NRHP text.

**Tier signature (Wainwright):**
```
T0  floors 1     ground   LOT
T1  floors 2     base     LOT ; CARVE(U, edge=N)          # court opens above the skylit ground floor
T2  floors 3-9   mid      (same footprint)
T3  floor 10     top      (same) ; CROWN(TRIM: overhanging slab cornice)
```
**One footprint change, at floor 2. The tripartite composition otherwise lives entirely in the floor-type
column**, which is what the tools already have. The missing pieces are the U-court and the second-storey type.

### 2.2 The classical column analogy and the Flatiron

The Flatiron's NRHP nomination states the scheme directly: "The exterior of the Flatiron Building is divided
into three sections: base, shaft, and capital. The lower five floors comprise the base … The twelve story
shaft … The capital of the building, from the 18th floor to the 21st" **[cited]**. That is **5 : 12 : 4**, a
much heavier base and capital than Sullivan's.

Footprint: a triangular lot of 197.5 ft (Fifth Ave), 214.5 ft (Broadway) and 86 ft (22nd St) **[cited-2]**.
That is a near-right triangle, hypotenuse 215.4 ft from the two legs **[derived]**, with an apex angle of
**23.5°** at the north point **[derived]**. Corners are rounded above ground.

⚠ The 1989 NRHP nomination gives **85 / 200 / 300 ft**, which **violates the triangle inequality**
(85 + 200 < 300). The script flags it, and it is set aside as a transcription error.

**Tier signature:** `LOT ; CORNER(round, all) → base(1-5), mid(6-17), top(18-21); CROWN(TRIM cornice +
balustrade); floor 22 INSERT penthouse (1905)`. The footprint never changes. This is the **typical**
early-skyscraper case, and today's tools can almost make it, except for the acute corner (§3.1, §3.4).

### 2.3 Art Deco: the stepped crown and the vertical pier

The Deco setback tower is the 1916 envelope rendered by Ferriss's stage-3 quantisation, with the articulation
choice made **at each step**. Three LPC reports describe what happens to the vertical lines at a setback, and
they disagree. **That disagreement is a STYLE parameter.**

| Building | What the piers/window strips do at a setback | Source |
|---|---|---|
| Empire State | "Where the vertical window strips rise to a setback, they end in simple modernistic metal caps, and begin again above the setback." | LP-2000 **[cited]** |
| Barclay-Vesey | "The piers … continuing above the rooflines of the setbacks, visually strengthened the overall verticality" | LP-1745 **[cited]** |
| Daily News | "Wherever the building is set back, these panels have miniature setbacks within them"; WP: "the tops of the piers terminate abruptly" | LP-1049 **[cited]**, WP **[cited-2]** |
| Chrysler | Nirosta ornament "above the setbacks"; corners at the 31st "extended outward" | LP-0992 **[cited]** |

→ `setback_termination ∈ {cap, continue_as_pinnacle, stop_flush, miniature_setback}`. This is a STYLE enum
that `TRIM` consumes at each terrace edge. It does not change a single dimension, which is the test.

**Stepped crowns:**
- Chrysler: "seven radiating terraced arches … a cruciform groin vault" (WP) **[cited-2]**;
- Empire State: setbacks at 72, 81, 85, then the mast (LP-2000) **[cited]**;
- American Radiator: "above the fifteenth story the sides are indented at the corners" (LP-0878) **[cited]**.

These are `OFFSET`/`CORNER` tiers so short (1–5 floors) that they read as a roof. They belong to `CROWN`,
not to the shaft (§3.9).

### 2.4 The slab

The slab is the 1930s answer to "why step at all?":
- 30 Rockefeller Plaza: "a 70-story tower whose facade rises sheer for 33 stories before expressing the
  elimination of three elevator banks with gentle setbacks … The RCA Building thus stands as an early example
  of the emerging architectural slab" (LP-1446) **[cited]**. The tower is 103 × 327 ft on a 200 × 670 ft plot
  (WP, citing Kayden/MAS 2000) **[cited-2]**.
- Daily News: "The setback is not pulled in from the sides, so that when seen head-on the building has the
  appearance of a slab until the very top" (LP-1049) **[cited]**.

Why a slab satisfies 1916: 103 × 327 / (200 × 670) = **0.25** **[derived]**. **It is a §9(d) tower from the
third floor up.** WP says "the tower section was recessed so far into the block that it could have risen
without any setbacks". Its setbacks are elective, driven by elevators: "maintained the 27-1/2 foot
relationship of office to building core and clearly expressed the reduced number of elevator shafts required
for the upper floors (42 at ground level narrowing to ten on the 53rd floor)" (LP-1446; the OCR reads "an the 53rd", corrected) **[cited]**.

**Slab depth = 2 × lease + core:** 103 = 2 × 27.5 + 48 ft **[derived]**. That is the `building_plans.md`
§2.2–2.3 rule written in limestone.

**Tier signature:** `PLACE(slab) ; OFFSET(edges=N,S, depth = Δcore/2) at each elevator drop`.

### 2.5 Podium + tower, and the tower in the plaza

**Lever House** (1952): "Above the second floor, the tower rises to accommodate 19 office floors and three
additional floors of mechanical equipment (for a total of 24 stories). The tower, only 53 feet wide, is a
vertical slab set perpendicular to the avenue." "The second floor, which hovers over the entire site … takes
the form of a horizontal slab which is wrapped around an open central courtyard." "Only about 30 percent of
the ground floor is indoor space" (LP-1277) **[cited]**. Floor-to-floor is 12 ft (WP) **[cited-2]**.

**Seagram** (1958): "Mies located the thirty-eight story tower … 100 feet back from Park Avenue", "backed by
a ten-story 'bustle,' full-height spine, and five-story wings"; columns "on 27'-9" centers" with a
"4'-7.5" module" (LP-1664) **[cited]**. 27.75 / 4.625 = **6 modules per bay** **[derived]**. As planned
(WP): slab 95 × 145, bustle 90 × 85, wings 90 × 200 **[cited-2]**. The slab is 145 / 27.75 = **5.2** by
95 / 27.75 = **3.4** bays **[derived]**. Either the WP figures are out-to-out, including column covers, or the
plan is not 5 × 3. I could not resolve this without drawings (§9).

**Tier signatures:**
```
Lever:    T0 f1    ground   LOT ; PILOTIS (enclosed 30 %)
          T1 f2    podium   LOT ; CARVE(O-court)
          T2 f3-21 mid      PLACE(180x53, anchor=54th St, setback 40)
          T3 f22-24 mech    (same) ; CROWN(mechanical band)
Seagram:  T0 f1-5   base    PLACE(slab, setback 100 from Park) ∪ bustle ∪ wings     (MERGE)
          T1 f6-10  mid     CELLS(drop wings)
          T2 f11-38 mid     CELLS(drop bustle)
          T3 f39    mech    CROWN(mechanical band)
```
The plaza is **not a tier**. It is ground that `SidewalkProcessor` dresses. That is the processor/decorating
pattern doing exactly its job.

### 2.6 The wedding cake

This is the 1916 ziggurat in its plainest form.

**Barclay-Vesey** (LP-1745) **[cited]**:
- "The building rises straight from the ground to the tenth story, where the first setback occurs along the
  length of the north and south facades. A setback also occurs at the center of the east and west facades at
  this point, creating light courts for the eleventh through the seventeenth stories in front of the tower. At
  the seventeenth story another major setback occurs at all facades. From this point the tower, measuring 108
  feet by 116 feet, rises to a total height of thirty-two stories."
- The site is a parallelogram ~210 × 250 ft, 52,000 sf. 210 × 250 = 52,500 **[derived, within 2 %]**.
- 19 bays E/W, 23 N/S.
- The 17th storey is a mechanical floor: it "forms a basement for the tower section". **A mid-height
  `mechanical` floor type sits exactly at the tier break.**
- The tower is 108 × 116 / 52,000 = **0.24** of the site **[derived]**: the 25 % tower rule again.
- "The orientation of the tower reflects the orthogonal grid of Manhattan and appears to have been rotated
  atop the parallelogram-shaped base". **The tower is re-aligned to a different frame from the base.** That is
  an `XFORM(align)` precedent (§3.7).

**Empire State** (LP-2000) **[cited]**:
- "On both the eastern, Fifth Avenue, facade and the western, rear, facade, the tower is dramatically set
  back above its base, and rises, with shallow setbacks at the 21st and 25th floors, to the 30th floor; from
  there it rises unobstructed to a shallow setback at the 72nd floor, then to the 81st floor setback … a final
  setback at the 85th floor marks the observatory."
- "The tower on the east and west facades is nine bays wide from the sixth to the 25th floor, seven bays wide
  to the 72nd floor, six bays wide to the 81st floor, and five bays wide to the mooring mast. The north …
  and south … facades … are fifteen bays wide from the sixth to the 21st floor, eleven bays wide to the 30th
  floor, and nine bays wide to the mooring mast."
- And on why: "The sizes of the floors diminish as the elevators decrease in number. In essence there is a
  pyramid of non-rentable space surrounded by a greater pyramid of rentable space" (Lamb, quoted in LP-2000).
  The program was "no space more than 28 feet from window to corridor".

⚠ The LPC says "seven bays wide **to the 72nd**" for E/W, while its own N/S paragraph puts the E/W 9 → 7
transition at the 25th. I tabulate 9 bays to 25 and 7 from 26 to 72, the reading that makes both paragraphs
true.

**Tier signature (ESB)** is in §6.2.

### 2.7 The tapered tower

**John Hancock Center / 875 North Michigan** (1970): 100 storeys, 1,128 ft **[cited-2]**. A continuous
taper with exterior X-bracing "generally 20 stories high" (SOM) **[cited-2]**. Use changes inside a single
taper: offices to the 43rd, a sky lobby at 44, residential 45–92, observatory 94 (WP) **[cited-2]**.

Plate dimensions:
- base 80.77 × 50.29 m (265 × 165 ft) **[trade]**;
- top 32 × 19.8 m (105 × 65 ft) **[trade]**;
- conflict: a snippet says the plate shrinks "from 40,000 square feet at the base to 18,000 square feet at
  the summit" **[snippet]**. The trade top gives 6,825 sf, so the two cannot both be right.

**Why towers taper** is `building_plans.md` §2.3: the core serves the floors above, so it shrinks with height,
and the plate shrinks to hold efficiency. Hancock also stacks plate depth by use: deep office plates below,
shallow residential plates above. The taper delivers both.

**Tier signature:** `TAPER(batter, floors 1-100)` with floor types by range. The use bands do **not** create
tiers in the footprint sense. They are floor-type ranges on one continuous `TAPER`. **The schema must let
floor-type ranges and footprint tiers be independent lists** (§7).

### 2.8 The bundled tube

**Willis Tower** (1974) **[cited-2, WP citing SOM/CTBUH sources]**:
- "Nine square 'tubes' … in a 3×3 matrix forming a square base with 225-foot sides", each "75 by 75 feet";
- "The northwest and southeast tubes terminate at the 50th floor";
- the NE and SW tubes end at the 66th;
- "The north, east, and south tubes end at the 90th floor";
- "the remaining west and center tubes reach 108 floors".

This is a tier stack **by construction**: footprint = a set of grid cells, and each tier drops named cells.
The script's grid interpreter regenerates it and classifies every tier **[derived; check E1]**:

| Floors | Cells | bbox (ft) | Area (cells) | Stated area (WP) | Corners convex/reflex | Walls (cells) |
|---|---|---|---|---|---|---|
| 1–50 | 9 | 225 × 225 | 50,625 | 52,000 | 4 / 0 | 3,3,3,3 |
| 51–66 | 7 | 225 × 225 | 39,375 | 41,420 | 6 / 2 | 1,1,1,1,2,2,2,2 |
| 67–90 | 5 | 225 × 225 | 28,125 | 30,170 | 8 / 4 | 1 × 12 |
| 91–108 | 2 | **150 × 75** | 11,250 | — | 4 / 0 | 1,1,2,2 |

The stated areas exceed n × 75² by 1,375 / 2,045 / 2,045 sf **[derived]**. The excess is 2.6 / 4.9 / 6.8 % of the stated areas.
The excess is probably the wall/column zone outside the 75 ft cell lines; that is **[UNVERIFIED]**.
⚠ The top tier is 150 E-W × 75 N-S. My first draft of the JSON had it rotated; check E1 caught it.

### 2.9 Twisting and rotating plates

**Turning Torso** (Malmö, 2005): "constructed in nine segments of five-story pentagons that twist relative to
each other as it rises; the topmost segment is twisted 90 degrees clockwise from the ground floor" (WP)
**[cited-2]**. 54 floors, 190 m.

9 × 5 = 45 ≠ 54 **[derived]**, so the "nine five-storey segments" account leaves 9 floors unexplained (gaps
between segments, or a different count). Rotation per segment boundary is 90° / 8 = **11.25°** **[derived]**,
assuming equal steps **[UNVERIFIED]**.

**Tier signature:** `XFORM(rotate θ_k about core centroid)` per segment. Precondition: the core lies inside
the intersection of all rotated plates.

### 2.10 Cantilevered and shifted boxes

**56 Leonard Street** (2017): "houses stacked in the sky" (architect, via WP), 60 floors, 821 ft
**[cited-2]**. No per-floor data read.

**Tier signature:** `XFORM(translate v_k)` per tier with `cantilever=true`. The area-monotonicity check is
relaxed, and the exposed underside becomes a **soffit**, not a roof (§3.7).

### 2.11 Bridged / linked towers

**Petronas Towers:** "A double decker skybridge connects the two towers on the 41st and 42nd floors" (WP)
**[cited-2]**. → `SPLIT` (two footprints from the start) + `BRIDGE(floors 41-42, between components 0 and
1)`.

### 2.12 The stepped / terraced residential section

There are two quite different things here.

- **The terraced section** (a ziggurat of housing; each unit's roof is the next unit's terrace) is one
  `OFFSET` per floor on **one edge only**, the sunny or view side, at a whole-unit-depth step.
  `OFFSET(edge=S, d=terrace_depth)` repeated. It is fully expressible.
- **Habitat 67** is not that. "354 identical, prefabricated concrete forms (11.7 × 5.3 × 3 m) arranged in
  various combinations, divided into three pyramids, reaching up to 12 residential storeys" (WP)
  **[cited-2]**. Each storey's footprint does exist, but boxes cantilever, bridge and rotate 90°
  independently, with no tier coherence. **It is a 3D packing of a single module, not a footprint stack.** It
  belongs with the `INSERT`/scatter tools, using a module catalog of one entry. It is not a massing program
  (§8).

### 2.13 Courtyard and light-court blocks (E, H, U, O plans), and the depth rule

The plan letters are the `CARVE` operator's outcomes:

| Plan | `CARVE` | Precedent |
|---|---|---|
| U | one court on one edge | Wainwright (court to N), Guaranty (light well to S), Chicago courtyard (court to street) |
| H | courts on two opposite edges | Equitable (Broadway + Nassau); Barclay-Vesey floors 11–17 (E + W) |
| E | two courts on one edge | (double courtyard, MPDF-CHI "M-shaped") |
| O | one interior hole | Lever's second-floor podium |

**The depth rule, from two independent sources that agree:**

- **Wing depth ≤ 2 L + corridor/core**, with lease depth *L*:
  - 25 ft: the American Radiator design rule, "90 percent of all office space was at most 25 ft from a window"
    (WP) **[cited-2]**; also the daylighting pattern guide in `building_plans.md` §2.2;
  - 27 / 27.5 ft: 30 Rock, WP / LP-1446 **[cited-2 / cited]**;
  - 28 ft: Empire State, LP-2000 **[cited]**.

  The corpus spread is **L = 25–28 ft (7.6–8.5 m)** across four independently designed 1920s–30s
  buildings. In 2026 `building_plans.md` §2.2 puts the range at 25–45 ft, from daylight-optimal to deep
  plate.
- **Court width ≥ k · h** (1916 area districts, §1.1), with k = 1/12 (A district) to 1/6 (C inner court) for
  courts and up to 1/3 for D-district rear yards.

Together: **a court-and-wing plan is generated by two numbers, L and k, plus the lot.** The wing depth comes
from L and the court width from k·h. The lot then decides how many wings fit. This is the "plan precipitates
from constraints" argument of `building_plans.md` §2.5, transposed to the section.

**Chicago courtyard apartments** (MPDF, Illinois SHPO) **[cited]**:
- "most commonly three stories tall, constructed with three apartment levels above unfinished raised
  basements";
- fireproof-construction rules "limited the height of most courtyard buildings to four stories";
- "Because each unit was required to have access to two stairs … apartments were typically limited to two
  units per floor at each entry";
- 1902 code: building coverage "to 75 percent, with higher percentages (up to 90 percent) on corner lots";
- landscaped courts "typically covered between 20 and 40 percent of the courtyard apartment site";
- courts ranged from "less than six feet wide" on a 50 ft lot to "100 feet by 115 feet — the width of four
  standard Chicago lots". That makes a standard lot **25 ft** **[derived]**.

The type example, Washington Manor (1922, NRHP) **[cited]**: a 100 × 180 ft lot, "three-story, U-shaped
masonry building set on a raised basement", set back "approximately twenty feet from sidewalk", wing ends
"three bays wide".

→ The Chicago courtyard is `LOT ; OFFSET(street, 20) ; CARVE(U, edge=street)`, 3 floors, **stair-entry
count = court perimeter / (2 units × unit width)**. The entry count is the module of this typology, not the
window bay.

**NYC Old Law ("dumbbell") tenement** (WP citing Lockwood, NYT 1978, and *The Living City*) **[cited-2]**:
- 25 × 100 ft lot;
- "By indenting the sides of the structure three feet", which opens an airshaft between abutting buildings;
- six storeys;
- four apartments per floor.

→ `LOT(25 wide) ; CARVE(side, depth 3) on both sides at mid-depth`. The airshaft is two mirrored 3 ft
notches, so ~6 ft wide when the neighbour is identical **[derived; UNVERIFIED that neighbours matched]**.
Building depth and coverage were not read. The 1879 (65 %) and 1901 (70 %) coverage figures are **[snippet]**
and are not used.

### 2.14 The mid-rise street-wall block with a recessed penthouse

This is today's NYC default and Haussmann's Paris. NYC contextual rules, from `roof_typology_and_math.md`
§3.1.2 (read 2026-08-15):
- ZR 23-432 base heights, e.g. R6B 30/45/55 ft and R12 60/155/325 ft **[cited there]**;
- ZR 23-433 setback above the max base height ≥ 10 ft (wide street) or ≥ 15 ft (narrow), never below 7 ft
  **[cited there]**.

→ `LOT ; tiers to base height ; OFFSET(street edges, 10|15) ; penthouse tier(s) to max height ; CROWN`.

Paris 1859 is the same shape with the penthouse replaced by the regulated comble (§1.8). This is the
commonest urban building on Earth, and it needs only `OFFSET` with a street mask. **It should be the first
thing the tier system makes.**

---

## 3. The operator vocabulary

### 3.0 What a tier is: the representation decides everything

Before the operators: **the choice of footprint representation decides whether facade modules survive a
setback.** That is the brief's most important question, so I start there.

```
Tier k = {
   floors      : [a, b]                       # inclusive, contiguous with tier k-1
   components  : [ Region, ... ]              # usually 1; 2+ after SPLIT
   frame       : origin, axis angle           # per component (XFORM changes it)
   grid        : u[] , v[]                    # bay widths along each frame axis (a SEQUENCE)
   flags       : cantilever, bridge, ...
}
Region = either
   GRID  : set of cells (i, j) on (u[], v[])  # orthogonal plans: the default
   POLY  : outer ring + holes, CCW / CW      # non-orthogonal plans, tapers, twists
Floor types are a SEPARATE list of ranges (ground/base/mid/top/mechanical/crown/skylobby...), because
Hancock changes use 3 times inside one continuous taper and Barclay-Vesey puts a mechanical
floor exactly at a tier break.
```

**Why a GRID with *non-uniform* bay sequences.** The evidence in §4.4 says:
1. setbacks are whole bays or windows;
2. bays are **not equal**. Empire State strips are "single, paired and triple". Woolworth is "2-3-2". The
   Daily News printing plant's "narrow bays are set in groups of three defined by wider white brick piers".
   Seagram is 6 modules per 27′-9″ bay.

A grid whose column widths are a *sequence* `u = [u_0 … u_n]` handles both at once. Dropping a column of
cells removes one bay, whatever its width. Parity changes like Empire State 7 → 6 are one column dropped from
one side, which is legal. Every surviving wall is a sum of whole bays **by construction**. The script's
interpreter proves the invariants on every tier of its worked examples (check E; tables in §2.8 and §6):
- `convex − reflex = 4` per outer loop;
- shortest wall ≥ 1 module.

**This is the same "build the classification once" argument as `footprint_plan.md` Layer 2.** On a grid, the
per-vertex and per-edge classification is a raster boundary trace, so it is exact and cheap. Corner IDs come
out as grid-line intersections, which gives them a **stable identity across tiers**. That solves the naming
problem `footprint_plan.md` §6b warned about ("if the start vertex moves … every wall index shuffles").

**When POLY is unavoidable:** acute or obtuse plans (Flatiron's 23.5° apex), tapers, twists, and curves.
There, offset arithmetic leaves sub-module remainders (§3.1, worked), and the remainder goes to a corner
closer.

### 3.1 `OFFSET`: the setback

**Definition (POLY).** Given a CCW polygon P with edges e_i and per-edge distances d_i ≥ 0, the offset P′ is
the **weighted straight-skeleton wavefront of P at time t = 1 with edge speeds d_i**. For a convex P this is
the intersection of inward half-planes `∩ H_i(d_i)`. For a non-convex P it is **not**: half-plane
intersection breaks at reflex vertices, and the skeleton handles them. In Houdini: `polyexpand2d` with a
per-edge "Inside Scale" attribute = d_i / d_max and offset = d_max. This is the same node and attribute the
roof report found unused (`roof_typology_and_math.md` §4.2).

**Definition (GRID).** Remove the outermost n_side rows/columns of cells on each named side (directional
erosion). This is exact when the side is grid-aligned. `INSET(W,E,S,N)` in the script.

**Parameters:** `d` (uniform) or `d[e]` (per edge) or `n[side]` (bays); `mask ∈ {all, street, [edges]}`.
`mask=street` is the 1916 and contextual case, because lot-line walls do not step.

**Edge-length arithmetic [derived; check C1–C3].** At a vertex of interior angle α with own offset d₁ and
neighbour offset d₂, the edge end moves back by

```
   δ = (d₂ + d₁ cos α) / sin α          uniform d:  δ = d · cot(α/2)
   α = 90°  → δ = d₂        (convex: shortens by the neighbour's offset)
   α = 270° → δ = −d₂       (reflex: lengthens by it)
   α = 135° → δ = 0.414 d   (chamfered corner)
   α = 45°  → δ = 2.414 d
   α = 23.5°→ δ = 4.81 d    (Flatiron apex)
```

Worked, Flatiron inset 10 ft all round (WP sides). The edges go from 86 / 215.4 / 197.5 to **60.74 / 152.14 /
139.49 ft**. The closed form equals the direct line-intersection offset to 10⁻⁶ (check C2 PASS). The triangle
vanishes at inset = inradius = **34.0 ft**. On a hypothetical 10 ft bay these edges are 6.07, 15.21 and 13.95
bays, so **every edge leaves a remainder** (0.74, 2.14, 9.49 ft) that has to become a corner piece. On a
rectilinear grid the remainder is zero by construction.

**Numeric ranges from the corpus:**

| Quantity | Range | Evidence |
|---|---|---|
| Setback depth, in bays | **1–5 typical; 10 max** | ESB 1–2 bays per end; 30 Rock 1, 2, 5; Daily News 1, 2, 10 (LP-2000/1446/1049) **[cited]** |
| Setback depth, in feet | 7.5 ft (Woolworth per side) … 18 ft (Daily News 2 bays) … 60 ft (ESB above base, WP) … 90 ft (Daily News 10 bays) | **[cited / derived]** |
| Contextual NYC setback above base | ≥10 ft wide st / ≥15 ft narrow, never <7 | ZR 23-433 via roof report **[cited there]** |
| Number of setbacks per building | 2 (Barclay-Vesey) … 7 (ESB) | **[cited]** |
| First setback as fraction of top floor | 0.05–0.55, median 0.19 | check D10 **[derived]** |

**Preconditions:**
- **Plate depth:** `D′ ≥ 2L + c(f)` for a central core (L = 25–28 ft from the corpus; c(f) from
  `building_plans.md` §2.3), or `D′ ≥ L + c` for a side core (Lever: 53 = 27.5 + 25.5 **[derived]**).
- **Elevator-driven setback**, when L is held constant: per-side setback = ½ × core shrinkage. ESB and 30 Rock
  do exactly this. LP-1446: "maintained the 27-1/2 foot relationship of office to building core and clearly
  expressed the reduced number of elevator shafts" **[cited]**.
- **No collapse:** d < the skeleton event time. A wing of width w vanishes when d ≥ w/2. A triangle vanishes
  at its inradius.
- **Envelope containment:** P′ at height z lies inside `ENVELOPE(z)` (§1.2), where an envelope applies.
- **Bulk caps:** SF §270 length/diagonal above h **[snippet]**.

**Roof handover.** The exposed band `P \ P′` becomes, at the top of tier k:
- a **terrace**: `SKELETON(w=0)` = flat, plus `TRIM(parapet/coping)` along the old outer edge;
- or a **sloped band** (mansard / envelope-hugging): `SKELETON` with `w = cot θ`, **truncated at offset d**.

The second case is the roof report's banded profile `slope(θ, to_run=d)`. Rooftop props on the terrace go to
`RooftopProcessor`. Parapet height comes from the zoning catalog: NYC 42–48 in window, SF ≤ 4 ft free, LA
counted (roof report §3.4).

**Classification effects:**
- **Rectilinear:** surviving vertices keep their convex/reflex type. Edge lengths change by ∓ the neighbours'
  offsets (table above). A wing narrower than 2d disappears. That is an edge event that **deletes 2 walls and
  2 corners**, so indices must be remapped, not renumbered. On a GRID, corner identity is a grid-line pair and
  survives.
- **General angle:** acute corners eat walls fast (4.8 d at 23.5°). A wall shorter than one module after
  offset needs a `corner_closer` piece (no opening) or a forced `CORNER(chamfer)`.
- **Walls shorter than a module:** impossible on GRID; must be tested on POLY.

### 3.2 `TAPER`: continuous setback

**Definition.** `OFFSET` per floor with `d(f) = r · (f − f₀)`. Equivalently, a **lifted weighted skeleton
with `w = r / h_floor` = cot of the wall's angle from horizontal**. A battered wall *is* a very steep roof
face. Parameters: r (ft per floor) or batter angle; per-edge r for asymmetric tapers.

**Range:** Hancock. Base 265 × 165 ft **[trade]**; the top is in conflict (105 × 65 ft **[trade]** vs
18,000 sf **[snippet]**). **I cannot give a cited batter**, so it is left as a parameter (§9).

**Preconditions:** as `OFFSET`, applied to every floor; core inside the top plate.

**Roof handover:** none for the walls. They are the skeleton faces themselves, so `TRIM` sweeps along the
inclined arrises. The top plate goes to `CROWN`.

**Classification / modules:**
- Vertex types are preserved. Edges shrink linearly, so **a fixed bay count with shrinking bay width** is the
  only way to keep whole modules (Hancock's X-bracing spans 20 storeys at a time **[cited-2]**).
- Otherwise drop a bay when `width/n < u_min`, which steps the facade.
- ⚠ The existing wall-module system assumes **vertical walls**. Inclined walls are outside its contract (§8).

### 3.3 `CARVE`: light courts and notches (U, E, H, O)

**Definition.** `P′ = P − R`, where R is either:
- an **edge court**: a rectangle anchored on edge e at position s along it, width w, depth q (GRID: a block
  of cells touching side e); or
- a **hole**: an interior rectangle (O-court).

Parameters: `edge, s, w, q` (in bays on GRID).

**Ranges:**

| Quantity | Range | Evidence |
|---|---|---|
| Court width | 1 bay of 7 (≈24 ft, Equitable) … Chicago "less than six feet" … 100 × 115 ft | LP-1935 **[cited]** + **[derived]**; MPDF-CHI **[cited]** |
| Court width per height | ≥ k·h, k = 1/12 … 1/6 (courts); 1/4–1/3 (rear yards) | ZR1916 §§11–14 **[cited]** |
| Courts as share of site | 20–40 % (Chicago full-court type) | MPDF-CHI **[cited]** |
| Coverage cap (Chicago 1902) | 75 % interior lot; up to 90 % corner | MPDF-CHI **[cited]** |
| Wing depth | ≤ 2L + corridor, L = 25–28 ft | §2.13 **[cited]** |

**Preconditions:**
- every remaining wing has depth ≥ L (single-loaded) or ≥ 2L + corridor (double-loaded);
- court width ≥ k × (height above the court floor);
- court depth < plate depth − L (or it becomes a `SPLIT`).

**Roof handover.** The court floor at the carve's lowest level is a roof:
- flat `SKELETON(w=0)` + `TRIM`;
- or `INSERT(skylight)` when the floor below is the "skylighted ground floor" (Wainwright NRHP)
  **[cited]**. Wainwright and Guaranty both start their court one floor up, over a full-lot ground floor.
  **That is the standard pattern, not an exception.**

**Classification effects (rectilinear) [derived]:**
- An edge court splits wall e into two and adds 3 walls (two court sides and the back). That is
  **+4 vertices: 2 convex at the mouth, 2 reflex at the back**. convex − reflex is unchanged.
- An O-court adds a second loop (4 vertices, all reflex from the material's side). The turning-number check
  becomes `convex − reflex = 4 × (outer loops − holes)`.
- **Court walls are new facades** with their own floor range (they start at the carve floor). They need
  `zone = Court` so MaterialStyle can give them the cheaper treatment real light courts got. The
  Equitable's "inner walls of these wings are faced in brick", and the Equitable "seventh bay" link is a
  distinct module **[cited]**.

### 3.4 `CORNER`: chamfer, notch, round, project

**Definition.** At a convex vertex v (POLY) or a convex grid corner (GRID):

| Kind | Geometry | Vertices | New corner angles | Precedent |
|---|---|---|---|---|
| `chamfer(c)` | replace v by a segment of length c | +1 | two at 180 − (180−α)/2 (135° for α=90°) | — (common; no cited case in this corpus) |
| `notch(a,b)` | remove an a×b rectangle at v | +2 (convex, reflex, convex) | 90, 270, 90 | American Radiator "indented at the corners" above the 15th (LP-0878); Daily News "outer two bays on either end are inset one bay" at the 33rd (LP-1049) **[cited]** |
| `round(r)` | replace v by an arc | arc | tangent | Flatiron "all three corners of the triangle are rounded" above ground (WP) **[cited-2]** |
| `project(a,b)` | add an a×b rectangle outward | +2 | 90, 270, 90 | Chrysler 31st: "corners of the building are extended outward" (LP-0992) **[cited]** |

**Ranges:** notch = 1 bay (American Radiator) or 2 × 1 bays (Daily News); Chrysler projections "spanning
about 15 feet" (the radiator-cap ornaments) **[cited]**.

**Preconditions:** a, b ≤ adjacent wall length − 1 module.

**Roof handover:** notch → a small terrace (flat + parapet); chamfer → a triangular terrace; project → its own
roof plus a **soffit** if it starts above a lower tier's edge.

**Classification:** chamfer creates **135° corners**, so the corner catalog keyed by angle band
(`footprint_plan.md` Layer 3) must carry a 135° entry. Notch and project create a **reflex** corner, which
needs the inner-corner treatment. The roof report's skeleton tie-break rule applies to any notch that a later
`OFFSET` meets.

### 3.5 `CELLS`: drop or add named grid cells

**Definition (GRID only).** `S′ = S − D` (drop) or `S ∪ A` (add, with `cantilever` flag if A is not
supported by tier k−1). This is the general form of which `OFFSET`/`CARVE`/`CORNER` on a grid are named
special cases.

**Ranges:** Willis, 75 ft cells, 9 → 7 → 5 → 2 **[cited-2]**. Daily News's zig-zag west face ("The eleventh
and twelfth bays from the south rise to the fifteenth floor before being pulled back two bays") **[cited]**.

**Preconditions:**
- remaining cells are 4-connected, or the result is declared a `SPLIT`;
- **no diagonal pinch** (two cells touching only at a corner). This is a degenerate boundary and the
  interpreter rejects it;
- core cells are never dropped.

**Roof handover:** each dropped cell's top at tier k is a terrace (flat + parapet). The Willis terraces at
50/66/90 are exactly these.

**Classification:** by boundary trace (check E1). Willis gives 4/0, 6/2, 8/4 and 4/0 convex/reflex corners.
Every wall is an integer number of cells **[derived]**.

### 3.6 `PLACE`: put a tower on the lot (podium + tower, tower in plaza)

**Definition.** Create a new component R (rectangle w × d, or a GRID region) **inside** the lot. It has:
- an anchor edge e of the lot and a setback s from it;
- an alignment: lot frame / world grid / angle φ;
- tier k−1 typically = the full lot (the podium), or ground only (the plaza).

**Ranges:**

| Precedent | Tower plan | Setback | Coverage | Source |
|---|---|---|---|---|
| Woolworth | 84 × 86 ft | 0 (on Broadway lot line) | — | LP-1273 **[cited]** |
| American Radiator | 79 × 63 ft on 77 × 98 lot | side setbacks (freestanding read) | 0.66 | WP **[cited-2]**; **[derived]** |
| Barclay-Vesey | 108 × 116 ft | all faces, re-aligned to grid | 0.24 | LP-1745 **[cited]** |
| 30 Rock | 103 × 327 ft | recessed into block | 0.25 | WP **[cited-2]** |
| Lever | 53 × 180 ft | 40 ft off 54th | 0.25 | LP-1277 / WP |
| Seagram | 95 × 145 ft (as planned) | 100 ft off Park | 0.23 slab; 0.66 slab+bustle+wings | LP-1664 / WP; **[derived]** |

**Preconditions:**
- coverage ≤ c_max: 0.25 (NYC 1916 §9(d), Chicago 1923 §21(d)), 0.40 / 0.50 (NYC 1961);
- the 75-ft distance test (NYC 1916);
- tower volume ≤ 1/6 (Chicago 1923);
- tower depth = 2L + c, or L + c with a side core.

**Roof handover:** the podium roof `lot \ tower` → flat + parapet (Lever's roof garden). The plaza is
ground and goes to `SidewalkProcessor`, not a roof.

**Classification:** a **new component with its own corner/wall numbering**. The naming standard needs a
component prefix (`C1_Wall_03`) once a tier can hold more than one region.

### 3.7 `XFORM`: rotate, translate, re-align

**Definition.** `P′ = T(P)`, with T a rotation about a pivot (usually the core centroid), a translation v, or
a change of frame (align to world grid).

**Ranges:**
- Turning Torso, 90° over 9 segments, 11.25° per boundary **[derived, assumes equal steps]**;
- Barclay-Vesey tower re-aligned to the Manhattan grid over a parallelogram base **[cited]**;
- 56 Leonard cantilevers: no numbers read.

**Preconditions:**
- **core ⊂ P_k ∩ P_{k+1}** (the stair and elevator shafts must stack);
- overhang depth ≤ structural limit. Not in any source read; a parameter;
- **wet-stack continuity** (`building_plans.md` §2.6 R2). For residential tiers, rotation must keep wet walls
  inside the intersection.

**Roof handover:**
- `P_k \ P_{k+1}` → terraces (triangles under rotation);
- **`P_{k+1} \ P_k` → SOFFIT**. This is a new face class: the underside of an overhang is neither a roof nor
  a wall. It needs its own `s@name` zone. The zone-name standard (`ab-zone-name-standard`) has no `Soffit`
  for massing yet, though the roof report uses soffit at eaves.

**Classification:** preserved within the tier. Relative to the tier below, every edge is new. Modules are
preserved.

### 3.8 `SPLIT`, `MERGE`, `BRIDGE`: Boolean structure

**Definitions:**
- `SPLIT(P, cuts, gap g)` → several components;
- `MERGE(A, B)` = union (Seagram slab ∪ bustle ∪ wings);
- `BRIDGE(c₁, c₂, floors [a,b], width)` = union with a connecting rectangle **only on floors a..b**.

**Ranges:** Petronas bridge on floors 41–42 **[cited-2]**. Seagram's union of three blocks with three
different heights **[cited]**.

**Preconditions:**
- `SPLIT` components each satisfy the plate-depth rule;
- a bridge spans less than a structural limit (parameter);
- after `MERGE`, coincident walls are **party walls** and are deleted, not rendered.

**Roof handover:** a bridge has a roof and a soffit. Split towers each get a `CROWN`.

**Classification:** `MERGE` deletes the shared walls and their corners. `SPLIT` creates cut walls of length =
cut depth.

### 3.9 `CROWN`: the terminal tier

**Definition.** The last footprint hands over to the roof operators of `roof_typology_and_math.md` §4.1.
Short terminal `OFFSET`/`CORNER` tiers (≤ ~5 floors, the Deco steps) are **classified as crown**, not
shaft, so the top-floor treatment applies to them.

| Crown | Roof operator | Precedent |
|---|---|---|
| Flat + cornice | `TRIM` (cornice), `SKELETON w=0` | Wainwright, Guaranty, Flatiron (NRHP) |
| Pyramid | `SKELETON` all-w, high pitch | Woolworth: "surmounted by a pyramid 105 ft. high" (LP-1273 quoting the original publication) |
| Mansard / comble | `SKELETON` banded `wall ; slope(45°)` or arc | Paris 1859/1884/1902 |
| Mast / spire / clock tower | `INSERT` (exempt from height: NYC 1916 §9(g); LA decorative towers) | ESB 158 ft mast; Chrysler spire; Eastern Columbia clock |
| Penthouse | `INSERT` + its own `SKELETON` | Flatiron 1905; Equitable two-storey penthouses + "temple" |
| Screen wall / mechanical band | `OFFSET(0)` tier with `floor_type=mechanical`, walls extended above roof | Daily News "walls rise to hide the service shafts"; Lever, Seagram mechanical floors |
| Terraced radial arches | **not a skeleton**: a revolved/terraced profile. `INSERT` from a catalog | Chrysler |

### 3.10 Composition: the schemes of §2 as operator sequences

| Scheme | Program | Example |
|---|---|---|
| Single extrusion (today's tools) | `LOT ; CROWN` | most of the library |
| Tripartite block | `LOT ; CARVE(U) at f2 ; CROWN(TRIM)` + floor types | Wainwright, Guaranty |
| Triangular / flatiron | `LOT ; CORNER(round) ; CROWN` (POLY) | Flatiron |
| Street wall + penthouse | `LOT ; OFFSET(street, 10/15) ; CROWN` | NYC contextual, Haussmann |
| Courtyard walk-up | `LOT ; OFFSET(street,20) ; CARVE(U)` | Chicago courtyard |
| H block | `LOT ; CARVE(edge) ; CARVE(opposite edge) ; CROWN(INSERT penthouses)` | Equitable |
| Wedding cake | `LOT ; [OFFSET(street, n bays)]ⁿ ; PLACE(tower) ; CROWN` | Barclay-Vesey, ESB, Chrysler |
| Envelope-generated | `FERRISS(lot, streets, m, grid, …)` → the above | any 1916-era block |
| Slab | `LOT(2 fl) ; PLACE(slab) ; OFFSET(per-edge, elevator-driven)` | 30 Rock, Daily News |
| Podium + slab | `LOT ; CARVE(O) ; PLACE(slab)` | Lever |
| Tower in plaza with bustle | `PLACE ∪ PLACE ∪ PLACE ; CELLS(drop) ; CELLS(drop)` | Seagram |
| Taper | `TAPER(r)` + floor-type ranges | Hancock |
| Bundled tube | `GRID ; CELLS(drop)ⁿ` | Willis |
| Twist | `[XFORM(rotate θ)]ⁿ` | Turning Torso |
| Stacked / cantilevered | `[XFORM(translate v), cantilever]ⁿ` | 56 Leonard |
| Twin + bridge | `SPLIT ; BRIDGE(a..b)` | Petronas |
| Terraced housing | `[OFFSET(one edge, unit depth)]ⁿ` | ziggurat housing |
| Volume block + lantern | `LOT (cap 264) ; PLACE(≤25 %, ≤1/6 vol)` | Chicago 1923 |
| Capped block + exempt tower | `LOT (cap 150) ; CROWN(INSERT tower)` | LA pre-1957 |

**Nine operators cover all twenty rows.** `OFFSET`, `CARVE`, `CORNER` and `CELLS` collapse into one on a
GRID (cell drop); they keep separate names because artists think in those words.

### 3.11 What is NOT expressible as a tier stack

1. **3D aggregations**: Habitat 67 (354 boxes; §2.12). Interlocking horizontal slabs that cross each other at
   different heights belong here too. → A separate `MODULE_PACK` tool.
2. **Non-vertical walls other than a constant batter**: curved or warped facades, inclined buildings,
   buildings that lean. `TAPER` handles only planar batters.
3. **Non-horizontal floors**: ramps, split levels and sloped slabs (the OMA section; `building_plans.md`
   §5.2). A tier is a set of horizontal floors by definition.
4. **Two floor-to-floor heights side by side in one tier**: the Daily News's "ten southernmost bays have
   smaller floor heights" (LP-1049) **[cited]**, and Barclay-Vesey's mezzanines above the 1st, 17th and 31st
   **[cited]**. Fixable cheaply: allow `floor_to_floor` per *component* rather than per tier, and model the
   two bay groups as two components that `MERGE` with a non-aligned floor grid. The facade tools would then
   need to match spandrels at the seam.
5. **Ornamental crowns that are not footprints**: Chrysler's radial arches, Gothic tourelles (Woolworth). →
   `INSERT` from a catalog. That is the honest answer, since these are designed objects.
6. **Overhangs that are not tiers**: oriels (Flatiron's "eight stories high" oriel rows), balconies and bay
   windows are facade-module business, not massing.

---

## 4. Vertical rhythm

### 4.1 Floor-to-floor heights by era and use

Measured or stated values only. Where a number is an average over a whole building it says so, because
averages hide double-height lobbies and plant floors.

| Use / era | Value | Mark | Source |
|---|---|---|---|
| Paris immeuble, upper storeys (1882 example) | **2.92 m** (9.58 ft) | [cited] | Richard-Bazire 2018, 197 bd St-Germain |
| Paris upper storeys, range and minimum | ~3 m down to **2.60 m** min | [cited, as her summary of Hautecœur] | Richard-Bazire 2018 |
| Paris ground + entresol (to 20 m cornice, 5 étages carrés) | **5.40 m** combined | [derived] | check D8 |
| NYC office slab, 1952 | **12 ft** (3.66 m) | [cited-2] | WP Lever House |
| Office towers 1925–1974, average = top-floor height ÷ (top floor − 1) | Chrysler **11.83**, ESB **12.12**, Tribune 12.30, Seagram 12.57, Willis **12.65** ft (3.61–3.86 m) | [derived] | check D8, from CTBUH/WP heights |
| Mixed office/residential taper, average | Hancock **10.65 ft** (3.25 m) | [derived] | check D8 |
| Contemporary residential, average | 56 Leonard **13.49 ft** (4.11 m) | [derived] | check D8 |
| Modern office, prestige / speculative / refurb | 4.0–4.2 / 3.6–4.0 / 3.5–3.9 m | [cited there] | `building_plans.md` §2.7 (SteelConstruction.info) |
| CTBUH height-calculator office storey | 3.9 m + one mechanical floor per 20 | [snippet] | CTBUH calculator via third-party copy |
| LA pre-1957 cap, implied average | **11.5 ft** (150 ft / 13 storeys) | [derived] | WP cap; check B8 |
| 1916 NYC base storey (Barclay-Vesey: 150 ft / 10 floors) | **15 ft** incl. a mezzanine above the 1st | [derived] | LP-1745; check D4 |
| NYC "qualifying ground floor" (residential Quality Housing) | 2nd floor ≥ **13 ft** above curb → +5 ft base height | [trade] | architecture-firm blog; official ZR 26-50 not read |

**Ground floor.** The corpus has no measured ground-floor heights, only qualitative ones:
- Sullivan's ground floor needs "ample spacing, ample light";
- Equitable's base has a "triple-height colonnade";
- Chrysler's entrances "rise for a height of three stories in proscenium fashion";
- ESB's entrances are three storeys high.

**[cited]**, all of them. The **number of storeys the base reads as** is well sourced (§4.2). The height of a
retail storey is not. A generator should expose `ground_ftf` as a parameter with the NYC 13 ft threshold as
the default **[trade]** until a primary figure is read.

**Mechanical floors.** Positions are well sourced:
- Barclay-Vesey 17th, at the tier break, "a basement for the tower section";
- Lever 22–24, three of 24 storeys = 12.5 % **[derived]**;
- Seagram's "tall mechanical story" at the top;
- Sullivan's cellar and attic.

So mechanical floors sit at **tier breaks and at the top**, never mid-tier in this corpus. The schema puts them
in the floor-type list (§7) so they can land anywhere.

**Two heights in one tier.** Daily News: "The ten southernmost bays on this side have smaller floor heights"
**[cited]**. This is a known limitation (§3.11 item 4).

### 4.2 Base : shaft : capital, measured

Counted in **storeys**, from the sources' own descriptions **[cited]**. Fractions **[derived]** (check D9).

| Building | Base : shaft : capital | Fractions | Basis |
|---|---|---|---|
| Wainwright 1891 | 2 : 7 : 1 | 0.20 : 0.70 : 0.10 | NRHP materials (sandstone / brick piers / frieze) |
| Guaranty 1896 | 1 : 11 : 1 | 0.08 : 0.85 : 0.08 | NRHP "double windows for eleven stories" |
| Flatiron 1902 | 5 : 12 : 4 | 0.24 : 0.57 : 0.19 | NRHP explicit |
| Equitable 1915 | 6 : 25 : 7 | 0.16 : 0.66 : 0.18 | LP-1935 ornament bands at 7th and 31st; arcade 32–35; cornices 37–38 |
| Empire State 1931 | 5 : 75 : 6 | 0.06 : 0.87 : 0.07 | LP-2000 "five-story base"; 81–85 executive + 86 observatory |

**Finding: the base and capital are fixed storey counts (1–6), not proportions.** As the building gets taller
the shaft absorbs all the growth: base fraction runs 0.20 → 0.06 from 10 to 86 storeys. Sullivan predicted
this: the base exists because the *program* changes there.

→ The tools' ground/mid/top model should take **base_floors** and **top_floors** as integers (catalog
defaults 1–2 and 1 for the Chicago-school type; 4–6 and 2–7 for the Beaux-Arts and Deco types). The shaft
should be "everything else". **Do not** expose a base *ratio*.

### 4.3 Where setbacks fall

As a fraction of the top floor **[derived]** (check D10):

| Building | Setback floors / top floor |
|---|---|
| Empire State | 0.06 0.24 0.29 0.35 0.84 0.94 0.99 |
| Chrysler (LPC floors) | 0.05 0.21 0.31 0.35 0.40 0.77 |
| Barclay-Vesey | 0.31 0.53 |
| American Radiator (WP floors) | 0.17 0.52 0.74 0.96 1.00 |
| Woolworth | 0.55 0.82 0.91 |
| Willis | 0.46 0.61 0.83 |
| Daily News (S face) | 0.19 0.36 0.75 0.92 |

- **First setback:** median 0.19, range 0.05–0.55. The extremes are the 1916 towers with a 4–5 storey base
  (ESB, Chrysler) and the pre-1916 Woolworth, which rose 30 storeys before its tower.
- **The setbacks cluster in two bands**: a lower band at 0.05–0.40 (the zoning "wedding cake", which follows
  the envelope) and an upper band at 0.75–1.0 (the crown).
- The long gap between the bands, 0.40–0.75, is the **tower shaft**: ESB has none between 30 and 72, Chrysler
  none between 31 and 59.

So a generator that places setbacks uniformly is wrong. The right prior is **"envelope steps low, crown steps
high, nothing in between"**. The structural reason is the §9(d) tower rule: once the plate is ≤ 25 % of the
lot, the law stops asking for setbacks, and only elevator drop-offs and the crown remain.

### 4.4 Does a setback remove whole facade bays?

**This is the question that matters most for the tools.** Here is every statement in the corpus that
describes a setback in facade units.

| Building | What the source says | Unit removed | Mark |
|---|---|---|---|
| Empire State | E/W faces "nine bays wide … seven … six … five"; N/S "fifteen … eleven … nine" | whole bays | LP-2000 [cited] |
| Daily News | "one major setback, two bays deep"; "outer two bays on either end are inset one bay"; "a ten-bay setback"; "one-bay deep setbacks at the seventh and thirteenth floors, and a two-bay deep setback at the 27th" | whole bays | LP-1049 [cited] |
| 30 Rockefeller Plaza | "recessed above the second-story level from two to five bays"; "a one-bay deep setback"; "a two-bay wide portion, recessed two bays deep"; "an outer three-bay wide portion, recessed five bays deep" | whole bays | LP-1446 [cited] |
| Woolworth | 30th–45th "three bays … the side bays contain two windows, while the center bay contains three"; 46th–53rd "the side bays only contain one window" | whole **windows**, bay count kept | LP-1273 / WP [cited / cited-2] |
| Equitable | the H-court = "The seventh bay, containing five window openings above the sixth story, is created by the link between the wings" | one whole bay | LP-1935 [cited] |
| Willis | tubes terminate | whole 75 ft cells | WP [cited-2] |
| Seagram | wings and bustle drop | whole blocks on the 27′-9″ grid | LP-1664 [cited] |
| Daily News spandrels | "Wherever the building is set back, these panels have miniature setbacks within them" | — (STYLE) | LP-1049 [cited] |

**Finding 1: yes. Every setback described in facade units is a whole number of bays or windows.** There is no
counter-example in the corpus.

**Finding 2: but the bays are not equal, so "whole bays" does not mean "whole multiples of one width".**
The evidence:
- **Woolworth**: one window comes off each side, yet the plan shrinks **7.5 ft per side** against an average
  window module of **12.0 ft** below the setback and 13.8 ft above **[derived; check D2]**. The windows and
  piers that remain are not the ones that left.
- **Empire State**: the short faces go **9 → 7 → 6 → 5**. A symmetric whole-bay removal cannot change parity.
  The script flags 7 → 6 and 6 → 5 (check D1). The LPC explains it: strips are "single, paired and triple",
  and above the 30th the face is "three sections of three bays each" with projecting flanks. A "bay" is a
  composite unit.
- **Empire State, again**: the often-quoted "60 ft deep on all sides" setback (WP citing Reynolds) gives bay
  widths of **20.3 ft** on the long face but **8.9 ft** on the short face, a ratio of 2.3 **[derived; check D1
  WARN]**. Either the 60 ft is not uniform or the bays differ by face. It cannot be both "60 ft all round" and
  "equal bays".

**Finding 3: what the piers do at the setback is STYLE, not geometry** (§2.3):
- Empire State: cap;
- Barclay-Vesey: continue as pinnacle;
- Daily News: stop abruptly, with miniature setbacks in the spandrels;
- Chrysler: ornament on the terrace.

**What the tools need, concretely:**

1. **Replace `ModuleWidth` (a maximum width) with a per-edge module *sequence***: `u_e = [u_0, …, u_n]`.
   For a regular facade it is n copies of one width, so nothing breaks. ESB's E face would be something like
   `[S, P, P, P, T, P, P, P, S]` (single / paired / triple strip widths), though I could not read the actual
   ESB sequence (§9).
2. **A setback is "remove k elements from the start and m from the end of the sequence"**, k and m integers,
   k ≠ m allowed. The plan dimension change is the *sum of the removed widths*, never `k × ModuleWidth`.
3. **The perpendicular face's sequence is what governs the setback depth.** A setback on the N face that
   removes 2 bays of the *E face's* sequence moves the N wall back by `u_E[0] + u_E[1]`. This is why the GRID
   representation (§3.0) uses `(u[], v[])`, the two face sequences, as its axes.
4. **The corner bay is special.** Wainwright's corner piers are "three times the width of those between the
   windows" (NRHP) **[cited]**. After a setback, the new corner needs a corner pier, so the bay next to the new
   corner changes type even though no bay was removed from it. The corner-classification layer
   (`footprint_plan.md` Layer 3) runs **per tier**, and the sequence carries a `corner_pier` element at both
   ends that is re-inserted after every removal.

---

## 5. Measured precedents (A3)

The full tier tables are in `massing_precedents_v001.json`. Every tier has `from_floor`, `to_floor`,
`width`, `depth` (or `area_sf`, bay counts, components), `ops`, `setback_note`, `floor_to_floor`, `source`
and `confidence`. Dimensions are only filled where read; everything else is `null`. Below is the census and a
condensed view. The script's section A checks each building:
- floors contiguous;
- last tier = stated floor count;
- area non-increasing unless a growth op is declared;
- tiers fit inside the lot;
- tier heights sum to the stated height within **10 %** where per-tier floor-to-floor is known. The 10 %
  covers lobbies, plant floors and roof-datum differences that the sources do not resolve.

**Census [derived; check A]:** 28 precedents.

| Level | Count | Buildings |
|---|---|---|
| full (every tier dimensioned) | **2** | Seagram, Willis |
| partial | **18** | Equitable, Woolworth, American Radiator, Barclay-Vesey, Empire State, Daily News, 30 Rock, Lever, Hancock, Wainwright, Guaranty, Flatiron, Eastern Columbia, NYC dumbbell, Chicago courtyard (Washington Manor), Haussmann type, Turning Torso, Habitat 67 |
| floors only (setback floors, no plan dims) | **3** | Chrysler, Bullock's Wilshire, Petronas (bridge floors) |
| height only (NO tier dimensions asserted) | **5** | Tribune Tower, Carbide & Carbon, LA City Hall, London terrace type, 56 Leonard |

**Condensed tier view** (ft; `—` = not read):

| Building | Year | Ht | Tiers (floors: plan) | Key source |
|---|---|---|---|---|
| Equitable | 1915 | 545 | 1–6 full lot (168/310/152/305 quad) · 7–38 H, courts 1 bay of 7 · 39–40 penthouses | LP-1935 |
| Woolworth | 1913 | 792 | 1–30 base (U to W) · 31–45 84×86 · 46–50 69×71 · 51–53 69×61 · 54–60 pyramid 105 ft | LP-1273 |
| American Radiator | 1924 | 338 | 1–5 77×98 · 6–15 79×63 · 16–23 corner notches, setbacks 17/22/23 | WP, LP-0878 |
| Barclay-Vesey | 1927 | — | 1–10 210×250 parallelogram · 11–17 H (courts E+W) · 18–32 108×116 re-aligned | LP-1745 |
| Empire State | 1931 | 1250 | 1–5 425×200 · 6–21 15×9 bays · 22–25 11×9 · 26–30 11×7 · 31–72 9×7 · 73–81 9×6 · 82–85 9×5 · 86 obs + mast | LP-2000 |
| Chrysler | 1930 | 925 | 1–4 site · 5–16 courts E/W · 17–24 · 25–27 · 28–31 · 32–59 shaft · 60–77 crown | LP-0992 |
| Daily News | 1930 | 476 | 1–9 base · 10–33 slab, bay setbacks 1/2/10 · 34–36 corner insets + screen | LP-1049 |
| 30 Rock | 1933 | 850 | 1–2 200×535 · 3–33 103×327 sheer N/S · 34–70 elevator setbacks | LP-1446, WP |
| Seagram | 1958 | 516 | 1–5 slab+bustle+wings 39,425 sf · 6–10 slab+bustle 21,425 · 11–38 95×145 · 39 mech | LP-1664, WP |
| Lever | 1952 | 307 | 1 open · 2 200×192 O-court · 3–21 53×180 · 22–24 mech; 12 ft ftf | LP-1277, WP |
| Willis | 1974 | 1451 | 1–50 225×225 (9) · 51–66 (7) · 67–90 (5) · 91–108 150×75 (2) | WP |
| Hancock | 1970 | 1128 | 1–100 taper 265×165 → (conflict) · use bands 1–43 / 44 / 45–92 / 93–100 | WP, trade |
| Wainwright | 1891 | 135 | 1 127.5×114 · 2–10 U (court N) | NRHP, HABS, WP |
| Guaranty | 1896 | 167 | 1 116×93 · 2–13 U (well S) | NRHP |
| Flatiron | 1902 | 307 | 1–21 triangle 197.5/214.5/86 · 22 penthouse | NRHP, WP |
| Tribune | 1925 | 465 | — | CTBUH |
| Carbide & Carbon | 1929 | 503 | — | WP |
| LA City Hall | 1928 | 454 | — (exempt from 150 ft cap) | WP |
| Eastern Columbia | 1930 | 264 | 1–13 block to 150 ft cap · clock tower exempt | WP |
| Bullock's Wilshire | 1929 | 241 (tower) | 1–2 base · 3–4 graduated · 5–6 tower · 7–9 copper extension | NRHP |
| NYC dumbbell | 1879 | — | 1–6 25 wide, 3 ft side notches | WP |
| Chicago courtyard | 1922 | — | 1–3 on 100×180 lot, U to street, 20 ft front setback | NRHP, MPDF |
| Haussmann type | 1859 | 20 m cornice | RdC+entresol 5.4 m · 5 × 2.92 m · comble | Richard-Bazire, techno-science |
| London terrace | 1774 | — | — (rates by area only) | snippet |
| Turning Torso | 2005 | 623 | 9 × 5-storey segments, 90° total | WP |
| Habitat 67 | 1967 | — | not a tier stack | WP |
| Petronas | 1998 | — | bridge 41–42 | WP |
| 56 Leonard | 2017 | 821 | — | WP |

**Use as a test corpus.** The ten buildings with dimensioned tiers or bay counts are the generator's
regression set:
- full + partial-with-dims: Seagram, Willis, Lever, Woolworth, 30 Rock, Barclay-Vesey, American Radiator,
  Wainwright, Guaranty;
- plus ESB by bay count.

A generator run with each building's massing program (§6) should reproduce the tier dimensions within the
cell tolerance. Willis already does (check E1).

---

## 6. A schema for a "massing program"

### 6.1 The schema

Small on purpose. A program is what a human, a catalog row, or an AI writing from a text brief would produce.
The interpreter turns it into tiers, and each tier goes to the existing wall/module/opening mechanics.

```jsonc
{
  "schema": "ab_massing_program/0.1",
  "units": "ft",                                   // or "m"; interpreter converts
  "lot":     { "poly": [[x,y],...], "streets": [ {"edge": 0, "width": 100}, ... ] },
  "typology": "NYC_1916_SetbackTower",              // catalog key: rule set + defaults (TYPOLOGY axis)
  "grid":    { "u": [..bay widths..], "v": [..], "frame": {"origin":[x,y], "angle": 0} },   // optional
  "storey":  { "default_ftf": 12.0, "overrides": [ {"floors":[1,1], "ftf": 18.0} ] },
  "tiers": [                                        // ordered, contiguous
    { "floors": [1, 5],  "op": "LOT" },
    { "floors": [6, 21], "op": "OFFSET", "mask": "all", "bays": {"N":0,"S":0,"E":0,"W":0}, "ft": 60 },
    { "floors": [22,25], "op": "OFFSET", "bays": {"W":2,"E":2} },
    { "floors": [86,86], "op": "CROWN", "roof": "INSERT", "insert": "mast", "height": 158 }
  ],
  "floor_types": [                                  // INDEPENDENT of tiers (Hancock, Barclay-Vesey)
    { "floors": [1,1],  "type": "ground" },
    { "floors": [2,5],  "type": "base" },
    { "floors": [6,80], "type": "mid" },
    { "floors": [81,85],"type": "top" },
    { "floors": [86,86],"type": "crown" }
  ],
  "style":     { "setback_termination": "cap", "module_sequence": "deco_strip_SPT" },   // STYLE axis
  "variation": { "seed": 7 }                                                            // VARIATION axis
}
```

**Operator records** (one `op` per tier; a tier may carry a list `ops: [...]` applied in order):

| op | fields |
|---|---|
| `LOT` | — (footprint = lot, optionally `inset` for a front yard) |
| `OFFSET` | `mask` (`all` / `street` / edge list), `bays{side:n}` **or** `ft` / `ft{edge:d}` |
| `TAPER` | `rate_ft_per_floor` **or** `batter_deg`, optional per-edge |
| `CARVE` | `edge`, `at` (bay index), `width` (bays), `depth` (bays or ft); or `hole: {rect}` |
| `CORNER` | `vertex` (corner id or `all_convex`), `kind` (`chamfer/notch/round/project`), `a`, `b` |
| `CELLS` | `drop: [cell names or (i,j)]`, `add: [...]`, `cantilever: bool` |
| `PLACE` | `w`, `d`, `anchor_edge`, `setback`, `align` (`lot`/`grid`/deg), `max_coverage` |
| `XFORM` | `rotate_deg`, `pivot` (`core`/xy), `translate: [dx,dy]`, `cantilever: bool` |
| `SPLIT` / `MERGE` / `BRIDGE` | `cuts` / `with` / `{a: comp, b: comp, width}` |
| `CROWN` | `roof`: `SKELETON` / `INSERT` / `TRIM` / `MECH_BAND`, plus the roof report's band string (e.g. `"slope(45,to_rise=4.5m)"`). It is a tier when it has floors (ESB observatory, Lever plant); otherwise a top-level `crown` attribute (Willis antennas) so floors stay contiguous. |

**Rules the interpreter enforces** (all mechanical, so all testable):
- floors contiguous;
- area non-increasing unless `cantilever`/`BRIDGE`/`XFORM`/`project` is declared;
- core inside every tier;
- plate depth ≥ 2L + core (central core) or L + core (side core);
- court width ≥ k · h;
- coverage and volume caps from the typology catalog;
- on GRID: no diagonal pinch, convex − reflex = 4 × (loops − holes), every wall ≥ 1 module.

### 6.2 Worked example 1: Empire State Building (setback tower)

```jsonc
{ "typology": "NYC_1916_SetbackTower", "units": "ft",
  "lot": { "poly": [[0,0],[425,0],[425,200],[0,200]],          // WP/Reynolds 425 x 200 [cited-2]; Emporis 424 x 187
           "streets": [ {"edge":0,"width":60,"name":"33rd"}, {"edge":1,"width":100,"name":"Fifth"},
                        {"edge":2,"width":100,"name":"34th"} ] },   // street widths [UNVERIFIED]
  "grid": { "u": "15 bays (long faces, widths unknown)", "v": "9 bays (short faces, widths unknown)" },
  "tiers": [
    { "floors":[1,5],   "op":"LOT" },
    { "floors":[6,21],  "op":"OFFSET", "mask":"all", "ft":60 },                 // WP/Reynolds; see D1 conflict
    { "floors":[22,25], "op":"OFFSET", "bays":{"W_end_of_long_faces":2,"E_end_of_long_faces":2} },   // 15 -> 11
    { "floors":[26,30], "op":"OFFSET", "bays":{"N":1,"S":1} },                  // short faces 9 -> 7
    { "floors":[31,72], "op":"OFFSET", "bays":{"W":1,"E":1} },                  // long faces 11 -> 9
    { "floors":[73,81], "op":"OFFSET", "bays":{"short_face_one_side":1} },      // 7 -> 6 (asymmetric / composite)
    { "floors":[82,85], "op":"OFFSET", "bays":{"short_face_other_side":1} },    // 6 -> 5
    { "floors":[86,86], "op":"CROWN", "roof":"INSERT", "insert":"mooring_mast", "height":158 }
  ],
  "floor_types": [ {"floors":[1,1],"type":"ground"}, {"floors":[2,5],"type":"base"},
                   {"floors":[6,80],"type":"mid"}, {"floors":[81,85],"type":"top"},
                   {"floors":[86,86],"type":"crown"} ],
  "storey": { "default_ftf": 12.12 },                                         // [derived] average, check D8
  "style": { "setback_termination":"cap", "module_sequence":"single_paired_triple_strips" } }
```

Run: `massing_check_v001.py` section E3 executes tiers 6–72 on a bay grid and reproduces 15×9 → 11×9 → 11×7
→ 9×7. Every wall is whole bays and every tier has 4 convex / 0 reflex corners. Tiers 73–85 **cannot** be
produced symmetrically (parity), and the program has to say which side loses the bay. ⚠ The LPC text implies
the flanks set back while the centre rises. That is really a `CARVE`/`CELLS` of the flank cells, not an
`OFFSET` of the whole face, and plan drawings would settle it (§9).

### 6.3 Worked example 2: Lever House (podium + slab)

```jsonc
{ "typology": "NYC_1916_TowerCoverage25", "units": "ft",
  "lot": { "poly": "L-shaped: 200 on Park, 192 on 54th, 155 on 53rd (WP)",
           "approx_rect": [200, 192] },
  "tiers": [
    { "floors":[1,1],   "op":"LOT", "pilotis": true, "enclosed_fraction": 0.30 },    // LP-1277
    { "floors":[2,2],   "op":"LOT", "ops":[ {"op":"CARVE","hole":"central courtyard (dims not read)"} ] },
    { "floors":[3,21],  "op":"PLACE", "w":180, "d":53, "anchor_edge":"54th", "setback":40,
                        "align":"lot", "max_coverage":0.25 },                         // LP-1277 + WP
    { "floors":[22,24], "op":"CROWN", "roof":"MECH_BAND" }                           // 3 mechanical floors
  ],
  "floor_types": [ {"floors":[1,1],"type":"ground"}, {"floors":[2,2],"type":"podium"},
                   {"floors":[3,21],"type":"mid"}, {"floors":[22,24],"type":"mechanical"} ],
  "storey": { "default_ftf": 12.0 } }                                                // WP
```

Checks (E2, D7):
- the slab fits the lot with the 40 ft setback;
- coverage is 0.248, which is "25 percent" in LP-1277;
- 24 × 12 = 288 ft against the stated 307 ft, a **6.2 %** difference, inside the 10 % tolerance. The
  difference is consistent with a taller ground floor and parapet. That last part is **[UNVERIFIED]**.

### 6.4 Worked example 3: Willis Tower (bundled tube)

```jsonc
{ "typology": "BundledTube", "units": "ft",
  "grid": { "u": [75,75,75], "v": [75,75,75],
            "names": {"SW":[0,0],"S":[1,0],"SE":[2,0],"W":[0,1],"C":[1,1],"E":[2,1],"NW":[0,2],"N":[1,2],"NE":[2,2]} },
  "tiers": [
    { "floors":[1,50],   "op":"CELLS", "add":"all" },
    { "floors":[51,66],  "op":"CELLS", "drop":["NW","SE"] },
    { "floors":[67,90],  "op":"CELLS", "drop":["NE","SW"] },
    { "floors":[91,108], "op":"CELLS", "drop":["N","E","S"] }
  ],
  "crown": { "roof":"INSERT", "insert":"antennas" },    // a crown with no floors of its own is an attribute, not a tier
  "floor_types": [ {"floors":[1,108],"type":"mid"} ] }   // use bands not read
```

Run: section E1 reproduces every tier's bbox and cell count against the JSON tier table (all PASS) and
classifies each tier's corners and walls (table in §2.8).

---

## 7. Implementation plan

### 7.1 The smallest vocabulary

**Nine operators** (§3), two footprint representations (GRID default, POLY fallback), one interpreter.
`OFFSET`, `CARVE`, `CORNER` and `CELLS` are one operation on a GRID (remove cells). They keep separate names
as **presets** of that operation because those are the words artists and the precedents use.

This is the fourth time the project has found the same shape:
- metal sections from a few parameters;
- mouldings from ten elements;
- roofs from four operators;
- massing from nine operators on a bay grid.

**And the massing operators reuse two roof operators outright.**
- `TAPER` and the zoning `ENVELOPE` *are* `SKELETON` with steep weights (§1.2, §3.2).
- `CROWN` *is* the roof report's operator set.

The only genuinely new geometry is the GRID boundary trace (about 40 lines in the script) and `PLACE`.

### 7.2 Where it sits among the existing tools

```
  Lot / footprint  ──►  MassingProgram (catalog row or authored JSON)
                         │  interpreter: GRID cells or POLY offset per tier
                         ▼
                    Tier stack  ──►  per tier: classify (Wall_NN / Corner_NN, convex/reflex, angle)
                         │                │
                         │                └─►  existing wall-module / opening mechanics,
                         │                     fed a MODULE SEQUENCE per edge (not ModuleWidth)
                         ├─►  terraces (P_k \ P_k+1)      ──►  roof SKELETON w=0 + TRIM ; RooftopProcessor
                         ├─►  soffits  (P_k+1 \ P_k)      ──►  new zone "Soffit"
                         ├─►  court floors                ──►  flat roof / INSERT skylight
                         └─►  crown                       ──►  roof SKELETON / INSERT / TRIM
  Ground outside the footprint (plazas)                    ──►  SidewalkProcessor
```

It slots between `BuildingFootprintGenerator` (whose Layer-2 classification it reuses per tier) and the wall
tools (`DowntownBuilding`, `SkyscraperGenerator`). **`SkyscraperGenerator` already consumes the footprint
HDA, so it is the natural first consumer**, for the same reason it validates the footprint rewrite first
(`footprint_plan.md` Phase 5).

### 7.3 Catalog vs parameter

| Item | Catalog (CSV row, real spec) | Parameter (artist) |
|---|---|---|
| Zoning rule set (NYC 1916 m-districts, NYC 1961 FAR/plaza/coverage, Chicago 1923 volume, LA 150 ft + exempt tower, Paris 1859/84/1902, NYC contextual, SF bulk) | ✅ `config/catalogs/massing_rules.csv`, a sibling of the roof report's §4.8 zoning catalog | — |
| Precedent programs (the 10 dimensioned buildings) | ✅ `massing_precedents_v001.json` → catalog rows | — |
| Lease depth L, court factor k, coverage caps | ✅ defaults per typology (25–28 ft; k from 1916 districts) | ✅ override |
| Bay sequence per face | ✅ named sequences (`chicago_window`, `deco_SPT`, `seagram_27_9`) | ✅ edit |
| Setback depths / which bays drop | ✅ from precedent | ✅ the main artist control |
| Storey heights | ✅ era/use defaults (§4.1) | ✅ |
| Base / top storey counts | ✅ typology defaults (§4.2) | ✅ |
| Setback termination, crown ornament | ✅ STYLE presets | ✅ |
| Weathering, re-clad tiers, rooftop additions | — | ✅ VARIATION layer |

### 7.4 The three axes, applied

- **TYPOLOGY** (drives dimensions): the rule set, the operator program, lease depth, coverage, storey
  heights, base/top storey counts, bay **sequence lengths**. *Changing typology changes the tier table.*
- **STYLE** (articulation only): setback termination (cap / continue / stop / miniature), crown ornament
  catalog, pier proportions *within* a bay's fixed width, materials.
  **The test: swapping Deco for Gothic on the ESB program must leave every tier's bbox and bay count
  identical.** This is directly checkable, since it is the tier table diffed before and after.
- **VARIATION** (condition): later infill of light courts (the Guaranty's light court was proposed for
  infill, WP **[cited-2]**), rooftop additions such as the Flatiron 1905 penthouse, re-clad tiers, mechanical
  clutter on terraces. **Several real "variations" are themselves massing operations applied later.** So the
  VARIATION layer can append operators, as long as it never edits the TYPOLOGY ones.

⚠ One subtlety worth recording: **the 1916-vs-contextual choice is typology, not style**. It changes
dimensions everywhere. This repeats the roof report's `NYC_SkyExposurePlane` vs `NYC_Contextual` split.

### 7.5 The mechanical verification test

Measured, not inspected. This extends `footprint_plan.md` §5 and the roof report's §4.6 to every tier.

1. **Parity against the corpus.** For each of the 10 dimensioned precedents, run its program and diff the
   tier table (floors, bbox, cell count / area) against `massing_precedents_v001.json`. Tolerance: exact on
   GRID cell counts; ±1 % on bbox; ±10 % on total height (stated reason in §5).
2. **Per-tier topology invariants:**
   - convex − reflex = 4 × (outer loops − holes);
   - no diagonal pinch;
   - N walls = N corners per loop;
   - `Corner_i` sits between `Wall_i` and `Wall_i+1`;
   - group names match `^(C\d+_)?(Wall|Corner)_[0-9]{2}$`.
3. **Module invariant:** every wall length is an exact sum of whole elements of its edge's module sequence
   (GRID), or the remainder is assigned to exactly one `corner_closer` (POLY).
4. **Monotonicity:** area non-increasing unless a growth op is declared; every tier's core region is inside
   the tier.
5. **Rule containment:** where a zoning typology is set, every tier at height z lies inside `ENVELOPE(z)`,
   and coverage/volume/height caps hold. These are the same constructions as check B.
6. **Hand-over completeness:** area(terraces) + area(top-tier roof) + area(court floors) = area(tier-0
   footprint) + area(cantilever soffits) − area(bridges). Every horizontal square foot of the building's plan
   projection is owned by exactly one roof, terrace or soffit. This is an Euler-style conservation check, and
   it catches every hand-over bug at once.
7. **Style invariance:** change the STYLE preset and re-run 1–6. The tier tables must be byte-identical.

`massing_check_v001.py` already implements 1 (for Willis), 2 (outer loops), 3 (GRID) and 4, plus the
envelope arithmetic of 5. Items 6 and 7 need geometry from Houdini.

### 7.6 Suggested order of work

1. **Street wall + penthouse** (`LOT ; OFFSET(street) ; CROWN`). It is the commonest building in any city
   and needs only one new op. Test against NYC contextual and Haussmann.
2. **GRID representation + module sequences** in the wall tools. This is the enabling change and is
   valuable even for single-tier buildings.
3. `CARVE` (U/H/O): Wainwright, Guaranty, Equitable, Chicago courtyards.
4. `PLACE` + coverage: Lever, 30 Rock, Seagram.
5. `CELLS`: Willis. This is free once 2 exists.
6. The Ferriss pipeline (`ENVELOPE_1916` → quantise → prune) as a **solver that writes programs**, not as
   an operator. It reuses `SKELETON`/`polyexpand2d` from the roof work.
7. POLY path (`TAPER`, `XFORM`, acute `OFFSET`) last, with corner closers.

---

## 8. What this approach cannot do

1. **Make 3D aggregations.** Habitat 67 and interlocking-slab buildings have per-floor footprints, but no
   tier coherence. They need a module-packing tool.
2. **Make walls that are not vertical or planar-battered.** Curved, warped, leaning, or "sculpted" towers are
   outside the vertical-wall contract of the existing facade tools, and outside `TAPER`.
3. **Represent non-horizontal floors**: ramps, split levels, sloped slabs.
4. **Represent two floor heights side by side** in one tier, without the per-component `ftf` extension
   (Daily News, Barclay-Vesey mezzanines).
5. **Decide setback depths from the elevator plan by itself.** The rule "setback = ½ core shrinkage at
   constant L" is sourced (ESB, 30 Rock), but core shrinkage needs a lift-traffic model
   (`building_plans.md` §2.3) that does not exist yet. Until then, setback depths are authored or catalogued.
6. **Generate the bay sequences.** The tools still need a module sequence per face. The corpus proves they are
   not uniform, but I could read none of them in full (ESB, Woolworth, Seagram). They are catalog data, not
   derivable.
7. **Guarantee whole modules on non-orthogonal plans.** On POLY footprints the remainders are real; corner
   closers absorb them. That is honest, but it is a visible compromise at acute corners.
8. **Make ornamental crowns.** Chrysler's arches and Woolworth's tourelles are `INSERT` catalog objects, not
   generated.
9. **Reproduce history.** Real towers were altered: the Flatiron penthouse added in 1905, Daily News and
   American Radiator annexes, infilled light courts. A program describes one state. Additions are VARIATION
   operations.
10. **Stand in for a structural check.** Cantilever, bridge and taper limits are parameters, not
    engineering.

---

## 9. Could not verify, and conflicts

### 9.1 Not read (blocked or not found)

| Item | Status | Effect |
|---|---|---|
| Chicago Landmarks designation reports (Tribune Tower, Carbide & Carbon) | chicago.gov PDF endpoints returned **403** to both fetchers | those two are height-only |
| SF Planning Code §270 / Table 270 | amlegal returned **403**; values seen in a snippet only | bulk caps marked **[snippet]** |
| Chicago 1923 §20 (5th volume district) | OCR garbled ("254"); diagram says 280 ft side-line | **[UNVERIFIED]** |
| Paris decrees 1859, 1884, 1902 (original texts) | not found; secondary site + one article read | 1884 arc radius unknown |
| London Building Act 1774 rates | snippet only; sources disagree on value bands | not used in any derivation |
| NYC 1879 / 1901 tenement-law coverage (65 % / 70 %) | snippet only | not used |
| Current ZR 91-23 plaza bonus; ZR 26-50 "qualifying ground floor" 13 ft | snippet / trade only | marked as such |
| CTBUH height calculator (3.9 m office) | third-party copy 503 | **[snippet]** |
| Plan dimensions per tier for ESB, Chrysler, Daily News, 30 Rock above the 33rd, Barclay-Vesey 11–17, Equitable court depth, Wainwright/Guaranty court dims | not in any document read | `null` in JSON |
| ESB, Woolworth, Seagram facade bay **sequences** (widths) | not read | §4.4 item 1 is a requirement without data |
| Street widths for the ESB and Ferriss examples | assumed 60 / 100 ft | marked **[UNVERIFIED assumption]** |
| Hancock batter | trade vs snippet conflict | no cited batter |

### 9.2 Conflicts the script surfaces (the 7 WARNs) and others found in reading

| Conflict | Values | Resolution in this report |
|---|---|---|
| ESB floor count vs tiers | 102 (incl. mast "equivalent" storeys) vs 86 real floors | tier table ends at 86; mast is `CROWN(INSERT)` |
| ESB "60 ft on all sides" vs bay counts | implied 20.3 vs 8.9 ft bays (ratio 2.3) | 60 ft kept as **[cited-2]** but flagged; not used to derive widths |
| ESB bay parity 7 → 6 → 5 | symmetric removal impossible | evidence that bays are composite (LPC) |
| ESB lot | 425 × 200 (WP/Reynolds) vs 424 × 187 (Emporis) | both recorded |
| ESB E/W 9 → 7 transition | "seven bays wide to the 72nd" vs N/S paragraph | reading at 25/26 chosen (§2.6) |
| Flatiron sides | WP 197.5 / 214.5 / 86 (consistent right triangle) vs NRHP 85 / 200 / 300 (**fails triangle inequality**) | WP used |
| Chrysler setback floors | LPC 16, 24, 27, 31, 59 vs WP 16, 18, 23, 28, 31, 60 | LPC in JSON, WP in note |
| American Radiator first setback | WP 4th floor vs LPC "rises up fifteen stories before it begins a series of setbacks" | both in JSON |
| Woolworth floors | LPC 60 vs WP 55 (53 top occupiable) | LPC; WP noted |
| Woolworth top tier | LPC 69 × 61 vs WP "octagonal plan above" the 50th | both recorded |
| 30 Rock floors | LPC 70 vs WP 66 | LPC |
| Lever floors | LPC 24 (incl. 3 mechanical) vs WP 21 | LPC |
| Lever base | LPC: ground + 2nd-floor slab; WP: "three-story base" | LPC |
| Seagram slab vs bays | 95 × 145 (WP) vs 27′-9″ bays → 3.4 × 5.2 bays | unresolved; needs drawings |
| Seagram coverage | LPC "fifty-two percent of the entire site" vs WP component areas (0.23 slab; 0.66 all blocks) | unresolved |
| Daily News frontage | LPC 125 ft on 42nd vs WP 90 ft | both recorded |
| Guaranty height | 167 / 164 / 152 ft | WP 167 used |
| Guaranty base | NRHP reads as 1 storey vs common "two-storey base" | NRHP |
| Eastern Columbia storeys | WP 13 vs NRHP district nomination 14 | WP; tier table ends at 13 + exempt tower (WARN 14 vs 13 is the tower) |
| Bullock's Wilshire | "five-story building" with a "six-story tower" + 3-storey extension; tower 241 ft from secondary sources only | tiers 1–9 recorded; WARN 9 vs 5 is intended |
| Tribune Tower floors | CTBUH 34 vs WP 36 | CTBUH |
| LA height-limit dates | 1904 / 1905 / 1911 origin; 1957 / 1958 repeal | ranges stated |
| Hancock top plate | 105 × 65 ft (trade) vs 18,000 sf (snippet) | both recorded; no batter derived |
| Turning Torso segments | 9 × 5 = 45 vs 54 floors | flagged |
| Willis cell areas | stated areas exceed n × 75² by 2.6–6.8 % | attributed (unverified) to the wall zone |
| Ferriss stage numbering | Ferriss's captions vs LP-1745's paraphrase | §1.4 |

### 9.3 Fabrication guard

I recorded no verbatim quotation that I did not read. The 1916 text was transcribed from rendered page images
because the OCR layer is unusable. Two cases are deliberately **not** quoted:
- the widely repeated description of the 1916 tower rule as "25 % of the ground-floor area". It is a
  secondary paraphrase, and the primary text says "25 per cent. of the area of the lot" **and** adds the 75 ft
  test;
- any 1923 Chicago §20 wording, where the OCR is unusable.

---

## 10. To request through USC

Grouped by what each would fix. None of these is paraphrased anywhere above.

**Tier 1: plan dimensions (turns "partial" rows into "full")**
1. Carol Willis, *Building the Empire State* (Norton / Skyscraper Museum, 1998). ESB floor plans per tier,
   bay widths, the elevator diagram that drives the setbacks.
2. Carol Willis, *Form Follows Finance: Skyscrapers and Skylines in New York and Chicago* (Princeton
   Architectural Press, 1995). The single best source on how zoning, lease depth and economics produced tier
   stacks in both cities. Several WP footnotes here point to it (pp. 90–96).
3. Jerold S. Kayden & Municipal Art Society, *Privately Owned Public Space: The New York City Experience*
   (Wiley, 2000). 1961 plaza-bonus history and the 30 Rock base/tower dimensions (WP cites pp. 8–12).
4. Original publication plates: *Architectural Forum* 109 (July 1958) "Seagram's Bronze Tower";
   *Architectural Record* 123 (June 1958) Drexler on Seagram. Typical floor plans with bay dimensions.
   Cited in LP-1664.
5. Ralph Walker, "The Barclay-Vesey Telephone Building", *The American Architect* 130 (5 Nov 1926). Plans
   for the H-tier (floors 11–17). Cited in LP-1745.
6. HABS/HAER measured drawings, if any exist, for the Guaranty and Wainwright buildings (court dimensions).
   The HABS MO-1140 data pages I read contain no plan dimensions.

**Tier 2: zoning primary texts**

7. Chicago Commission on Historical and Architectural Landmarks, designation reports for **Tribune Tower**
   (1989; amended 2018) and **Carbide & Carbon Building** (1996). The PDFs are 403 to automated fetching.
8. A clean scan or transcription of the **Chicago Zoning Ordinance 1923**, §20 (5th volume district).
9. Paris: the texts of the **décret du 27 juillet 1859**, **décret du 23 juillet 1884** and **décret du
   13 août 1902**, or François Loyer, *Paris XIXe siècle: l'immeuble et la rue* (Hazan, 1987), which the one
   article I read relies on.
10. **London Building Act 1774** (14 Geo. 3 c. 78), the schedule of rates.
11. **NYC Tenement House Act 1901** text, and Richard Plunz, *A History of Housing in New York City*
    (Columbia UP, 1990), for dumbbell dimensions and coverage.
12. Harvey Wiley Corbett, "Zoning and the Envelope of the Building", *Pencil Points* 4 (April 1923). The
    first publication of the four stages (cited in LP-1745 note 13).

**Tier 3: current code, for the contextual typology**

13. San Francisco Planning Code §270 and Table 270 (current), and §272 (S / S-2 tower bulk).
14. NYC ZR §12-10 "qualifying ground floor" and §26-50; ZR §91-23 (current plaza bonus).

**Free, worth reading next, no request needed:** the remaining LPC reports on 1916-era setback towers
(e.g. 40 Wall St, Chanin, the Fuller Building LP-1460, already downloaded). These are the cheapest way to add
bay-counted tiers to the corpus.

---

## 11. Sources fetched and read (2026-11-30)

**Primary [cited]**
- NYC Board of Estimate, *Building Zone Resolution* (1916): https://www.nyc.gov/assets/planning/download/pdf/about/city-planning-history/1916_zoning_resolution.pdf (§§8, 9, 11–14 read from page images)
- NYC DCP, *Zoning Handbook* (1961): https://www.nyc.gov/assets/planning/download/pdf/about/city-planning-history/zoning_handbook_1961.pdf (pp. 18, 21)
- *Chicago Zoning Ordinance* (1923): https://archive.org/details/ChicagoZoningCode1923
- H. Ferriss, *The Metropolis of Tomorrow* (1929): https://archive.org/details/mettomo00ferr
- L. H. Sullivan, "The Tall Office Building Artistically Considered" (1896): https://archive.org/details/tallofficebuildi00sull
- NYC LPC designation reports:
  - LP-2000 Empire State: https://s-media.nyc.gov/agencies/lpc/lp/2000.pdf
  - LP-0992 Chrysler: https://s-media.nyc.gov/agencies/lpc/lp/0992.pdf
  - LP-1273 Woolworth: https://s-media.nyc.gov/agencies/lpc/lp/1273.pdf
  - LP-1935 Equitable: https://s-media.nyc.gov/agencies/lpc/lp/1935.pdf
  - LP-1745 Barclay-Vesey: https://s-media.nyc.gov/agencies/lpc/lp/1745.pdf
  - LP-1049 Daily News: https://s-media.nyc.gov/agencies/lpc/lp/1049.pdf
  - LP-1664 Seagram: https://s-media.nyc.gov/agencies/lpc/lp/1664.pdf
  - LP-1277 Lever House: https://s-media.nyc.gov/agencies/lpc/lp/1277.pdf
  - LP-1446 Rockefeller Center: https://s-media.nyc.gov/agencies/lpc/lp/1446.pdf
  - LP-0878 American Radiator: https://s-media.nyc.gov/agencies/lpc/lp/0878.pdf
- NRHP / NHL nominations:
  - Wainwright: https://npgallery.nps.gov/NRHP/GetAsset/NHLS/68000054_text
  - Guaranty: https://npgallery.nps.gov/GetAsset/60eb559a-ea6b-4b6f-b356-ce74c4678874
  - Flatiron: https://npgallery.nps.gov/NRHP/GetAsset/NHLS/79001603_text
  - Bullock's Wilshire: https://npgallery.nps.gov/NRHP/GetAsset/NRHP/78000685_text
  - Broadway Theater & Commercial District: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000484.pdf
- HABS MO-1140 data pages (Wainwright): https://tile.loc.gov/storage-services/master/pnp/habshaer/mo/mo0200/mo0297/data/mo0297data.pdf
- Chicago courtyard apartments, MPDF: https://dnrhistoric.illinois.gov/content/dam/soi/en/web/dnrhistoric/documents/Chicago%20Courtyard%20Apartments%20Multiple%20Property%20Document%20Form.pdf
- Washington Manor nomination: https://dnrhistoric.illinois.gov/content/dam/soi/en/web/dnrhistoric/documents/Chicago%20-%20Washington%20Mannor%20Apartments%20(5113-5123%20W%20Washington%20Blvd).pdf
- A. Richard-Bazire, "Les immeubles", *LHA* 36 (2018): https://journals.openedition.org/lha/1036

**Secondary [cited-2]**
- CTBUH Skyscraper Center:
  - Empire State: https://www.skyscrapercenter.com/building/empire-state-building/261
  - Willis: https://www.skyscrapercenter.com/building/willis-tower/169
  - Tribune: https://www.skyscrapercenter.com/building/tribune-tower/9017
- SOM, 875 North Michigan Avenue: https://www.som.com/projects/875-north-michigan-avenue/
- English Wikipedia, wikitext via the MediaWiki API: Empire State Building, Chrysler Building, 30 Rockefeller
  Plaza, Woolworth Building, Equitable Building (Manhattan), American Radiator Building, Barclay–Vesey
  Building, Daily News Building, Seagram Building, Lever House, Willis Tower, 875 North Michigan Avenue,
  Wainwright Building, Prudential (Guaranty) Building, Flatiron Building, Tribune Tower, Carbide & Carbon
  Building, Los Angeles City Hall, Eastern Columbia Building, Bullocks Wilshire, Old Law Tenement, Turning
  Torso, Habitat 67, Petronas Towers, 56 Leonard Street
- techno-science.net, "Règlements d'urbanisme de Paris": https://www.techno-science.net/fr/definitions/reglements-d-urbanisme-de-paris

**Snippet / trade only:** SF Planning Code Table 270 (amlegal, 403); CTBUH height calculator (third-party
copy); skyscraperpage (Hancock plates); London 1774 rates; tenement coverage percentages; ZR 91-23 and the
"qualifying ground floor" (fontanarchitecture.com).

**Project files built on:** `U:/AB_Standardization/research/roof_typology_and_math.md` (§0, Summary, §3,
§4), `U:/AB_Standardization/research/building_plans.md` (§2.2–2.4, §2.6, §2.7),
`U:/AB_Standardization/research/footprint_plan.md` (Layers 2–3, §6b naming).
