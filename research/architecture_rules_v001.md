# Architecture Rules v001 — the facade and proportion rules, reduced to what a generator can apply

Research for the AssetBash building tools, study track **A1: the rules**.
2026-11-30. Companion to `building_plans.md` (August 2026, interior plans),
`roof_typology_and_math.md` (roofs) and `footprint_plan.md` (outline + edge
classification). A sibling track is studying **massing and the section**
(setbacks, base-shaft-capital as massing, podium/tower, zoning envelopes);
where a rule here has a massing consequence it is stated in one line and handed
over.

Arithmetic in this document marked **[derived]** is reproduced by
`architecture_rules_check_v001.py` in this folder. Its output is quoted in §12.

---

## Summary — the argument in one page

The building tools already do the mechanical part: footprint → walls →
repeating modules → openings, with ground / middle / top treated separately.
What makes the output read as *extruded* rather than *designed* is not a
missing style. It is that **the module, the bay and the opening are currently
independent numbers.** In every system studied here — Vitruvius, Palladio,
Vignola, Durand, Sullivan, Le Corbusier, Mies, Meier — they are **one number
seen at three scales**, and the whole craft is the rule that ties them together
plus the place where that rule is allowed to slip.

Reduced to a generator, the facade vocabulary is small:

```
  MODULE      one base length m (a column diameter, a mullion pitch, a panel)
  BAY         b = n * m                  (the bay is QUANTISED by the module)
  RHYTHM      a palindromic string over bay types   e.g.  A B B C B B A
  ZONES       a vertical string over storey types   e.g.  base | typical^k | attic
  SLACK       one designated element per run that absorbs misfit
              (corner contraction, Serliana side light, narrow end pane)
  CORNER      a distinct module type, never a stretched bay
```

Six things worth internalising, each with its evidence below:

1. **The bay is a multiple of the facade's smallest repeat, not an input.**
   Ware's *American Vignola* is explicit: Doric pier axes must be a multiple of
   1¼ diameters (the triglyph pitch), Ionic of ⅙ D (the dentil), Corinthian of
   ⅔ D (the modillion) [cited]. Seagram's 27'-9" bay holds exactly six 4'-7½"
   modules; 860–880 Lake Shore Drive's 21 ft bay holds four 5'-3" mullion
   pitches [cited; ratios derived]. Same rule, 2,000 years apart (§1.3, §3.1).
2. **Every system has a designated slack element.** Vitruvius contracts the
   corner intercolumniation for the triglyph (and calls it a false method)
   [cited]; Palladio's Basilica in Vicenza keeps the arch of the Serliana
   constant and lets the side openings vary to absorb unequal medieval bays
   [cited]; Mies's 860–880 has narrower panes beside each column, an A-B-B-A
   rhythm [cited]. **A generator that distributes misfit evenly across all bays
   is the single commonest reason procedural facades look wrong** (§1.8).
3. **Superposition is a scale series, not a stack of copies.** Each storey's
   order is ⅚ the scale of the one below (upper diameter of one = lower
   diameter of the next), axes stay vertical, walls step back [cited]. That is
   a per-floor module switch with vertical axis continuity — implementable
   today (§1.4).
4. **Ground / middle / top is a programme derivation, not a style.** Sullivan
   (1896) derives it from five functional zones and explicitly rejects the
   base-shaft-capital column analogy [cited]. Longstreth's eleven commercial
   "compositional types" are the practical enum of zonings [cited via a state
   preservation office] (§1.7, §6.4–6.5).
5. **Durand (1802–05) is the first procedural architecture, and his
   algorithm is four sentences long**: draw equidistant parallel axes; cross
   them; put walls on axes and columns on intersections; halve the
   inter-axis spacing and put doors, windows and arcades on the new axes —
   plan first, then section, and *"l'élévation n'est que le résultat de l'un
   et l'autre"* [cited, French original] (§6.1).
6. **The module is usually inherited from context.** Meier's Frankfurt museum
   takes the 17.60 m square of the neighbouring Villa Metzler, divides it by 16
   to get the 1.10 m enamel panel, and rotates the whole grid 3.5° to follow the
   river [cited]. That is a three-step computable chain — and the same move as
   §2.1 of `building_plans.md`, where parking sets the grid (§4.1).

The honest limit (§8): rules produce *correct* facades. They do not choose
*which* correct facade, and the canonical authors break their own rules in
their own worked examples — Vitruvius at Fano, Vignola in his own buildings
(Ware: *"He did not himself adhere closely to his own rules"* [cited]),
Mies at Barcelona (the "uniform 1 m grid" is a later redrawing; the stone
layout uses a changing module [cited]). Deviation must be a first-class,
site-driven feature, not noise.

---

## Relation to `building_plans.md` — what is new here

`building_plans.md` (2,680 lines, August 2026) is about **interior plans**:
grid / core / partition as three composing vocabularies, Vitruvius's
*symmetria* and the intercolumniation names (§5A.2), the domus and basilica as
plan and section types, the Palladian **plan** grammar (§6.1), and Le
Corbusier / OMA / MAD / Morphosis as plan operators (§5).

This document is about **exteriors and proportion**, and adds, without
repeating:

| New here | Where |
|---|---|
| The orders as a full module system, three authors side by side (Vitruvius, Palladio's *Quattro Libri* Book I, Vignola via Ware), with the numbers and where they disagree | §1.1–1.2 |
| Column height paired to intercolumniation (Vitruvius III.3 and Palladio I.13 both give it; the August doc lists spacings only) | §1.3 |
| Bay quantisation by triglyph / dentil / modillion pitch; the angle-triglyph problem as the original corner rule | §1.3, §1.8 |
| Superposition as a ⅚ scale series | §1.4 |
| The Roman arch / arcade bay and Palladio's opening, pier and window rules from Book I chs. 11, 13, 25 | §1.5–1.6 |
| Attic, rustication, wall-veil treatments, Serliana, temple front on a wall, symmetry and centre-bay rules | §1.7–1.10 |
| Le Corbusier re-read for a **facade** generator: regulating lines as a verification function; the Modulor series verified from *Modulor 2* (the August doc had it as [snippet]) | §2 |
| **Mies van der Rohe** (absent from the August doc) — bays, mullion modules, corner, plaza/lobby, pavilion vs tower, from federal and municipal designation documents | §3 |
| **Richard Meier** (absent) — panel modules per building, grid rotation angles, circulation as volume, material-by-geometry | §4 |
| OMA deepened only where it yields an exterior operator (stack/shift; facade/interior decoupling) | §5 |
| **Typology as theory** (Durand, Quatremère, Argan, Rossi, Moneo, Muratori, Conzen, Longstreth) and **typology as a data structure** — a TYPE record schema filled for 11 types | §6 |
| A consolidated rule / preference / signature table with a fourth column: what the generator must expose | §7 |

---

## 0. Confidence marks

Same scheme as `building_plans.md` §0, used identically:

| Mark | Meaning |
|---|---|
| **[derived]** | Follows from arithmetic on stated figures. Reproduced by the check script (§12). |
| **[cited]** | Read by me from a source fetched in this session — a primary text, a government designation document, or a scholarly paper. URL in §11. |
| **[snippet]** | Seen only in a search-engine summary of a source I could not open. Second-hand. |
| **[trade]** | From a magazine, blog, firm or vendor page I did read. Directionally right, not authoritative. |
| **[UNVERIFIED]** | Recalled, not read. Must be checked before it drives geometry. |

Two qualifications specific to this document:

- **Old texts were read through OCR.** Palladio (Ware's 1738 translation),
  Vignola (W. R. Ware's *American Vignola*, 1903/1904/1920 editions) and
  Durand (*Précis*, 1802) were read as Internet Archive OCR text. Where the OCR
  is garbled I say so; one figure (Palladio's Corinthian column height) is
  resolved against a second statement in the same book and flagged.
- **"[cited] via X"** means the fact is from a secondary scholarly source I
  read (e.g. Moneo on Quatremère), not from the primary, which I did not read.

---

## 1. The classical system as a facade and proportion system

`building_plans.md` §6.1 treats the Palladian *plan* grammar and states the
grammar's own limit: *"ground plans only — not façades."* This section supplies
what an exterior generator needs: the orders as a module system, the bay, the
opening, the storey and the corner.

Three authors are used throughout, and they must not be conflated:

| Author | Text read | Date | Character |
|---|---|---|---|
| **Vitruvius** | *De architectura*, Gwilt translation at LacusCurtius | c. 30–15 BC | Prescriptions, often as graduated tables. Self-contradicting in places (§5A.4 of the August doc; §1.3 here) |
| **Palladio** | *I Quattro Libri*, Ware's 1738 English translation (OCR) | 1570 | Says outright that his measures follow *"not so much … Vitruvius, as … the observations I have made on several antient edifices"* [cited, Book I ch. 12] — i.e. a **survey-derived** canon |
| **Vignola** | via W. R. Ware, *The American Vignola* Part I (1920 ed.) and Part II (1929 ed.) | 1562; Ware 1903 | The simplified teaching canon. Ware: *"Vignola's Orders are to be regarded only as an admirable standard … to be departed from … whenever there is any reason for doing so"* [cited] |

### 1.1 The module — three authors, three different base units

**This is the first trap for a generator.** "The module" is not one quantity.

| Author | Module | Subdivision | Source |
|---|---|---|---|
| Vitruvius, Doric temple | **front width ÷ 27** (tetrastyle diastyle) or **÷ 42** (hexastyle); column = 2 modules | — | [cited, IV.3.3–4] |
| Vitruvius, other orders | column lower diameter `D` | ratios of D or of column height | [cited, III.3, III.5] |
| Palladio, all orders except Doric | **`D`**, the lower diameter | **60 minutes** | [cited, I.13: *"The module shall be the diameter of the column at bottom, divided into sixty minutes"*] |
| Palladio, Doric | **`D/2`** | **30 minutes** | [cited, I.13: *"except in the Dorick Order, where the module is but half the diameter"*] |
| Vignola | **`D/2`** | **12 parts** (Tuscan, Doric) or **18 minutes** (Ionic, Corinthian, Composite) | [cited, Ware Pt I, Plate II] |
| Ware (recommended practice) | `D` | fourths and sixths, occasionally eighths and twelfths | [cited] |

⭐ **Generator rule:** store everything in **units of `D`** internally and
convert at the boundary. A table that says "Doric architrave = 1 module" means
`D` in Vitruvius's Book III sense, `D/2` in Palladio and Vignola. Getting this
wrong doubles the entablature.

Vitruvius's Doric front division **closes exactly** for the diastyle case
[derived]: with a triglyph 1 module wide and a metope 1½, one triglyph-plus-
metope pitch is 2½ modules; two triglyphs in each side intercolumniation and
three in the centre (IV.3.4, [cited]) give side axial spacing 3 × 2½ = 7½ and
centre 4 × 2½ = 10; plus one column width (2 modules, half at each end):

```
  tetrastyle:  7.5 + 10 + 7.5            + 2 = 27   ✓  (text: 27)
  hexastyle:   7.5 + 7.5 + 10 + 7.5 + 7.5 + 2 = 42   ✓  (text: 42)
```

⚠ **The systyle (monotriglyphic) case does not close** [derived]. One triglyph
per side intercolumniation and *"three triglyphs and three metopae"* in the
centre (IV.3.7–8, [cited]) give 5 + 7.5 + 5 + 2 = **19.5** for a tetrastyle
front; the text says **23**. Hexastyle: 29.5 vs the implied 35. The LacusCurtius
page marks the 27 and 42 with a symbol it does not explain; I could not check
whether the 23 is a known corruption. **Use the reconstruction (19.5), and
record that the text disagrees** — it is another instance of the August doc's
§5A.5 point that the canonical numbers do not always close.

### 1.2 The orders as a parametric table

Column height in diameters (including base and capital), entablature as a
fraction of column height, pedestal as a fraction of column height. All
[cited] unless marked.

| Order | Vitruvius col. H/D | Palladio col. H/D | Vignola col. H/D | Palladio entablature / col. H | Vignola entablature / col. H | Palladio pedestal | Vignola pedestal |
|---|---|---|---|---|---|---|---|
| Tuscan | 7 (IV.7.2: *"thickness below … one seventh of their height"*) | 7 (*"seven modules"*) | **7** | — (wooden architrave) | ¼ | *"one module in height"* | ⅓ |
| Doric | 6 (first temples) → **7** (IV.1.6–8); 14 modules = 7 D in IV.3.4 | 7½–8 alone; **17⅓ modules = 8⅔ D** with pilasters | **8** | ¼ (*"a fourth part of the altitude"*) | ¼ | square dado (H = W) | ⅓ |
| Ionic | 8 (temple of Diana) → **8½** (IV.1.8) | **9** | **9** | ⅕ | ¼ | ½ the arch width | ⅓ |
| Corinthian | capital = 1 D high; shaft as Ionic | **9½** (I.13) ⚠ | **10** | ⅕ | ¼ | ¼ of column | ⅓ |
| Composite | — | **10** | **10** | ⅕ | ¼ | ⅓ of column | ⅓ |

⚠ **Palladio's Corinthian height.** The OCR of Book I ch. 17 reads *"five
modules and a half"*; chapter 13 of the same book pairs *"nine diameters and a
half; as in the Corinthian"* with the two-diameter intercolumniation [cited]. I
take **9½** and treat "five" as an OCR error of "nine". Check against a clean edition before shipping (§13).

**Where the three disagree, and why it matters for generation:**

- **Entablature weight.** Vignola (via Ware) holds the entablature at ¼ of the
  column for every order; Palladio drops it to ⅕ for Ionic, Corinthian and
  Composite [cited]. On a 10 D Corinthian column that is 2.5 D (Vignola) vs
  2.0 D (Palladio) — a 25 % heavier cornice line [derived]. **This is the
  single largest visual difference between "Vignola" and "Palladio" classicism
  and should be one enum, not two presets.**
- **Greek vs Roman scaling.** Ware: *"In the Greek Orders … the Entablature
  always about two diameters … the taller the Column, the lighter the
  Entablature, relatively; but in the Roman Orders, the taller the Column, the
  heavier the Entablature, actually"* [cited]. That is a **scaling mode**: Greek
  = entablature ∝ D; Roman = entablature ∝ column height. A generator needs the
  switch, because it governs what happens when a designer stretches the order
  to fit a taller storey.
- **Palladio's Doric does not sum to his own fraction** [derived]: architrave
  1 + frieze 1½ + cornice 1⅙ = **3⅔ modules**, but a quarter of the 17⅓-module
  pilaster-backed column is 4⅓, and a quarter of a free-standing 15–16-module
  column is 3¾–4. His part-by-part figures give a lighter entablature than his
  headline ratio. Same lesson again: **store the parts, derive the total, do
  not trust the headline fraction.**
- **Vignola's 19-part rule** — the most useful single number for a facade
  generator. With pedestal = ⅓ column and entablature = ¼ column, the whole
  order divides into **19 parts: pedestal 4, column 12, entablature 3**
  [cited, Ware Pt I; derived check]. Without pedestal: **5 parts, column 4,
  entablature 1** [cited]. *Given a storey height, the order follows.* That is
  the inverse problem a facade tool actually faces, solved in one line.

**Vitruvius's graduated tables — and Palladio shifts them.** The August doc
(§5A.3) established that Vitruvius tabulates ratios by size band. The orders
carry two more such tables [cited, III.3.12 and III.5.8]:

| Column height | Vitruvius: top diameter | Palladio: top diameter (I.13) |
|---|---|---|
| ≤ 15 ft | ⅚ D | 5½ / 6½ D (at 15 ft) |
| 15–20 ft | 5½ / 6½ D | 6½ / 7 D |
| 20–30 ft | 6 / 7 D | 7 / 8 D |
| 30–40 ft | 6½ / 7½ D | — |
| 40–50 ft | 7 / 8 D | — |

| Ionic column height | Vitruvius architrave height |
|---|---|
| 12–15 ft | ½ D |
| 15–20 ft | H / 13 |
| 20–25 ft | H / 12½ |

⭐ **At every height Palladio states, he tapers *less* than Vitruvius**
[derived, §12]: his 15 ft column gets Vitruvius's 15–20 ft ratio, his 20–30 ft
column Vitruvius's 40–50 ft ratio. ⚠ As printed in Ware's translation the
Palladio table is **non-monotonic** — the 15–20 ft band (6½/7 = 0.929) tapers
less than the 20–30 ft band (7/8 = 0.875) [derived]. A reading of 6½/7½ would
make it monotonic and equal to Vitruvius's 30–40 ft band; I suspect a
transcription error but could not check the Italian (§13). Both encode the same perceptual
rule (*"the higher the columns are, the less they must diminish; because the
height, by reason of the distance, has that effect"*, Palladio [cited]), with
different constants. For a generator: **taper is a function of absolute height,
not a constant ratio**, and it is a band lookup — the same data structure the
August doc already found for the atrium wings.

### 1.3 Intercolumniation — paired with column height, and quantised by the frieze

The August doc's §5A.2 gives Vitruvius's five spacing names. What it does not
give — and what a generator needs — is that **both Vitruvius and Palladio pair
each spacing with a column slenderness**, so spacing and height are one choice,
not two:

| Name | Clear spacing (D) | Vitruvius column H/D (III.3.10) | Palladio's pairing (I.13) |
|---|---|---|---|
| Pycnostyle | 1½ | 10 | 10 D — *"as in the Composite"* |
| Systyle | 2 | 9½ | 9½ D — *"as in the Corinthian"* |
| Eustyle | 2¼ (centre 3) | 8½ | 9 D — *"as in the Ionick"* |
| Diastyle | 3 | 8½ | 7½–8 D — *"as in the Dorick"* |
| Araeostyle | > 3 (timber architrave) | 8 | 7 D — Tuscan (*"thickness … a seventh part of their height"*) |

All [cited]. The pairing is the **inverse-slenderness rule**: the wider the
gap, the stouter the column, because *"if small columns are placed in the
larger spaces, the greatest part of their beauty will be taken away, by the
quantity of air"* (Palladio) [cited].

**Vitruvius's eustyle front divisions close exactly** [derived]: with columns
1 D, side bays 2¼ D and centre 3 D, a tetrastyle front is 4 + 4½ + 3 =
**11½** D, hexastyle **18**, octastyle **24½** — the three numbers III.3.7 gives
[cited]. So his eustyle is a fully specified string: `C s C s C S C` with
`s = 2¼`, `S = 3`.

**Ware's modern revisions — the spacing is set by the cornice, not by taste.**
Ware (Pt I, Plate XVIII) [cited]:

- Moderns make the eustyle **2⅓ D** clear (3⅓ D on centres), *"as this brings
  every Column in Ionic and Corinthian colonnades exactly under a Dentil, and
  every alternate one just under a Modillion, the Dentils being one-sixth of a
  Diameter on centers, and the Modillions two-thirds of a Diameter."*
- Coupled columns: no closer than 1⅓ D on centres (bases) or 1½ D (Ionic/
  Corinthian capitals) — and 1½ D = 9 dentil pitches, so the dentil again lands
  on the axis.
- **Doric: column centres must be a multiple of 1¼ D**, because the triglyph
  pitch is ½ D triglyph + ¾ D metope. Monotriglyph = 2½ D on centres (1½ D
  clear); ditriglyph = 3¾ D (2¾ D clear) [cited; derived].
- *"In actual practice these rules for Intercolumniation are seldom exactly
  followed"* [cited].

⭐⭐ **Rule (bay quantisation).** The bay is not chosen; it is **the smallest
multiple of the entablature's repeat unit that is at least the required
opening**:

```
  pitch[order] = { Doric: 1.25 D,  Ionic: D/6,  Corinthian: 2D/3,  Composite(Vignola): D/4 }
  bay(target)  = pitch * ceil(target / pitch)
```

Ware's Roman-arch dimensions verify it to the fraction (§1.5; all [derived] in
§12). This one rule is what makes a classical facade's cornice read as
*continuous with* its bays rather than laid over them — and it has an exact
modern twin in Mies (§3.1).

**The angle-triglyph problem — the original corner rule.** Vitruvius IV.3.2,
[cited]: at the angles *"the triglyphs are set at the extremity of the frieze"*,
so *"the metopae adjoining the angular triglyphs are not square, but wider …
by half the width of the triglyph. Those who resolve to make the metopae equal,
contract the extreme intercolumniation half a triglyph's width. It is, however,
a false method."* His own fix (IV.3.5) is a **half-metope at the corner**.

Read as a generator: a repeating frieze cannot simultaneously (a) centre a unit
over every column and (b) terminate on a unit at the corner. Something absorbs
the half-unit. The three historical choices are exactly three **corner
policies**:

```
  CORNER_POLICY ∈ {
     WIDEN_END_PANEL      wider metope at the angle           (Vitruvius: rejected)
     CONTRACT_END_BAY     narrower last intercolumniation      (Vitruvius: "false"; Greek practice)
     HALF_UNIT_AT_ANGLE   a half-metope terminates the run     (Vitruvius's own fix)
  }
```

⚠ Note the contradiction inside one chapter: Vitruvius calls angle contraction
false, yet his own Doric system needs *some* absorption. A generator needs the
enum, not one answer.

### 1.4 Superimposed orders across storeys

**Order sequence** (Palladio I.12) [cited]: *"the most solid may be placed
undermost … the Dorick must always be placed under the Ionick; the Ionick under
the Corinthian; and the Corinthian under the Composite."* Tuscan may replace
Doric at the base of very large buildings. Orders may be **skipped** (Corinthian
directly on Doric) provided strength still decreases upward.

**Scale per storey — three authors, three rules:**

| Source | Upper order relative to lower | Mark |
|---|---|---|
| Vitruvius, basilica (V.1) | upper columns **¼ smaller** (×¾) | [cited in August doc §5A.4] |
| Durand (*Précis* II) | upper columns lower than the lower, *"quelquefois, d'un quart"* | [cited] |
| Vignola / Ware | **lower diameter of upper = upper diameter of lower**, i.e. ×**⅚** with the usual ⅙ diminution, *"as if they were all cut from a single piece of tapering stone"* | [cited] |

Ware works the ⅚ rule through the five orders stacked in sequence [cited]: scale
1, ⅚, ²⁵⁄₃₆, ≈⅗, ≈½; relative order heights *"as 7, 6f, 6i, 5f, and 5, very nearly"* — the
fractions are OCR-garbled in the scan; recomputed [derived]: **7.00, 6.67, 6.25,
5.79, 4.82**. And the consequence that makes it a *system*:

> *"This system of Superposition makes the distance apart of the Columns in each
> story, when expressed in terms of their own Diameter, six-fifths of that in
> the story below. A Eustyle Intercolumniation in one story thus exactly
> produces a Diastyle Intercolumniation in the story above, and a Doric
> Monotriglyph Intercolumniation, a Systyle"* [cited].

Check [derived]: eustyle 3⅓ D on centres × 6/5 = **4 D** = diastyle on centres;
monotriglyph 2½ × 6/5 = **3** = systyle on centres. ✓

**Axes and wall.** Superposed columns keep their axes in one vertical line in
elevation; in section *"the upper ones are set back, the wall … generally
growing thinner as it goes up"*, giving *"a slightly pyramidal effect … of
value, preventing it from looking top-heavy"* (Ware) [cited]. Palladio I.11
gives the wall rule: walls above ground half the foundation thickness; *"those
of the second story half a brick thinner than the walls of the first"*; the set-
off on the outside *"may be covered with a fascia and a cornice"* [cited] — i.e.
**the string course is where the wall steps back**.

⭐ **Generator rule (per-floor module switch).** For storey `k`:
`D_k = D_0 · (5/6)^k`; column axes fixed in plan; wall plane offset inward by
`Δt_k` (half a brick per storey in Palladio); a string course at every step.
**Massing consequence (one line, for the sibling track):** superposition
produces a small per-storey inward batter of the wall plane — real, but
millimetre-scale, not a setback.

⚠ **Strictness.** The ⅚ rule is a **preference** (Ware: *"it is usual"*); the
order *sequence* (strongest lowest) is a near-universal **convention**; the
vertical continuity of axes is the only part with a structural basis (loads
come down).

### 1.5 The bay as the unit of composition — the Roman arch and the arcade

The **Roman arch** (Ware Pt II): *"This combination of a full order with a wall
pierced by an arch is called the Roman Arch"* — the August doc's bay, with an
opening in it. Ware's standard (after Chambers, following Vignola) [cited]:

```
  opening height        ≈ 2 × opening width        ("two squares")
  pier width            ≈ ½ opening width (Tuscan: a little more)
  pilaster width        = ½ pier                    (no pedestal)
  pier face each side   = ½ D
  archivolt width       = ½ D
  plinth under pilaster = ¾ D (or 1 D)
  pier, to impost       ≈ ⅓ opening width, "about three squares high"
```

and the **quantisation** (all [cited], arithmetic [derived] in §12):

| Order | Pilaster axes | = | Opening | Height |
|---|---|---|---|---|
| Doric, no pedestal | 6¼ D | 5 triglyph pitches | 4¼ D | 8 D |
| Tuscan | — | — | 3¾ D | 7 D |
| Ionic, no pedestal | 6½ D = 39/6 | 39 dentils | 4½ D | 9 D |
| Corinthian, no pedestal | 6⅔ D = 40/6 | 10 modillions | 4⅔ D | 10 D |
| Doric, with pedestal | 7½ D | 6 triglyph pitches | 5¼ D | 10⅔ D (Chambers: 9½) |
| Ionic, with pedestal | 8 D = 48/6 | 48 dentils | — | — |
| Corinthian, with pedestal | 8⅔ D = 52/6 | 13 modillions | — | — |
| Superposed Doric → Ionic | 6¼ → 7½ D | 6¼ = ⅚ × 7½ | — | — |
| Ionic under Corinthian | 6⅔ → 8 D | 6⅔ = ⅚ × 8; 8 = 12 × ⅔ | — | — |
| Ionic Palladian motive over Doric | 7½ → 9 D | 9 = ⁶⁄₅ × 7½ | — | — |

Ware also states the honest qualifier: *"But here, as in the spacing of
columns, and indeed as in the proportions of the Orders themselves, usage
greatly varies, and authorities differ"* [cited].

**Palladio's arcade and loggia rules** (Book I) [cited]:

| Order | Pier : void | Arch height |
|---|---|---|
| Ionic | pier = ⅓ void | 2 squares |
| Corinthian | pier = ⅖ void | 2½ squares (including arch thickness) |
| Composite | pier = ½ void | 2½ squares under the vault |
| Loggias in general (I.13) | pier ≥ ⅓ of void; **corner piers ⅔ of void**, *"that so the angles of the fabrick may be both strong and solid"*; very heavy loads ½ to 1 × void | — |

⭐ **Two generator rules fall out:**

1. **Corner piers are thicker than intermediate piers** — Palladio gives the
   ratio: ⅔ of the void at the corner vs ⅓ in the run. *The corner module is a
   different module.* This is precisely the `Corner_i` vs `Wall_i` split the
   tools already make, now with a number.
2. **An arcade ends in a pier** (Ware: an arcade *"must end in a pier, if it
   terminates"*, square or L-shaped or *"a group of three"*) [cited]. A run of
   arches never terminates on a void. In string terms: `P (A P)^n`, never
   `(P A)^n`.

### 1.6 Openings — Palladio's window rules are a complete specification

Book I ch. 25, read in full [cited]. This is the most directly usable passage
in the *Quattro Libri* for an exterior generator, and the August doc does not
have it:

| Rule | Value | Quotation |
|---|---|---|
| Window width vs the room it lights | between ¼ and ⅕ of the room's breadth | *"the windows ought not to be wider than the fourth part of the breadth of the rooms, or narrower than the fifth"* |
| Window height | **2⅙ × width** | *"two squares and a sixth part of their breadth more in height"* |
| Worked example | room 18 × 30 ft (= 5:3, *"two thirds more than the breadth"*); breadth ÷ 4½ → window 4 ft; height 8 ft 8 in | *"I divide the breadth into four parts and a half, one I give to the breadth of the void of the window, and two to the height, adding one sixth part"* |
| All windows in one storey | **equal**, regardless of room size | *"altho' the rooms … are made large middling and small, the windows, nevertheless, ought to be all equal in the same order or story"* |
| Upper storeys | **⅙ shorter** per storey | *"in the second story, ought to be a sixth part less in the height of the void … if other windows are placed higher, they ought to diminish still a sixth part"* |
| Alignment | void over void, solid over solid, left mirrors right | *"that the void may be over the void, and the solid upon the solid"* |
| Distance from corners | ≥ the opening's own width | ch. 11: *"so much space must be left between the aperture and the angles as the width of the opening"*; ch. 25 repeats it |
| Jambs | ⅙ to ⅕ of the opening's width | *"not less in thickness than the sixth part of the breadth of the void, nor more than the fifth"* |
| Interior doors | 2–3 ft wide, 5–6½ ft high | [cited] |
| Principal doors | "no certain and determinate rule" — then: floor-to-joist height in 3½ parts, 2 to the height, 1 to the breadth, less ¹⁄₁₂ of the height (after Vitruvius IV.6) | [cited] |

[derived] from the worked example: width 4 ft; height 8⅔ ft; H/W = 2.17;
second-storey window 7.22 ft, third 6.02 ft.

⭐⭐ **Why this matters more than any proportion:** "all windows in one storey
equal" + "void over void" + "⅙ shorter per storey" is a **complete opening
policy for a classical facade in three rules** — and it is the opposite of what
a per-room or per-wall generator naturally produces. A tool that sizes windows
from the room behind them violates the first rule; a tool that places windows
per floor violates the second. **The window grid is a facade-level object
with one width per storey and one column per bay.**

Ware's general door rule is consistent: *"Doorways are generally about twice as
high as they are wide, or … two squares high. Common doors are three or four
feet wide and six or eight feet high"* [cited].

### 1.7 The tripartite elevation — base, piano nobile, attic, rustication

The vertical composition of a classical facade, as rules:

- **Attic**: *"generally made about a quarter as high as the Order below, and
  should not be more than a third, and they should have a high Plinth, or even
  a double Plinth … so as not to be too much hidden by the projection of the
  Cornices"* (Ware) [cited]. That is a **numeric top-zone rule**: attic height
  ∈ [¼, ⅓] × order height, plus a visibility constraint (the attic's plinth
  must clear the cornice's sightline shadow — the same sightline logic as the
  basilica parapet in August §5A.4).
- **Rustication**: *"sometimes applied to the whole surface of a wall, but is
  more frequently used in arches … and upon the quoins at the corners of
  buildings"* (Ware) [cited]. So rustication has **three placements** —
  `{WHOLE_WALL, VOUSSOIRS, QUOINS}` — and the third is a corner treatment.
- **The wall veil**: when orders are applied to a wall, *"they sometimes
  constitute the main fabric, the wall behind them being only a screen, or Wall
  veil … But sometimes the wall is the real structure, the architectural
  features being, as it were, carved upon its surface"* (Ware) [cited]. ⭐ Ware
  in 1903 states the frame/infill distinction that the August doc attributes
  to the free plan (§5.1) — and adds that applied features *"are not really
  bound by such restrictions"* of structure. **The classical facade generator
  should carry the same `classical_mode ∈ {STRUCTURAL, APPLIED}` flag the
  August doc proposes for plans** (August §5A.6).
- **Wall-surface zoning** (Ware Pt II, Plate XIV) [cited]: a continuous
  pedestal or **dado** at the bottom, an **attic** at the top on a string course
  shaped like an entablature, either or both omitted; between them plain wall,
  panels, or single/coupled pilasters, possibly with a second, smaller order in
  the bays. *"The employment of an attic without a pedestal course is less
  common."* That is a three-zone grammar with optional ends — `[dado] body
  [attic]`, where `attic ⇒ dado` is the usual implication.
- **Piano nobile**: Palladio's ⅙-per-storey window reduction (§1.6) makes the
  storey hierarchy explicit — the lowest *principal* storey has the tallest
  windows. ⚠ The specific Italian palazzo arrangement (rusticated ground floor
  as base, the principal floor above it with the largest windows and
  pedimented aediculae, a lower top floor or mezzanine) is **convention**, and
  I did not read a numeric source for it in this session — mark the zone
  heights [UNVERIFIED] until measured examples are pulled (§13).

⭐ **Sullivan's tripartite is a different rule with the same appearance.** See
§6.5 — Sullivan derives base / typical / attic from *programme*, and rejects the
column analogy by name. The generator should keep both derivations, because
they make different predictions: the classical tripartite scales the zones by
the **order** (attic = ¼ order); Sullivan's scales them by **use** (base = the
public floors, however many; attic = mechanical, however tall).

### 1.8 The adjustment element — the Serliana at Vicenza, and why it matters

**The Palladian motive** (Ware Pt II) [cited]: *"The archivolt is supported by a
small column that carries, for an impost, an entablature of two members, that
is, an architrave and cornice, without any frieze. The other end of this
architrave rests upon a pilaster … backed by a large pilaster that runs as high
as the top of the keystone of the arch and helps carry a large entablature."*
As a bay type it is a **three-part bay inside one order bay**: `side light |
arch | side light`, two orders (small columns inside, large pilasters framing).

**What Palladio actually did with it at the Basilica, Vicenza** (begun 1546,
upper level finished 1597): wrapped an existing 15th-century hall in two
superimposed loggias, Doric below and Ionic above, and *"could modify the width
of the side openings to create a balanced work"*; at the corners the side
openings are *"reduced a little to better fit the size of the building"*
[trade — Finestre sull'Arte]. A Vicenza historical marker, seen only in a
search summary, is more explicit: an open arch *"of constant dimensions flanked
by two rectangular openings of varying width and thus capable of absorbing any
differences in bay width"* [snippet].

⭐⭐ **This is the most important single design device in this document for a
procedural facade**, and it is worth stating as an operator:

```
  OP-SLACK  (the adjustment element)
    A facade run consists of k bays whose true widths w_i vary
    (inherited structure, irregular lot, a footprint from the generator).
    Choose ONE sub-element per bay that is allowed to vary:
        Serliana:  the side lights      (arch fixed)
        Doric:     the end metope / end intercolumniation
        Mies 860:  the pane beside the column cover   (§3.3)
    Hold every other sub-element at its canonical size.
    Constraint: slack_i ∈ [slack_min, slack_max]; if violated, change the bay
    count, never the canonical element.
```

The failure mode it prevents is the one every naïve facade tool has: **uniform
stretching**, where a misfit of 30 cm is spread over every window so that no
window is canonical. Real facades are canonical almost everywhere and irregular
in one designated place.

### 1.9 Pediment, temple front and the even-column rule

- **Even number of columns on a front, wider centre bay** (Palladio I.13)
  [cited]: *"An even number of columns ought always to be placed in the fronts
  of edifices, that an intercolumniation may be made in the middle somewhat
  larger than the others, that the doors and entries, usually placed in the
  middle, may be the better seen."* So the axis falls on a **void**, and the
  void is the widest.
- **Odd-column fronts exist** — Ware lists tristyle, pentastyle, heptastyle and
  enneastyle Greek fronts (Argos, Assos, Thoricus, Paestum), with *"a column
  instead of an intercolumniation coming on the axis"*, and notes that in all
  of them *"the entrances were apparently on the sides"* [cited]. ⭐ That is a
  testable coupling rule: **axis-on-column ⇒ no entrance on that face.**
- **Raking cornice** (Ware): modillions and dentils keep **vertical axes** in line
  with those below (Maison Carrée is the exception, set square to the corona);
  a modillion falling at the apex is broken [cited]. For a generator: the
  pediment's repeat units are **projections of the horizontal cornice's units**,
  not a fresh distribution along the slope.
- **The temple front applied to a wall** appears in Longstreth's commercial
  vocabulary as its own type: *"Temple Front — One compositional unit — Usually
  two to three stories in height — Two types: Portico across front; Recessed
  entrance with twin columns"* (THC summary of Longstreth) [cited via]. In the
  August doc's terms that is `classical_mode = APPLIED` on a commercial plan.

### 1.10 Symmetry and central-bay emphasis — rhythm as a string

Every rule in §1.3–1.9 produces a **palindromic string over bay types**. That is
the right data structure; adjectives like "symmetrical" are not.

| Rhythm | Example | Source |
|---|---|---|
| `C s C S C s C` (s = 2¼ D, S = 3 D) | Vitruvius eustyle tetrastyle | [cited] |
| `P (A P)^n` | any arcade (ends on a pier) | [cited, Ware] |
| `Q b b b B b b b Q` | corner quoins + central entrance bay | composite of §1.5–1.9 |
| `A B B A` within a structural bay | 860–880 Lake Shore Drive mullions | [cited, §3.3] |
| `end | main | end` | Longstreth *enframed block*: *"main section … bracketed by narrower end bays"* | [cited via] |
| `wing | CENTRE | wing` | Longstreth *central block with wings*: *"projecting center section and subordinate flanking units"* | [cited via] |

⭐ **Generator rule:** represent a facade's horizontal composition as a string
over a small alphabet `{corner, end, bay, centre, slack}` produced by a grammar
whose start symbol is the facade width and whose terminals carry widths in
module units. Palindrome is a **constraint**, not a construction (it can be
broken deliberately — Barcelona, Seagram's flagpole being *"the only asymmetrical
feature of the plaza"* [cited, LPC report]). The existing `Wall_i` segmentation
already produces the runs; this adds the alphabet.

### 1.11 Room proportion only insofar as it sets the bay

Two Palladio rules link interior proportion to exterior bay, and they are the
only room-proportion material needed here (the seven room ratios are in August
§6.1):

1. **Window width = room breadth ÷ 4½** (range ¼–⅕) [cited, §1.6]. So a facade
   whose rooms are 18 ft deep-or-wide carries 4 ft windows. Combined with
   "all windows in a storey equal", the **principal room sets the window width
   for the whole storey**.
2. **Storey height from room breadth.** Book I ch. 23: flat-ceilinged rooms are
   **as high as they are broad**; square vaulted rooms ⅓ higher than broad; for
   oblong vaulted rooms Palladio gives the arithmetic, geometric and harmonic
   means of length and breadth (his numeric example: 9 and 4 ft → 6 ft, the
   geometric mean) [cited; OCR of ch. 23 badly garbled — the geometric example
   is legible, the others I reconstruct from the figure labels, so treat the
   three-means formulation as [cited, OCR-damaged]]. [derived]: H_harmonic ≤
   H_geometric ≤ H_arithmetic always, so **the three means are three storey-
   height presets in a fixed order** for a given plan.

⭐ The second rule is where plan and section lock together: in a Palladian
facade the **storey height is the principal room's breadth**, so bay width and
storey height are one decision. That is why the classical facade looks
"proportioned" without any facade-level proportion rule — it inherits it.

### 1.12 How strict is any of this? — the classical row

| Statement | Strictness | Evidence |
|---|---|---|
| Strongest order lowest | Near-universal convention | Palladio I.12; Ware |
| Axes continuous through storeys | **Rule** — loads come down | Ware; Palladio *"void over the void"* |
| Bay = multiple of frieze repeat | **Rule within a system**; the misfit is absorbed by a named slack element | Vitruvius IV.3; Ware Pt I–II |
| Corner piers heavier than run piers | **Rule** with a structural reason (*"strong and solid"*) | Palladio I.13 |
| Openings ≥ one opening-width from corner | **Rule** with a structural reason | Palladio I.11, I.25 |
| Windows equal per storey; ⅙ shorter per storey up | **Preference** (Palladio's canon) | Palladio I.25 |
| Specific column H/D per order | **Preference**, and the authors disagree by up to 1½ D | §1.2 |
| Entablature ¼ vs ⅕ | **Preference** — a named school difference | §1.2 |
| ⅚ superposition scale | **Preference** | Ware: *"it is usual"* |
| Any table, applied without deviation | **Not historical practice** — *"seldom exactly followed"* (Ware); Vignola *"did not himself adhere closely to his own rules"* (Ware); Vitruvius's Fano (August §5A.4) | — |
---

## 2. Le Corbusier re-read as constraints on a facade and massing generator

Extends `building_plans.md` §5.1 (Five Points, Dom-Ino, Modulor as plan
operators; Pessac). Nothing there is repeated. The August doc marked the Modulor
figures **[snippet]**; they are now verified below from *Modulor 2*.

Sources read this session: *Towards a New Architecture* (Etchells translation,
1931 printing, OCR) [cited]; the Five Points as reproduced from Conrads,
*Programs and Manifestoes* (a university course page) [cited via]; *Le Modulor 2*
(Spanish edition, PDF) [cited]; the Cité de l'architecture's fact sheet on the
Cité radieuse, Marseille [cited].

### 2.1 The Five Points as facade/massing constraints

From the 1926 text (Le Corbusier and Pierre Jeanneret), as reproduced [cited
via a course page; the fetch tool returned a close summary rather than the
verbatim text, so these are paraphrases with the numbers as given]:

| Point | What the text specifies | Generator constraint |
|---|---|---|
| **Pilotis** | supports at equal intervals, independent of the interior; raise the house **3, 4, 6 or more metres** | `ground_zone ∈ {ENCLOSED, PILOTIS}`; if PILOTIS, ground-zone height ∈ [3, 6+] m and the ground-floor enclosure is a *subset* (lobby, stair) of the plate above |
| **Roof garden** | flat roof as terrace; planting **up to 3–4 m** tall | roof operator = flat + planting volume; massing: the top storey may be partly open |
| **Free plan** | covered in August §5.1 | — |
| **Horizontal window** | runs from support to support; claim: a room lit this way receives **eight times** the light of vertical windows of equal area | `opening_type = RIBBON`: one opening per bay run, sill and head continuous across columns. ⚠ The 8× figure is Le Corbusier's own claim; I have no measured source; treat as rhetoric |
| **Free facade** | slabs cantilever beyond the supports, so the facade carries nothing; windows may run **~10 m on a house, ~200 m on a public building** (League of Nations) | facade plane offset **outboard** of the column line by a cantilever `c > 0`; facade module independent of column pitch |

⭐ **The free facade is the exterior twin of the free plan and it has one hard
geometric precondition**: the column line must sit *inside* the slab edge. That
is one parameter — `facade_offset = slab_edge − column_line` — and it decides
whether the facade may ignore the structural bay. When it is zero (columns in
the facade plane) the facade must respect the bay (Mies, §3). **This parameter
is the switch between the Corbusian and the Miesian facade families.**

### 2.2 The window as an assembly of standard units

*Towards a New Architecture*, caption to *"Interior of a reinforced concrete
house"* (1915) [cited]:

> *"Mass-production doors, windows, cupboards: the windows are built up of one,
> two, a dozen units … All these units, which big industry can supply, are based
> on a common unit of measurement: they can be adapted to one another exactly.
> The framework of the house being made, these elements are set up in their
> proper places in the empty shell."*

and of the concrete house: *"The walls do not carry any weight; the windows go
right round the house"* [cited].

⭐ That is the **infill catalog** model AssetBash already uses for doors and
windows (`ModuleWidth` as a maximum): a window is `n` copies of one unit inside
a frame opening. **The module is the unit, not the window.**

### 2.3 Regulating lines — a *verification* function, by his own definition

The chapter *"Regulating Lines"* [cited]:

- *"The regulating line is a means to an end; it is not a recipe."*
- *"A regulating line is an assurance against capriciousness: it is a means of
  verification which can ratify all work created in a fervour, the schoolboy's
  rule of nine, the Q.E.D. of the mathematician."*
- On his own 1916 villa: *"The general mass of the facades, both front and
  rear, is based on the same angle (A) which determines a diagonal whose many
  parallels and their perpendiculars give the measure for correcting the
  secondary elements, doors, windows, panels, etc., down to the smallest
  detail."*
- Captions for the Capitol and the Petit Trianon: *"Placing of the right
  angle."*
- On Blondel's Porte Saint-Denis: *"A bold regulating line, on the unit of 3,
  divides the ensemble … and governs everything according to the same unit
  of 3."*

⭐⭐ **Le Corbusier defines the regulating line as a check, not a generator.**
That is exactly how a procedural system should use it, and it reduces to
geometry:

```
  S5  REGULATING-LINE AGREEMENT  ("the place of the right angle")

  Let R0 be the facade rectangle, aspect a0 = W/H.
  A secondary rectangle Ri (window, door, panel, bay) is REGULATED if its
  diagonal is parallel or perpendicular to R0's diagonal:
        parallel       <=>  ai = a0          (similar rectangle)
        perpendicular  <=>  ai = 1 / a0      (reciprocal rectangle)
  S5 = fraction of secondary rectangles with
        min( |ln ai - ln a0| , |ln ai + ln a0| ) < eps
  Strong form: Ri's corner lies ON a diagonal of R0 or of another regulated Rj.
```

Cheap, deterministic, and the same kind of numeric "does this make sense"
signal as the August doc's space-syntax scores (§4.3, S1–S4). It belongs beside
them as **S5**, **off by default** — it is a preference (§7). A toy run is in
§12 (three of four test rectangles regulated, S5 = 0.75).

### 2.4 The Modulor — verified, and what kind of object it is

From *El Modulor 2* (Spanish edition) [cited]:

- **Origin**: in January 1946 the key figure was **108** cm, *"provenient from
  175 and leading to 216"* (a 1.75 m man). It *"slid usefully to 6 feet, i.e.
  183 cm"*, which led to **113** and its double **226**. He writes that he moved
  from 108 to 113 *"to make peace with the foot-inch"*, passing *"from a man of
  1 m 75 to a man of 182.9"*. ⭐ The final Modulor was **re-scaled to agree with
  imperial units** — worth knowing before anyone calls it a human constant.
- **Construction** (*"la trama"*): start at 1, then 1.618, then each term the
  sum of the two before — 1, 1.618, 2.618, 4.236, 6.854, 11.090 … *"Es la serie
  roja del Modulor."* The blue series (*"la urdimbre"*) is the red doubled: 2,
  3.236, 5.236, 8.472, 13.708, 22.180 … [cited].
- **Working values**: Pierre Jeanneret at Chandigarh replaced the numbers with
  letters — *"with eleven letters in the red series and eleven letters in the
  blue series I could regulate all my buildings. Starting from A 183 (height of
  a man) I descended to H = 6 centimetres, and starting from A′ 226 … to H′ = 8
  centimetres"*; the upper terms listed are red **2.96, 4.79, 7.75 m** and blue
  **3.66, 5.92, 9.58 m** [cited].
- **On a facade**: Modulor 2 quotes a description of an east facade using
  *"2.26 under the ceiling [divided into 86 and 140] and 33 of floor
  thickness"*, noting that *"almost exclusively sizes of the blue series"* were
  used [cited]. [derived]: 86 + 140 = 226 ✓; 226 + 33 = **259 cm floor-to-
  floor**, and 33 is itself a blue term.
- **The Unité, Marseille**: apartment type E2 is **3.66 m wide** and 24 m deep
  [cited, Cité de l'architecture]. 3.66 = 2 × 1.83, a **blue-series term**
  [derived] — the module is visible as the bay.

Published values vs the exact series `113·φ^k` and `226·φ^k` are tabulated by
the check script (§12) [derived]: every published value is within **0.65 cm**
of the exact term; all eleven red values are nearest-centimetre roundings; in
the blue series **12 and 958 are not** — they are twice the rounded red term
(2 × 6, 2 × 479) — while 53 and 33 are nearest-centimetre and *not* doubles. The
published blue ladder mixes two rounding rules. (The intermediate values 70, 43,
27, 16, 10 and 140, 86, 53, 33, 20, 12 are the commonly printed ones; Modulor 2
as read gives only the ends and upper terms, so the script *checks* them against
the series rather than trusting them.) For a generator: **compute the series,
do not type in the table.**

⭐ **What kind of object the Modulor is, for this project:** a **geometric
dimension series with two interleaved ladders** — a quantiser whose step grows
with size. That property is the right one for a facade (a 6 cm moulding step
and a 4.79 m bay step in one table). The mechanism is reusable with any seed;
the specific numbers are Le Corbusier's. **Method: dimension series. Signature:
these values.** (A mild disagreement with August §5.5, which classes "the
Modulor" wholesale as signature — §9.)

### 2.5 The brise-soleil and the Unité facade

At the Unité the facades are *"rhythmed by brise-soleil"*; the internal
shopping street at **levels 7 and 8** is *"signalled by the vertical blades of
their brise-soleil"* [cited, Cité de l'architecture]. Structure: **36 pilotis**
carry an *"artificial ground"* on which the in-situ concrete frame stands; four
independent blocks separated by expansion joints; each apartment is a cell
*"assembled in the factory then inserted on site into the concrete carcass"* —
Le Corbusier's *"bottle rack"* [cited]. Overall 135 m × 24 m × 56 m, 337
dwellings [cited, Cité]; Structurae gives 137 m long [trade].

Two generator rules:

1. **The brise-soleil is a facade depth layer whose grid is the apartment
   grid**, and a *change of its pattern* marks a *change of programme in
   section* (the shopping street). That is a per-floor module switch driven by
   programme — OMA's programme stack (August §5.2 OP-1) expressed on the skin.
2. **The bottle rack is frame/infill made literal** at building scale: frame
   bays sized to the cell (3.66 m), cells as inserted units. For AssetBash it is
   the cleanest precedent for `frame ⊕ instanced cells` — packed-primitive
   instancing at the apartment level.

⚠ Brise-soleil depth, blade pitch and any sun-angle rule were **not** in the
sources read; do not invent them (§10).

### 2.6 Where the claims do not survive

One line beyond August §5.1 (Pessac): the **8× daylight claim** for the ribbon
window has no measured source in anything I read and must never become a scoring
constant; and the Modulor's "human" basis was **re-scaled to the foot** by Le
Corbusier's own account (§2.4). Both support the August recommendation: take the
mechanism, drop the justification.

---

## 3. Mies van der Rohe — the bay made visible

New in this document. The sources are unusually good, because three Mies
buildings have government designation documents that state dimensions:

- **Seagram Building** — NYC Landmarks Preservation Commission, designation
  report LP-1664, 3 October 1989 (David M. Breiner) [cited].
- **S. R. Crown Hall** — National Historic Landmark nomination, NPS, 2001 (Eric
  D. Thompson), which also discusses 860–880 Lake Shore Drive and the IIT campus
  grid [cited].
- **Farnsworth House** — National Historic Landmark nomination, NPS (designated
  2006) [cited].

The 860–880 Lake Shore Drive Chicago Landmark report (chicago.gov) returned 403
to every fetch; its figures here come from the Crown Hall nomination and from
trade sources, marked as such.

### 3.1 The structural bay and the facade module — numbers

| Building | Bay | Facade / planning module | Bay ÷ module | Other | Mark |
|---|---|---|---|---|---|
| **IIT campus** (1940s) | **24 ft × 24 ft**, 12 ft high | — | — | *"The unit length … is twenty-four feet in both directions, with half of that meant as the modular height of the interiors"* (Schulze, quoted) | [cited, Crown Hall NHL] |
| **860–880 Lake Shore Drive** (1949–51) | **21 ft** | mullions at **5'-3"** centres | **4** [derived] | 26 storeys each; mullions of standard 8-in wide-flange | 5'-3" [cited, Crown Hall NHL]; 21 ft, 26 storeys, 8-in [trade] |
| **Crown Hall** (1956) | **60 × 120 ft** structural bay | **10 ft building module** | 6 × 12 [derived] | 120 × 220 ft plan; 4 exposed bents at 60 ft; 20 ft roof cantilever each end; girder depth 6'-3"; main floor clear 18 ft; lower floor 12 ft; main floor 6 ft above grade; height 27'-5" | [cited, NHL table] |
| **Farnsworth House** (1951) | columns at **6.60 m** | — | — | 8 external columns; interior clear height ≈ 2.85 m; floor raised 5'-3" above the flood plain; south elevation *"three bays wide"* | [cited, NHL quoting Blaser] |
| **Seagram** (1958) | columns on **27'-9"** centres | **4'-7½"** module | **6** [derived] | 38 storeys; tower on 52 % of the site; set back 100 ft from Park Avenue | [cited, LPC] |

[derived]: Crown Hall 220 = 3 × 60 + 2 × 20 ✓; Farnsworth 3 × 6.60 = 19.80 m
between the end columns of a long side.

⭐⭐ **Rule (Miesian bay quantisation): bay = n × facade module, n small and
integer — 4 at 860–880, 6 at Seagram, 6 × 12 at Crown Hall.** It is the same
rule as §1.3 (bay = n × frieze pitch) with the mullion in place of the triglyph.
And at Seagram the LPC report states what the module is actually for:

> *"Supported by a steel skeleton of columns on 27'-9" centers, the building
> accommodates a 4'-7.5" module used to furnish the interior with standardized
> parts such as floor-to-ceiling doors and partitions and low profile perimeter
> diffusers"* [cited]

and calls Seagram *"the first fully modular modern office tower due to the
modular planning grid which integrates the partition system … the lighting …
and the modular high- and low-tension electrical services"* [cited].

⭐ **The facade module is the partition module.** Interior walls land only on a
mullion. This is the one place where August's FRAME / INFILL / SKIN separation
(§5.1) is *not* independent in a Miesian building: SKIN and INFILL share a
module. For a generator it is one coupling constraint — `partition_x ∈
mullion_x` — and it is what makes an office floor read correctly from the
street at night.

### 3.2 The applied I-beam mullion — structure represented, not expressed

Seagram, LPC [cited]: *"The tower is articulated by four-and-one-half by six
inch bronze I-beam extrusions, continuous vertical elements applied to represent
structural intent and provide shadow to the surface. Horizontal bands, created
by Muntz metal spandrels and pinkish-gray glass, balance the exterior's strong
verticality."* Exterior columns and all beams are **encased in concrete**
[cited] — so the visible bronze is cladding over fireproofing over steel.

860–880, NHL nomination quoting Spaeth [cited]: *"the mullions signify the
phenomenon of the structure, if not its reality. To some critics the applied and
apparently functionless I-beams were decoration."* The nomination contrasts
Crown Hall, where *"the I-beams … are fully functional."*

Mies's own defence, as reproduced without a primary citation [trade]: *"It was
very important to preserve and extend the rhythm which the mullions set up on
the rest of the building"*; the model *"did not look right"* without the steel
sections on the corner columns; secondarily they stiffened the cover plates and
helped hoisting. And Schulze on Lake Shore Drive, quoted by Newton (ACSA 2003)
[cited]: *"an elegantly structural look about it even if it is not
structural."*

⭐ **For a generator**: in the Miesian family the mullion is a **representation
of the structural grid at a subdivision of it**, carried continuously over
columns and spandrels alike. It is *not* a window frame. Two consequences:

1. Mullions are **continuous vertical extrusions over the full facade height**
   (Seagram: *"continuous vertical elements"*), generated once per facade, not
   per window.
2. The mullion is an I- or T-section — it belongs in `MetalExtrusionMaker`, not
   in the window catalog. (Birkhäuser's *Mies van der Rohe: The Built Work*,
   seen only in a search summary, says the 860–880 mullions were made from two
   standard T-profiles [snippet].)

### 3.3 The corner — the most relevant Miesian rule for these tools

The tools already isolate corners (`Corner_i` between `Wall_i` and `Wall_i+1`).
Mies supplies three documented corner solutions.

**(a) 860–880: column cover plus mullion, A-B-B-A rhythm** — NHL nomination,
quoting Spaeth [cited]:

> *"Since the window mullions, at five-foot three-inch center, were mounted on
> top of plates covering the columns, the windows adjacent to the columns are
> narrower than those in the center of the bays. This A-B-B-A rhythm is unique
> among Mies' tall buildings."*

As geometry [derived, §12]: four 5'-3" pitches per 21 ft bay; the column cover
of width `c` takes `c/2` from each adjacent pane:

```
  pane_B (mid-bay)        = p − t
  pane_A (beside column)  = p − t − c/2
  p = 5'-3" mullion pitch, t = mullion flange width, c = column-cover width
```

`c` and `t` are **not** in any source I read [UNVERIFIED]; the rule is exact,
the numbers are not (the script prints A/B for illustrative values only). ⭐
**This is OP-SLACK (§1.8) again**: mid-bay panes are canonical; the pane beside
the column absorbs the column.

**(b) IIT: the "serrated" corner** — NHL nomination quoting Schulze [cited]: the
structural members *"were expressively exposed at the corner, while a negative
reveal between I-beam and brick infill avoided a possibly untrue adjacency
between the edges of the two materials."* All the 1940s campus buildings but
Perlstein Hall *"have these 'serrated' corner treatments."* The corner is
**re-entrant**: column exposed, both infill planes stopped short with a reveal.
In the tools' terms `Corner_i` is **a void plus a column**, not a mitre.

**(c) Seagram: the recessed ground floor frees the outer column row** — *"The
tower's first story, recessed to reveal the outermost row of bronze-clad
columns, is faced in clear glass with bronze mullions"* [cited, LPC]. At the
base the corner is a free-standing column.

⚠ The exact detail of Seagram's *tower* corner was **not** in the LPC text
[UNVERIFIED]. Do not model it from memory.

⭐⭐ **Generator rule (Miesian corner family).** The corner is never a mitred
continuation of the wall; it is one of

```
  CORNER_MIES ∈ {
    COVER_PLUS_MULLION   column cover with applied I-section; the adjacent panes
                         narrower (A-B-B-A)                         (860–880)
    SERRATED             exposed column, re-entrant, infill stopped with a
                         reveal on both faces                       (IIT)
    FREE_COLUMN          at a recessed base the column stands clear of the glass
                                                (Seagram base; Farnsworth)
  }
```

### 3.4 Podium, plaza and the recessed glazed lobby

Seagram, LPC [cited]: the tower occupies *"only fifty-two percent of the entire
site, 100 feet back from Park Avenue"*; the plaza is *"elevated three risers
above the Park Avenue sidewalk"*, pink granite with verde-antique parapets and
*"identical rectangular pools"*; the glass lobby and raised tower are *"elements
refined from his designs for the 860-880 Lake Shore Drive buildings"*. Behind the
slab: a ten-storey "bustle", a full-height spine and five-storey wings. A trade
source gives the setback as **90 ft** and the tower as **five bays wide**
[trade]; the LPC's 100 ft is preferred.

Massing, one line each (sibling track): **(1)** tower set back behind a raised
plinth-plaza, site coverage ≈ 50 %; **(2)** the LPC report says the plaza's
success shaped the **1961 zoning revision** that allowed larger buildings in
return for public plazas [cited] — a massing rule with a documented origin.

Facade rules:

- **Recessed base**: the ground-storey glass line sits behind the column line
  by at least the column depth, so the columns read free-standing. A per-floor
  SKIN offset relative to FRAME at `floor = 0`.
- **A uniform night appearance is designed**: blinds with three positions only
  (open, half-closed, closed), slats fixed at 45°, and a twenty-foot perimeter
  band of luminous ceiling panels so that *"at night the building is
  characterized by its consistent lighting level"* [cited]. ⭐ For rendering: a
  Miesian tower's emissive pattern should be **uniform per facade**, not
  randomised per window. The randomised lit-window pattern is right for other
  types and wrong for this one.

### 3.5 The 5:3 claim — what is documented

The brief asks about a 5:3 proportional system claimed for Seagram. **I found no
documentation of it.** Documented: the tower is symmetrical; bay 27'-9" with a
4'-7½" module (bay = 6 modules) [cited]; a trade source says *five bays wide*
and a spine *three windowed structural bays wide* [trade]. No source I read gives
the tower's depth in bays or states a 5:3 ratio. ⚠ **Treat 5:3 as
[UNVERIFIED].** If the tower is five bays by three, the plan is 5:3 by
construction — but the three is unconfirmed. The MoMA Mies van der Rohe Archive
drawings would settle it (§13).

### 3.6 Pavilion vs tower; universal space

| | **Pavilion** (Barcelona, Farnsworth, Crown Hall) | **Tower** (860–880, Seagram) |
|---|---|---|
| Structure | few supports; long span; roof as a plane | regular grid; repeated floor |
| Facade | full-height glass between the structure; the structure **is** the order | curtain wall; the mullion **represents** the structure |
| Base | raised floor on a plinth or podium (Farnsworth 5'-3"; Crown Hall 6 ft) | recessed glazed lobby; plaza |
| Interior | universal space — Crown Hall's *"120 foot wide by 220 feet long, 18-foot high column-free hall"*, subdivided by free-standing walls and two non-structural shafts [cited] | modular office floor on the facade module |
| Corner | column outside the glass line (Farnsworth floor and roof suspended from the column edges [cited]) | §3.3 |

⭐ **Universal space as an operator**: subdivide with elements that **do not
reach the ceiling** — Crown Hall's oak partitions are 7'-9" under an 18 ft
ceiling [cited]; at Barcelona Mies proposed ending walls *"one centimeter below
the ceiling"* [cited, Newton]. Cheap, legible, and visible through glass.

**The prescription/practice gap at Barcelona** — Clare Newton, *"The Barcelona
Pavilion — Real and Imagined"*, 91st ACSA International Conference, Helsinki
2003 [cited]:

- *"In the Mies approved plan prepared for Blaser, a uniform meter wide grid was
  proposed across the podium controlling the placement of walls. In contrast,
  the stone layout plan, held in the Mies archive, reveals a changing module.
  Various researchers have shown the uniform module to be incorrect."*
- *"The columns are not sufficient to carry the roof loads, and so extra columns
  are hidden within the walls."*
- Construction photographs show *"a patched up structure of bolted plates and
  girders that are later concealed."*

⭐ The "Miesian grid" is partly a **retrospective drawing convention** — the
Mies-approved 1960s plan regularised the building. Same lesson as Fano and
Vignola: **the canonical drawing is cleaner than the canonical building.** For
AssetBash that argues for a small `module_jitter` in the APPLIED layer of even
the most regular types — at the stone-joint scale, never at the bay.

---

## 4. Richard Meier — the panel grid, the rotated grid, circulation as volume

New in this document. Meier's own site (richardmeier.com) did not resolve from
this machine. The best source found is a scholarly article written while the
buildings were new — Peter Cannon-Brookes, *"Frankfurt and Atlanta: Richard
Meier as a designer of museums"*, *International Journal of Museum Management
and Curatorship* 5:1 (1986), 39–64, DOI 10.1080/09647778609515004 — read in full
[cited]; plus a 2010 Archinect interview with Meier by Ben Nicholson on the
Atheneum [cited]; a Getty page and an encyclopedia entry on the Getty Center
[cited / trade].

### 4.1 The panel module — and where it comes from

| Building | Panel module | Derivation | Mark |
|---|---|---|---|
| **Museum für Kunsthandwerk** (now Museum Angewandte Kunst), Frankfurt, 1979–85 | **1.10 m** square white enamelled steel; **55 cm** squares on the link to the old villa | The neighbouring Villa Metzler's square plan sets a grid **4 × 17.60 m**; *"this basic module, itself divided into a grid of 16 units square, echoes the basic proportions of the classicizing elevations of the Villa Metzler and its fenestration, whilst 17.60 m ÷ 16 provides the 1.10 m module of the metal panels"* | [cited, Cannon-Brookes] |
| **High Museum of Art**, Atlanta, 1983 | square white porcelain-enamelled steel panels; **size not stated** in the article | — | [cited] for material; size [UNVERIFIED] |
| **The Atheneum**, New Harmony, 1979 | square white porcelain-enamel, steel-backed panels; **2'-6"** per a slide-deck summary | Meier, asked whether the panels follow a Fibonacci series: *"Yes. For the Athenaeum, yes."*; on an earlier 2:3 relationship: *"There were so many other considerations to take into account"* | material + Fibonacci answer [cited, Archinect]; 2'-6" [snippet] |
| **Getty Center**, Los Angeles, 1984–97 | **30 in** (76.2 cm) square: stone cut *"into 30-inch blocks to conform to the grid"*, the grid *"used as the basis of the Getty design"* | travertine for **rectilinear** surfaces; enamelled aluminium panels for **curvilinear** areas | [cited, encyclopedia entry by C. A. H. Flores]; a 60 in panel for metal-clad buildings and 15 in subdivisions [snippet, conflicting sources] |

⚠ The brief's "3-foot / roughly 90 cm" panel is **not** confirmed for any
building I could source: Frankfurt is 1.10 m, the Getty 30 in, the Atheneum
probably 30 in [snippet]. **There is no single Meier panel size** — the module
is derived per project.

⭐⭐ **Rule (module from context), stated as Frankfurt does it:**

```
  OP-MODULE-FROM-CONTEXT
    1. pick a reference object on site      (Villa Metzler: square plan)
    2. its plan dimension = the major grid   (17.60 m; 4 x 4 major grid)
    3. module = major / n, n chosen so the module is a buildable panel
                                              (17.60 / 16 = 1.10 m)
    4. rotate the grid by the site's competing alignment  (3.5°, §4.2)
    5. half-module (0.55 m) at the junction with the reference object
```

[derived] 4 × 17.60 = 70.40 m; 17.60 / 16 = 1.10 m; 1.10 / 2 = 0.55 m ✓.

That is the classical move — size everything from one module by ratio (August
§5A.2) — with the module taken **from a neighbour** instead of from a column.
For AssetBash: a building's facade module can be an *input from an adjacent
building's module*, which is a cheap and powerful way to make a generated block
read as one street.

### 4.2 The rotated grid — the angles are documented and they are small

| Building | Angle | What sets it | Mark |
|---|---|---|---|
| Frankfurt | **3.5°** | *"Owing to the curve of the river bank and the desirability of aligning the new building with the Museum für Völkerkunde … as well as with the façade of the Villa Metzler, the grid is pivoted on the north-east corner of the Villa Metzler through 3½ degrees"*; the intersection of the two grids sets the pedestrian routes and the central court | [cited] |
| Atheneum | **5°** off the town grid | Meier: *"the shift really is a device to say that we are not relating to New Harmony in only one way"* | [cited, Archinect] |
| High Museum | entry ramp **45°** to the building grid; auditorium **15°** | figure caption, Cannon-Brookes | [cited] |
| Getty | two axes (*"the deflecting axes of the overall layout"*) | angle **not stated** in what I read | [cited] for existence; angle [UNVERIFIED] |

⭐ **The rotation is a pivot about a named point by a small angle derived from a
second site alignment.** Compare Morphosis in August §5.4, where the second
grid is assigned to an *element class*; in Meier the second grid governs a
**part of the plan and the routes through it**, and the angle is small enough
(3.5°–5°) that it reads as tension rather than as a second building. The
45° entry ramp at the High is the exception that proves the rule: a large
rotation is reserved for **circulation**.

Operator:

```
  OP-PIVOT-GRID(pivot_point, theta, region)
    theta from a second site line (river, neighbour, town grid)
    typically |theta| ∈ [3°, 5°] for building parts; 45° allowed for a ramp
    the overlap of the two grids marks courts and routes
```

### 4.3 Circulation as an expressed volume

Cannon-Brookes [cited]: at Frankfurt *"the key element for circulation round
the building is the main ramp"*; at the High *"the ramp structure is moved into
a central position in the composition so that its curved form constitutes the
wall of a quarter-rotunda and encloses a grand central open space or atrium
which extends from the main/ground-floor level to the glazed roof structure"*.
He records a **change of intent**: at Atlanta the ramp went *"from a
fundamentally functional device to a dominant architectural feature"*. Meier,
1983, quoted there: *"That main space, the atrium space, the social space, the
public space, is the center, the core."* The High's plan is *"three quadrants
with the fourth removed"* — at Frankfurt as well [cited].

⭐ **Rule (served/served-as-object):** the vertical circulation — ramp or stair
— is a **separately massed, curved or rotated element** set against an
orthogonal panel-clad body. For a facade/massing generator that is one operator:
extract the circulation core from the plate and give it **its own geometry
class** (curve, ramp, glazing) rather than hiding it in the core. It is the
inverse of the commercial core of August §2.3, which is buried.

### 4.4 Material by geometry, and why the metal panel

- Getty: *"rough-cleft Italian travertine"* for rectilinear surfaces;
  enamelled aluminium panels for curvilinear areas [cited].
- Meier on the Atheneum: *"I wanted a material that would age well. But also
  enable us to deal with rectilinear and curvilinear forms, and a metal panel
  has that ability."* [cited]

⭐ **Rule: material is assigned by surface curvature class.** Planar → stone
(or panel); single-curved → metal panel. That is directly implementable from
per-primitive curvature, and it is the first rule in this document that maps
onto the existing `MaterialStyle` zone contract rather than onto geometry.

### 4.5 White as a rule — and its documented exception

Meier: *"The whiteness of the architecture is all color"*; and on the
"Grays and Whites" debate, *"I always thought that the distinction … is a
made-up distinction"* [cited, Archinect]. At the Getty, local groups **rejected
the white-enamelled exteriors and his alternative metal panels** before the
travertine-and-panel scheme was approved [cited, encyclopedia entry], and the
Getty describes its stone as *"ranging in color from light beige to honey"*,
16,000 tons from Bagni di Tivoli [cited, getty.edu].

⭐ So "Meier = white" is a **signature with a documented override by context**
(a planning objection). For the generator: colour is a signature parameter;
the panel grid is not.

### 4.6 Datum matching — the High Museum

Cannon-Brookes quotes Meier [cited]: *"The height of the new High Museum is
exactly the same as the height of the Memorial Arts Building. So that datum,
that roof line, is consistent. Neither dwarfs one another"*; and the granite
base gives *"a tactile relationship with the church."*

⭐ **Rule (datum from neighbour):** a new building's cornice/parapet height is
set equal to a neighbour's. **Massing consequence for the sibling track**: the
parapet height is an input from the adjacent lot, not from the storey count.

### 4.7 What I could not source for Meier

Smith House (1965–67) and Douglas House (1971–73): the public/private split by
side (glazed public face, closed private face), and the free-standing frame —
I have these from memory only and **did not read a source** [UNVERIFIED]. They
are the core of the "public/private split read on the elevation" rule the brief
asks for; §13 lists the monograph to pull. Jubilee Church: not researched in
this session.

---

## 5. Rem Koolhaas / OMA — only what adds an exterior rule

August §5.2 has Bigness (five theorems, read from a reproduction), the
programme stack, platform/void (Seattle), the continuous ramp, section-to-plan
rotation and programmatic collision. This section adds only generator rules for
**exteriors**.

⚠ **Source limits, stated first.** *Delirious New York* (1978) and *S,M,L,XL*
(1995, which contains "Typical Plan") were **not read**. An Internet Archive
item appears to be an unauthorised upload of *Delirious New York* and I did not
use it. The terms *lobotomy* and *vertical schism* are known to me here only via
secondary sources [snippet]; nothing below quotes Koolhaas on them. OMA's project
pages were read [cited].

### 5.1 The licence an exterior generator needs — and Sullivan gave it first

The claim attributed to *Delirious New York* — that in the Manhattan skyscraper
the exterior and interior become independent projects (the "lobotomy"), and that
each floor can hold an unrelated programme (the "vertical schism") [snippet] —
is the same statement as August's Bigness theorem 3 (*"the distance between core
and envelope increases to the point where the facade can no longer reveal what
happens inside"*, [cited there]).

⭐ What this document adds is that **the American office building had already
stated the licence in 1896**, from the opposite direction. Sullivan
[cited, Lippincott's 1896 text]: *"an indefinite number of stories of offices
piled tier upon tier, one tier just like another tier, one office just like all
the other offices, — an office being similar to a cell in a honey-comb, merely a
compartment, nothing more"*, so *"we take our cue from the individual cell,
which requires a window with its separating pier, its sill and lintel, and we,
without more ado, make them look all alike because they are all alike."*

Read together, the two give one exterior rule with two regimes:

```
  FACADE / INTERIOR COUPLING
    Ground zone:    COUPLED   — the facade shows the programme (entrance,
                                shopfronts, lobby height)            (Sullivan)
    Typical zone:   DECOUPLED — the facade shows a repeated cell, whatever
                                the floor contains            (Sullivan; Koolhaas)
    Deep plate:     DECOUPLED absolutely past the lease-span threshold
                                                    (August §5.2, theorem 3)
```

For AssetBash this is permission to generate the **typical-zone facade with no
knowledge of the floor plan** — which is what the tools do today — *and* an
instruction to couple the ground zone to programme, which they do not.

### 5.2 The stacked / shifted box as an operator

OMA project pages [cited]: **De Rotterdam** is *"three interconnected mixed-use
towers accommodating offices, apartments, a hotel"* plus conference, shops,
restaurants and cafés (begun 1997, built 2009–13); **CCTV**'s *"loop poses a
truly three-dimensional experience, culminating in a 75-metre cantilever"*
(2002–12). Neither page gives the shift heights or block-by-block programme;
those are [UNVERIFIED] here.

The operator, stated without inventing their numbers:

```
  OP-STACK-SHIFT
    Input:  programme bands B1..Bn (from August §5.2 OP-1), each with its own
            plate depth d_i, floor-to-floor h_i and facade module m_i
    For each band boundary: offset the upper block by (dx, dy), |dx| ≤ shift_max
    The shift exposes a roof terrace on the lower block and a soffit on the upper
    Facade: each block carries ITS OWN module and rhythm — a per-block module switch
    Constraint: cores stay aligned through the shift (the shift is in the plate,
                not in the core)          — same move as August §5.3 OP-MAD
```

⭐ The facade rule hiding in OP-STACK-SHIFT is **one module per programme block**
— Longstreth's *stacked vertical block* (*"series of layers, rather than coherent
whole"*, §6.4) at tower scale. The massing (the shift itself) belongs to the
sibling track.

⚠ **CCTV's facade diagrid** is widely described as varying in density with
structural demand; Arup's 2005 *Arup Journal* paper on the structure was
blocked to fetch and I read only a search summary that the whole facade acts as
*"a continuous structural tube"* [snippet]. The rule "pattern density follows
load" is therefore [UNVERIFIED] for CCTV; §13 lists the paper.

### 5.3 The typical plan

Koolhaas's essay "Typical Plan" (in *S,M,L,XL*) — **not read**. The August doc's
§2.2–2.4 already contain the quantitative content (lease span, efficiency) that
the essay celebrates; nothing further is claimed here.

---

## 6. Typology — as theory, and as a data structure

### 6.1 Durand — the first procedural architecture, in his own words

J.-N.-L. Durand, *Précis des leçons d'architecture données à l'École
polytechnique*, vol. 1 (1802), read in the French original (Internet Archive
OCR) [cited]. Translations below are mine; the French is given where the
wording carries the rule.

**The objective function.** Architecture's means are *convenance* and
*économie*: *"La convenance renferme la solidité, la salubrité, et la commodité.
L'économie comprend la symétrie, la régularité et la simplicité."* And
*"La disposition est la seule chose à laquelle doive s'attacher l'architecte"* —
character, effect and variety *"résultent naturellement d'une disposition qui
embrasse la convenance et l'économie."* Symmetry is filed under **economy**, not
beauty.

**The algorithm (Part II, "Combinaison des élémens"), verbatim:**

> *"Après avoir tracé des axes parallèles, équidistans; et coupé
> perpendiculairement ces axes par d'autres axes éloignés, les uns des autres,
> autant que les premiers: on place, à la distance d'autant d'entr'axes qu'on le
> juge convenable, les murs sur les axes; et les colonnes, les pilastres, etc.
> sur les intersections de ces mêmes axes: ensuite, on divise en deux, les
> entr'axes; et sur les nouveaux axes donnés par cette division, on place les
> portes, les croisées, les arcades, etc."*

As a procedure:

```
  DURAND
    1. axes: two families of parallel, equidistant lines, same spacing e
    2. walls on axes (at chosen multiples of e)
    3. columns and pilasters on axis intersections
    4. halve e; doors, windows, arcades on the half-axes
    5. vertical combinations follow from horizontal ones; the ELEVATION is a
       RESULT: "où l'on s'est occupé, d'abord, du plan; puis, de la coupe et
       dont l'élévation n'est que le résultat de l'un et l'autre"
```

and the further rules in the same chapter [cited]:

- columns equally spaced throughout one building; **widely spaced in cheap
  private buildings, tightly in major public ones** (a cost-to-spacing rule);
- the distance from colonnade to wall ≥ the intercolumniation; **2 or 3
  inter-axes** when columns are tall and close, so the portico is actually
  sheltered;
- engaged pilasters **only at wall ends, building corners, and where cross-walls
  meet** — never as pure decoration; where pilasters and columns coexist, the
  pilasters ≥ **3 inter-axes** apart;
- façade walls run *"directement d'un angle à l'autre, la ligne droite étant la
  plus courte"*; cross-walls should run the full length or width;
- *"s'il y a des colonnes à l'extérieur d'un édifice, il faut que les murs
  correspondent à l'une d'entre elles"* — **interior walls land on exterior
  columns**;
- openings in every intercolumniation when columns are wide-spaced, **every
  other one** when close-spaced;
- generative scope: *"Si la seule division du carré en deux produit tant de
  dispositions simples … combien il doit résulter de nouvelles dispositions par
  la division du carré en trois, en quatre etc.; par les divisions du
  parallélogramme et du cercle"* — **recursive subdivision of square,
  rectangle and circle** as the plan generator.

⭐⭐ **Durand is a grid-and-subdivision grammar with a cost objective, published
in 1802**, and three of his rules are precisely AssetBash rules already:
openings on the half-axes (= window centred in the bay), pilasters only at
corners and wall junctions (= `Corner_i` gets the pier), and elevation as the
*result* of plan and section (= the facade is generated from the frame, not
drawn). He is the missing link between Vitruvius's module and Stiny's grammar,
and the August doc does not mention him.

Moneo's reading (below) adds the decisive point: Durand **"avoided the idea of
type; he used the word *genre*"** for buildings classed by programme
(hospitals, prisons, libraries…), and his two instruments were *"the continuous,
undifferentiated grid"* and *"the use of the axis as a support for the reversal
of its parts"* [cited, Moneo]. Grid + mirror axis — the Palladian grammar's
stage 1 again.

### 6.2 Quatremère, Argan, Rossi, Moneo — type as the thing a generator stores

Read: Rafael Moneo, *"On Typology"*, *Oppositions* 13 (Summer 1978), 22–45,
full text [cited]. Quatremère, Argan and Rossi below are **[cited via Moneo]**;
I did not read their primaries.

- **Moneo's definition** [cited]: *"What then is type? It can most simply be
  defined as a concept which describes a group of objects characterized by the
  same formal structure. It is neither a spatial diagram nor the average of a
  serial list. It is fundamentally based on the possibility of grouping objects
  by certain inherent structural similarities."* And: *"Architecture … is not
  only described by types, it is also produced through them."*
- **Quatremère de Quincy** (*Dictionnaire historique d'architecture*, 1788–1825):
  type tied to *"needs and nature"*, reaching back to the first moment a form
  was connected to a purpose; type as *"something vague, undefined"* (Moneo's
  quotation). ⚠ The famous type-vs-model sentence — that a model is copied as
  it is, whereas a type is something from which works not resembling each
  other can be conceived — is **not** quoted in what I read; I know it only
  from memory [UNVERIFIED]. The distinction is nevertheless exactly the one a
  generator needs: **a MODEL is an asset; a TYPE is a parameter record from
  which non-identical assets are produced.**
- **Argan** (1963): type is identified *a posteriori*, *"through the comparison
  and overlapping of certain formal regularities"*; *"the 'inner formal
  structure' of a building or series of buildings"*; two moments — *"the moment
  of the typology, and the moment of the formal definition"* [cited via Moneo].
  ⭐ That two-moment model **is** the two-layer design this project already
  uses: catalog (typology, inert, received) then generator (formal definition,
  per instance).
- **Alexander Klein** (*Das Einfamilienhaus*): Moneo credits him with treating
  type as *"a working instrument"*, *"checking dimensions, clarifying
  circulation, emphasizing orientation"* [cited]. ⭐ This is the closest
  historical precedent for a **parametric type record** — and Klein's book is
  on the request list (§13).
- **Rossi**: type based on *"memory and reason"*; type is *"functionally
  indifferent"* — *"the corridor, for example, is a primary type; it is
  indifferently available to the program of an individual house and to a
  student residence or a school"*; *"the permanence of types through history"*
  is the proof of the discipline's autonomy [cited via Moneo].
- **Muratori** (*Studi per una operante storia urbana di Venezia*): type as
  *"formal structure … that demonstrated a continuity among the different
  scales of the city"*; in Venice *calli*, *campi* and *corti* are *"typal
  elements … intimately related with each other, and each is without meaning
  if not considered"* together [cited via Moneo].

⭐ **Rossi's "functional indifference" is the single most useful idea in the
typology literature for a generator**: the *same* type record must be able to
carry *different* programmes. A two-part commercial block (§6.4) is a shop with
offices above in 1900 and a café with flats above in 2026, with no change to
the facade type. Type and programme are **separate axes** — which matches the
project's existing three-axis preset system.

### 6.3 Pevsner, Caniggia, Conzen — what I could and could not read

- **Pevsner, *A History of Building Types*** (1976): not read. Its value here
  would be a functional classification of nineteenth-century building
  programmes (Durand's *genres*, extended). Listed in §13.
- **Caniggia & Maffei** (*Composizione architettonica e tipologia edilizia*,
  1979): not read. The "typological process" (a base type, typically a narrow-
  fronted row house on a deep plot, transforming by fusion and densification)
  is known to me from memory [UNVERIFIED]. Listed in §13.
- **M. R. G. Conzen**, *Alnwick, Northumberland: A Study in Town-Plan Analysis*
  (1960): not read. Via search summaries only [snippet]: the **burgage cycle** —
  *"the progressive filling-in with buildings of the backland of burgages,
  terminating in the clearing of buildings and a period of urban fallow prior to
  the initiation of a redevelopment cycle"*; the **plot series** and the
  **fringe belt** as further concepts.

⭐ The burgage cycle is an **ageing operator on a plot** in exactly the sense of
August §5.1's Pessac modification layer: `plot_coverage(t)` rises from a
front building to a fully infilled backland, peaks, then resets. For a city
generator it gives *rear-of-plot clutter as a function of plot age* — and it is
a parcel-scale counterpart to the footprint work. Treat as [snippet] until the
book is pulled.

### 6.4 Longstreth's compositional types — the facade-zoning enum

Richard Longstreth, *The Buildings of Main Street: A Guide to American
Commercial Architecture* (1987) — **book not read**; read via the Texas
Historical Commission's survey training summary [cited via]. Eleven
compositional types, each a statement about **how many vertical zones the
facade has and how they relate**:

| Type | Storeys | Zoning rule (as summarised by THC) |
|---|---|---|
| One-part commercial block | 1 | parapet; display windows |
| Two-part commercial block | **2–4** | public zone (display windows) below a belt course; private zone above |
| Enframed window wall | — | large glazed display area within a simple surround; little or no separation between floors |
| Stacked vertical block | **≥ 5** | *"Series of layers, rather than coherent whole"*; *"varied treatments for each layer"* |
| Two-part vertical block | **≥ 4** | base 1–2 storeys; upper zone a vertical "shaft" — pilasters, engaged columns, piers or smooth wall rising between windows |
| Three-part vertical block | — | as two-part, plus a distinct capital zone; base generally 1–3 storeys |
| Temple front | 2–3 | one compositional unit; portico, or recessed entrance with twin columns |
| Vault | 2–3 | tall, comparatively narrow centre opening; massiveness |
| Enframed block | 2–3 | main section bracketed by narrower end bays; classical treatment |
| Central block with wings | 2–4 | projecting centre, subordinate flanking units |
| Arcaded block | 2–3 | series of tall, evenly spaced round-arched openings |

⭐⭐ **This is the facade-zoning vocabulary the tools need, already
classified by a historian and already in use by US preservation offices.** It
is an enum of eleven, each a short grammar over `{base, shaft, capital, end bay,
centre, arch}`. It replaces the current fixed *ground / middle / top* with a
choice of zoning grammars of which ground/middle/top (= three-part vertical
block) is one. The THC summary gives storey ranges; zone *heights* are not in
what I read [UNVERIFIED].

### 6.5 Sullivan's tripartite, verbatim — a programme derivation

Louis Sullivan, *"The Tall Office Building Artistically Considered"*,
*Lippincott's Magazine*, March 1896 (Internet Archive OCR) [cited]. The five
functional zones:

> *"1st, a story below-ground, containing boilers, engines … 2d, a ground-floor,
> so called, devoted to stores, banks, or other establishments requiring large
> area, ample spacing, ample light, and great freedom of access. 3d, a second
> story readily accessible by stairways, — this space usually in large
> subdivisions, with corresponding liberality in structural spacing and in
> expanse of glass and breadth of external openings. 4th, above this an
> indefinite number of stories of offices piled tier upon tier … 5th and last,
> at the top of this pile is placed a space or a story that … is purely
> physiological in its nature, — namely, the attic."*

and the rejection of the column analogy, by name:

> *"Certain critics, and very thoughtful ones, have advanced the theory that the
> true prototype of the tall office building is the classical column,
> consisting of base, shaft, and capital … Other theorizers … quote the many
> trinities in nature and in art"* — whereas *"From this results, naturally,
> spontaneously, unwittingly, a three-part division, — not from any theory,
> symbol, or fancied logic."*

The attic *"having no division into office-cells, and no special requirement
for lighting, gives us the power to show by means of its broad expanse of wall,
and its dominating weight and character … that the series of office-tiers has
come definitely to an end."* [cited]

⭐ **Generator rule (zones from programme):**

```
  zones = [ below_grade?, ground(public, large openings), second(public-ish,
            wide openings), typical^k (identical cells), attic(mechanical,
            broad wall, few/no windows) ]
  expressed facade zones = merge(ground, second) | typical^k | attic
```

The attic gets **fewer, smaller openings and more wall** because it has no
cells — a functional reason for the heavy top. That is a concrete correction
to a generator that simply repeats the typical-floor window into the top storey.

### 6.6 The TYPE record — schema

Combining the above: Moneo (type = shared formal structure), Argan (a posteriori,
two moments), Rossi (functionally indifferent), Klein (dimensions, circulation,
orientation), Longstreth (facade zoning), and the rules in §1–§5. A type is a
**record of ranges and enums**; an instance is a draw from it plus site inputs.

```
  TYPE
    id, name, lineage (parent type ids), era [from, to], region
    programme_default            # Rossi: overridable without changing the type
    -- plot / plan --
    frontage_m      [min, max]
    plot_depth_m    [min, max]
    plan_depth_m    [min, max]   # building depth; cf. August §2.2 lease span
    bay_m           [min, max]   # structural or compositional bay
    module_m        value | derive_rule   # §1.3, §3.1, §4.1
    bays_per_front  [min, max]
    -- section --
    storeys         [min, max]
    storey_h_m      { ground: [..], second: [..], typical: [..], top: [..] }
    -- facade --
    zoning          Longstreth enum (§6.4)
    rhythm          grammar string over {corner, end, bay, centre, slack}
    opening         { type: PUNCHED | RIBBON | CURTAIN | ARCADE,
                      w_over_bay: [..], h_over_w: [..],
                      per_storey_rule: EQUAL | DIMINISH(1/6) | BY_ZONE }
    alignment       VOID_OVER_VOID | FREE
    corner          enum (§1.3, §1.5, §3.3): QUOIN | HEAVY_PIER | HALF_UNIT |
                    COVER_PLUS_MULLION | SERRATED | FREE_COLUMN | CHAMFER_ENTRY |
                    ROUNDED | PLAIN
    slack           which element absorbs misfit (§1.8)
    -- top --
    roof            roof-operator id (roof_typology_and_math.md)
    top_treatment   CORNICE | PARAPET | ATTIC(¼–⅓) | NONE
    -- ornament --
    ornament_intensity  0..3
    ornament_order      Tuscan..Composite | NONE
    classical_mode      STRUCTURAL | APPLIED | NONE      # August §5A.6
    -- material / ageing --
    material_palette    MaterialStyle zone ids
    ageing_ops          list (Pessac ops, burgage infill, ...)
    -- provenance --
    sources             per field, with confidence mark
```

Every field is either a range (sampled), an enum (selected), or a derive-rule
(computed from other fields). **No field is free text.** That is the test for
whether a type description is usable by the generator.

### 6.7 Types filled — eleven records, sourced where I could source them

Ranges marked `—` are **not sourced in this session** and must be authored or
measured; they are left empty deliberately rather than filled from memory.

**T1 — Georgian London terrace house (1774 Act)**
```
  era 1774–c.1840 · region London · lineage: terrace house
  rate (London Building Act 1774):  1st > £850 or > 9 squares on the ground floor;
       2nd £300–850, 5–9 squares  [cited, Act text via vLex];
       3rd, 4th: lower bands — sources disagree (3rd £150–300/350, 4th < £150,
       < 350 sq ft)  [snippet]
       (a "square" of building = 100 sq ft  [UNVERIFIED — standard trade unit])
  external wall at foundation: 1st rate 2½ bricks / ≥ 1'-9½"; 2nd 2 bricks /
       ≥ 1'-5½"  [cited, Act]; party wall 1st rate 3½ bricks / ≥ 2'-6½" [cited]
  zoning: dado/basement | principal storeys | attic  (§1.7)
  opening: PUNCHED, VOID_OVER_VOID, DIMINISH upward (Palladian canon §1.6 —
       applicability to London terraces [UNVERIFIED])
  frontage, storey heights: —
```
⭐ The 1774 Act is a **type system written into law**: rates are keyed to value
and floor area, and the rate sets the wall thickness. That makes "rate" a
derived field — `rate = f(area, value)` → `wall_t = table[rate]`.

**T2 — Palladian villa (Veneto, 16th c.)**
```
  plan: Stiny & Mitchell tartan grid, mostly 5x3 (August §6.1)
  room ratios: Palladio's seven (August §6.1)
  storey height: flat ceiling = room breadth; vaulted: means (§1.11)
  opening: w = room breadth / 4.5 (range 1/5–1/4); h = 2⅙ w; EQUAL per storey;
           upper storey −1/6  [cited, I.25]
  corner: openings ≥ one opening width from corner  [cited]
  front: even column count, centre intercolumniation widest  [cited]
  order: by intercolumniation pairing (§1.3); entablature ⅕ (Ionic+)  [cited]
```

**T3 — Main Street two-part commercial block (US, c. 1850–1930)**
```
  zoning: TWO_PART_COMMERCIAL — public zone with display windows, belt course,
          private zone above  [cited via THC/Longstreth]
  storeys: 2–4  [cited via]
  ground: storefront = bulkhead | display window | transom; recessed entry;
          pilasters at party walls; cornice or parapet at top  [cited, WA DAHP
          "Anatomy of Main Street" vocabulary]
  corner: CHAMFER_ENTRY on corner lots ("double entry at chamfered corner")  [cited, WA]
  frontage, storey heights: —        programme_default: retail + offices/flats
```

**T4 — Chicago School tall office (1890–1910)**
```
  zoning: THREE_PART_VERTICAL by Sullivan's derivation (§6.5)  [cited]
  zones: ground + second (large openings) | typical^k (identical cells,
         "window with its separating pier, its sill and lintel") | attic
         (broad wall, no cells)  [cited]
  facade/interior: DECOUPLED in typical zone  [cited]
  bay, storey heights, storeys: —   (Wainwright, Guaranty measurements to pull, §13)
```

**T5 — Beaux-Arts bank / civic temple front (US, c. 1890–1930)**
```
  zoning: TEMPLE_FRONT or VAULT (2–3 storeys)  [cited via THC]
  classical_mode: APPLIED on a commercial plan (August §5A.6)
  order: full, pedestal 1/3, entablature 1/4 (Vignola) — 19-part division  [cited]
  bay: quantised by frieze pitch (§1.3)
  front: even column count, wider centre (§1.9)
```

**T6 — Haussmannian apartment block (Paris, 1853–c.1900)**
```
  height: facade ≤ 20 m on streets wider than 20 m (règlement 27 July 1859);
          roof within a 45° line; minimum storey height 2.60 m  [snippet]
  -> massing rule; hand to sibling track
  zoning, balcony storeys, rhythm: —   (APUR / règlement text to pull, §13)
```

**T7 — Setback tower (NYC, 1916–61)** — massing type; **owned by the sibling
track**. Facade note only: setbacks create *multiple tops*; each needs a top
treatment, not only the last.

**T8 — Slab block on pilotis (Unité d'habitation, Marseille, 1947–52)**
```
  overall 135 × 24 × 56 m  [cited, Cité]  (137 m [trade])
  ground: PILOTIS, 36 supports carrying an "artificial ground"  [cited]
  bay: 3.66 m = Modulor blue term; units 24 m deep, through-building  [cited; derived]
  frame/infill: "bottle rack" — factory-made cells inserted in a cast frame  [cited]
  facade: brise-soleil grid = unit grid; pattern change at the shopping street,
          levels 7–8  [cited]
  roof: roof garden / terrace (Five Points)  [cited]
  dwellings 337 [cited]
```

**T9 — Miesian curtain-wall tower (1951–1970s)**
```
  bay = n × mullion module, n ∈ {4, 6}: 21 ft / 5'-3"; 27'-9" / 4'-7½"  [cited]
  mullion: continuous applied I-section, full height  [cited]
  corner: COVER_PLUS_MULLION (A-B-B-A) | SERRATED  [cited]
  base: recessed glazed lobby, columns free; plaza on raised plinth  [cited]
  partition module = mullion module  [cited, Seagram]
  night emission: uniform per facade  [cited, Seagram]
```

**T10 — Miesian clear-span pavilion**
```
  Crown Hall: 120 × 220 ft; bents at 60 ft; 20 ft cantilevers; 10 ft module;
              18 ft clear; floor 6 ft above grade  [cited]
  Farnsworth: 8 columns at 6.60 m; ≈ 2.85 m clear; floor 5'-3" above grade  [cited]
  interior: universal space, partitions short of the ceiling  [cited]
```

**T11 — Meier white-panel institution (1975–1997)**
```
  module: derived from context (Frankfurt 17.60/16 = 1.10 m) or 30 in (Getty)  [cited]
  grid: second grid pivoted 3.5°–5°; 45° reserved for circulation  [cited]
  circulation: ramp as a separate curved volume; atrium  [cited]
  material: planar → stone/panel; curved → metal panel  [cited]
  colour: white (signature), overridable by context (Getty)  [cited]
  datum: parapet = neighbour's height  [cited, High]
```

The honest summary: **T2, T8, T9, T10, T11 can be generated from what is
sourced here; T1, T3, T4, T5 need storey heights and frontages measured (HABS /
survey drawings, §13); T6, T7 belong to the massing track.**

---

## 7. Consolidated rule / preference / signature table — with what the generator must expose

Same three classes as August §5.5. **RULE** = structural, geometric or
code-like, always on. **PREFERENCE** = a canon or school, chosen from a catalog
with era/region weights. **SIGNATURE** = identifies one architect; behind an
explicit, named, off-by-default switch.

| # | Statement | Class | Source (§) | AssetBash must expose |
|---|---|---|---|---|
| 1 | Bay = integer multiple of the facade's smallest repeat (frieze pitch, mullion, panel) | **RULE** | §1.3, §3.1, §4.1 | `facade_module_m`; `bay = n·module`; bay never an independent float |
| 2 | Misfit is absorbed by one designated element; canonical elements are never stretched | **RULE** | §1.3, §1.8, §3.3 | `slack_element` enum per rhythm; `slack_min/max`; on violation change the bay count |
| 3 | Column/pier axes continuous through all storeys; void over void | **RULE** | §1.4, §1.6 | vertical axis list shared by all floors; per-floor modules must be divisors/multiples on those axes |
| 4 | Corner piers heavier than run piers; openings ≥ one opening-width from the corner | **RULE** | §1.5, §1.6 | `corner_module_type`, `corner_pier_ratio` (default ⅔ void vs ⅓), `min_corner_solid = opening_w` |
| 5 | An arcade or colonnade ends on a solid | **RULE** | §1.5 | rhythm grammar terminals: run must start and end on `P` |
| 6 | Facade plane outboard of column line ⇒ facade may ignore the bay; flush ⇒ must respect it | **RULE** | §2.1, §3 | `facade_offset` (slab edge − column line); switches free vs bay-bound facade |
| 7 | Typical-zone facade need not reveal the plan; ground zone does | **RULE** (programme-derived) | §5.1, §6.5 | `ground_zone_coupled_to_programme = true`; typical zone generated plan-blind |
| 8 | Attic / top zone has no cells: fewer, smaller openings, more wall | **RULE** (programme-derived) | §6.5 | `top_zone_opening_density` < typical |
| 9 | Taper and many ratios are graduated by absolute size (band tables) | **RULE** (method) | §1.2; August §5A.3 | band-lookup CSV keyed to metres, not a constant ratio |
| 10 | Interior partitions land on the facade module (Miesian office) | **RULE** within the type | §3.1 | `partition_snap = mullion_grid` coupling flag |
| 11 | Material by surface curvature class (planar → stone/panel; curved → metal) | **PREFERENCE** with a fabrication basis | §4.4 | per-primitive curvature → `MaterialStyle` zone |
| 12 | Windows equal per storey; upper storeys ⅙ shorter; H = 2⅙ W; W = room breadth / 4½ | **PREFERENCE** (Palladio) | §1.6 | `opening.per_storey_rule ∈ {EQUAL, DIMINISH(k)}`, `h_over_w`, `w_from_room` |
| 13 | Order superposition at ⅚ scale; strongest order lowest | **PREFERENCE** (Vignola/Ware) | §1.4 | **per-floor module switch** `module[k] = module[0]·s^k`, `s` default ⅚; `order[k]` sequence |
| 14 | Entablature ¼ (Vignola) vs ⅕ (Palladio); Greek (∝ D) vs Roman (∝ H) scaling | **PREFERENCE** (school) | §1.2 | `ornament_order`, `entablature_ratio`, `entablature_scaling ∈ {GREEK, ROMAN}` |
| 15 | Whole order in 19 parts (pedestal 4, column 12, entablature 3) | **PREFERENCE** (Vignola) | §1.2 | inverse solver: storey height → order dimensions |
| 16 | Attic ¼–⅓ of the order below, on a high plinth | **PREFERENCE** | §1.7 | `top_treatment = ATTIC(ratio)` |
| 17 | Even column count, wider centre bay; odd count ⇒ no entrance on that face | **PREFERENCE** / coupling rule | §1.9 | rhythm grammar palindrome with `centre` symbol; `entrance_face` check |
| 18 | Durand: walls on axes, columns on intersections, openings on half-axes | **PREFERENCE** (method) — also the default AssetBash behaviour | §6.1 | axis lattice as the single source of wall, column and opening positions |
| 19 | Facade zoning chosen from Longstreth's eleven compositional types | **PREFERENCE** catalog (US commercial, 1850–1950) | §6.4 | `zoning` enum replacing fixed ground/middle/top |
| 20 | Module inherited from a neighbour; datum = neighbour's parapet | **PREFERENCE** (contextual) | §4.1, §4.6 | `module_source = NEIGHBOUR(id)`; `parapet_h = NEIGHBOUR(id)` |
| 21 | Second grid pivoted 3.5°–5° about a named point; 45° only for circulation | **PREFERENCE** → **SIGNATURE** when applied as a style | §4.2 | `OP-PIVOT-GRID(pivot, θ, region)`; θ bound by element class |
| 22 | Regulating-line agreement (similar / reciprocal rectangles) | **PREFERENCE** (Le Corbusier's check) | §2.3 | score **S5**, off by default |
| 23 | Dimension series (geometric, two ladders) as quantiser | **PREFERENCE** (method) | §2.4 | `dimension_series(seed, ratio, ladders)` |
| 24 | Pilotis ground zone; roof garden; ribbon window | **PREFERENCE** (modernist catalog) | §2.1 | `ground_zone=PILOTIS`, `opening_type=RIBBON`, roof op |
| 25 | Uniform night emission per facade | **PREFERENCE** → Miesian | §3.4 | `emission_pattern ∈ {RANDOM_CELLS, UNIFORM}` |
| 26 | The Modulor's specific values | **SIGNATURE** — Le Corbusier | §2.4 | series preset `MODULOR_RED/BLUE` |
| 27 | Applied I-section mullion over column cover; A-B-B-A; serrated corner; recessed lobby + plaza | **SIGNATURE** — Mies | §3 | corner enum values; `mullion_profile`; `base_recess` |
| 28 | White enamel square-panel grid; ramp as curved volume; quadrant-minus-one plan | **SIGNATURE** — Meier | §4 | `panel_grid`, `circulation_volume`, colour preset |
| 29 | Stacked/shifted programme blocks each with its own module; loop/cantilever | **SIGNATURE** — OMA (the per-block module switch alone is a preference) | §5.2 | `OP-STACK-SHIFT`; per-block module |
| 30 | Serliana with variable side lights | **SIGNATURE** — Palladio (the *slack mechanism* it embodies is rule 2) | §1.8 | bay type `SERLIANA`, slack = side lights |

**The four controls that carry most of this** — the brief's examples, made
concrete:

```
  bay_rhythm         grammar string over {corner, end, bay, centre, slack}   rules 1,2,5,17,30
  per_floor_module   module[k], order[k], opening_rule[k]                  rules 3,12,13,15
  corner_module_type QUOIN | HEAVY_PIER | HALF_UNIT | COVER_PLUS_MULLION |
                     SERRATED | FREE_COLUMN | CHAMFER_ENTRY | PLAIN         rules 4,27
  storey_series      zones from programme (Sullivan) or from order (§1.7);
                     heights from a dimension series or band table          rules 7,8,9,19,23
  ornament_order     NONE | Tuscan..Composite, with entablature ratio and
                     scaling mode                                           rules 14,16
```

---

## 8. What is NOT reducible to rules — an honest list

1. **Choosing among correct answers.** Every rule here narrows the space; none
   picks the point. Two facades can satisfy every row of §7 and one be good.
   That residue is Vitruvius's *eurythmia* (August §5A.1), and nothing in this
   research computes it.
2. **When to break a rule.** Vitruvius at Fano breaks his column rule for a
   sightline; Palladio's Basilica breaks uniform bays because the old building
   forced it; Meier pivots a grid 3.5° because of a river. **The trigger for
   deviation is site-specific and narrative.** A generator can host deviation
   (OP-SLACK, OP-PIVOT-GRID) but it cannot know *which* site fact matters.
3. **Ornament as content.** The orders' *proportions* reduce to tables; capitals,
   sculpture, the specific profile of a cornice moulding do not reduce beyond
   the ten moulding elements the project already has. Their selection is
   authored.
4. **Material judgement.** Meier's choice of enamel because it ages well, the
   Getty's travertine because stone is *"associated with public architecture"*
   [cited, getty.edu] — reasons, not rules.
5. **Meaning and decorum.** Durand's *convenance*, Vitruvius's *decor*, Rossi's
   memory: what a building of this type *should* look like *here* is a cultural
   judgement. The TYPE record (§6.6) stores the outcome of that judgement; it
   cannot make it.
6. **Signatures cannot be recombined freely.** A Miesian mullion on a Meier panel
   grid on a Palladian rhythm satisfies the rules and is pastiche. §7's
   signature switches must be **mutually exclusive by default**.
7. **The rules were never applied without deviation.** Ware says the
   intercolumniation rules are *"seldom exactly followed"*; Vignola did not
   follow his own; Barcelona's "uniform grid" is a later redrawing. A generator
   that applies the tables perfectly is *more* regular than any building it
   imitates. The jitter layer must be designed — and its amplitude is art
   direction, not fact.
8. **Typology's own critics.** Moneo: types *"must be the starting point"*, but
   Rossi's types *"communicate only with themselves and their ideal context"*
   [cited]. A type catalog produces plausibility, not place.

---

## 9. Where I disagree with `building_plans.md` (August 2026)

Mostly I extend it; four points of difference:

1. **The Modulor (§5.1, §5.5).** August marks the Modulor figures **[snippet]**
   and classes "the Modulor" as **signature**. The figures are now [cited] (§2.4)
   and correct. But the classification should split: the **mechanism** (a
   two-ladder geometric dimension series used as a quantiser) is a general
   method — Vitruvius's graded tables and Ware's sixths are relatives — and only
   the **values** are signature. Also, Le Corbusier re-scaled the series to the
   foot (§2.4), which weakens August's "human body" framing further than August
   says.
2. **"Corbusier read Vitruvius" (§5A.2).** August states the parallel *"is not a
   coincidence — Corbusier read Vitruvius."* Nothing I read in this session
   supports or refutes that specific claim; *Towards a New Architecture*'s
   regulating-lines chapter cites the Piraeus arsenal, Notre-Dame, the Capitol,
   Blondel and the Petit Trianon, not Vitruvius. I would mark it [UNVERIFIED]
   until a source is found.
3. **Upper-order reduction.** August §5A.4 gives Vitruvius's basilica rule
   (upper columns ¼ smaller) without competitors. There are at least three
   rules — ¾ (Vitruvius), *"quelquefois d'un quart"* (Durand), ⅚ (Vignola/Ware)
   — and ⅚ is the one with a geometric justification (upper lower-diameter =
   lower upper-diameter). The generator default should be ⅚, with ¾ as the
   Vitruvian preset.
4. **§6.1's limit "ground plans only — not façades"** is right about Stiny &
   Mitchell, but should not be read as saying the Palladian system lacks a
   facade specification. Book I chs. 11–25 contain a nearly complete opening and
   corner policy (§1.5–1.6 here). The grammar is missing a stage, not the source.

No figure in the August doc was found to be wrong.

---

## 10. Could not verify

| Claim | Status | What would settle it |
|---|---|---|
| Seagram 5:3 proportional system; tower depth in bays | no source found | Mies archive drawings (MoMA) |
| Seagram tower-corner detail | not in the LPC text | same |
| 860–880: bay count per face, column-cover width `c`, mullion flange `t` | Chicago Landmark report 403 | the report (chicago.gov) or HABS |
| 860–880: 21 ft bay | [trade] only (consistent with 4 × 5'-3") | same |
| Meier 3 ft (≈ 90 cm) panel | not found for any building; Frankfurt 1.10 m, Getty 30 in | Meier monographs (§13) |
| High Museum panel size; Getty axis angle; Smith and Douglas house elevations | not found | same |
| Atheneum 2'-6" panel | [snippet] | same |
| Getty 60 in / 15 in panel variants | [snippet], sources conflict | *Building the Getty* (Meier 1997) |
| CCTV diagrid density following stress | [snippet] | Arup Journal 2005-2 (blocked) |
| De Rotterdam shift heights, per-block programme | not on OMA's page | OMA monograph / *Elements* |
| *Delirious New York* "lobotomy", "vertical schism", Downtown Athletic Club section | not read | the book (§13) |
| Quatremère's type-vs-model sentence | memory only | Younés translation (§13) |
| Caniggia's typological process; Conzen's burgage-cycle stage names | memory / [snippet] | Caniggia & Maffei; Conzen 1960 |
| Palladio Corinthian 9½ D (OCR "five") and diminution 15–20 ft band (non-monotonic as printed) | OCR / translation | a modern critical edition (Tavernor & Schofield, MIT 1997) |
| Palladio's three vault-height means beyond the geometric example | OCR damaged | same |
| Vitruvius systyle front 23 parts vs reconstruction 19½ | text vs arithmetic | Rowland & Howe, or the Budé edition with commentary |
| Georgian 3rd/4th rate thresholds; "square" = 100 sq ft | [snippet] / [UNVERIFIED] | Act text; Survey of London |
| Haussmann 20 m / 45° / 2.60 m | [snippet] | the 1859 règlement; APUR |
| Piano nobile zone heights; Main Street storey heights; Chicago School bays | not sourced | HABS measured drawings |
| Five Points verbatim text | read as a close summary only | Conrads, *Programs and Manifestoes* |
| Le Corbusier's 8× ribbon-window daylight claim | his claim; no measurement | — (do not use) |
| Pevsner's building-type classification | not read | the book |

---

## 11. Sources fetched and read

**Classical**
- Vitruvius, *De architectura*, Gwilt translation, LacusCurtius —
  `penelope.uchicago.edu/Thayer/E/Roman/Texts/Vitruvius/3*.html` and `4*.html`
  (III.3, III.5, IV.1, IV.3, IV.7).
- Palladio, *The Four Books of Architecture*, trans. Isaac Ware (1738), Internet
  Archive OCR — `archive.org/stream/gri_33125011569684` (Book I chs. 11–25).
- W. R. Ware, *The American Vignola*, Part I (1920 ed.) —
  `archive.org/download/americanvignola01wareuoft`; Part II (1929 ed.) —
  `archive.org/download/TheAmericanVignolaPartII`.
- Finestre sull'Arte, *The Palladian Basilica of Vicenza, classical harmony* —
  `finestresullarte.info/en/travel/the-palladian-basilica-of-vicenza-classical-harmony` [trade].

**Le Corbusier**
- *Towards a New Architecture*, trans. F. Etchells, Internet Archive OCR —
  `archive.org/download/in.ernet.dli.2015.208774`.
- *El Modulor 2* (Spanish ed.), Monoskop —
  `monoskop.org/images/d/d1/Corbusier_Le_Modulor_2_ES.pdf`.
- Five Points reproduction — `hosting.uaa.alaska.edu/afbeb/AET121/AET121_lecorbusier_five_points.htm`.
- Cité de l'architecture et du patrimoine, *La Cité radieuse* fact sheet —
  `citedelarchitecture.fr/sites/default/files/documents/2017-09/fo_citeradieuse_def_0.pdf`.
- M. Leśniakowska, *"Le Corbusier's numbers and measures"*, *Academia* (PAN) —
  `journals.pan.pl/Content/127198/...` (context on 175 cm base; not used for numbers).

**Mies**
- NYC LPC, *Seagram Building, including the plaza*, LP-1664 (1989) —
  `s-media.nyc.gov/agencies/lpc/lp/1664.pdf`.
- NPS, *S. R. Crown Hall* NHL nomination (2001) —
  `npgallery.nps.gov/NRHP/GetAsset/NHLS/01001049_text`.
- NPS, *Farnsworth House* NHL nomination —
  `npgallery.nps.gov/GetAsset/bdafd4cc-bd13-457f-92d5-24df171df7b6`.
- C. Newton, *"The Barcelona Pavilion — Real and Imagined"*, 91st ACSA
  International Conference, Helsinki 2003 —
  `acsa-arch.org/proceedings/International Proceedings/ACSA.Intl.2003/ACSA.Intl.2003.85.pdf`.
- ArchDaily, *AD Classics: 860-880 Lake Shore Drive* [trade]; Archiseek, *860-880
  Lake Shore Drive* [trade].

**Meier**
- P. Cannon-Brookes, *"Frankfurt and Atlanta: Richard Meier as a designer of
  museums"*, *Int. J. Museum Management and Curatorship* 5:1 (1986) 39–64,
  DOI 10.1080/09647778609515004 — via `architecture-history.org/library/AJ/`.
- Archinect, *The New Harmony Athenaeum: Richard Meier interviewed by Ben
  Nicholson* (2010).
- Getty, *Architecture | Getty Center* — `getty.edu/visit/center/architecture.html`.
- C. A. H. Flores, Getty Center entry (after Sennott, *Encyclopedia of Twentieth
  Century Architecture*), architecture-history.org [trade/encyclopedia].

**OMA**
- OMA, *De Rotterdam* and *CCTV Headquarters* project pages — `oma.com/projects/...`.

**Typology**
- J.-N.-L. Durand, *Précis des leçons d'architecture*, vol. 1 (1802), Internet
  Archive OCR — `archive.org/download/prcisdesleon01dura`.
- R. Moneo, *"On Typology"*, *Oppositions* 13 (1978) 22–45 —
  `usmodernist.org/OPP/OPP-1978-13.pdf`.
- L. Sullivan, *"The Tall Office Building Artistically Considered"* (1896),
  Internet Archive OCR — `archive.org/download/tallofficebuildi00sull`.
- Texas Historical Commission, *Commercial Architecture* (Longstreth types) —
  `thc.texas.gov/public/upload/preserve/survey/survey/Commercial Architecture.pdf`.
- Washington DAHP, *Anatomy of Main Street* — `dahp.wa.gov/sites/default/files/Anatomy_of_MainStreet.pdf`.
- London Building Act 1774 (Fire Prevention (Metropolis) Act) text excerpt, vLex.

**Fetch failures** (why some items are [snippet]): chicago.gov landmark PDF
(403); sah-archipedia.org (403); architecturelab.net (403); hmdb.org (403);
c82.net (403); arup.com journal PDF (blocked); richardmeier.com and
architecture.org (DNS); curatorialproject.com (TLS certificate failure — not
bypassed); cam.ac.uk article (HTML wall). An Internet Archive upload of
*Delirious New York* appears unauthorised and was deliberately not used.

---

## 12. Check script output

`architecture_rules_check_v001.py`, run with Python 3.11 (`python -I`).
**FAILURES: 0** — every [derived] figure in this document reproduces. The
script also reports where the **sources'** own numbers do not close (marked
MISMATCH); those are findings, not errors. Condensed:

```
§1.1 Vitruvius Doric front:   diastyle tetrastyle 27 = text 27  agrees
                              diastyle hexastyle  42 = text 42  agrees
                              systyle tetrastyle  19.5 vs text 23   MISMATCH
                              systyle hexastyle   29.5 vs implied 35 MISMATCH
§1.2 entablature, 10 D Corinthian: Vignola 2.5 D, Palladio 2.0 D, +25 %   OK
     Palladio Doric parts 3.667 modules vs 1/4 of column 4.333 / 3.75 / 4.0  MISMATCH
     Vignola 19 parts = 4 + 12 + 3                                       OK
     order height with pedestal: Tuscan 11.083 D … Corinthian 15.833 D
     diminution: at the same height Palladio tapers less                 True
                 Vitruvius table monotonic                               True
                 Palladio table as printed monotonic                     False  MISMATCH
                 (a 6½/7½ reading of the 15–20 ft band would be monotonic)
§1.3 eustyle fronts 11.5 / 18 / 24.5 D                                    agree
     monotriglyph 2.5 / ditriglyph 3.75 on centres; 3⅓ D = 20 dentils = 5 modillions  OK
§1.4 superposition heights 7.000 6.667 6.250 5.787 4.823; eustyle→diastyle, monotriglyph→systyle  OK
§1.5 Roman arch axes / pitch: Doric 5, Ionic 39, Corinthian 10; with pedestal 6, 48, 13  OK
§1.6 Palladio window: 4 ft × 8.667 ft, H/W 2.1667; storey 2: 7.222 ft; storey 3: 6.019 ft  OK
§1.11 vault means for 9 × 4 ft: A 6.500, G 6.000 (= Palladio), H 5.538; H ≤ G ≤ A   OK
§2.4 Modulor: all published values within 0.65 cm of 113·φ^k / 226·φ^k;
     red all nearest-cm; blue 12 and 958 = 2 × rounded red, not nearest-cm
     86 + 140 = 226; 226 + 33 = 259; 366 = 2 × 183                        OK
§3.1 Seagram 27'-9" / 4'-7½" = 6; 860–880 21' / 5'-3" = 4; Crown Hall 3×60+2×20 = 220,
     120/10 = 12, 60/10 = 6; Farnsworth 3 × 6.60 = 19.80 m                OK
§3.3 A-B-B-A pane widths printed for illustrative c, t (UNVERIFIED values)
§4.1 Frankfurt 4 × 17.60 = 70.40; 17.60/16 = 1.10; 0.55; Getty 30 in = 76.2 cm  OK
§2.3 S5 toy facade: 3 of 4 rectangles regulated, S5 = 0.75
FAILURES: 0
```

---

## 13. To request through USC

Grouped by what each would change. **Nothing in this document paraphrases a
work listed here as unread.** DOIs/ISBNs are given where I saw them; those
marked ⚠ I did not verify.

### Tier 1 — would turn [UNVERIFIED] into [cited] for numbers that drive geometry

| # | Citation | Settles |
|---|---|---|
| 1 | Palladio, A., *The Four Books on Architecture*, trans. R. Tavernor & R. Schofield, MIT Press, 1997 ⚠ ISBN not verified | Corinthian 9½ D; diminution table; vault-height means; clean text for every §1.5–1.6 rule |
| 2 | Vitruvius, *Ten Books on Architecture*, trans. I. D. Rowland, commentary T. N. Howe, Cambridge UP, 1999 (also August §9 #29) | the systyle 23-part front; the band tables |
| 3 | Chicago Commission on Chicago Landmarks, *860–880 North Lake Shore Drive Apartments*, designation report (c. 1996) — chicago.gov PDF blocked to automated fetch | bay count, column-cover width, mullion detail |
| 4 | Schulze, F. & Windhorst, E., *Mies van der Rohe: A Critical Biography*, new and revised ed., University of Chicago Press, 2012 ⚠ | Seagram tower bays, corner detail, the 5:3 question |
| 5 | Meier, R., *Building the Getty*, Knopf, 1997 ⚠; and Frampton, K. & Rykwert, J., *Richard Meier, Architect* (Rizzoli, multi-volume) ⚠ | Getty module variants and axis angle; Smith/Douglas house elevations; High Museum panel size |
| 6 | HABS measured drawings — Wainwright Building (St. Louis), Guaranty Building (Buffalo), representative Main Street blocks — via the Library of Congress HABS/HAER collection (free, but large; worth a librarian's help) | T3/T4 storey heights and bays |

### Tier 2 — the typology theory that was read only through Moneo or not at all

| # | Citation | Why |
|---|---|---|
| 7 | Durand, J.-N.-L., *Précis of the Lectures on Architecture*, trans. D. Britt, intro. A. Picon, Getty Research Institute, 2000 ⚠ | English text and Picon's analysis of the grid method; vol. 2 (*Marche à suivre*) not read |
| 8 | Quatremère de Quincy, *The Historical Dictionary of Architecture*, trans. S. Younés, Andreas Papadakis, 1999 | the *Type* entry verbatim (type vs model) |
| 9 | Rossi, A., *The Architecture of the City*, MIT Press / Oppositions Books, 1982 | type as permanence, primary elements, first-hand |
| 10 | Argan, G. C., "On the Typology of Architecture", *Architectural Design* 33 (Dec. 1963) ⚠ | the a-posteriori definition first-hand |
| 11 | Vidler, A., "The Third Typology", *Oppositions* 7 (1976) — free on Monoskop | typology after Rossi |
| 12 | Klein, A., *Das Einfamilienhaus, Südtyp* (1934) ⚠ | ⭐ the earliest parametric type study Moneo identifies — dimensions, circulation, orientation |
| 13 | Pevsner, N., *A History of Building Types*, Princeton UP / Thames & Hudson, 1976 | functional type classification |
| 14 | Caniggia, G. & Maffei, G. L., *Architectural Composition and Building Typology: Interpreting Basic Building*, Alinea, 2001 (Eng. trans.) ⚠ | the typological process — a transformation grammar on row houses |
| 15 | Conzen, M. R. G., *Alnwick, Northumberland: A Study in Town-Plan Analysis*, Institute of British Geographers Publication 27, 1960 | burgage cycle, plot series — a plot-ageing operator |
| 16 | Longstreth, R., *The Buildings of Main Street: A Guide to American Commercial Architecture*, Preservation Press, 1987 | the eleven types first-hand, with zone proportions |

### Tier 3 — OMA, read only second-hand

| # | Citation | Why |
|---|---|---|
| 17 | Koolhaas, R., *Delirious New York*, Oxford UP 1978 / Monacelli 1994 | lobotomy, vertical schism, Downtown Athletic Club section — quoted nowhere here |
| 18 | OMA, Koolhaas, R. & Mau, B., *S,M,L,XL*, Monacelli, 1995 | "Typical Plan", "Bigness" (the latter read from a reproduction in August) |
| 19 | Carroll, C., Cross, P., Duan, X. et al., "CCTV Headquarters, Beijing, China: structural engineering design and approvals", *The Arup Journal* 2005 No. 2 ⚠ author list partial | whether diagrid density follows stress |

### Tier 4 — computational facade literature, flagged for the next study track

| # | Citation | Why |
|---|---|---|
| 20 | Müller, P., Wonka, P., Haegler, S., Ulmer, A. & Van Gool, L., "Procedural Modeling of Buildings", *ACM Trans. Graphics* 25(3), 2006 (SIGGRAPH) ⚠ DOI not verified | the CGA split grammar — the facade-grammar baseline the §1.10 rhythm strings and §7 controls should be compared against |
| 21 | Wonka, P., Wimmer, M., Sillion, F. & Ribarsky, W., "Instant Architecture", *ACM Trans. Graphics* 22(3), 2003 ⚠ | split grammars with attribute-matching control — closest prior art to the TYPE record driving a facade |
| 22 | Stiny, G., "Introduction to shape and shape grammars", *Environment and Planning B* 7, 1980 ⚠ | for extending August §6.1's grammar with a facade stage |

⚠ Items 20–22 are recalled bibliographic references, not fetched in this
session; they are listed because they are the obvious next comparison, and their
details must be checked before citing.
