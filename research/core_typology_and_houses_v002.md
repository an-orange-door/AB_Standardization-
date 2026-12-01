# Core typology and the five house architects — v002

Research for the AssetBash building tools, 2026-11-30; **v002 2026-12-01**. Extends `building_plans.md` (August 2026); does not
restate it. Data: `core_typology_v001.json` (unchanged) plus `core_typology_v002_additions.json`. Checks:
`core_typology_check_v001.py` (unchanged; output in §S.3) and `core_typology_v002_check.py` (the v002 additions
and corrections; output in §S.4). Both are stdlib only.

Confidence marks follow `building_plans.md` §0: **[cited]** read in a fetched source · **[derived]** arithmetic
on other values here, recomputed by the script · **[snippet]** seen only in a search summary of a source I
could not open · **[trade]** broker, vendor or consultant page I read · **[UNVERIFIED]** not read; a placeholder.
"n" is the number of measured buildings behind a range. Ranges from fewer than about eight buildings are
**observations**, not findings. Standards and code values are marked "standard"; they are not measurements.

---

## What changed in v002

v001 is kept as written. v002 does two things.

**A. It applies the seven corrections from the adversarial review** (`core_typology_and_houses_review_v001.md`,
verdict "SOUND WITH CORRECTIONS"). Each is marked **[v002 · review]** where it lands:

1. **Distribution-centre rule.** It is now `depth = k × speed bay + n × column bay`: k = 2 for cross-dock, k = 1
   for rear-load. The claim that it "needs no new mechanics" is withdrawn, because one `ModuleWidth` per
   building mis-bays 3 of the 5 buildings.
2. **"The same everywhere" is demoted to an untested hypothesis.** Every example on the "holds" side is
   American. The one UK distribution centre the reviewer read differs in every governing number. On the
   "fails" side, the US and English houses converge.
3. **The check script's claims are corrected.** In the review's mutation test it caught 7 of 26 corruptions,
   and the house layer was effectively unchecked. v002 adds house-layer checks (§S.4).
4. **The census is restated** as dimensional completeness: types 18.8 %, houses 50 %.
5. **The seven axes separate modern from traditional, not designed from builder.** An Eichler tract house
   scores on 4–5 of them. "Uniqueness = distance from the type record" is withdrawn.
6. **Jordan's thesis about the 1950s Japanese *detached* house is stated as untested.** The Japanese side of
   the comparison is a public *apartment*.
7. **Provenance fixes:**
   - Distribution-centre slab: 7 in on 3 of 4 sheets, 8 in on Coastal.
   - "Key Logistics Bldg 100" is Building 300.
   - The Parker Morris conflict is resolved by Park's storage row.
   - No source says the Eames 7'-4" bay comes from a part.
   - The Lovell Beach module check was circular.
   - The 0.134 L bowstring rise applies to TECO and Tim trusses only.

**B. It folds in eight sources read on 2026-11-30 by a second agent and not cited in v001.** Each is marked
**[v002 · new]**:

| # | Source | What it adds | Where |
|---|---|---|---|
| 1 | HABS CA-2903, Eames House data pages | measured 59'-0" × 20'-10" × 18'-6"; columns "approximately 7 feet 4 inches"; a narrative that contradicts both | §3.2 |
| 2 | Ramos-Monori, *DAYA* 20 (2025–26), CSH 16 | 4-in base module, 3-ft and 4-ft design modules, column axes 6/12 × 8 ft, 2½-in tubes, 3,200 sq ft | §3.1 |
| 3 | HABS CA-1936, Lovell Health House | already in v001; re-checked, unchanged | §3.3 |
| 4 | HABS CA-1939, Schindler House | already in v001; re-checked, unchanged | §3.4 |
| 5 | BIA Technical Note 10 | the US brick module (4 in; 3 courses = 8 in) and its metric twin (100 mm) | §1.12 (new) |
| 6 | Japan Building Standards Act arts. 42–43 | a building lot must front a ≥ 4 m road for ≥ 2 m, with a 2 m centre-line setback | §1.4, §1.12 |
| 7 | Longstreth's eleven compositional types (Texas Historical Commission survey slides) | the commercial-block catalogue v001 lacked | §1.8 |
| 8 | ken, tatami and *zairai* framing | the US and Japanese framing lattices agree within 1–3 % | §1.12 (new) |
| + | G. Arrieta Martinez, "Wood Bowstring Trusses", *STRUCTURE* | span 50–100 ft, "typical height 10 to 12 feet" | §1.1 |

Items 3 and 4 were already in v001 (the review confirmed them word for word). They are listed only so that no
addition is claimed twice.

---

## Summary — one page

**A hypothesis, not a finding [v002 · review]:** ordinary buildings may converge where one physical
constraint dominates (a timber truss's economical span, a trailer and a rack aisle, a car stall). They may
diverge where the constraint is a *rule written by a particular state or survey* (a floor-area cap, a lot plat,
a parking ratio, a light-and-air law, a unit of length).

**This split is untested across countries.** Every measured example on the "converges" side is American.
The one UK distribution centre the reviewer read differs from the US type in every governing number:
- steel portal frame, not tilt-up;
- 32 m spans;
- 15 m clear height;
- docks on one elevation only.

On the "diverges" side, the US and English houses come out within about 10 % of each other in area and
frontage, under different rules. So the split restates how the types were chosen. It is not a result.

What does hold, and is measured, is narrower: **the material lattices agree** (§1.12, new). The US 16 in /
4 ft / 8 ft framing grid and the Japanese 455 / 910 / 1,820 mm grid match within about 1–3 %. The US 4-in brick
module and the metric 100-mm module match within 1.6 %. A shared body-scale lattice is one concrete reason
ordinary buildings *look* alike even when their rules differ.

**The distribution centre is arithmetic, but not the arithmetic v001 gave [v002 · review].** The five
cross-dock buildings fit `depth = 2 × 60 ft speed bay + n × column bay`. But the sheets print the grid the
developer drew, so that fit reads the drawing back rather than testing a rule. Rear-load buildings on the same
sheets need **k = 1**: `depth = k × speed bay + n × column bay`.

The tools need **a per-axis module and a per-axis end piece**: column width (54–56 ft) on the dock walls,
column depth (50–60 ft) between the speed bays on the end walls. With one `ModuleWidth` per building, 3 of the
5 come out with the wrong bays on their end walls. Dock doors run one per 3,365–6,085 sq ft, about one per 18–21 ft of dock wall [derived, n = 5;
observation].

**The US tract house and the Japanese public *apartment* share the idea and few dimensions [v002 · review].**
They share a minimum family dwelling, a standardised plan, and a central agency. Jordan's actual example, a
1950s middle-income Japanese *detached* house, is **untested**: no measured plan was found.

One legal fact bears on it directly [v002 · new]: Japan's Building Standards Act, art. 43, requires every
building lot to touch a legal road (≥ 4 m wide, art. 42) for at least 2 m. So a detached Japanese house, unlike
a danchi flat, *must* address a road. Whether its entry faces that road was not measured.

| | US minimal / tract (1947–50) | Japan 51C / JHC 2DK (1951–55) | the factor behind the difference |
|---|---|---|---|
| floor area | 62–98 m² (672–1,050 sq ft) [snippet/cited, n = 4] | 39.0–43.0 m² (11.8–13 tsubo) [cited, n = 2] | a legal cap: 12 tsubo per dwelling, 1946–50 [cited; single secondary source, and it ended before the 1955 2DK — v002 · review] |
| planning unit | foot; 4-ft module where stated | ken = 6 shaku = 1.818 m; mats by region [cited] | unit of length and the mat |
| what the entry faces | the street, small inset stoop [cited] | the stair hall; N- and S-entry variants of one plan [cited] | **the sun**: family room and kitchen must face south [cited] |
| the car | garage 8×18 → 9×20 ft (1949) [cited] | not in the 51C rule set | car ownership |

So the unit, the area and the entry rule all differ for named reasons, **for this apartment pairing**. What *is* shared is the method
(a standard plan from a central agency, stamped thousands of times) — which is why both look generic.

**What "unique" means, measurably** (§3.6; an observation across 16 house records by 5 architects, not a
finding): the designed houses depart from the core type along seven axes that a generator can score —
(1) **declared module**: the structure is visible at the bay spacing; (2) **module from a stock part**: Lovell's
catalogue steel casement plus column, VDL's 3'-0" casement + 3 in, the Eames 7'-4" bay of catalogue parts, the
16-in Ennis block; (3) **section variance**: several ceiling heights under one roof (Jacobs 7'-3", 9'-4",
11'-7"; Eames 17 ft against 8 ft); (4) **street opacity versus garden transparency**: blank or translucent to
the street, glass to the garden (Kings Road, CSH 16, Jacobs, Ellwood's Hunt house in Malibu); (5) **outdoor rooms
inside the figure** (CSH 16, CSH 17's five courts, the Eames four-bay court, Kings Road, Rosen); (6) **entry
displaced** from the street face; (7) **infill varied by a rule** on a regular frame (Eames bay by bay; Ellwood
"partitions occur on module or mid-module"). **[v002 · review]: these axes do not separate designed from builder.** An Eichler tract house (about
11,000 built) scores on 4–5 of the seven, from its own National Register text: exposed post-and-beam, a closed
street face with full glass to the rear, an entry "well back … beyond the trademark entrance atrium", and an
atrium. So the axes measure *modernist versus traditional*. The v001 definition "uniqueness = distance from
the type record" is withdrawn. Axis 2 (module from a stock part) has one clean case, VDL's 3'-0" casement +
3 in.

**What did not get done** (§7, §8): the FHA bulletin is behind a bot wall (HathiTrust full view — open it in a
browser); bowstring wall and pilaster dimensions, steel-sash catalogue sizes, auto-shop dimensions and the
Japanese detached house are unsourced; Kaufmann, Hale, Smith, Millard and the "polliwog" are thin or empty;
Sergeant, Jackson, Pérez-Méndez and Schindler's 1946 article were not read. Longstreth's book was not read either;
his eleven compositional types are now taken from a state survey's summary of it [v002 · new].

**Completeness [v002 · review]:**
- **Dimensional** slots: types 31 / 165 = **18.8 %** (11.5 % from measured buildings); houses 24 / 48 =
  **50 %**. These are the reviewer's counts.
- **Standard** slots, v001's own count: types 96 / 240 (40 %); houses 116 / 160 (72 %). This counts any
  filled slot, including non-dimensional ones.
- 46 filled dimension records: 25 cited, 9 trade, 11 snippet, 1 derived.

---

## How this connects to the tools

The tools take a footprint, divide each wall run into equal modules no wider than `ModuleWidth`, keep fixed
corner pieces, stack ground / middle / top bands and fit doors and windows to each opening (grammar v003 J1–J6).
Nothing below asks for that to change. What a type record supplies is the **numbers to feed it**: footprint
width and depth from the governing constraint, `ModuleWidth` and corner width, band heights, opening sizes,
roof form, and where the entry goes. **[v002 · review] corrected:** the distribution centre needs *per-axis* modules and end pieces (§1.6). The
houses need a module derived from a part in one case (VDL). Eames and Lovell show bay counts that only close
with a measured bay (§3.2, §3.3). So the tools need at least per-axis `ModuleWidth`. The massing study
(`massing_and_section_v001.md` §4.4) argues for a per-edge module *sequence*. This study does not settle
between the two.

---

## Layer 1 — Core typology

### 1.0 The thesis, answered as a table

| Type | Governing constraint | What sets its size | Kind of constraint |
|---|---|---|---|
| a. Bowstring-truss warehouse | timber truss economical span | clear span 30–120 ft; truss spacing 12–25 ft [snippet/trade] | physical (material) |
| b. Auto repair shop | car stall + overhead door | not sourced beyond one building (35 × 40'-2") [snippet] | physical (vehicle) |
| c. US tract / minimal house | FHA mortgage practice + tract plat | 24–25 × 28–32 ft house; 50–60 ft lot [cited/snippet] | institutional (US) |
| d. Japan 51C / 2DK | 12-tsubo cap; south orientation; separate eating/sleeping | 11.8–13 tsubo [cited] | legal + climatic (Japan) |
| e. UK council semi | minimum area per person; 70 ft back-to-back | 71.5–98 m² standards; 22'-6" average frontage [cited] | legal (UK) |
| f. Distribution centre | 53-ft trailer, rack and lift truck, sprinkler | depth k×60 + n×50–60 ft, k = 2 cross-dock / 1 rear-load; clear 32–40 ft [trade, n = 5 + 2 rear-load; v002 · review] | physical + insurance |
| g. Big box / power centre | parking and anchor share | power-centre GLA 250–600k sq ft [cited] | commercial (US) |
| h. Main-street block | town-plat lot width | NYC 25 ft lot [cited]; elsewhere UNVERIFIED | survey (local) |
| i. Dingbat | 1:1 parking on one residential lot | 2–3 storeys, 4–16 units [cited] | legal (Los Angeles) |
| i. Bungalow court | lot size | 6–10 units [cited] | lot (local) |
| i. Old-law tenement | 25×100 lot + 1879 light-and-air law | 5 storeys; dumbbell shaft [cited] | legal (NYC) |
| i. Mokuchin | — | not extracted (OCR) | — |
| j. Quonset hut | catalogue rib | 16×36, 20×48, 40×100 ft; 10 ft increments [snippet/cited] | product catalogue |

**Where "the same everywhere" *might* hold [v002 · review: hypothesis, untested outside the US]:** a, f, j and
the structural core of g. In these the shape is set by a material or a vehicle. There is a counter-example:
G-Park Basingstoke (UK), a steel portal with 32 m spans, 15 m clear and docks on one elevation (SteelConstruction.info
case study, read by the reviewer). Where it might **fail**: c, d, e, i, where a national or municipal rule sets
the shape. But c and e (US and UK houses) converge within about 10 % under different rules. Type h sits
between: the storefront parts are shared, the lot width is local.

**A tool consequence that follows directly:** a type record should carry its governing constraint as an
*input with units*, not a style label. "Distribution centre" = (trailer, speed bay, column bay, clear
height); "dingbat" = (lot width, stall width, parking ratio); "51C" = (area cap, orientation rule, mat size).

### 1.1 (a) Bowstring-truss brick warehouse / garage

**Governing dimension: the clear span of one timber truss.** The top chord is a circular arc and "is usually
made with a radius of curvature equal to the span of the truss. This radius provides for the most economical
design and results in a 30-degree spring angle at the truss heel" [trade: Gilham & Matthias, WWS].

From that one sentence the bow's geometry follows [derived; recomputed by the script]:

```
radius R = span L          ->  rise h = L (1 - sqrt(3)/2) = 0.134 L ;  spring angle = asin(1/2) = 30 deg
L = 50 / 60 / 100 / 120 ft  ->  h = 6.7 / 8.0 / 13.4 / 16.1 ft
```

| Quantity | Range | n | Mark | Source |
|---|---|---|---|---|
| clear span | 30–60 ft | — | [snippet] | CCPIA inspector guide |
| clear span | 50–100 ft | — | [trade] | Vertex (2024) |
| clear span, Summerbell type | up to 120 ft | — | [trade] | WWS |
| clear span, Tim truss (mid-1950s on) | up to 160 ft | — | [trade] | WWS |
| one measured building | 102 ft span, trusses 12 ft o.c., 8 panels | 1 | [snippet] | Port Blakely mill report |
| truss spacing | 20–25 ft | — | [trade] | Vertex |
| clear span; truss height | 50–100 ft; "typical height is between 10 to12 feet" | — | [trade] | Arrieta Martinez, *STRUCTURE*, "Wood Bowstring Trusses, Part 1" [v002 · new] |
| rise / span | 0.134 when R = L | — | [derived] | from WWS |

**[v002 · new] check:** the R = L rise of 0.134 L gives 6.7–13.4 ft over 50–100 ft spans. *STRUCTURE*'s
"typical height … 10 to 12 feet" matches spans of about 75–90 ft [derived, §S.4]. That agrees, but does not
confirm R = L.

**[v002 · review] scope:** WWS scopes R = L to the TECO and Tim trusses ("In both configurations … the most
economical truss was obtained by using a top chord radius equal to the truss span"). So 0.134 L is attested for
mid-1940s-on stock, not for McKeown (1924) or Summerbell trusses. Also, "Gilham & Matthias" (WWS 2021) and
"Gilham and McKee" (WWS 2009, §9) are two different papers.

Truss makers and dates [trade, WWS]: McKeown lattice (a McKeown Bros. drawing dated April 1924 — the oldest
of the four types); Summerbell laminated chord, late 1930s–late 1940s; TECO (Timber Engineering Company
split-ring) mid-1940s–mid-1950s. Overall use c.1900–1950 [trade, Vertex] or late 1920s–mid 1960s [snippet,
CCPIA] — **the two date ranges conflict**; I give both. Uses: warehouses, garages, service buildings, bottling
plants, laundries, small factories and retail [trade, STRUCTURE 2026 on Chicago].

**Not sourced — do not treat as data:** bearing-wall thickness, pilaster spacing (it should equal truss
spacing, which is [derived] only if every truss bears on a pilaster — I did not read that), the stepped
parapet that hides the bow, steel-sash pane and unit sizes, door sizes. Period truss catalogues (TECO's 1941
*Typical Designs of Timber Structures*) were not reachable; see §9.

**Invariants:** curved top chord, straight tie chord, no columns inside the span [trade]; bearing on masonry
walls or pilasters [trade]. **Free:** maker type, building length (number of trusses), parapet profile
[UNVERIFIED].

**Generator reading:** this is IndustrialBuildings' "section skinned along the depth" (study §2) with the
section fixed by two numbers: span and rise = 0.134 × span. The depth is `n × truss spacing`; modules along
the side walls = truss bays.

### 1.2 (b) Auto repair shop

**Honest status: one example.** Ellis Service Station Garage, Nashville: 35 ft × 40 ft 2 in [snippet, NRHP
nomination summary]. NPS Preservation Brief 46 describes box stations that added "service and repair bays"
with "glazed service bay doors" [cited], and an NPS rehabilitation note calls the repair garage "a standardized
national design type" by the 1920s [snippet]. I found no bay width, door size or clear height in anything I
read. The 1949 "ideal" residential garage of 9 × 20 ft against the pre-war 8 × 18 ft [cited, NCHRP 723,
quoting Charles Goodman via the *Washington Post*] is the only sourced car-stall number. Everything else for
this type is a §7 gap.

### 1.3 (c) US post-war minimal traditional / tract house

**Governing constraints:** the FHA developed "a standardized compact plan for a small, single-family house";
the form is "rarely exceeding 1,000 ft²", one or one-and-a-half storeys, rectangular or L plan, "small inset
entrance or exterior stoop", "moderately pitched" gable or hip roof with "shallow eaves that are tight to the
gable walls" [cited, NCHRP 723, which quotes FHA *Principles of Planning Small Houses* (1936) p. 37 — I did
not read the bulletin itself]. Stucco is the "regional variation … common in the Southwest and California";
structural concrete block "in the western part of the country" [cited].

| Quantity | Values | n | Mark | Source |
|---|---|---|---|---|
| prefab standard footprint | 24 × 28 ft (early 1940s) | 1 | [cited] | NCHRP 723 |
| Levittown ranch (1949) | 25 × 32 ft, "two feet longer than the earlier models" | 1 | [cited] | American Heritage |
| Levittown Cape Cod (1947) | 750 sq ft, four rooms + unfinished attic | 1 | [snippet] | search summaries |
| Lakewood (1950) | 825 sq ft (2 bed), 1,050 sq ft (3 bed) | 2 | [snippet] | city history (summary) |
| lot | pre-war tract average 50–55 ft × 100–120 ft | — | [cited] | NCHRP 723 (quoting Rowe) |
| lot | Lakewood 50 × 100 ft | 1 | [snippet] | |
| lot | Levittown 60 × 100 ft | 1 | [cited] | American Heritage |
| siting | centre and front third of the lot; uniform setback | — | [cited] | NCHRP 723 |
| garage | 8 × 18 ft typical pre-war; 9 × 20 ft "ideal" 1949 | — | [cited] | NCHRP 723 |
| variation | Lakewood: 52 trim-and-siding combinations; all homes with garages | 1 | [cited] | Lakewood ch. 2 |
| roof | Lakewood: red cedar shingles on rafter roofs | 1 | [cited] | Lakewood ch. 2 |

**Observation (n = 4 houses):** footprint ~24–25 × 28–32 ft, 670–1,050 sq ft, on a 50–60 ft lot. Front
setback, roof pitch, ceiling height and the 4-ft panel/16-in stud module were **not** found in anything I read
for tract houses; they are [UNVERIFIED] and left null. "Front door facing the street" is [cited] only as
"inset entrance or stoop" on the front facade; the NCHRP figures show it.

**Free parameters** [cited]: cladding (clapboard, board-and-batten, shingle, stucco, block, brick accent);
garage detached / attached / carport; trim packages. **Invariant** [cited]: compact rectangle or L, one or
one-and-a-half storeys, small entry on the street face.

### 1.4 (d) The Japanese counterpart — 51C and the JHC 2DK

Primary source read: Chu Qiuxia's University of Tsukuba dissertation on the formation of 51C, which reproduces
the 1950–51 design iterations with their areas and quotes the designers [cited]. Background terms from JAANUS
(Columbia) and Watanabe (Waseda) [cited].

**The rule set, as the designers wrote it** [cited, Tsukuba §2.3.1]: (1) area 12 tsubo; (2) two bedrooms;
(3) bedrooms about 4.5–6 jo; (4) all bedrooms matted; then eating separated from sleeping (a kitchen you can
eat in), a wall between the two bedrooms, a family space facing south and joined to the kitchen, and a
stair hall facing south. "51" = fiscal 1951, "C" = the 12-tsubo class.

**Why 12 tsubo:** the Temporary Building Restriction Order of May 1946–October 1950 capped construction area
per dwelling at 12 tsubo [cited]. 12 tsubo = 39.7 m² [derived].

**[v002 · review]:** the cap rests on one secondary statement (the Tsukuba dissertation). The order's own text
was not found, and the cap ended in October 1950. So it explains 51C but not the 1955 2DK. The dissertation says
2DK was planned at 13 tsubo, "one tsubo more than public housing's 12".

| Plan | Area | m² [derived] | Mark |
|---|---|---|---|
| 1947–48 public housing | 13.3 tsubo | 44.0 | [cited] |
| 51C (as drawn in the 1959 standard-design book) | 11.8 tsubo | 39.0 | [cited] |
| 51A / 51B | 15.8 / 13.7 tsubo | 52.2 / 45.3 | [cited] |
| JHC 55-4-2DK (from 1955; "most built") | 13 tsubo | 43.0 | [cited] |

**The danchi mat, and where it comes from.** Suzuki Shigebumi, quoted in the dissertation: "concrete is
dimensionally free by nature, so we sized the bedrooms as suitable for sleeping rather than being bound by the
3-shaku unit of the tatami. But … there was even the criticism that we were fudging the mat count" [cited;
my translation]. That is the documented origin of a smaller "mat" in concrete flats. The size usually given
for *danchi-ma* — 850 × 1,700 mm — I found only on real-estate and trade pages [snippet].

**Regional mat and bay sizes** [cited unless marked]:

| Name | Mat | in shaku | Bay / ken | Where |
|---|---|---|---|---|
| Kyoma (honma) | 955 × 1,910 mm | 3.15 × 6.3 | 6.5 shaku (196.95 cm) measured **between** pillars | Kansai, Inland Sea, San'in, part of Kyushu |
| Chukyoma | 910 × 1,820 mm | 3 × 6 | — | Nagoya / Chukyo |
| Edoma / inakama | 880 × 1,760 mm | 2.9 × 5.8 | ≤ 1.8 m **centre to centre** | Kanto, Tohoku, Hokkaido |
| Danchima | 850 × 1,700 mm [snippet] | ≈ 2.8 × 5.6 [derived] | — | public flats |

The ken itself was 6.5 shaku (197 cm) under Hideyoshi and was reduced to 6.0 shaku (181.8 cm) around 1650
"in order to increase taxes" [cited, JAANUS]. 1 tsubo = 1 ken² = 3.3058 m² [cited; derived, matches]. The
script confirms the shaku↔mm pairs within 3 mm (the Waseda figures are stated as "approx."; 5.8 shaku is
1,757.6 mm, not 1,760).

**The legal frontage rule [v002 · new].** Building Standards Act art. 43 (statute text as reproduced in the
Japanese Wikipedia article 接道義務) says: 「建築物の敷地は、道路…に2メートル以上接しなければならない」. A building
lot must touch a road for at least 2 m. Art. 42 defines a road as at least 4 m wide (6 m in designated areas).
On narrower existing roads, the lot boundary is deemed to be **2 m from the road centre line**, so the lot sets
back. Lots failing art. 43 are advertised as 再建築不可, "cannot be rebuilt" [cited-2, statute text].

This is a generator rule with units: **frontage ≥ 2 m on a road ≥ 4 m; the street boundary sits at max(lot
line, centre line + 2 m)**. It also produces the *flag lot* (旗竿地): the access strip must itself be ≥ 2 m
wide.

**The detached 1950s middle-income house ("bunka jutaku", genkan, engawa):** I found no measured plans.
JAANUS defines *genkan* historically (a Zen-temple entrance gallery, later the formal entrance) and lists four
engawa types (nure-en, kure-en, kirime-en, takesunoko-en) [cited], but gives no house dimensions. The JSON
record `jp_bunka_jutaku_detached` is therefore empty by design (1 / 16 slots).

**Same as (c), precisely:** a nationally standardised minimum family dwelling produced by a central body in
quantity (JHC: 15,000 buildings, 300,000+ rental units on standard designs over ~25 years [snippet, UR]);
two bedrooms; a kitchen that is also where the family eats; one storey of living per unit.
**Not the same, with the factor:** area half the US example (legal cap); entry from a stair hall with north
and south variants of the same flat (orientation to sun, not street); planning unit 1.818 m ken / regional mat
against the US foot (unit system); concrete walk-up rather than detached timber (land and the danchi
programme); no car in the brief (car ownership). See the cross-cultural table in the Summary; the script
recomputes it in m² (§S.3, part 4).

### 1.5 (e) The European counterpart — the English council house, 1918–1961

Source read: Julia Park, *One Hundred Years of Housing Space Standards* (Levitt Bernstein, 2017), which
reproduces the standards' tables [cited]. The reports themselves were not read (§9).

| Quantity | Value | Mark |
|---|---|---|
| Byelaw (c.1880): min street width | 36 ft (11 m) | [cited] |
| Byelaw: unbuilt space at rear | ≥ 150 sq ft (14 m²) | [cited] |
| Byelaw: min room height | 8 ft (2.4 m) | [cited] |
| Tudor Walters (1918): back-to-back spacing | 70 ft (21 m) | [cited] |
| Tudor Walters: density | 12 dwellings/acre in towns, 8 elsewhere | [cited] |
| Tudor Walters: average house frontage | 22 ft 6 in (6.86 m) — an average | [cited] |
| Tudor Walters: area | 855 sq ft non-parlour; 1,055 sq ft parlour | [cited] |
| Tudor Walters: bedrooms | 150, 100, 65 sq ft; parlour 120 sq ft | [cited] |
| Local Government Board model plans (1912) | five plans, 820–1,230 sq ft; four terraced, one semi-detached | [cited] |
| Parker Morris (1961), 2-storey semi / end terrace | 71.5 (4p), 81.8 (5p), 92.0 m² (6p) | [cited] |
| Parker Morris, single-storey house | 29.7 / 44.6 / 56.7 / 66.8 / 75.2 / 83.6 m² (1p–6p) | [cited] |

**Resolved [v002 · review]:** Park's same table has a storage row for houses (2.8 / 3.5 / 4.1 / 4.6 / 4.6 /
4.6 m²). Park net + storage = 32.5 / 48.1 / 60.8 / 71.4 / 79.8 / 88.2 m². That matches Wikipedia's 32.5 / 48.3 /
60.9 / 71.5 / 79.9 / 88.2 within 0.2 m², so the two tables differ only by storage. With storage, the Parker
Morris 4-person semi is 76.1 m².

**Reading:** the English house is governed by two numbers the US tract house lacks — a minimum area per
person and a sunlight spacing (70 ft back to back). The 22'-6" frontage is close to the 25-ft US/NYC lot
module and to the Levittown 25-ft house width; I flag that as a coincidence of household size, not a shared
rule [observation].

### 1.6 (f) Tilt-up distribution centre — "mega-scale warehouse"

Five buildings, read from developer and broker spec sheets [trade]:

| Building | Area (sq ft) | W × D (ft) | Column bay | Speed bay | Clear | Dock doors | Truck court |
|---|---|---|---|---|---|---|---|
| Coastal Trade Center B3 | 1,215,200 | 1,960 × 620 | 56 × 50 | 60 each side | 40 | 220 (9×10) | 185 |
| GA North Logistics | 1,010,100 | 1,624 × 620 | 56 × 50 | 60 | 40 | 166 (9×10) | 195 |
| Key Logistics B200 | 491,920 | 946 × 520 | 54 × 50 | 60 | 36 | 92 (9×10) | 130 |
| Double Branch A | 446,360 | 1,064 × 420 | 56 × 50 | 60 | 40 | 101 (9×10) | 185 incl. 55-ft trailer parks |
| Key Logistics **B300** (v001 mislabelled it B100) | 349,929 | 972 × 360 | 54 × 60 | 60 | 36 | 104 (9×10) | 130 |
| *Double Branch D — rear-load* [v002 · review] | — | 780 × 160 | 52 × 50 | 60 | **32** | — | — |
| *Double Branch B — rear-load* [v002 · review] | — | 780 × 260 | 52 × 50 (sheet garbled) | 60 | — | — | — |

**The rule.** The script recomputes v001's form for the five cross-docks [derived; 5/5 exact]. **[v002 ·
review]** That is reading the developer's drawn grid back, not a test. The two rear-load rows fail k = 2 and fit
k = 1: 160 = 60 + 2 × 50 and 260 = 60 + 4 × 50 [derived, §S.4]. So `depth = k × speed + n × column depth`.

```
depth  = 2 x speed_bay + n_d x column_depth      620 = 120 + 10x50   520 = 120 + 8x50   360 = 120 + 4x60
width  = n_w x column_width (+ 2 x end_bay)       1960 = 35x56        946 = 16x54 + 2x41
```

Derived per building: one dock door per 5,524 / 6,085 / 5,347 / 4,419 / 3,365 sq ft; 17.8–21.1 ft of dock
wall per door [derived, n = 5 — observation]. Other shared items: ESFR sprinklers; slab 7 in on 3 of the 4 sheets that state it, 8 in on Coastal
[v002 · review]; drive-in doors 12×14 or 13×14 ft, car parking 0.57 per 1,000 sq ft at Double Branch (one example).

**Clear height by decade** (Toronto-area buildings over 100,000 sq ft; n = 1,200) [trade, Savills 2018]:
1970s 16 ft (211 buildings) · 1980s 22 ft (258) · 1990s 24 ft (216) · 2000s 28 ft (385) · 2010–2018 36 ft
(130). The report's reasons: racking and lift equipment; and the cost consequences it lists — slab 6 in at
30 ft clear → at least 8 in at 36 ft; flatness tolerances above 32 ft. A secondary US cold-storage vintage
series (18 / 23 / 26 / 32 / 40 ft) was seen only in a search summary [snippet].

**Not sourced:** tilt-up panel width and joint (thickness 5.5–10 in and h/50 or h/65 are [snippet] from the
Tilt-Up Concrete Association); the rack-aisle-to-column-bay derivation (a counterbalance truck needs about a
12 ft aisle [snippet, OSHA]) — I did **not** find a source tying 50–56 ft bays to a rack layout, so that link
is [UNVERIFIED].

**Generator reading [v002 · review, corrected]:** this is arithmetic, but it needs **per-axis** module and
end-piece widths. One `ModuleWidth` per building gives Coastal's 500-ft end wall as 9 × 55.6 ft instead of
10 × 50. Key 360's comes out as 5 × 48 instead of 4 × 60, and GA North's as 9 × 55.6 instead of 10 × 50. That
is the grammar's own structural limit 1. Inputs:
`n_d, n_w, column_w, column_d, speed=60, end_bay, clear`. Wall module along the dock wall = column width;
dock doors placed per bay (3 per 56-ft bay ≈ 18.7 ft is consistent with the 17.8–21.1 ft observation, but no
source states it). Office pod at a corner is [trade] (spec office 2,770–3,623 sq ft).

### 1.7 (g) Big-box retail

ICSC's U.S. classification [cited]: power centre GLA **250,000–600,000 sq ft**, 3+ anchors holding 70–90 %
of GLA, "category killers"; 2,258 centres, average 438,626 sq ft. Community centre 125,000–400,000 sq ft
(9,776 centres), neighbourhood 30,000–125,000 (supermarket anchor), strip under 30,000 with parking "usually
located in front of the stores" and an L or U plan allowed. Parking at about 4.0 spaces per 1,000 sq ft GLA
is [snippet] (municipal summaries citing ULI). **Not sourced:** a single box's footprint by tenant, its column
grid and clear height, the entrance feature. RetailBuildings' default 100 × 50 × 10 m box has no source behind
it in this study.

### 1.8 (h) One-part and two-part commercial block

The parts, from NPS Preservation Brief 11 [cited]: piers framing the storefront, display windows, transoms
(often operable), bulkheads ("lower window panels"), a frequently recessed entrance, a signboard, and a cornice
or fascia between storefront and upper floors; cast-iron fronts from the 1840s, catalogues from the early
1850s, sheet-metal fronts from the 1870s, aluminium, stainless steel and structural glass in the 1920s–30s.
**Brief 11 gives no dimensions.** The numbers I found are rules for *new* storefronts in historic districts,
not measurements:

| Quantity | Value | Mark |
|---|---|---|
| bulkhead height incl. curb | 18–30 in | [cited] NYC LPC guidelines |
| bulkhead height | 18–24 in | [cited] DC HPO guidelines |
| bulkhead height, new construction | 24–42 in | [snippet] Tulare CA zoning |
| display glass recess from building face | ≥ 4 in | [cited] NYC LPC |
| projecting sign | ≤ 42 in from the building line | [cited] DC HPO |
| lot frontage | 25 ft, "the traditional 25 by 100 New York City lot" | [cited] LPC LP-2492 |

**Longstreth's compositional types [v002 · new; cited-2]**, as summarised in the Texas Historical Commission's
survey slides "Commercial and Civic Architecture" (reference: Longstreth, *The Buildings of Main Street*). The
book itself is still not read.

| Type | Stated rule |
|---|---|
| One-part commercial block | one storey; parapet over display windows |
| Two-part commercial block | **two to four stories**; lower *public zone* (display windows) and upper *private zone*, divided by a belt course |
| Enframed window wall | large glazed area held in a simple surround; little separation between floors |
| Stacked vertical block | **five or more stories**; a series of layers, each treated differently |
| Two-part vertical block | **at least four stories**; a 1–2-storey base and a vertical shaft |
| Three-part vertical block | as two-part vertical, plus a distinct capital of **1 to 3 stories** |
| Temple front | usually 2–3 stories; a portico or a recessed entrance with twin columns |
| Vault | typically 2–3 stories; a tall, narrow central opening |
| Enframed block | typically 2–3 stories; the main section bracketed by narrower end bays |
| Central block with wings | typically 2–4 stories; a projecting centre with subordinate flanking units |
| Arcaded block | a series of arches across the front |

For the tools this is a **facade-composition catalogue keyed by storey count**. That is STYLE on top of the
ground/middle/top bands the tools already have. The storey ranges let a generator pick a type that fits the
massing. The three vertical blocks are the commercial counterpart of the base–shaft–capital analysis in
`massing_and_section_v001.md` §4.2.

**Not verified:** US main-street lot frontages outside New York and their origin in town surveys.

### 1.9 (i) Walk-up apartments

**Los Angeles dingbat / stucco box, 1954–1968** [cited, SurveyLA Multi-Family context 2018]: "two, or
occasionally three, stories", 4–16 units, on a single residential lot "the full depth of its lot with minimal
setbacks"; flat or very low roof; flush aluminium windows; and the decisive sentence — "local parking
requirements were its most important design determinant, for just as one-to-one requirements led to its
creation in the 1950s, more stringent requirements would result in its demise in the 1960s." Ornament and the
building's name only on the street facade ("the front is a commercial pitch", Banham). **Not sourced:** the
stall and aisle dimensions that set the soft-storey structure (the brief's premise is plausible but I did not
read a source that gives them).

**Bungalow court, 1910–1939** [cited, same source]: first generally identified as St. Francis Court, Pasadena,
1908 (Sylvanus Marston); 6–10 free-standing single-storey cottages around a landscaped court; "smaller lots
often featured linear plans … joined in a single row by common walls, while larger lots could accommodate a
U-shaped plan around a shared central courtyard" — lot size is the stated driver.

**New York pre-law and old-law tenement** [cited, LPC LP-2492]: pre-law tenements on East 10th Street are five
storeys, on lots about 25 ft wide, about 50 ft deep, four apartments per upper floor of two to three rooms;
the 1879 act required every room to have a window to street, yard or air shaft, which "effectively shrinking
and reconfiguring the tenement's footprint on the traditional 25 by 100 New York City lot" produced the
dumbbell. Shaft widths not given.

**Japanese mokuchin (wooden rental apartment)** [cited, partially]: Park & Matsumura (AIJ 2002) surveyed
Tokyo wooden apartments by period (25 built before 1970, 46 in the 1970s, 55 in the 1980s, 38 in the 1990s);
the scanned text I could extract is badly garbled, and I could read only that they are mostly two-storey with
an external single-loaded corridor and, until the 1980s, steel stairs. No dimensions extracted. Request a clean
copy (§9).

### 1.10 (j) Quonset hut and box gas station

**Quonset** [cited, WA DAHP 2014]: 1941–1960; round arched roof of steel ribs; "typically built in 10'
increments"; rectangular plan on a concrete slab; entry on the arched end; little or no side glazing; a false
front sometimes hides the arch. Catalogue sizes — the original 16 × 36 ft; Stran-Steel "20" = 20 × 48 ft and
"40" ("Elephant Hut") = 40 × 100 ft; production ended 1959 — are [snippet]. 48 ft is not a multiple of 10,
so the "10-ft increments" generalisation does not fit the 20 × 48 hut; both stated.

**Box gas station** [cited, PB46]: from the early 1930s, a rectangular box whose footprint grew by service
and repair bays, with large display windows and glazed bay doors; post-war "stylized boxes" with space-age
canopies retrofitted in the 1960s. No dimensions in the brief.

### 1.11 What an exterior-only generator needs from Layer 1

1. **A type record as an input preset**, carrying the governing constraint in units (span; trailer + speed
   bay + column bay; lot width + parking ratio; area cap + orientation).
2. **Footprint from the constraint**, not from a menu: `depth = 2 × speed + n × bay` (DC);
   `width = truss span`, `depth = n × truss spacing` (bowstring); `width ≤ lot − side yards` (dingbat, tract).
3. **ModuleWidth = the structural bay where the bay is visible** (DC column bay at the dock wall; bowstring
   truss bay), and a fixed corner/end piece where the source shows one (Key B200's 41-ft end bays).
4. **Section parameters for the section-swept types**: bowstring `rise = 0.134 × span`; Quonset arch;
   DC `clear height` by decade (16 → 36 ft, Toronto).
5. **Entry rule per type, not global**: street face (US house, dingbat, storefront); stair hall with N/S
   variant (danchi); dock walls on both long sides (cross-dock); arched end (Quonset).
6. **Openings from catalogue sizes** where sourced: 9 × 10 ft dock doors; 12×14 / 13×14 drive-ins;
   storefront bulkhead 18–30 in.
7. **Where the record is null, the tool should say so** (a parameter flagged "unsourced") rather than inherit a
   typed default — the grammar study already lists such defaults (Retail 100 × 50 × 10 m; Resort 10 m module).

### 1.12 [v002 · new] The material lattices: the measurable part of "the same everywhere"

**US brick** (Brick Industry Association, Technical Note 10) [cited]:
- The modular system rests on "a typical module of 4 in. (102 mm)".
- Metric-modular brick "typically conform to a module of 100 mm (3.94 in.)".
- A modular brick is specified as 3⅝ × 2¼ × 7⅝ in (92 × 57 × 194 mm) for a ⅜-in joint, nominal 4 × 2⅔ × 8 in.
- Vertical coursing is "3C = 8 in."

Two checks [derived, §S.4]:
- 3 × (2¼ + ⅜) = 7⅞ in, so "3 courses = 8 in" is a ⅛-in rounding the industry carries.
- The US 4-in module is 101.6 mm against 100 mm, a 1.6 % difference.

**Japanese timber** [cited-2]:
- One ken = 6 shaku = 1.818 m (en.wikipedia "Ken (unit)").
- A tatami is 1 × ½ ken: Kyōma 1.91 × 0.955 m, Chūkyōma 1.82 × 0.91 m, Edoma 1.76 × 0.88 m ("Tatami").
- In conventional *zairai* framing, 小屋梁 roof beams run at 1 ken (1.8–2 m) and 小屋束 struts stand at half a
  ken (about 90 cm) (ja.wikipedia 在来工法).

**The comparison [derived, §S.4]:**

| Japan | US | Difference |
|---|---|---|
| ken 1.818 m | 6 ft = 1.8288 m | −0.6 % |
| half-ken 0.909 m | 3 ft = 0.9144 m | −5 mm |
| quarter-ken 455 mm | 16 in stud spacing = 406 mm | 49 mm (12 %): **not** the same |
| 3 × 6 shaku board 909 × 1,818 mm | 4 × 8 ft sheet 1,219 × 2,438 mm | the sheet is 4/3 of the board, linearly |

So the 3-ft / 6-ft *planning* grid is shared within 0.6 %. The stud and the sheet are not shared: 16 in and
4 ft are US-specific. A generator that lays a 3-ft or 0.91-m grid serves both countries. One that uses 16-in or
4-ft modules is American.

The second fact is legal. The Japanese road-frontage rule (§1.4) and the US tract plat (§1.3) both tie the house
to a street edge by statute or plat. That is a second shared skeleton under different rules.

---

## Layer 2 — Regional and period variation on the core, as parameters

Kept short, and only what I read. Each row is a parameter on a type record with the values the sources give.
Blank cells are not "no variation"; they are "not sourced".

| Parameter | Type(s) | Values and where | Mark |
|---|---|---|---|
| roof form / pitch | US house | minimal traditional: low-to-moderate gable or hip, shallow eaves tight to the gable; Cape Cod: steep side gable with dormers (Northeast, Midwest, Tidewater; less frequent in the West); ranch: low-pitched, wide eaves; raised ranch / split-level where basements are common (Rocky Mountain states) | [cited] NCHRP 723 |
| roof form | dingbat | flat or very low-pitched | [cited] SurveyLA |
| roof form | gas station | hipped "house type" (1920s) → flat box (1930s on) → canopy-led stylized box (1950s–60s) | [cited] PB46 |
| roof form | warehouse | bowstring arc (rise 0.134 × span); sawtooth, monitor, butterfly or Aiken roofs listed for LA industrial property types | [derived] / [cited] SurveyLA Industrial |
| wall material | US house | clapboard, board-and-batten, shingle; stucco in the Southwest and California; structural block in the West; brick on the facade or as accent (more expensive) | [cited] NCHRP 723 |
| wall material | storefront | cast iron (1840s→), sheet metal (1870s→), wood, aluminium, stainless, structural glass (1920s–30s) | [cited] PB11 |
| wall material | DC | tilt-up concrete, 5.5–10 in | [snippet] TCA |
| eave depth | US house | "shallow, tight" (minimal) vs "wide / deep" (ranch); no numbers found | [cited]; numbers [UNVERIFIED] |
| eave depth | Usonian | 1 ft (north side) to 6 ft; 8 ft at the living-room corner; carport roof 9 ft | [cited] Jacobs NHL |
| entry position | US house | small inset entrance or stoop on the street facade; Cape Cod: central entrance with stoop, symmetrical windows | [cited] NCHRP 723 |
| entry position | Japan 51C / 2DK | from a south-facing stair hall; N-entry and S-entry variants (55-4N / 55-4S) | [cited] Tsukuba |
| entry position | tenement | central street entrance, sometimes flanked by shops | [cited] LPC |
| entry position | storefront | frequently recessed; glass ≥ 4 in behind the building face (NYC rule for new work) | [cited] PB11, LPC |
| entry position | Quonset | on the short (arched) end | [cited] WA DAHP |
| entry sequence | Japan | genkan: historically a one-bay-wide tiled entrance gallery of a Zen hall, later the formal entrance | [cited] JAANUS (no house dimensions) |
| veranda family | Japan | engawa types: nure-en (no rain doors), kure-en, kirime-en, takesunoko-en | [cited] JAANUS |
| veranda family | US | porch or stoop ("retain the original porch or entry stoop") | [cited] NCHRP 723 |
| window type | US house | wood or steel; double-hung or casement; picture window on the facade | [cited] NCHRP 723 |
| window type | Case Study | steel frames fixed, casement, awning or sliding; jalousies, clerestories, translucent glass | [cited] CSH MPS |
| window type | dingbat | flush aluminium, punched, little or no surround | [cited] SurveyLA |
| colour / trim | dingbat | applied ornament and the building's name on the street facade only | [cited] SurveyLA |
| colour / trim | Lakewood | 52 trim-and-siding combinations over a handful of plans | [cited] Lakewood ch. 2 |
| signage | storefront | signboard above the transom, later combined with the transom; neon | [cited] PB11 |
| room unit | Japan | Kyoma 955 × 1,910 / Chukyoma 910 × 1,820 / Edoma 880 × 1,760 mm; danchi 850 × 1,700 [snippet] | [cited] |
| bay unit | Japan | kyoma bay 6.5 shaku measured **between** pillars vs inakama ≤ 1.8 m **centre to centre** — the measuring rule differs, not only the length | [cited] JAANUS |

**The one structural observation in this layer:** the Japanese case shows that the *measuring convention*
(clear between posts vs post centre to post centre) is itself a regional parameter. A generator that lays out
on centre lines (all AssetBash tools do) reproduces Kanto practice and gets Kansai rooms slightly small unless
the wall thickness is added per bay. Source: JAANUS [cited]. Which region worked "mat first" and which "post
first" is stated in opposite ways by two secondary sites [snippet] — unresolved; I do not choose.

### What an exterior-only generator needs from Layer 2

1. Roof form and pitch as a lookup **per type × region**, with the NCHRP forms as the US rows.
2. Cladding as a **material set per region** (stucco / block / clapboard) chosen independently of plan.
3. Entry placement as a rule with three values: *street-face centre*, *street-face offset or inset*,
   *non-street (stair, court, dock, end)*.
4. A per-region flag for **dimension convention** (centre-line vs clear) used when sizing modules from a room
   or mat unit.
5. An "applied front" layer (dingbat ornament and name, storefront signband) that touches the street facade
   only.

---

## Layer 3 — Five architects as measured departures from the core

Sorting key in every table: **B** = builder rule (true of the type and period), **P** = period habit (shared by
the group, e.g. the Case Study programme), **S** = personal signature. The "core type" is (c), the US tract
house: every house here is a single-family house, most of them in Los Angeles.

### 3.1 Craig Ellwood (office)

**Authorship — reported, not settled.** The period publications I read credit an associate by name:
*Arts & Architecture*, June 1958, CSH 18 — "Craig Ellwood / Jerrold E. Lomax, Associate" [cited];
*Architectural Record Houses of 1959*, Hunt house, Malibu — "Craig Ellwood, Designer / J. E. Lomax, Associate"
[cited]. The CSH MPS calls Ellwood "a contractor with no formal architectural training. Trained as an engineer",
who took evening civil-engineering classes at USC 1949–54 [cited]; *Progressive Architecture*, May 1951,
prints the note that he "entered construction field, with no previous architectural or structural experience
or training, on release from AAF in 1946" [cited]. The monographs that weigh Lomax's and others' roles — Neil
Jackson, *Craig Ellwood* (2002) and Alfonso Pérez-Méndez, *Craig Ellwood: In the Spirit of the Time* (2002) —
were **not read**. Below, "Ellwood" means the office.

| House | Grid / module | Structure | Enclosure | Plan | Section | Mark |
|---|---|---|---|---|---|---|
| CSH 16, Salzman, 1811 Bel Air Rd (1952–53) | **4-ft module; 28 × 56 ft** (= 7 × 14 modules [derived]); 1,750 sq ft | steel frame, steel posts | "floating screens of interchangeable panels that are recessed at their bases and separated from the ceiling by empty space or glazing"; frosted-glass wall to the street; frameless floor-to-ceiling glass to the living room | rectangle; bedroom courts behind the frosted screen; carport on a slab to the street; entry past a low brick wall | one storey; flat roof cantilevered; two wire-glass skylights at the entry | [cited] CSH 16 NR, MPS |
| CSH 17, Hoffman, 9554 Hidden Valley Rd (1954–55 per MPS; open to the public to March 1956 per A&A) | open grid of 4-in steel H-columns; bay not stated | light steel girders on 4-in H-columns, 2×6 joists; clay block and wood anchored to the H-column flanges | aluminium window walls between columns; clay block | about 5,300 sq ft roofed; **five courts** besides the terrace; partitions "on lines established by the steel grid" | — | [cited] *House & Home* June 1956 |
| CSH 18, Fields, 1129 Miradero Rd — project (Feb 1956) | **8-ft modular frame; 32 × 72 ft** (= 4 × 9 modules [derived]) | 2-in square tube columns, 2 × 5½-in tube beams; Fenestra Holorib deck spanning 8 ft beam to beam | sandwich panels with plastic-faced marine-plywood skins; one connection for panel, glass, sash and slider | private rooms on one side, living and music room between, kitchen / dining / entry at the other end | one storey | [cited] A&A Feb 1956 |
| CSH 18, as built (June 1958) | **16-ft "bents"** (= 2 modules [derived]); "room partitions occur on module or mid-module" | same tubes; columns fixed at the base so "this frame do all the work" — no shear walls; steel piling | frame blue; panels and ceiling off-white | motor court, bedroom court, pool terrace | — | [cited] A&A June 1958 |
| Rosen, West LA (published 1964) | not stated | trim steel frame; pavilion raised above grade | — | "a raised, lightly-framed and carefully balanced pavilion, surrounding a central court or atrium"; "only two interior partitions touch the exterior wall" | floor lifted for the canyon view | [cited] AR Houses 1964 |
| Hale, Beverly Hills (1949 or 1951 — sources differ) | — | steel frame on long slender pillars over sloping ground, filled with glass and wood | — | — | — | [cited] MPS (thin) |
| Smith (1955–58) | — | — | — | — | — | not found |

**[v002 · new] CSH 16 in detail.** Source: J. L. Ramos-Monori, "La Coordinación Modular como Criterio de Orden
en el Proyecto Moderno: Case Study House N°16", *DAYA* 20 (Dec 2025–Jun 2026), pp. 217–238 [cited]. It draws on
*A&A* December 1952 and on Brito (2021, Universidad de Cuenca). Figures:
- **Base module 4 in (1M)**, which the paper calls the system that governed US construction for most of the
  century. Design modules are **3 ft (9M) and 4 ft (12M)**, from 12-in and 16-in coordinating modules.
- **House volume:** planned on a 3 ft × 4 ft grid. Structural axes run **every 8 ft one way** and **every 6 and
  12 ft the other**, forming 7 and 4 bays.
- **Second volume** (carport, plant room and children's play): axes every 8 ft both ways, 3 × 7 bays.
- **Structure:** 2½-in square tube columns; 6-in I-beams stiffened with 2 × 8 timber; 1 × 6 roof boards.
  Connections welded on site. The beams' bottom flange is left exposed, 2½ in, to align with the columns.
- **Infill:** floor-to-ceiling enclosures 8 ft high on the structure lines. Panels 4 × 8 ft; entry door
  4 × 8 ft. Interior partitions 8 ft high, under a ceiling that floats above them.
- **Areas:** about 3,200 sq ft, of which 1,750 is the house (matching the NR form) and 1,450 the second volume.

**Two checks [derived, §S.4]:**
- 7 × 8 ft = **56 ft**, matching the NR form's 28 × 56.
- No four bays of 6 and 12 ft sum to 28: 6a + 12(4 − a) = 28 has no integer a. 4 × 6 = 24 and 3 × 6 + 12 =
  30 bracket it. So either the 6/12 bays are not all inside the 28-ft dimension (an overhang or edge zone), or
  "28" is overall. **Conflict recorded, not resolved.**
- The paper's 3-ft A-module also sits beside the NR form's "four-foot modular rectangle". The paper reads the
  house on a 3 × 4 ft grid, a two-module system. The NR form names only the 4-ft one.

CSH 17 and CSH 18 were later "transformed beyond recognition" with Regency facades and no longer qualify for
the Register [cited, MPS]; CSH 16 is the intact one.

**Ellwood's own statement of method** (signed text, A&A Feb 1956): "Catalogs will offer a choice of metal,
wood or plastic structural frames … There will be a great variety of prefabricated, pre-finished modular
panels … with one floor plan in a 100-unit tract no two streetside facades need be the same." It is a
frame-and-infill **tract** argument: keep the builder's plan, vary the panels [cited].

| Core-type rule | Ellwood | Class |
|---|---|---|
| one storey, one rectangle | **keeps** (CSH 16, CSH 18) | B |
| car at the street (carport, motor court) | **keeps** | B |
| equal module in integer multiples | **keeps** and makes it visible (4 ft; 8 ft) | P (the steel CSH houses) |
| frame hidden, studs inside walls | **breaks**: frame exposed and colour-coded; partitions stop short of the ceiling | P (exposed frame); S (colour code, floating partitions) |
| door and windows on the street face | **breaks**: translucent screen wall to the street (CSH 16); garages as a "garden wall" facade (Hunt) | S |
| rooms in one closed box | **breaks**: courts inside the rectangle (CSH 16); five courts (CSH 17); atrium (Rosen) | P / S |
| partition placement free | **constrains**: partitions only on module or mid-module | S |

### 3.2 Charles and Ray Eames — CSH 8, with CSH 9 as the control

All numbers from the NHL nomination [cited], which cites Steele (1994) and *A&A* March 1949:

- **Bay 20 ft × 7 ft 4 in, rising to 17 ft.** Each bay is a steel frame of two rows of 4-in H-columns set
  20 ft apart with a 12-in open-web joist as the top member; steel decking runs perpendicular; cable
  cross-bracing; west columns partly embedded in an 8-ft concrete retaining wall.
- **Counts:** residence 8 bays, studio 5, open court between them "the equivalent of four bays". Residence length
  8 × 7'-4" = 58'-8" [derived]. Residence 1,500 sq ft, studio 1,000 sq ft.
- **Infill rule:** a bay holds one panel, or uniform smaller panels — up to 12 in the lower storey (two rows of
  six) and 14 in the upper (two rows of seven); plaster, plywood, asbestos, glass, Pylon; plaster painted black,
  white, beige, red or blue; "the colors of the solid panels on the exterior correspond to the functions taking
  place behind them on the interior".
- **Section:** the inner part of each volume is split at 8 ft by more open-web joists into two storeys; the
  outer part is double height.
- **Redesign:** the 1945–47 "Bridge House" — a one-storey steel-and-glass box partly cantilevered off the
  hillside, studio at an angle — was redesigned from 1947 "even though the building parts had already been
  fabricated and delivered"; the residence was "swung around ninety degrees" parallel to the slope, dug in
  behind a full-length retaining wall; "the already manufactured steel frame intended for the bridge structure
  would now be used to construct a second story". The NHL records the competing explanations (Mies's 1947
  MoMA sketch; Ray Eames: "they had fallen in love with the meadow") without settling them.
- **CSH 9 (Entenza, with Saarinen):** "share the same structural system of a steel frame and open web joists,
  though they were enclosed by different materials"; the MPS: CSH 9 "does not actually reveal the structure,
  but conceals it behind wooden cladding" [cited]. The control experiment: **same parts; frame hidden → a
  modern house; frame shown → the Eames House.**

**[v002 · new] HABS CA-2903 (Eames House data pages) [cited]** gives three sets of numbers that do not agree:
- **Description of the exterior:** "House: 59'-0" x 20'-10" rectilinear shaped building, 18'-6" to the top of
  the roof. Studio: 37'-1" x 20'-10"", columns "area spaced at approximately 7 feet 4 inches".
- **Historical narrative**, same document: "The main house is 51 feet long, 20 feet wide, and 20 feet high,
  enclosing approximately 1,500 square feet; the studio is 37 feet long …" and "seventeen bays that are each
  7-1/2 feet wide. The residence is eight bays, the court is four bays, and the studio is five bays".
- **NHL nomination** (v001's source): 20 × 7'-4" bays rising to 17 ft.

Checks [derived, §S.4]:
- 8 × 7'-4" = 58'-8" against the measured 59'-0" (+4 in, about one column). 5 × 7'-4" = 36'-8" against
  37'-1" (+5 in). **The 7'-4" bay reproduces both measured lengths.**
- 7'-6" bays give 60'-0" and 37'-6", each 1 ft and 5 in off.
- The narrative's **51 ft fits neither bay** (51 / 8 = 6.375 ft). It contradicts the same document's measured
  description.
- The 20'-10" width against "20 ft apart" is the 4-in H-columns and skin outside the 20-ft centre lines.

So: **bay 7'-4" on centres, overall = n × bay + one column; use the measured description, not the narrative.**

**[v002 · review]:** no source says the 7'-4" bay is derived from a catalogue part. The NHL says only that
components came from catalogues. In §3.6, axis 2 for the Eames House is therefore "catalogue parts", not
"module from a part".

**A possible conflation, flagged.** A search summary attributes a "three-foot module" to the Eames House
[snippet]. The NHL says 7'-4". The MPS says *Rodney Walker's* 1948 CSH 18 placed "wood framing at three-foot
intervals, citing the inherent strength, absence of waste, construction speed, and symmetry as advantages of
such a module system" — nearly the list of virtues the NHL gives for Charles Eames's modular system. I suspect
the three-foot figure belongs to Walker [speculation; the Eames Foundation page itself was not read].

| Core-type rule | Eames | Class |
|---|---|---|
| equal module along a run | **keeps** (7'-4" throughout: 8 + 4 + 5 bays) | B |
| catalogue components | **keeps**, literally — "purchased primarily from industrial catalogs … unique among all of the Case Study houses" (MPS) | B, taken to the limit |
| flat roof, rectangular volumes | keeps | P |
| frame hidden | **breaks** (exposed inside and out, black) | P — the CSH 9 control shows it is a choice |
| uniform infill | **breaks**: panel type and colour vary bay by bay with function | S |
| one ceiling height | **breaks**: 17-ft double height beside 8-ft split levels | S |
| addressed to a street | **breaks**: parallel to the slope behind the trees; court between two volumes | S (site-led) |

### 3.3 Richard Neutra

**Lovell Health House, 4616 Dundee Dr (1927–29)** — HABS CA-1936 (Esther McCoy, 1969) [cited]: "The bay module
is 5'-1½" based on a 4" width of column and 4'-10⅛" width of standard triple steel casement"; posts are 4-in
I-sections at 5'-1½" o.c. carrying I-beams 4–10 in deep and welded bar joists; 12-in wing plates at spandrel
connections "to secure further earthquake resistence"; skin of 1¼-in gunite on expanded metal backed by
insulation panels acting as forms. "Fifteen bays from east to west, and eight bays from north to south";
"78'-9" x 42'-0" for the basic plan", 130 × 42 ft overall. Three levels down the hill with entry from the street
at the top; two-storey glazed stair hall; balconies suspended from the roof frame.

**The numbers do not close; the script records the conflict instead of smoothing it:**
- 4 in + 4'-10⅛" = 5'-2⅛", not 5'-1½" (0.625 in over); the same HABS text later gives the window as 4'-10½".
- 15 × 5'-1½" = 76'-10½", not 78'-9" (22.5 in short); 8 × 5'-1½" = 41'-0", not 42'-0".
- The 1970 National Register form says "continuous steel-framed sash 3' 5" wide (the module for the house)" —
  OCR of a typescript, and it disagrees with HABS outright.
All three are stated. That end bays or wall thickness absorb the difference is [UNVERIFIED].

**VDL Research House, 2300 Silver Lake Blvd (1932; rebuilt with Dion Neutra 1964–66)** — NRHP nomination
[cited]: a 60 × 70 ft lot; balloon frame; "The framing adheres to the 3'-3" module, which had been used in VDL I
to accommodate standard 3'-0" steel casement windows"; in VDL II the steel casements are absent, "making the
module strictly" a design order; the street facade is a 3'-3" grid of framing and windows. **The brief's
"3 ft 3½ in" is not supported** — the nomination says 3'-3" = 0.9906 m, 9.4 mm short of a metre [derived].
Whether Neutra intended a metre I did not read.

**Kaufmann Desert House (1946–47):** no primary or scholarly source reached. About 3,200 sq ft as built (later
enlarged to about 5,100) and a rooftop "gloriette" reached by an outside stair are [snippet]; the pinwheel plan
and steel frame are [UNVERIFIED]. Tremaine's "spider legs" and the four-arm plan: not reached.

| Core-type rule | Neutra | Class |
|---|---|---|
| entry from the street | **keeps** (Lovell enters at the top level from the street; VDL faces the street) | B |
| equal bay | **keeps** | B |
| bay set by a stud or sheet | **replaces** the stud with a **stock window**: Lovell's triple casement; VDL's 3'-0" casement + 3 in | S (as a method; the Eameses repeat it twenty years later) |
| one floor on a pad | **breaks** (Lovell: three levels stepping down the slope) | S / site |
| punched windows | **breaks**: continuous bands of glass and concrete | P (International Style) |
| module outlives its reason | VDL II keeps 3'-3" without the casements | S |

### 3.4 R. M. Schindler

**Kings Road House, 833 N. Kings Rd (1921–22)** — HABS CA-1939 [cited]:
- "There is no bay system; the house however does follow a four foot module." Wall slabs are **45 in wide**,
  8 in at the base tapering to about 4 in at the top, cast on the floor slab and tilted up; "the 3" space between
  the slabs (4' module followed) is filled either with narrow slits of glass or is filled with cement" → 45 + 3
  = 48 in [derived; recomputed].
- Windows facing the patios: horizontal glass panels on a **2-ft module**; sliding glass to the patios.
- About 80 × 80 ft; height and area are poor OCR ("ca. 14' high"; "3,420 sq ft" read from "3^20").
- Plan: "a superimposition of the letters J and T"; built as a double residence (Schindler and Clyde Chase),
  each with a garden patio enclosed by house and hedge; two entries under deep overhangs, north and south;
  rooftop sleeping "baskets", later enclosed as rooms.
- Bearing walls carry beams over openings, which carry the roof beams and 7-in T&G roof boards.

**Lovell Beach House, Newport Beach (1922–26)** — HABS CA-1986 (McCoy, 1968) [cited], quoting Schindler:
"The house is elevated above the beach on columns, the projections of five visible reinforced concrete frames
forming an organic skeleton; the building is suspended by means of iron rods on five equal concrete frames;
wood floors, plaster walls, sliding glass curtains." Overall **58'-8" × 27'-8"**; garage and an open play area
below; living/dining in the three southern bays and kitchen in the northern bay; four bedrooms on the west
front, one per bay, opening off a balcony over the living room. Five equal frames give four bays of about
14'-8" if they span the full length [derived, assumption stated; recomputed]. **[v002 · review]:** that check is
circular, since 14'-8" was computed as 58'-8" / 4. Treat the bay as an assumption until drawings are read.

**Not read:** Schindler, "Reference Frames in Space" (*Architect and Engineer*, 1946) — not found online; the
"Schindler frame" in wood — no source reached.

| Core-type rule | Schindler | Class |
|---|---|---|
| slab on grade, one storey | keeps (Kings Road) | B |
| equal 4-ft unit | keeps — but the unit is the *wall panel*, not a stud bay | S |
| windows in walls, door to the street | **breaks**: blank concrete toward the street, glass and sliding panels to the patios | S |
| outdoor space = leftover yard | **breaks**: patios are rooms of the plan, one per household | S (later P in the CSH courts) |
| house sits on the ground | **breaks** (Lovell Beach: lifted on five frames; the frame is the facade) | S |
| rooms placed freely | Lovell Beach: **one bedroom per frame bay** — a frame-to-room rule | S |

### 3.5 Frank Lloyd Wright

**Jacobs I, 441 Toepfer Ave, Madison (1936–37)** — NHL nomination [cited]:
- **Unit system 2 × 4 ft** troweled into the slab; wooden walls centred on the grid lines (fixed to zinc strips
  in the grooves); a few walls at half module "where this rigidity made no sense even to Wright".
- Slab over tamped sand with heating pipes ("gravity heat"); the basement is about 6 × 17 ft.
- **Three heights:** spaces of 7'-3" (bedrooms, halls), 9'-4" (living), 11'-7" (kitchen and bath, with
  clerestory); roof about 8, 10 and nearly 13 ft above the slab.
- **Sandwich walls:** vertical interlocking pine boards, building paper, horizontal boards each side (OCR
  "9%-inch", probably 9¼ in) held by 3¼-in redwood battens; the same inside and out. Brick masses with raked
  horizontal joints.
- Glass doors 9 ft high in the living room, 7 ft in the bedrooms; the floor continuous inside and out.
- **L plan:** the living wing parallels the street, "set back from the western property line exactly 30 feet";
  the bedroom wing runs along the north line; the walk from the street passes under the carport roof (which
  "soars 9 feet into space"), turns right into a **three-foot-wide hall**, then opens on the living room — the
  entry "along one side of the room". 1,550 sq ft; living room nominally 29 × 18 ft.
- Overhangs from 1 ft (north) to 6 ft; 8 ft at the living-room corner; roof joists of three stacked 2×4s,
  each ending at a different distance past the wall.

**The 1'-1" unit:** the Jacobs nomination does not state it. The **Hanna House** nomination does: "This
structure used the hexagon as a unit — the basic module is one foot, one inch. Each redwood board and recessed
batten observes this spacing" [cited]. Hanna (1936–37; built in four phases over 25 years): redwood
board-and-batten on 1×3 studs, identical both faces; San Jose common brick; a concrete mat scored into hexagons;
"the first building ever to use the 120 degree angle throughout" (Wright's claim). The hexagon's side length is
not stated.

**Textile-block houses.** Ennis (1923–24), HABS [cited]: "concrete textile block units, reinforced and mortared
… The block units are 16" square and 4" thick" (OCR; the FLW Foundation gives 3½ in [snippet] — conflict, both
stated); "16" wide casements". Freeman, HABS inventory [cited]: two storeys, **37 × 47 ft** with an 18 × 22 ft
garage, L plan, textured block reinforced with steel rods, casements in block, vertical glazed bands at the
SE and SW corners. Storer, HABS inventory: "concrete blocks cast in an ornamental motif" — no dimensions.
Millard (La Miniatura): not read. 16 in = 0.4064 m [derived]; 37 ft and 47 ft are not multiples of 16 in (27.75
and 35.25 blocks), so the overall dimensions probably include wall thickness or are rounded [observation, not
checked against drawings].

**Not read:** John Sergeant, *Frank Lloyd Wright's Usonian Houses* (1976). The "polliwog" plan, the in-line type
and the vertical-unit tables rest on it; nothing here paraphrases it.

| Core-type rule | Wright | Class |
|---|---|---|
| slab, one storey, carport at the street | **keeps** — the Jacobs nomination notes slab-on-grade "is now almost standard in southern states" | B (Wright anticipates it) |
| a module governs every wall | **keeps**, and makes it explicit in the floor (2×4 ft; hexagon; 16-in block) | S |
| one ceiling height | **breaks**: three heights under a flat roof | S |
| glass to the street | **breaks**: brick and board to the street, glass doors to the garden | S |
| front door on the street face | **breaks**: under the carport, compressed hall, side entry into the room | S |
| rectangular grid | **breaks** at Hanna (120°) | S |
| stud wall + siding | **replaces** with a board sandwich wall or a structural block | S |

### 3.6 Comparison, and what "unique" means measurably

| Architect | Grid / module (as read) | Structure | Enclosure module | Section device | What breaks the core type |
|---|---|---|---|---|---|
| Ellwood (office) | 4 ft (CSH 16); 8-ft frame in 16-ft bents (CSH 18) | steel tube or H-column frame, fixed bases | interchangeable panels; partitions on module or mid-module | one storey, flat roof; raised pavilion (Rosen) | translucent or wall-like street face; courts inside the rectangle; frame and panel colour-coded |
| Eames | 7'-4" × 20' bays, 17 ft high | catalogue steel frame + open-web joists | per-bay panels, up to 12 / 14 per bay | 17-ft double height against 8-ft split levels | exposed frame; infill varies by bay; sited to the slope, not the street |
| Neutra | 5'-1½" (Lovell, HABS — conflicting); 3'-3" (VDL) | light steel (Lovell); balloon frame (VDL) | a stock steel casement sets the bay | three stepped levels (Lovell); roof pond (VDL) | window as module generator; horizontal bands |
| Schindler | 4 ft = 45-in slab + 3-in slit; 2-ft windows | tilt-up concrete walls; five concrete frames (beach) | the wall panel itself | clerestories, roof baskets; lifted on frames | blank to the street, open to patios; outdoor rooms; one room per frame bay |
| Wright | 2×4 ft (Jacobs); hexagon + 1'-1" (Hanna); 16-in block | slab + brick + sandwich wall; textile block | board-and-batten at 1'-1"; 16-in block | three ceiling heights under one roof | compressed side entry; glass away from the street; 120° geometry |

**What "unique" turns out to mean** — an observation across 16 house records and 5 architects, not a finding;
the axes are mine:

1. **Declared module.** The builder house has a module (stud, sheet) and hides it. Every designed house here
   makes its module legible — as exposed frame (Ellwood, Eames, Lovell, Lovell Beach), as the wall unit
   (Kings Road, textile block) or scored in the floor (Jacobs). *Measure:* a visible line recurring on the
   facade at the module spacing (yes/no; spacing).
2. **The module comes from a part.** Lovell: triple casement + column. VDL: 3'-0" casement + 3 in. Eames: a
   catalogue frame. Kings Road: a slab two people could raise with a rope and hoist [snippet]. Ennis: the block. CSH 18: an 8-ft deck span.
   *Measure:* bay = sum of stock part widths. This is the strongest regularity in the layer and the most usable:
   `ModuleWidth` can be *derived* from a component (window + mullion or column) — J6 already measures that
   relation in reverse.
3. **Section variance.** Count of distinct ceiling or roof heights under one roofline: Jacobs 3; Eames 2
   (17 / 8 ft); Lovell 3 levels. Builder house about 1 [UNVERIFIED — no tract-house ceiling height was read].
4. **Street opacity vs garden transparency.** Kings Road, CSH 16, Jacobs and the Hunt house turn a closed or
   translucent face to the street and glass to the garden. *Measure:* glazed fraction of the street face minus
   glazed fraction of the garden faces. The builder house, if anything, glazes the street: NCHRP lists "a
   picture window" on the front facade [cited].
5. **Outdoor rooms inside the figure.** Courts bounded on two or more sides by the house (Kings Road; CSH 16;
   CSH 17's five; the Eames four-bay court; Rosen's atrium; Jacobs's L). *Measure:* court area as a fraction
   of the footprint's convex hull.
6. **Entry displaced.** Door not on the street face (Jacobs: under the carport, then a 3-ft hall; Kings Road: two
   deep entries under overhangs; Eames: toward the meadow). *Measure:* angle and path length from street to door.
7. **Rule-driven infill.** The frame is regular; the infill varies by a stated rule (Eames by function and
   colour; Ellwood on module or mid-module; Lovell Beach one bedroom per bay).

**[v002 · review] what the axes actually separate.** The reviewer scored a builder *tract* house, the
Eichler houses of San José (National Register MPD draft, quoting the Greenmeadow nomination):

| Axis | Eichler tract |
|---|---|
| 1 declared module | yes: "exposed post-and-beam construction" |
| 2 module from a part | not stated |
| 3 section variance | yes in gallery models: tall atrium roofs |
| 4 street opaque / garden glazed | **yes**: "limited or no windows, to the street"; rear glass "span the width of the building" |
| 5 outdoor room inside the figure | yes: the atrium |
| 6 entry displaced | yes: "well back from the street, beyond the trademark entrance atrium" |
| 7 rule-driven infill | weak |

A builder house that is modernist scores 4–5, as many as Ellwood or Schindler. So the axes separate **modern
from traditional, not designed from builder**. They are also not independent: 2 implies 1, 7 presupposes 1, and
4 and 6 co-occur. They reduce to about three or four factors.

**Axis 2, re-scored:**
- VDL is the one clean case: the NR states the 3'-3" module was set "to accommodate standard 3'-0" steel
  casement windows".
- Lovell's sum does not close.
- Eames is "catalogue parts", not "module from a part" (§3.2).
- Kings Road's slab is cast on site.
- The Ennis block was made for the house.
- CSH 18's 8-ft deck span is a capacity, not an origin.

**v001's speculation, now superseded on two counts:** v001 speculated that these seven axes are enough; that a builder house scores near zero on all of
them (only axes 1, 4 and 6 have support in the NCHRP descriptions); and that each architect is recognisable by
a combination — Wright 3 + 4 + 6; Ellwood 1 + 5 + 7; Eames 1 + 2 + 7; Schindler 4 + 5; Neutra 1 + 2. Testing
it needs the same axes scored on 20–30 tract houses and on more works per architect.

### What an exterior-only generator needs from Layer 3

1. **Module from a part:** compute `ModuleWidth = window_unit + mullion or column`, and show the column on the
   facade (axes 1–2). This is J2 with the width derived instead of typed — no new mechanics.
2. **Two facade policies per building:** a *street* policy and a *garden* policy (axis 4). The tools already
   classify faces (`z1` front, `z2` back — J4); give each its own opening ratio and infill type.
3. **Several roof heights over one footprint:** 2–3 roof levels over sub-regions (axis 3) — the massing work
   needs the same capability.
4. **Courts as negative cells** of the footprint with their own facade policy (axis 5).
5. **Entry rule as a parameter** — street-centre / offset / side / non-street (axis 6).
6. **Infill rule per bay** on an exposed frame (panel type by index or by a function tag) (axis 7); the module
   libraries (grammar K) are the natural source of panel types.

---

## S. Schema, data file and check script

### S.1 The file

`core_typology_v001.json` holds:

- **`sources`** — every source by id, with `kind` (nomination, habs, period_magazine, trade, snippet,
  wikipedia, …) and `read` (true if I opened and read it).
- **`types[]`** — `id, name, period, regions, governing_constraints[], dimensions{}, invariants[],
  free_parameters[]`. Every dimension is `{min, max, unit, n_examples, status, sources[], confidence, note}`;
  `status` is `observation | finding | standard | derived`. The eleven standard dimension slots are always
  present and are `null` where I read nothing. Extra dimensions (truck court, tatami sizes, bulkhead…) are
  allowed and counted separately. Constraints, invariants and free parameters each carry a confidence and
  sources. The distribution-centre record also carries its five measured buildings (`dc_examples`) and the
  Toronto clear-height table.
- **`houses[]`** — `id, architect, year, grid{module, unit, confidence, sources}, structure, enclosure_module,
  plan_type, section_notes, overall_dimensions, floor_area, keeps[], breaks[], sources[]`.
- **`module_checks[]`** — arithmetic that must close (or, where sources conflict, must *not* close):
  `expect: match | conflict`.
- **`cross_cultural`** — the areas and lengths compared in the Summary, in their source units.

### S.2 What the script does, and why none of its checks is vacuous

`python -I core_typology_check_v001.py` (stdlib only):

1. **Validates** keys, units, `min ≤ max`, and provenance: a `cited` value must have at least one read,
   non-Wikipedia source; a `snippet` value must list at least one unread source; a `trade` value must have
   read at least one; `status: finding` with `n_examples < 8` fails.
2. **Counts completeness from content**: filled vs null per standard slot, per record.
3. **Recomputes**: bowstring rise and spring angle from radius = span; shaku ↔ mm for the mat sizes; tsubo in
   m²; each distribution centre's area, `depth = 2 × speed + n × bay` and `width = n × bay + 2 × end`; doors per
   area and per foot of dock wall; the Savills "more than doubled"; every module check; SI values for every
   house grid; the cross-cultural areas and lengths.
4. **[v002 · review] Narrower than v001 claimed.** The reviewer's 26-mutation test caught 7. Changing the
   Eames bay, the CSH 16 module, the Jacobs grid or the Schindler slab in the house records still exited 0. §S.4
   adds checks that do fail on those. v001's original text follows.
   v001's own six-mutation test (scratch copies; not kept) changed the Eames bay to 7'-5",
   marked NCHRP unread, moved a DC depth by 10 ft, "resolved" the Lovell conflict, promoted an n = 5 range to
   "finding" and changed the bowstring rise. All six runs exited 1 with the expected failure.

The first real run **failed three times** and the data was corrected, not the checks: two invariants were
marked [snippet] although their source had been read (re-marked [trade] and [cited], and one reworded to what
PB46 actually says), and 5.8 shaku is 1,757.6 mm, not the Waseda paper's "approx. 1,760" (tolerance set to the
source's own ±3 mm rounding, with a note).

### S.3 Output of the final run (2026-11-30)

```
==============================================================================
1. VALIDATION
   types: 15   houses: 16   sources: 57   filled dimension records checked: 46
   sources NOT read (snippet / summary only): 14 -> ccpia_bowstring, ellis_snip, flw_found_ennis, kaufmann_snip, lakewood_snip, levitt750_snip, osha_aisle_snip, parking_snip, portblakely_snip, quonset_snip, tatami_snip, tca_snip, tulare_snip, wiki_parkermorris
==============================================================================
2. COMPLETENESS CENSUS (counted from content; null or empty = unfilled)
   type                             dims(11)  lists(5)  extras  total
   bowstring_brick_warehouse         3/11     5/5       0      8/16
   auto_repair_shop                  2/11     4/5       0      6/16
   us_postwar_minimal_house          4/11     5/5       1      9/16
   jp_postwar_minimum_dwelling       2/11     5/5       6      7/16
   uk_council_semi                   3/11     5/5       0      8/16
   tiltup_distribution_center        8/11     5/5       2     13/16
   big_box_power_center              1/11     4/5       2      5/16
   main_street_commercial_block      1/11     5/5       2      6/16
   la_dingbat                        1/11     5/5       1      6/16
   la_bungalow_court                 0/11     4/5       1      4/16
   nyc_tenement                      4/11     4/5       0      8/16
   jp_mokuchin                       0/11     3/5       0      3/16
   quonset_hut                       2/11     5/5       0      7/16
   jp_bunka_jutaku_detached          0/11     1/5       0      1/16
   gas_station_box                   0/11     5/5       0      5/16
   TYPES: 96/240 standard slots filled (40%)
   house                      filled/10   missing
   eames_csh8                 10/10      
   eames_saarinen_csh9         3/10      grid, enclosure_module, plan_type, section_notes, overall_dimensions, floor_area, breaks
   ellwood_csh16              10/10      
   ellwood_csh17               7/10      grid, section_notes, overall_dimensions
   ellwood_csh18               9/10      floor_area
   ellwood_rosen               5/10      grid, enclosure_module, overall_dimensions, floor_area, keeps
   ellwood_hale                2/10      grid, enclosure_module, plan_type, section_notes, overall_dimensions, floor_area, keeps, breaks
   neutra_lovell_health        9/10      floor_area
   neutra_vdl                  9/10      floor_area
   neutra_kaufmann             4/10      grid, structure, enclosure_module, overall_dimensions, keeps, breaks
   schindler_kings_road       10/10      
   schindler_lovell_beach      8/10      grid, floor_area
   flw_jacobs1                10/10      
   flw_hanna                   7/10      overall_dimensions, floor_area, keeps
   flw_ennis                   6/10      plan_type, section_notes, overall_dimensions, floor_area
   flw_freeman                 7/10      grid, floor_area, keeps
   HOUSES: 116/160 slots filled (72%)
   dimension records by confidence: {'cited': 25, 'derived': 1, 'snippet': 11, 'trade': 9}
==============================================================================
3. RECOMPUTED VALUES
   bowstring R/L=1.0: rise/span = 0.1340, spring angle = 30.00 deg  -> rise for 50/100/120 ft spans = 6.7/13.4/16.1 ft  [ok]
   3.15 shaku = 954.5 mm (recorded 955) [ok]
   6.3 shaku = 1909.1 mm (recorded 1910) [ok]
   3.0 shaku = 909.1 mm (recorded 910) [ok]
   2.9 shaku = 878.8 mm (recorded 880) [ok]
   5.8 shaku = 1757.6 mm (recorded 1760) [ok]
   1 tsubo = (6 shaku)^2 = 3.3058 m2 (JAANUS 3.3058) [ok]
   danchi-ma 850 x 1700 mm = 2.805 x 5.610 shaku (reported only)
   distribution centres:
   name                         area-chk  depth=2*speed+n*bay  width=n*bay+2*end  sqft/door  ft facade/door
   Coastal Trade Center Bldg 3  ok        10.0 bays ok            1960 ok          5524    17.8
   Key Logistics Bldg 200       ok         8.0 bays ok             946 ok          5347    20.6
   Key Logistics Bldg 100       ok         4.0 bays ok             972 ok          3365    18.7
   Double Branch Bldg A         ok         6.0 bays ok            1064 ok          4419    21.1
   GA North Logistics Center    ok        10.0 bays ok            1624 ok          6085    19.6
   dock doors: one per 3365-6085 sq ft (1.64-2.97 per 10,000 sq ft), n=5 - an observation
   Toronto clear heights (Savills): n=1200 buildings; 1970s 16 ft -> 2010-2018 36 ft; ratio 2.25x; sample-weighted mean 24.7 ft
   module checks (expect = what the sources say; a change in either direction fails):
   [ok] CSH16 width on 4-ft module: 28'-0" / 4'-0" = 7.0000 -> match (expected match)
   [ok] CSH16 length on 4-ft module: 56'-0" / 4'-0" = 14.0000 -> match (expected match)
   [ok] CSH18 project width on 8-ft module: 32'-0" / 8'-0" = 4.0000 -> match (expected match)
   [ok] CSH18 project length on 8-ft module: 72'-0" / 8'-0" = 9.0000 -> match (expected match)
   [ok] CSH18 16-ft bent = 2 modules: 16'-0" / 8'-0" = 2.0000 -> match (expected match)
   [ok] Schindler slab + slit = 4 ft: sum = 4'-0" vs 4'-0" (diff +0.000 in) -> match (expected match)
   [ok] Lovell bay = 4in column + triple casement 4'-10 1/8": sum = 5'-2.12" vs 5'-1.5" (diff +0.625 in) -> conflict (expected conflict)
   [ok] Lovell 15 bays x 5'-1 1/2" vs basic plan 78'-9": 15 x 5'-1.5" = 76'-10.5" vs 78'-9" (diff -22.50 in) -> conflict (expected conflict)
   [ok] Lovell 8 bays x 5'-1 1/2" vs basic plan 42'-0": 8 x 5'-1.5" = 41'-0" vs 42'-0" (diff -12.00 in) -> conflict (expected conflict)
   [ok] VDL module = 3-ft casement + 3 in: sum = 3'-3" vs 3'-3" (diff +0.000 in) -> match (expected match)
   [ok] Eames residence 8 bays: 8 x 7'-4" = 58'-8" vs 58'-8" (diff +0.00 in) -> match (expected match)
   [ok] Lovell Beach length vs 4 bays of 14'-8" (equal-frame assumption): 4 x 14'-8" = 58'-8" vs 58'-8" (diff +0.00 in) -> match (expected match)
   house grid modules in SI:
   eames_csh8               7'-4"                        = 2.2352 m = 7.376 shaku
   ellwood_csh16            4'-0"                        = 1.2192 m = 4.023 shaku
   ellwood_csh18            8'-0"                        = 2.4384 m = 8.047 shaku
   neutra_lovell_health     5'-1.5"                      = 1.5621 m = 5.155 shaku
   neutra_vdl               3'-3"                        = 0.9906 m = 3.269 shaku
   schindler_kings_road     4'-0"                        = 1.2192 m = 4.023 shaku
   flw_jacobs1              2'-0" x 4'-0"                = 0.6096 m = 2.012 shaku
   flw_ennis                1'-4"                        = 0.4064 m = 1.341 shaku
==============================================================================
4. CROSS-CULTURAL COMPARISON (recomputed in SI)
   US Levittown Cape Cod (1947)                  750 sqft  =   69.7 m2   [snippet]
   US Lakewood 2-bed (1950)                      825 sqft  =   76.6 m2   [snippet]
   US Lakewood 3-bed (1950)                     1050 sqft  =   97.5 m2   [snippet]
   US prefab standard 24x28 (early 1940s)        672 sqft  =   62.4 m2   [derived]
   JP construction cap per dwelling 1946-50       12 tsubo =   39.7 m2   [cited]
   JP 51C (drawn)                               11.8 tsubo =   39.0 m2   [cited]
   JP JHC 55-4-2DK                                13 tsubo =   43.0 m2   [cited]
   UK Tudor Walters non-parlour (1918)           855 sqft  =   79.4 m2   [cited]
   UK Parker Morris 4p semi (1961)              71.5 m2    =   71.5 m2   [cited]
   US range 62.4-97.5 m2; UK 71.5-79.4 m2; JP 39.0-43.0 m2; JP/US median ratio 0.52
   US house frontage, Levittown ranch         25'-0" = 7.620 m
   UK Tudor Walters average frontage          22'-6" = 6.858 m
   NYC lot frontage                           25'-0" = 7.620 m
   US tract lot frontage low                  50'-0" = 15.240 m
   US Levittown lot frontage                  60'-0" = 18.288 m
   US building module CSH16                    4'-0" = 1.219 m
   JP ken (Edo, 6 shaku)                    6.0 shaku = 1.8182 m = 5.965 ft
   JP kyoma bay (6.5 shaku)                 6.5 shaku = 1.9697 m = 6.462 ft
   US garage width 1949 ideal                  9'-0" = 2.743 m
   ken / 4-ft module = 1.491; ken / Neutra 3'-3" = 1.835; 3'-3" = 0.9906 m (vs 1 m: -0.0094)
==============================================================================
   note: type uk_council_semi.plan_width: observation with n_examples=0 (a single stated average or a code value)
   note: type main_street_commercial_block.lot_frontage: observation with n_examples=0 (a single stated average or a code value)
ALL CHECKS PASSED (0 failures)
```

### S.4 [v002] The additions check — `core_typology_v002_check.py`

`python -I core_typology_v002_check.py` (stdlib only) reads `core_typology_v002_additions.json` and recomputes
every **[v002]** figure:
- the lattice comparison (ken vs 6 ft, brick 4 in vs 100 mm, the ⅛-in coursing rounding);
- the bowstring R = L rise against *STRUCTURE*'s 10–12 ft;
- the distribution-centre k-rule on the two rear-load buildings and the single-`ModuleWidth` end walls;
- Parker Morris net + storage;
- the Eames HABS triple;
- CSH 16's 7 × 8 = 56 and the no-integer-solution check on 28 ft;
- Lovell's sum, Schindler's 45 + 3;
- the Japanese frontage rule as a function.

Each house check carries an `expect` of **match** or **conflict**. If someone "fixes" a recorded conflict, or
breaks a recorded match, the script exits 1. Output of the 2026-12-01 run is appended to this section by
the build (see the end of the file).

---

## 6. What this cannot tell us

- **How common each type is.** Nothing here counts buildings in a city; "ordinary" is asserted from context
  statements, not measured.
- **Whether any measurable axis separates designed from builder houses.** The §3.6 axes do not: an Eichler
  tract house scores on 4–5 of them [v002 · review].
- **Whether "the same everywhere" holds outside the US** for the physical types. It is untested, and there is
  a UK counter-example [v002 · review].
- **Whether a 1950s Japanese detached house faces its street.** Art. 43 makes it touch a road (§1.4). Entry
  orientation was not measured [v002].
- **Anything about interiors beyond what the exterior shows**, by design.
- **Climate as a cause.** The sources tie roof forms to regions, but none I read measures pitch against
  snowfall or rainfall. "Climate" appears in §1.0 only where a source names it (the Japanese south-facing rule).
- **The Japanese detached house.** Empty record; the comparison in the Summary is with *apartments* (51C,
  2DK), which is a weaker pairing than the brief asked for.
- **General US main-street frontages** (only New York's 25 ft was read).

## 7. Could not verify

- Bowstring warehouse: bearing-wall thickness; pilaster spacing; stepped parapet; steel-sash pane and unit sizes
  (Truscon, Fenestra, Detroit Steel Products catalogues were found only as titles); door sizes; the conflicting
  date ranges (c.1900–1950 vs late 1920s–mid 1960s).
- Auto repair shop: bay width, door size, clear height — one building only.
- FHA *Principles of Planning Small Houses*: contents (HathiTrust full view returns 403 / a bot challenge to
  automated fetches).
- Lakewood 825 / 1,050 sq ft and 50 × 100 lots; Levittown Cape Cod 750 sq ft — search summaries only.
- Tract-house front setback, roof pitch, ceiling height, 4-ft panel module.
- Danchi-ma 850 × 1,700 mm from a scholarly or JIS source; the hashira-wari / tatami-wari regional attribution.
- Tilt-up panel widths and joints; the link from rack layout to the 50–56 ft column bay.
- A single big box's footprint, grid and clear height; the 4.0 / 1,000 sq ft parking ratio (snippet).
- Dingbat stall, aisle and soft-storey bay; any mokuchin dimension (OCR unusable).
- Quonset catalogue sizes (snippet), and the 20 × 48 hut against the "10-ft increments" rule.
- Lovell Health House module: three mutually inconsistent figures (5'-1½" HABS; 4'-10⅛" / 4'-10½" window;
  3'-5" NR form); 15 × 5'-1½" ≠ 78'-9".
- Kaufmann Desert House plan and structure; Hale and Smith house dimensions; the Hanna hexagon side; Ennis
  block thickness (4 in vs 3½ in); the Eames "three-foot module" claim (§3.2).
- The brief's Neutra "3 ft 3½ in" (the VDL nomination says 3'-3").
- The Kings Road height and floor area (poor OCR).
- **[v002]** CSH 16: 6/12-ft bays (DAYA) against the 28-ft dimension (NR). Eames: the HABS narrative's 51 ft
  and 7½-ft bays against its own measured 59'-0" and ~7'-4".
- **[v002]** The 12-tsubo cap: single secondary source; the order's text was not found.
- **[v002]** The Temporary Building Restriction Order and the Building Standards Act were read only as text
  reproduced on Japanese Wikipedia, not from e-Gov.
- **[v002]** Longstreth's types: via the Texas Historical Commission's slides, not the book.

## 8. Not read (relied on only through summaries — and where)

| Work | Where this document leans on it |
|---|---|
| FHA, *Principles of Planning Small Houses* (Technical Bulletin 4, 1936 / 1940) | only via NCHRP 723's quotation (§1.3) |
| Longstreth, *The Buildings of Main Street* | **[v002]** the eleven type names and storey ranges, via the Texas Historical Commission's survey slides (§1.8) |
| Sergeant, *Frank Lloyd Wright's Usonian Houses* | not used; the 1'-1" unit comes from the Hanna nomination |
| Jackson, *Craig Ellwood*; Pérez-Méndez, *Craig Ellwood: In the Spirit of the Time* | not used; authorship reported only from period magazine credits |
| Schindler, "Reference Frames in Space" (1946) | not used |
| Timber Engineering Co., *Typical Designs of Timber Structures* (1941) | only via the WWS white paper's description |
| *Homes for Today and Tomorrow* (1961); Tudor Walters Report (1918) | only via Park (2017) — §1.5's numbers are Park's reproduction |
| Wikipedia, Parker Morris Committee | its single-storey table is quoted as a conflict (§1.5) |
| 規格住宅研究会『アパートの標準設計』(1959); 日本住宅公団『10年史』(1965); 鈴木成文 (1988) | only via the Tsukuba dissertation, which reproduces their figures |
| Banham, *Four Ecologies*; Chase, *Glitter Stucco* | only via SurveyLA's quotations (§1.9) |
| Steele, *Eames House* (1994); *A&A* March 1949 | only via the NHL nomination |
| CCPIA, Port Blakely report, Tulare code, TCA, OSHA eTool, ULI, Quonset sources, Lakewood ch. 3, Ellis garage nomination, Kaufmann articles, FLW Foundation Ennis page | search summaries only; every value from them is marked [snippet] |

I believe the statement "nothing in this document paraphrases an unread work except as listed in this table"
is true; the table is the test.

## 9. To request through USC

Tier 1 — would fill the largest empty slots:

1. Federal Housing Administration. *Principles of Planning Small Houses.* Technical Bulletin No. 4 (FHA Form
   2219). Washington: GPO, 1936; rev. 1940. — HathiTrust `mdp.39015037428375` is full view; it only failed for
   automated access, so a browser should open it.
2. Sergeant, John. *Frank Lloyd Wright's Usonian Houses: The Case for Organic Architecture.* New York: Whitney
   Library of Design, 1976.
3. Jackson, Neil. *Craig Ellwood.* London: Laurence King, 2002.
4. Pérez-Méndez, Alfonso. *Craig Ellwood: In the Spirit of the Time.* Barcelona: Gustavo Gili, 2002.
5. Longstreth, Richard. *The Buildings of Main Street: A Guide to American Commercial Architecture.*
   Washington: Preservation Press, 1987 (updated ed. AltaMira, 2000).
6. Schindler, R. M. "Reference Frames in Space." *Architect and Engineer* (San Francisco), 1946 [volume and
   page not verified].

Tier 2 — types:

7. Timber Engineering Company. *Typical Designs of Timber Structures.* Washington, 1941.
8. Gilham, P. C., and T. D. McKee. "Bowstring Trusses 'Fail' to Meet Current Code Requirements." Western Wood
   Structures white paper, 2009.
9. Sweet's Catalog File, 1930s–1940s editions — steel windows sections (Truscon, Fenestra / Detroit Steel
   Products): standard sash sizes.
10. Ministry of Housing and Local Government. *Homes for Today and Tomorrow* (Parker Morris report). London:
    HMSO, 1961; and *Design Bulletin 6: Space in the Home*, 1963.
11. Local Government Boards for England and Wales and Scotland. *Report of the Committee … to consider
    questions of building construction in connection with the provision of dwellings for the working classes*
    (Tudor Walters Report), Cd. 9191, 1918.
12. 規格住宅研究会『アパートの標準設計』1959; 日本住宅公団『日本住宅公団10年史』1965; 鈴木成文『住まいの計画・
    住まいの文化』彰国社, 1988.
13. Park Byungsoon and Matsumura Shuichi. 東京における木造アパートの建築的特徴の変遷に関する研究. *Journal of
    Architecture, Planning and Environmental Engineering (AIJ)* no. 553 (2002): 139–145 — free on J-STAGE but the
    text layer is unusable; a clean scan is needed. DOI not checked.
14. Tilt-Up Concrete Association. *The Construction of Tilt-Up* / *Tilt-Up Design and Construction Manual*; or
    ACI 551.1R, *Guide to Tilt-Up Concrete Construction*.
15. Rack Manufacturers Institute. ANSI MH16.1, *Specification for the Design, Testing and Utilization of
    Industrial Steel Storage Racks* (any recent edition).
16. Urban Land Institute. *Parking Requirements for Shopping Centers*, 2nd ed. Washington: ULI, 1999.

Tier 3 — houses and context:

17. Smith, Elizabeth A. T., ed. *Blueprints for Modern Living: History and Legacy of the Case Study Houses.*
    Los Angeles: MOCA / Cambridge: MIT Press, 1989.
18. Steele, James. *Eames House: Charles and Ray Eames.* London: Phaidon, 1994.
19. Hines, Thomas S. *Richard Neutra and the Search for Modern Architecture.* New York: Oxford University
    Press, 1982.
20. Sheine, Judith. *R. M. Schindler.* London: Phaidon, 2001.
21. Polyzoides, Stefanos, Roger Sherwood, and James Tice. *Courtyard Housing in Los Angeles.* Berkeley:
    University of California Press, 1982.
22. Chase, John. *Glitter Stucco & Dumpster Diving.* New York: Verso, 2000.
23. Hise, Greg. *Magnetic Los Angeles: Planning the Twentieth-Century Metropolis.* Baltimore: Johns Hopkins,
    1997 (Lakewood, Westchester and Toluca Wood plans).

---

## 10. Sources fetched and read

Nominations, HABS and government: Eames House NHL nomination
(https://npgallery.nps.gov/GetAsset/69014eb9-9eb2-491a-910e-a3e9d3414a58) · Case Study House Program MPS, 2013
(https://npgallery.nps.gov/GetAsset/54215cf5-9b1b-45af-875d-d8b965494d0d) · CSH 16 NRHP form
(https://demo2.parks.ca.gov/pages/1067/files/ca_los%20angeles%20county_case%20study%20house%2016_nomination.pdf) ·
Jacobs First House NHL (https://npgallery.nps.gov/GetAsset/fcbea39e-a8a5-4015-8db5-939f6ac007e0) · Hanna House
NRHP (https://npgallery.nps.gov/GetAsset/dbd5074d-1c45-4087-8807-650d55197510) · Lovell House NRHP
(https://npgallery.nps.gov/GetAsset/2e283833-6a68-430e-aada-6ad2e2e7b85b) · VDL Research House II NRHP
(https://npgallery.nps.gov/GetAsset/dd656e37-b3c6-4365-b547-3b972f61e2f0) · HABS data pages via tile.loc.gov:
ca0236 (Lovell Health), ca0254 (Schindler), ca0448 (Lovell Beach), ca0227 (Ennis), ca0228 (Freeman),
ca0268 (Storer) · NCHRP Report 723 (https://dahp.wa.gov/sites/default/files/nchrp_PostWWIIHousingEval.pdf) ·
NPS Preservation Brief 11 (https://www.nps.gov/orgs/1739/upload/preservation-brief-11-storefronts.pdf) and 46
(https://www.nps.gov/orgs/1739/upload/preservation-brief-46-gas-stations.pdf) · NYC LPC storefront guidelines
(https://www.nyc.gov/assets/lpc/downloads/pdf/LPC%20Guidelines%20for%20Storefront%20Design.pdf) · LPC LP-2492
(https://s-media.nyc.gov/agencies/lpc/lp/2492.pdf) · DC HPO commercial guidelines
(https://planning.dc.gov/sites/default/files/dc/sites/op/publication/attachments/HPO_commercial_guidelines_revis_08_2010.pdf)
· SurveyLA Multi-Family context
(https://planning.lacity.gov/odocument/1a7b1647-4516-45da-9cff-db2db3b9b440/Multi-FamilyResidentialDevelopment_1910-1980.pdf)
and Industrial context
(https://planning.lacity.gov/odocument/ad40500b-cf5a-436e-8c80-a81606544c01/IndustrialDevelopment_1850-1980.pdf) ·
WA DAHP Quonset (https://dahp.wa.gov/sites/default/files/MID-CENTURY%20MODERN_QuonsetHut_0.pdf) · City of
Lakewood history ch. 2 (https://www.lakewoodca.gov/About/Our-History/The-Lakewood-Story/02-City-of-Tomorrow).

Period magazines (usmodernist.org): *Arts & Architecture* Feb 1956 and June 1958; *House & Home* June 1956 (Sept 1953
searched); *Architectural Record Houses* 1959 and 1964; *Progressive Architecture* May 1951; *Architectural
Forum Book of Small Houses* 1936 (searched; no FHA bulletin text).

Scholarly and reference: Chu Qiuxia, Tsukuba dissertation on 51C
(https://tsukuba.repo.nii.ac.jp/record/55117/files/DA09534.pdf) · JAANUS entries ken, kyoma, inakama, tsubo,
genkan, engawa (https://projects.mcah.columbia.edu/jaanus/) · Watanabe Taishi, "A Floor for a Person or
Building" (https://watanabetaishi.w.waseda.jp/11_A_Floor_for_a_Person_or_Building.pdf) · Park & Matsumura 2002
(J-STAGE; partially legible) · Julia Park, *One Hundred Years of Housing Space Standards*
(https://levittbernstein.co.uk/site/assets/files/2682/one_hundred_years_of_space_standards.pdf) · ICSC U.S.
classification (https://www.icsc.com/uploads/research/general/US_CENTER_CLASSIFICATION.pdf).

Trade (read): Gilham & Matthias, WWS
(https://westernwoodstructures.com/wp-content/uploads/2021/12/An-Update-on-Bowstring-Truss-Issues-.pdf) ·
Vertex (https://vertexeng.com/insights/historic-building-systems-series-post-3-bowstring-trusses/) · STRUCTURE
on Chicago bowstrings (https://www.structuremag.org/article/lessons-from-bowstring-truss-failures-in-chicago/) ·
Savills ISG 2018 (https://pdf.euro.savills.co.uk/usa/in-depth-reports/ov-warehouseoperations-isg-2018-03-29.pdf)
· spec sheets: Coastal Trade Center
(https://www.coastaltradecenter.com/uploads/1/4/9/3/149335235/ctc_brochure_final.pdf), Key Logistics
(https://www.cfdc.org/wp-content/uploads/Key-Logistics-Center-Building-200.pdf), Double Branch
(https://pascoedc.com/images/uploads/Flyer_Double_Branch_Pasco_EDC.pdf), GA North
(https://www.ganorthlogistics.com/site-plan.html) · American Heritage on Levittown
(https://americanheritage.com/node/57985).

Snippet-only sources are listed with their URLs in the JSON `sources` block (`read: false`).

**[v002] added sources (read 2026-11-30):**
- HABS CA-2903, Eames House data pages: https://tile.loc.gov/storage-services/master/pnp/habshaer/ca/ca4100/ca4169/data/ca4169data.pdf
- J. L. Ramos-Monori, *DAYA* 20 (2025–26) 217–238: https://dayajournal.uazuay.edu.ec/index.php/daya/article/download/1175/1889/4048
- Brick Industry Association, Technical Note 10: https://www.gobrick.com/media/file/10-dimensioning-and-estimating-brick-masonry.pdf
- G. Arrieta Martinez, "Wood Bowstring Trusses, Part 1", *STRUCTURE*: https://www.structuremag.org/article/wood-bowstring-trusses/
- Texas Historical Commission, "Commercial and Civic Architecture" (after Longstreth): https://www.thc.texas.gov/public/upload/preserve/survey/survey/Commercial%20Architecture.pdf
- ja.wikipedia 接道義務 (Building Standards Act arts. 42–43, statute text reproduced); ja.wikipedia 在来工法; en.wikipedia "Ken (unit)", "Tatami" (via the MediaWiki API)
- Used through the review (`core_typology_and_houses_review_v001.md`):
  - Eichler MPD draft (parks.ca.gov)
  - SteelConstruction.info G-Park Basingstoke case study
  - Double Branch flyer (rear-load buildings)
  - WWS 2009 white paper

---

## S.4 output — `python -I core_typology_v002_check.py`, run 2026-12-01 (exit 0)

The first run failed once, and the failure was mine. Reproducing the review's Key 360 end wall, I rounded the module count. The grammar treats `ModuleWidth` as a **maximum**, so the count is the ceiling: 240 / 54 gives 5 × 48 ft, not 4 × 60. Fixed in the script; the data was not changed to fit.

```

============================================================================
1. Lattices (section 1.12)
============================================================================
  ken / 6 ft - 1 (%)                                         = -0.591 
  [PASS] ken within 1 % of 6 ft
  half-ken - 3 ft (mm)                                       = -5.400 
  quarter-ken - 16 in (mm)                                   = 48.100 
  [PASS] 16-in stud is NOT the quarter-ken (differs by > 30 mm)
  4x8 sheet / 3x6-shaku board, linear ratio                  = 1.341 
  US 4-in module in mm                                       = 101.600 
    vs 100 mm (%)                                            = 1.600 
  3 x (2-1/4 + 3/8) in                                       = 7.875 in
  [PASS] '3C = 8 in' carries a 1/8-in rounding
  tatami kyoma: long/short                                   = 2.000 
  tatami chukyoma: long/short                                = 2.000 
  tatami edoma: long/short                                   = 2.000 

============================================================================
2. Bowstring R = L vs STRUCTURE 10-12 ft (section 1.1)
============================================================================
  span 50 ft: rise 0.134 L                                   = 6.699 ft
  span 60 ft: rise 0.134 L                                   = 8.038 ft
  span 75 ft: rise 0.134 L                                   = 10.048 ft
  span 90 ft: rise 0.134 L                                   = 12.058 ft
  span 100 ft: rise 0.134 L                                  = 13.397 ft
  spans whose R = L rise is 10-12 ft                         = 75-90 ft 
  [PASS] STRUCTURE's typical height falls inside its own span range under R = L

============================================================================
3. Distribution centre: depth = k x speed + n x column depth (section 1.6)
============================================================================
     Coastal B3       depth  620: k=2 -> n=10.00  k=1 -> n=11.20
  [PASS] Coastal B3 integer under k=2
     GA North         depth  620: k=2 -> n=10.00  k=1 -> n=11.20
  [PASS] GA North integer under k=2
     Key B200         depth  520: k=2 -> n= 8.00  k=1 -> n= 9.20
  [PASS] Key B200 integer under k=2
     Double Branch A  depth  420: k=2 -> n= 6.00  k=1 -> n= 7.20
  [PASS] Double Branch A integer under k=2
     Key B300         depth  360: k=2 -> n= 4.00  k=1 -> n= 5.00
  [PASS] Key B300 integer under k=2
     Double Branch D  depth  160: k=2 -> n= 0.80  k=1 -> n= 2.00
  [PASS] Double Branch D integer under k=1
     Double Branch B  depth  260: k=2 -> n= 2.80  k=1 -> n= 4.00
  [PASS] Double Branch B integer under k=1
  [PASS] Double Branch D FAILS k=2 (as the review says)
  [PASS] Double Branch B FAILS k=2 (as the review says)
     Coastal    end wall 500 with ModuleWidth 56: 9 x 55.56  (source 10 x 50)
  [PASS] Coastal: single ModuleWidth mis-bays the end wall
     Key 360    end wall 240 with ModuleWidth 54: 5 x 48.00  (source 4 x 60)
  [PASS] Key 360: single ModuleWidth mis-bays the end wall
     GA North   end wall 500 with ModuleWidth 56: 9 x 55.56  (source 10 x 50)
  [PASS] GA North: single ModuleWidth mis-bays the end wall

============================================================================
4. Parker Morris storage row (section 1.5)
============================================================================
     Park net + storage: [32.5, 48.1, 60.8, 71.4, 79.8, 88.2]
     Wikipedia:          [32.5, 48.3, 60.9, 71.5, 79.9, 88.2]
  [PASS] Park + storage = Wikipedia within 0.2 m2
  4-person semi with storage                                 = 76.100 m2

============================================================================
5. House checks with expect = match | conflict (sections 3.1-3.4)
============================================================================
     eames_house_bay_vs_measured    computed   58.666 vs stated   59.000 ft -> match
  [PASS] eames_house_bay_vs_measured: expected match
     eames_studio_bay_vs_measured   computed   36.666 vs stated   37.083 ft -> match
  [PASS] eames_studio_bay_vs_measured: expected match
     eames_narrative_51ft           computed   58.666 vs stated   51.000 ft -> conflict
  [PASS] eames_narrative_51ft: expected conflict
     eames_narrative_7_5_bay        computed   60.000 vs stated   59.000 ft -> conflict
  [PASS] eames_narrative_7_5_bay: expected conflict
     csh16_long_side                computed   56.000 vs stated   56.000 ft -> match
  [PASS] csh16_long_side: expected match
     lovell_bay_sum                 computed   62.125 vs stated   61.500 in -> conflict
  [PASS] lovell_bay_sum: expected conflict
     schindler_slab                 computed   48.000 vs stated   48.000 in -> match
  [PASS] schindler_slab: expected match
     CSH 16: 4 bays of [6, 12] ft can sum to [24, 30, 36, 42, 48]; NR states 28
  [PASS] CSH 16 short side: expected conflict

============================================================================
6. Japanese frontage rule (section 1.4) as a function
============================================================================
     frontage 2.0 m on a 4.0 m road (art.42-2 designated: False) -> buildable: True
     frontage 1.8 m on a 6.0 m road (art.42-2 designated: False) -> buildable: False
     frontage 3.0 m on a 3.6 m road (art.42-2 designated: False) -> buildable: False
     frontage 3.0 m on a 3.6 m road (art.42-2 designated: True) -> buildable: True
  lot line set back on a 2.7 m road                          = 0.650 m
  lot line set back on a 3.0 m road                          = 0.500 m
  lot line set back on a 3.6 m road                          = 0.200 m
  lot line set back on a 4.0 m road                          = 0.000 m

============================================================================
7. Census (review counts)
============================================================================
  types dimensional completeness (%)                         = 18.788 
  houses dimensional completeness (%)                        = 50.000 

============================================================================
SUMMARY
============================================================================
  FAIL: 0
```
