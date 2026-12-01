# Adversarial review — core_typology_and_houses_v001 (+ JSON, check script)

Reviewer run 2026-11-30. Files under review were not edited. Evidence script: `core_typology_review_v001.py`
(stdlib; run `python -I core_typology_review_v001.py`; mutated copies go to a temp directory). Every source quoted
below was downloaded and read in full text on 2026-11-30 unless marked otherwise.

## Verdict: SOUND WITH CORRECTIONS

The **house data (Layer 3) is good**: every architect dimension I checked against its primary source is
there, word for word (D, E, F, G, H below). The **type layer's two headline conclusions should not be built on as
written**, and the check script and completeness census claim more than they deliver. Corrections, in order of
consequence:

1. **Distribution centre (claim B).** Change the rule to `depth = k × speed bay + n × column bay`, with k = 2
   for cross-dock and k = 1 for rear-load. Two rear-load buildings on a spec sheet the author read fail the
   2 × 60 rule. Withdraw "that is AssetBash's J1 + J2 … needs no new mechanics": with one `ModuleWidth` per
   building (grammar v003 J, structural limit 1), 3 of the 5 buildings come out with the wrong bays on the end walls.
2. **"The same everywhere" (claim A).** Demote it from the Summary's first sentence to an untested hypothesis.
   Every example on the "holds" side is American. The one non-US distribution centre I checked differs in frame,
   span, clear height and dock arrangement. On the "fails" side, the US and English houses converge (area and
   frontage within about 10 %), so only Japan diverges, and there the comparison is with apartments.
3. **Check script.** Replace "can fail on every check" with what it actually covers. It caught 7 of 26
   corruptions. The house layer is effectively unchecked: the Eames bay, CSH 16 module, Jacobs grid and the Schindler slab can
   all be changed in the house records with exit 0.
4. **Census.** Report dimensional completeness separately: types 31 / 165 = 18.8 % (11.5 % from measured
   buildings), not "40 %". Houses: 24 / 48 = 50 % of the dimensional slots, not "72 %".
5. **Axes of uniqueness (claim K).** An Eichler *tract* house scores on at least 4 of the 7 axes from its own
   National Register text, so the axes separate modern from traditional, not designed from builder. Do not
   compute "uniqueness = distance from the type record" from them.
6. **Jordan's thesis about the 1950s Japanese house.** Say plainly that it is **untested**. Remove "the house is
   where 'the same everywhere' is false" from the Summary, or qualify it as "the Japanese *public apartment*".
7. **Small provenance fixes.** The slab is "7 in (3 of 3)" but Coastal states 8 in. The "Key Logistics Bldg 100"
   is Building 300 on the sheet. The Parker Morris "conflict" is resolved by Park's own storage row. The Eames
   7'-4" bay is not stated by any source to come from a part. The Lovell Beach module check is circular.

---

## 1. The check script and the census

### 1.1 Run as shipped — NOT A PROBLEM
`python -I core_typology_check_v001.py` exits 0. Its output is byte-identical to the document's §S.3 from the
"1. VALIDATION" line to "ALL CHECKS PASSED (0 failures)".

### 1.2 Mutation test — CONFIRMED: 7 of 26 caught (script part 1)

| # | corruption | result |
|---|---|---|
| 01 | Eames bay 7'-4" → 7'-5" in the **house record** (grid + overall) | MISSED |
| 02 | swap CSH 16 and CSH 18 overall dimensions | MISSED |
| 03 | swap two DCs' clear heights (40 ↔ 36) | MISSED |
| 04 | UK floor_area unit m2 → sqft, value unchanged | MISSED |
| 05 | cross-cultural Parker Morris 71.5 m² → 71.5 sq ft | MISSED |
| 06 | Coastal depth 620 ft entered as 189 (metres) | caught |
| 07 | mark a read source (Vertex) unread | MISSED |
| 08 | mark Tsukuba (sole source of 51C areas) unread | caught |
| 09 | mark Port Blakely (unread) read | caught |
| 10 | relabel the Wikipedia source as a read nomination | MISSED |
| 11 | min > max | caught |
| 12–13 | delete a cited source | caught (both) |
| 14 | Eames floor area 2,500 → 25,000 sq ft | MISSED |
| 15 | Jacobs grid 2×4 → 3×5 ft | MISSED |
| 16 | `snippet` record with its sources list emptied | MISSED (`known` is empty, so the rule never runs) |
| 17 | `finding` status by typing `n_examples: 8` (no new data) | MISSED (n is never checked against anything) |
| 18 | Coastal speed bay 60 → 85 (620 = 170 + 9 × 50) | MISSED |
| 19 | Key 972 × 360 column depth 60 → 40 (240 = 6 × 40) | MISSED |
| 20–21 | Lovell Beach length; Schindler slab 3'-9" → 3'-8" (house records) | MISSED |
| 22 | bowstring R/L 1.0 → 1.2 with its "expected" values updated | MISSED: the derived check stores its own input and its own answer |
| 23 | an all-null dimension shell added to an empty slot | MISSED, and the census rises to 97/240 |
| 24 | house slot filled with the string "not stated" | MISSED, and the census rises to 117/160 (73 %) |
| 25 | CSH 16 grid 4'-0" → 3'-6" (house record) | MISSED |
| 26 | control, the author's kind: the Eames `module_checks` literal 7'-5" | caught |

**Why it matters.** §S.2 says the author "changed the Eames bay to 7'-5"" and the script failed. It fails only
if the copy of 7'-4" inside `module_checks` is changed (#26). The house record that a tool would actually read
(`houses[].grid.module`) is printed but never checked (#01, #15, #25). The script's docstring claims "There is no
check that cannot fail". That is literally true and beside the point: the gap is coverage, not vacuity. Apart
from provenance flags, nothing in the 16 house records is validated. If Jordan builds presets from the JSON, a
typo in a house record will pass.

### 1.3 Census — CONFIRMED (script part 2)
- "Types 96 / 240 = 40 %" is 31 dimension slots plus 65 list slots. The list slots are `period`, `regions`,
  `governing_constraints`, `invariants` and `free_parameters`; 65 of 75 are filled because almost every record
  states a period and a region. **Dimensional completeness is 31 / 165 = 18.8 %.** Only 19 / 165 = 11.5 % hold a value from a
  measured building (status observation, n ≥ 1).
- Five of the 31 "filled" dimension slots hold a different quantity: DC `wall_module` = panel **thickness**;
  dingbat `storey_or_clear_height` = a storey **count**; big-box `floor_area` = a whole power **centre**; UK
  storey height = a c.1880 byelaw value on a 1918–61 type; Japanese `wall_module` = the national ken, not a measured
  module.
- Two list slots count as filled although every item in them is `UNVERIFIED` (auto shop
  `governing_constraints`; Japan `invariants`).
- "Houses 116 / 160 = 72 %" counts `sources` as one of the ten slots, which is filled in 16 / 16 records by
  construction. It also counts interpretive `keeps` / `breaks` lists as data. **The dimensional slots (grid,
  overall_dimensions, floor_area) are 24 / 48 = 50 %.** Two of those 24 are not the house: VDL's "overall" is
  the lot, and Jacobs's is the living room.

A reader will take "40 % filled" to mean 40 % of the numbers. It is 19 %.

---

## 2. Claim B — the distribution-centre rule

**The claim** (Summary; §1.6): "All five buildings whose spec sheets I read reproduce *exactly* from two rules
… `depth = 2 × 60 ft speed bay + n × column bay` … That is AssetBash's J1 + J2: fixed corner pieces plus equal
modules"; §1.6 "this is the easiest type in the study and it needs no new mechanics."

**Arithmetic for the five — NOT A PROBLEM.** All five reproduce, and the 60-ft speed bay is in every source:
- Coastal: "COLUMN SPACING 56' wide x 50' deep (60' dock bays-each side)"
  (https://www.coastaltradecenter.com/uploads/1/4/9/3/149335235/ctc_brochure_final.pdf).
- Key Logistics: the 946-ft building prints its bay string "41' 54' … 54' 41'" (16 × 54 + 2 × 41 = 946) and a
  depth of 60' + 8 × 50' + 60'.
- Double Branch Bldg A: "Column Spacing: 56' (w) x 50' (d) … Speed Bay: 60' … Load Type: Cross-Dock".
- GA North: "Speed bay depth: 60' bays at dock walls … Dock configuration: Cross-dock".

**Why the fit is not evidence — CONFIRMED.** The sheets print the grid the developer drew the building on.
Recovering n from W, D and the printed grid is reading the drawing back, not testing a rule. By chance alone, a depth
that is a round 10 ft fits `120 + n × 50` one time in five. What the fit cannot show is that the rule
belongs to the *type*. The author picked only cross-docks, and the same sources contradict the rule:

| building (same sheets the author read) | W × D | grid | loading | 2 × speed rule | 1 × speed rule |
|---|---|---|---|---|---|
| Double Branch Bldg D | 780 × 160 | 52 × 50, speed 60 | **rear-load** | n = 0.8 **FAIL** | n = 2 ok |
| Double Branch Bldg B | 780 × 260 | (garbled; 52 × 50 as D) | **rear-load** | n = 2.8 **FAIL** | n = 4 ok |
| Double Branch Bldg E | 2,480 × 620 | 56 × 50 | cross-dock | depth ok | width 2,480 / 56 = 44.29 **FAIL** without an unprinted end bay |
| Coastal Bldg 5 | 1,008 × 470 | 56 × 50 | cross-dock | ok | — |

Double Branch flyer: "Building Dimensions: 780' (w) x 160' (d) · Column Spacing: 52' (w) x 50' (d) · Speed Bay:
60' · Clear Height: 32' · Rear-Load" (https://pascoedc.com/images/uploads/Flyer_Double_Branch_Pasco_EDC.pdf).
The same flyer also undercuts the "clear 36–40 ft" range: Building D is 32 ft.

**"Matches the tools' mechanics" is an analogy, not a correspondence — CONFIRMED on the grammar's own text.**
Grammar v003 J2: "equal modules no wider than the width (module width is a maximum)". Structural limit 1: "One
module width per building … the same on every side". A DC needs the column *width* (54–56 ft) on the dock walls
and the column *depth* (50–60 ft) between 60-ft speed bays on the end walls. One `ModuleWidth` = column width, with
the speed bays as fixed end pieces, gives:

    Coastal  end wall 500 ft -> 9 x 55.56 ft   (source 10 x 50)  WRONG
    Key 360  end wall 240 ft -> 5 x 48.00 ft   (source  4 x 60)  WRONG
    GA North end wall 500 ft -> 9 x 55.56 ft   (source 10 x 50)  WRONG
    Key 520 and Double Branch A: ok

A DC preset therefore needs per-axis module width and per-axis end-piece width. That is a change to J1/J2, not
"no new mechanics". It is the same limitation the grammar already lists as limit 1.

**Consequence.** A DC preset built as written mis-bays 3 of 5 of the author's own buildings, and mis-sizes every
rear-load building by 60 ft of depth.

## 3. Claim A — "the same everywhere"

**The claim** (Summary, first sentence; §1.0): it "HOLDS where a material or a vehicle sets the size
(bowstring, distribution centre, Quonset, the structural core of the big box)" and "FAILS where a national or
city rule sets it".

**Measured examples behind each type** (from the JSON and text):

| type | independent measured buildings | non-US examples |
|---|---|---|
| bowstring | 1 (Port Blakely, snippet) | 0 |
| auto repair | 1 (snippet) | 0 |
| US tract house | 2 footprints (one of them the "prefab standard", not a house) + 2 snippet areas | — |
| 51C / 2DK | 0 buildings; 2 standard plans | n/a |
| UK council semi | 0 buildings; standards only | n/a |
| distribution centre | 5, all Class-A cross-docks in the US Southeast | 0 (Toronto clear heights only) |
| big box | 0 boxes (centre-level GLA bands) | 0 |
| Quonset | 0 (catalogue sizes, snippet) | 0 |
| dingbat, bungalow court | 0 (context-statement ranges) | — |

**CONFIRMED: the "holds" half was never tested across countries.** No type on the "holds" side has a single
non-US building, so "the dimension is the same in any country" has no data under it. The hedge "in any country that uses the same truss, trailer or
rib" makes it unfalsifiable: any difference can be blamed on a different trailer.

**Counter-example, "holds" side — CONFIRMED.** G-Park Basingstoke (GLP, UK) is "a steel portal-framed
structure; a construction solution used for the vast majority of distribution centre projects in the UK … three
32m-wide spans, while the perimeter columns are spaced at 8.25m centres … hit-and-miss configuration (16.5m-wide
spacings) … clear height to underside of haunch of 15m … 19 dock levellers, which are located along one elevation"
(SteelConstruction.info case study, https://www.SteelConstruction.info/images/b/bb/G-Park_Basingstoke.pdf). Against
the US type: steel portal versus tilt-up; 105-ft spans versus a 50 × 56 ft grid; 49 ft clear versus 36–40; one dock
elevation versus cross-dock; a 27-ft facade bay. The trailer differs too (EU 13.6 m semi-trailer versus the US
53 ft; my knowledge, not sourced here). The type the document calls its cleanest "same everywhere" result differs
by country in every governing number.

**Counter-example, "fails" side — CONFIRMED from the document's own numbers.** US and English houses are set by
different rules (FHA practice versus Tudor Walters / Parker Morris) yet converge. Areas: US 62–98 m², UK 71.5–98 m²
(Levittown Cape Cod 69.7 m² against the Parker Morris 4-person semi at 71.5 m²). Width: Levittown house 25 ft
against Tudor Walters' average frontage of 22'-6". The document notices and calls it "a coincidence of household
size, not a shared rule" (§1.5). That is exactly the mechanism by which different rules produce "the same
everywhere". The split into "holds" and "fails" therefore restates how the types were chosen (US physical types
versus a Japanese apartment), not a finding.

**Quietly dropped risk.** The opening hedges ("Ranges from fewer than about eight buildings are observations, not
findings") are gone by the Summary: "The thesis holds for the governing dimension and fails for the envelope",
and the DC result "vindicates the existing tool mechanics". Both are stated as findings, from n ≤ 5 in one region.

**Consequence.** A region parameter set that treats DC, Quonset or bowstring dimensions as invariant will be
wrong outside the US. The tool would carry a false invariance.

## 4. Claim 6 — Jordan's actual thesis (the 1955 Japanese *house*)

**UNTESTED — CONFIRMED by the document itself.** §1.4: "I found no measured plans" for the detached house. The
JSON record `jp_bunka_jutaku_detached` is 1 / 16 (only `regions`). §6: "the comparison … is with *apartments*". Yet
the Summary table's "what the entry faces → the stair hall … **the sun**" compares a tract house's front door with
a walk-up flat's door onto a stair hall. That says nothing about whether a detached Japanese house's genkan faces its
street. The Summary headline "The house is where 'the same everywhere' is false" rests on an apartment.

What I could reach in the time: Masuzawa's 1952 minimum house at about 9 tsubo footprint / 15 tsubo floor
(search summary only). That makes a detached middle-income Japanese house of the period about 30 m² of footprint
and two storeys, against the US 62–98 m² single storey. This hints that area would still diverge, but entry
orientation is unknown. I could not reach Government Housing Loan Corporation standard plans. **Verdict: neither
supported nor refuted. The document should say so in the Summary.**

## 5. Claim K — the seven axes of uniqueness

**Scored on a builder tract house — CONFIRMED that the axes do not separate designed from builder.** The San
José Housing Tracts of Joseph Eichler MPD (draft; Eichler built about 11,000 houses), quoting the Greenmeadow
National Register nomination
(https://demo2.parks.ca.gov/pages/1067/files/CA_Santa%20Clara_San%20Jose%20Housing%20Tracts%20of%20Joseph%20Eichler%20MPD_DRAFT.pdf),
§E pp. 10–11:
"exposed post-and-beam construction … they present clean and simple elevations, with limited or no windows, to
the street … A flat front entry door is usually placed well back from the street, beyond the trademark entrance
atrium … The rear of the homes feature floor-to-ceiling glass and a sliding-glass door that together, in most cases,
span the width of the building"; later models have "indoor atriums under tall and/or pitched roofs".

| axis | Eichler tract (MPD text) | Koenig CSH 22 (reasoned, not sourced here) |
|---|---|---|
| 1 declared module | **yes**: exposed post-and-beam | yes |
| 2 module from a part | not stated | partly (steel deck) |
| 3 section variance | **yes** in gallery models (tall atrium roof) | no (one flat roof) |
| 4 street opaque / garden glazed | **yes, the strongest case in the study** | yes |
| 5 outdoor room inside the figure | **yes**: atrium | yes: the L around the pool |
| 6 entry displaced | **yes**: "well back … beyond the atrium" | yes |
| 7 rule-driven infill | weak | weak |

A builder tract house scores on 4 to 5 of the 7 axes, as many as Ellwood or Schindler in §3.6. The axes measure
*modernist versus traditional*, not *designed versus builder*. The builder baseline in §3.6 is the minimal-traditional house, which is a
selection effect. The Jacobs nomination even says Wright first drew Jacobs I "exactly the width of their 60 foot
wide lot", which is the tract lot.

**Axes not independent — PLAUSIBLE.** Axis 2 implies axis 1 (a part-derived module is a declared module). Axis 7
presupposes axis 1 (a regular frame). Axes 4 and 6 co-occur whenever the street face is closed. The seven reduce to
roughly three or four factors.

**"Module from a part … the strongest regularity" — CONFIRMED weak on the document's own evidence.**
- VDL: the module from a casement is stated (NR: "The framing adheres to the 3'-3" module, which had been used in
  VDL I to accommodate standard 3'-0" steel casement windows").
- Lovell: the sum does not close (+0.625 in). The document says so itself.
- Eames: the NHL says only "bay modules measuring 7'4" wide" and that components came from catalogs. **No source
  says 7'-4" derives from a part.**
- Kings Road: the slab is site-cast, not a stock part.
- Ennis: the textile block was made for the house (PLAUSIBLE that it is not a stock part).
- CSH 18: the 8-ft deck span is a capacity the A&A text cites, not the origin of the module.

So **one clean case**. `ModuleWidth = window + mullion` is a reasonable tool feature, but it is not supported as
a regularity.

## 6. Claim C — bowstring rise

**Arithmetic — NOT A PROBLEM.** With R = L: rise = L − √(L² − L²/4) = L(1 − √3/2) = 0.13397 L. The tangent at
the heel satisfies sin θ = (L/2)/R = 0.5, so θ = 30°. Recomputed in script part 5. Sensitivity: R = 1.2 L gives
0.109 L and 24.6°; R = 0.75 L gives 0.191 L and 41.8°.

**Premise — holds with a caveat (CONFIRMED scope).** WWS 2021 (Gilham & Matthias,
https://westernwoodstructures.com/wp-content/uploads/2021/12/An-Update-on-Bowstring-Truss-Issues-.pdf, p. 1): "The
top chord is usually made with a radius of curvature equal to the span of the truss. This radius provides for the
most economical design and results in a 30-degree spring angle at the truss heel." The quotation is verbatim. The
earlier WWS 2009 paper
(https://westernwoodstructures.com/wp-content/uploads/2022/01/Bowstring_Trusses-Fail-to-Meet-Current-Code-Requirements.pdf)
scopes the same statement: "In **both configurations** [the TECO and Tim trusses of Timber Structures, Inc.], the most
economical truss was obtained by using a top chord radius equal to the truss span." I found no independent
(non-WWS) source, and the TECO manual was not reached. **Correction:** mark rise = 0.134 L as attested for TECO and
Tim trusses (mid-1940s on), not for McKeown (1924) or Summerbell trusses or the c.1900–1930 stock. Two small
points: the document names "Gilham & Matthias" in §1.1 but "Gilham and McKee" in §9, and those are two different papers.
The §1.1 rise table lists 60 ft, which the script does not print (8.04 ft is correct).

## 7. Primary-source checks, claims D–J

| claim | source read (2026-11-30) | passage | verdict |
|---|---|---|---|
| D Eames 7'-4" × 20', 17 ft; 8 / 5 / court of 4 | Eames NHL, https://npgallery.nps.gov/GetAsset/69014eb9-9eb2-491a-910e-a3e9d3414a58 | "composed of 20' x 7' 4" bays that rise to a height of 17 feet … The residence consists of eight bays and the studio is five bays wide. The open court … is the equivalent of four bays in width." | **agree** |
| E CSH 16 4-ft module, 28 × 56 | CSH 16 NR (parks.ca.gov URL in doc) | "The dimensions of the house are 28 feet by 56 feet based on a four-foot modular rectangle"; "1750-square feet" | **agree** |
| E CSH 18 8-ft frame, 32 × 72 | A&A Feb 1956, https://usmodernist.org/AA/AA-1956-02.pdf | "Basically, the plan is a rectangle 32'x72' … The 8-foot modular structural steel tube frame … Holorib … will span 8 feet, beam to beam" | **agree** (1956 project, as the doc says) |
| E "module or mid-module"; Lomax | A&A June 1958, https://usmodernist.org/AA/AA-1958-06.pdf | "Jerrold E. Lomax, Associate"; "Since room partitions occur on module or mid-module"; "16-foot 'bents'" | **agree** |
| E Ellwood statement | A&A Feb 1956 | "with one floor plan in a 100-unit tract no two streetside facades need be the same" | **agree**, verbatim |
| F Kings Road 45 + 3 = 48 in | HABS CA-1939 data, tile.loc.gov ca0254 | "they are 45" wide. The 3" space between the slabs (4' module followed) is filled either with narrow slits of glass or is filled with cement"; "There is no bay system … does follow a four foot module" | **agree** |
| F Lovell Beach 5 frames, 58'-8" × 27'-8" | HABS CA-1986 data, ca0448 | "five equal concrete frames"; "Overall dimensions: 58'-8" x 27'-8""; bedrooms "in each of the four bays along the west front" | **agree**; the 4 × 14'-8" bay is an assumption, and its module check is circular (14'-8" was computed as 58'-8"/4, then checked against 58'-8") |
| G Jacobs 2 × 4 ft, 7'-3" / 9'-4" / 11'-7" | Jacobs NHL, https://npgallery.nps.gov/GetAsset/fcbea39e-a8a5-4015-8db5-939f6ac007e0 | "troweled with straight lines producing a module of 2 feet by 4 feet"; "7 feet 3 inches-bedrooms … 9 feet 4 inches-living room … 11 feet 7 inches-kitchen and bathroom" | **agree** |
| G 1'-1" unit is Hanna's | Hanna NR, https://npgallery.nps.gov/GetAsset/dbd5074d-1c45-4087-8807-650d55197510 | "the basic module is one foot, one inch. Each redwood board and recessed batten observes this spacing" | **agree**; the Jacobs NHL text does not state 1'-1" (searched) |
| G 16-in block | HABS Ennis, ca0227 | "The block units are 16" square and [4"] thick"; "16" wide casements" | **agree** |
| H VDL 3'-3" | VDL NR, https://npgallery.nps.gov/GetAsset/dd656e37-b3c6-4365-b547-3b972f61e2f0 | "The framing adheres to the 3'-3" module, which had been used in VDL I to accommodate standard 3'-0" steel casement windows" | **agree** |
| H Lovell 5'-1½" and the conflict | HABS CA-1936 ca0236; Lovell NR | "The bay module is 5'-1-1/2" based on a 4" width of column and 4'-10-1/8" width of standard triple steel casement"; NR "sash 3' 5" wide (the module for the house)" | **agree**: the conflict is reported faithfully |

### Claim I — Japan
- **12-tsubo cap: cited faithfully; I could not verify it independently (holds with a caveat).** Tsukuba
  dissertation, ch. 1: 「国は1946年5月から1950年10月のあいだ「臨時建築制限令」いわゆる坪数制限令を発し、戸当たりの建設面積に12坪までという制限を課した」
  (https://tsukuba.repo.nii.ac.jp/record/55117/files/DA09534.pdf). Two searches for the order's text and its figure (12
  versus 15 tsubo; the 1946 order versus the 1947 rules) returned no primary text. The value rests on one secondary
  statement, and that should be marked. Note also that the cap ended in October 1950. The 1955 JHC 2DK at 13 tsubo
  (「公営住宅の12坪より1坪大きい13坪で考えられた」) post-dates it, so "legal cap" explains 51C but not 2DK.
- **51C 11.8 tsubo, 51A / 51B 15.8 / 13.7, 1947–48 13.3, 2DK 13**: all present in the dissertation's figure
  captions (「51C (11.8 )」「51B (13.7 )」「51A (15.8 )」「1947,48 (13.3 )」). **Agree.**
- **Rule set (12 tsubo, two bedrooms, 4.5–6 jo, all matted)**: 「①面積は12坪である … ②2寝室がある … ③寝室は4.5～6畳程度である … ④寝室は全て畳敷である」. **Agree.**
- **Ken**: JAANUS (https://projects.mcah.columbia.edu/jaanus/record/ken): "In Toyotomi Hideyoshi's … time … one ken
  was equal to 6.5 shaku … around 1650, the length of one ken was reduced to 6.0 shaku, 181.8 cm, in order to increase
  taxes". **Agree**; the quotation is verbatim. 6 × 10/33 m = 1.8182 m.
- **Mats**: shaku↔mm within 3 mm (script). The danchi-ma page (akiyajapan) gives "Danchima … 1.70 m by 0.85 m".
  The [snippet] mark is honest; the page is a vendor page.

### Claim J — England
- Park (https://levittbernstein.co.uk/site/assets/files/2682/one_hundred_years_of_space_standards.pdf): "855 square
  feet (79.4m2) for a nonparlour house · 1,055 square feet (98m2) for a parlour house"; "(back to back) spacing of 70
  feet (21m) and a density of 12 dwellings per acre … A Tudor Walters house had an average frontage of 22 feet 6
  inches (6.86m)". Parker Morris table: "2 storey house (semi/end terrace) 71.5 81.8 92.0" (4p, 5p, 6p). **Agree.**
  "71.5–92" is the 4- to 6-person semi **net of storage**.
- **The "conflict" with Wikipedia is not a conflict — CONFIRMED.** Park's same table has a storage row for houses:
  2.8 / 3.5 / 4.1 / 4.6 / 4.6 / 4.6 m². Park net + storage = 32.5 / 48.1 / 60.8 / 71.4 / 79.8 / 88.2. The Wikipedia
  figures the document quotes are 32.5 / 48.3 / 60.9 / 71.5 / 79.9 / 88.2. All agree within 0.2 m² (script part 6).
  §1.5 says "I could not check the report". The answer was on the page the author read. With storage, the
  Parker Morris 4-person semi is 76.1 m².

## 8. Random sample of 15 dimension records (seed 20261130 over 75 numeric records)

| # | record | source checked | result |
|---|---|---|---|
| 1 | danchi mat 850 × 1700 [snippet] | akiyajapan | pass |
| 2 | US lot frontage 50–60 | NCHRP 723 "average lot size of 50 to 55 ft wide by 100 to 120 ft deep"; American Heritage "standard sixty-by-one-hundred-foot plots" | pass |
| 3 | dingbat 2–3 storeys | SurveyLA MF "two, or occasionally three, stories … between four and sixteen units" | pass (but a count in a height slot) |
| 4 | bungalow court 6–10 units | SurveyLA MF "between six and ten units" | pass |
| 5 | strip centre < 30,000 sq ft, n = 68,936 | ICSC table | pass |
| 6 | 51C / 2DK 11.8–13 tsubo | Tsukuba | pass |
| 7 | DC width 946–1,960 | sheets | pass |
| 8 | main-street lot 25 ft | LPC LP-2492 "traditional 25 by 100 New York City lot" | pass (tenement source used for main street; flagged by the author) |
| 9 | bowstring span 30–120 | Vertex "between 50 and 100 feet"; WWS "spans up to 120 feet"; CCPIA snippet | pass |
| 10 | dock door 9 ft | all four sheets "(9' X 10')" | pass |
| 11 | 51C bedrooms 4.5–6 jo | Tsukuba | pass |
| 12 | **DC slab 7 in, n = 3 ("3 of 3 that state it")** | Coastal: "THICKNESS 8" - 4,000 psi"; Key, GA North, Double Branch 7" | **FAIL**: 4 sheets state it, 3 say 7 in and 1 says 8 in; the JSON lists 2 sources for n = 3 and omits Double Branch |
| 13 | Lovell Beach 58'-8" × 27'-8" | HABS | pass |
| 14 | Lovell Health 78'-9" × 42'-0", 15 × 8 bays, 130' × 42' | HABS | pass |
| 15 | bulkhead 18–42 in | LPC "between 18 inches and 30 inches in height, including a curb"; DC HPO "between 18" and 24" high"; Tulare snippet | pass |

**14 / 15 pass.** No figure I sampled is a Wikipedia value marked as cited from a primary report. The only
Wikipedia source (`wiki_parkermorris`) is marked unread and used only as a stated conflict. One label error outside
the sample: the JSON's "Key Logistics Bldg 100" (972 × 360, 349,929 sq ft) is **"BUILDING 300"** on the Key sheet
(https://www.cfdc.org/wp-content/uploads/Key-Logistics-Center-Building-200.pdf).

## 9. Quotations checked verbatim (none fabricated)
WWS radius sentence; Eames NHL bay and court sentences; Eames NHL "Charles saw the many benefits of a modular
system"; CSH MPS "does not actually reveal the structure, but conceals it behind wooden cladding"; MPS "unique among
all of the Case Study houses … purchased primarily from industrial catalogs"; MPS Walker "wood framing at
three-foot intervals, citing the inherent strength, absence of waste, construction speed, and symmetry"; MPS "a
contractor with no formal architectural training"; MPS CSH 18 "transformed beyond recognition"; A&A 1956 Ellwood
statement; A&A 1958 "module or mid-module"; SurveyLA "most important design determinant"; Jacobs "set back from the
western property line exactly 30 feet" and "rigidity made no sense even to Wright"; Hanna "one foot, one inch";
JAANUS "in order to increase taxes". **All present as quoted.** The Walker passage supports the author's flagged
suspicion that the "three-foot module" belongs to Walker, not the Eameses.

## 10. Claims A–K at a glance

| claim | status |
|---|---|
| A "same everywhere" split | **does not hold** as stated: the "holds" side is untested outside the US, with a UK DC counter-example; the "fails" side shows US ≈ UK |
| B DC two rules + tool match | **holds with a caveat** for the 5 chosen (arithmetic exact). **Does not hold** as a type rule (rear-load) or as a match to one-ModuleWidth tools (3 of 5 wrong) |
| C bowstring 0.134 L, 30° | **holds with a caveat**: maths exact; premise single-firm and scoped to TECO / Tim trusses |
| D Eames | **holds** |
| E Ellwood (16, 18, Lomax) | **holds** |
| F Schindler (Kings Rd, Lovell Beach) | **holds**; the 14'-8" bay is an assumption with a circular check |
| G Wright (Jacobs, Hanna, Ennis) | **holds** |
| H Neutra (VDL 3'-3"; Lovell conflict) | **holds** |
| I Japan (cap, 51C, ken, mats) | **holds with a caveat**: the cap is single-source and not independently verified; it does not explain the 1955 2DK |
| J England | **holds**; the "conflict" is resolved by Park's storage row |
| K seven axes; ModuleWidth from window + mullion | **does not hold** as a designed-versus-builder measure (Eichler); the "strongest regularity" has one clean case |
| Jordan's 1955 Japanese house claim | **untested** |

## 11. What I tried and could not break

- **Every Layer-3 dimension I opened** (D–H, 12 passages across 9 primary documents) is in its source as stated,
  including the conflicts the author chose to keep. Attempted to refute D by looking for other bay counts in the
  NHL: it says 8 / 5 / 4. Could not.
- **Bowstring arithmetic**: could not break it. Rise and spring angle are exact for R = L.
- **The five DC buildings as selected**: tried a speed bay other than 60 against the sources. All five sheets print
  60 ft, so I could not break the five; I broke the generalisation (§2).
- **Provenance marks**: no [cited] value I sampled rests on an unread or Wikipedia source. The [snippet] marks are
  conservative (the danchi-ma page could be read).
- **Tudor Walters and Parker Morris figures**: all agree with Park.
- **JAANUS ken and 51C areas**: agree with the sources.
- **Fabricated quotations**: none found in 16 checked.

Not checked: the CSH 17 *House & Home* text, the Hunt and Rosen AR Houses entries, the kyoma "between pillars"
JAANUS entry, the Savills Toronto table, the ICSC power-centre figures beyond the table row, and NCHRP 723's FHA
quotations.

The review's own weight: the counter-examples in §2–§5 come from documents I fetched and read, except the EU
trailer length and the CSH 22 scores, which are reasoned. The Japanese 12-tsubo question is open, not refuted.

Sources fetched for this review beyond the document's own: G-Park Basingstoke case study
(https://www.SteelConstruction.info/images/b/bb/G-Park_Basingstoke.pdf); San José Eichler MPD draft
(https://demo2.parks.ca.gov/pages/1067/files/CA_Santa%20Clara_San%20Jose%20Housing%20Tracts%20of%20Joseph%20Eichler%20MPD_DRAFT.pdf);
WWS 2009 (https://westernwoodstructures.com/wp-content/uploads/2022/01/Bowstring_Trusses-Fail-to-Meet-Current-Code-Requirements.pdf).
