# Review v001 — `architecture_rules_v001.md` and its check script

Adversarial review, 2026-11-30. Reviewer's reproducible checks:
`architecture_rules_review_v001.py` (same folder; `python -I`, no dependencies).
Primary texts were downloaded and searched, not recalled. The files under review were not edited.

## Verdict: SOUND WITH CORRECTIONS

The source work is better than average. Every quotation I checked against its primary text is
verbatim: 23 passages across Seagram LPC, Sullivan, Durand, Palladio/Ware 1738, the American Vignola,
Vitruvius and the Crown Hall nomination. Every number in the three TYPE records I traced comes from a cited
source. Nothing is invented. The problems are in four other places:
(a) the generator rules the document builds on those sources;
(b) two readings that put words in an author's mouth;
(c) a few confidence marks that rise between body and summary;
(d) a check script that confirms the author's arithmetic but cannot catch a wrong source.

**Corrections required before building** (detail in the findings):

1. Rewrite table rules 1 and 2 and OP-SLACK against the tool as it is built (grammar v003 J2). Make
   "canonical elements never stretched" a PREFERENCE, not a RULE. Allow two symmetric slack elements. Give
   the case where no bay count is feasible. (F1, F2)
2. Remove Sullivan as the authority for "typical zone is plan-blind". He argues the opposite.
   Rule 7 then rests only on [snippet] Koolhaas and August's Bigness reproduction. (F3)
3. The Vitruvius systyle "mismatch" is a Gwilt mistranslation. The Latin and Morgan both say 19½ / 29½.
   Delete it as a source inconsistency and take it out of §10 and §13. (F4)
4. §1.4: the superposition batter is about 110 mm per storey, not millimetres. Correct the hand-off to
   the massing track. (F5)
5. §1.11 / T2: Palladio takes the window size from a reference room proportioned 5:3, not from the
   "principal room". (F6)
6. Fix the marks: the 21 ft bay is [trade] in the summary and T9, as it already is in the body. T11's
   "45° reserved for circulation" contradicts the document's own 15° auditorium. Attribute ⅚
   superposition to Ware ("it is usual"), not Vignola. The §13 sentence "nothing in this document
   paraphrases a work listed here as unread" is false. (F7)
7. §1.4 and §9.3: Durand's "d'un quart" is the same rule as Vitruvius's, and Durand also gives "d'un
   diamètre seulement". There are two rules plus a variant, not three. (F9)
8. §6.7: withdraw "T2, T8, T9, T10, T11 can be generated from what is sourced here". (F12)
9. §3.3 A-B-B-A formula: pane_A = p − t/2 − c/2, not p − t − c/2. (F8)
10. Close two open items the reviewer settled. Palladio's Corinthian 9½ D: the "five" is a printer's
    error, corrected in Ware's own 1738 errata. The non-monotonic taper table is in the 1570 Italian, so
    it is not a transcription error. (F10)

---

## Process risk: structural damage from the WFC cross-append — NOT A PROBLEM

Checked:
- Sections run Summary, Relation, 0–13 in order.
- Subsections 1.1–1.12, 2.1–2.6, 3.1–3.6, 4.1–4.7, 5.1–5.3 and 6.1–6.7 are contiguous, with no gaps.
- `grep -i "wfc|wave function|collapse"` finds nothing.
- No line longer than 60 characters appears twice.
- No table ends mid-row.
- No sentence stops mid-way.
- Every cross-reference into `building_plans.md` resolves: §2.1, 2.2, 2.3, 4.3 (S1–S4), 5.1–5.5,
  5.2 OP-1, 5.3 OP-MAD, 5A.1–5A.6 and 6.1 ("ground plans only — not façades", line 1721).
- §12 matches an actual run of the script: 0 failures, the same MISMATCH lines.

One cosmetic seam: line 660–661 has `---` straight after a table row, with no blank line. It is probably
the rebuild join. It renders as a break in GFM.

---

## Findings, ranked by what they would cost Jordan

### F1. The central generator rules conflict with the tool they target — CONFIRMED

The claim (table rule 1): *"Bay = integer multiple of the facade's smallest repeat … bay never an
independent float"*. Rule 2: *"Misfit is absorbed by one designated element; canonical elements are never
stretched … on violation change the bay count"*. Rule 12: *"Windows equal per storey"*.

**Why it fails on this tool:**

- Grammar v003 J2: *"`resample` each run at the module width … equal modules no wider than the width
  (module width is a maximum)"*. That produces a different float module on every run. Review script R10:
  23 m → 2.875 m, 17 m → 2.833 m, 11 m → 2.750 m.
- J6 sizes each window from its own opening. Windows therefore differ run to run, which breaks
  Palladio's "all windows in one storey equal" — the very rule the document calls the most valuable.
- "Module" means two things. AssetBash's wall *module* is the document's *bay* (one opening per module).
  The document's "module" is a sub-bay repeat: triglyph, mullion, pane (§2.2: *"The module is the unit,
  not the window"*). Rule 1 read with AssetBash's meaning is either vacuous or a demand to replace J2.
  That is a day lost to a word.
- J2's own column records that Apartment and Victorian already "leave a short remainder module", which
  is the slack approach. J6 lists it as a defect source ("wrong for remainders"). The document recommends
  the variant the grammar study flags, and does not mention that the study flags it.

**OP-SLACK as written has no solution for some runs.** Review script R9: module 3.0 m, slack ∈ [1, 2] m.
For a 20.5 m or 21.2 m run, no bay count works. "Change the bay count" fails whenever
slack_max − slack_min < module.

**It also contradicts its own precedents.** "Choose ONE sub-element per bay" against a palindrome
requirement (§1.10) breaks symmetry. Every cited precedent uses two slack elements: 860–880 A…A, and the
Serliana's left and right side lights.

**Consequence:** a facade rewrite started from §7 would hit J2 on day one and have no stated fallback.

### F2. "Canonical elements are never stretched" is classed RULE; the main source stretches them — CONFIRMED

The document's own authority, Ware, does the opposite in several places:

- *American Vignola* Pt I, p. 43 (archive.org `americanvignola01wareuoft`, OCR ~l. 3110–3122). For coupled
  Corinthian columns: *"it is necessary to widen each of the two caissons between the Modillions by
  one-twelfth Diameter, and increase the width of the Dentils and Interdentils by one-eighth"*.
- Ware Pt II, p. 5 (`TheAmericanVignolaPartII`, OCR ~l. 737): *"If a Corinthian arch is set above a
  Doric arch … either the modillions must be set nearer together or the triglyphs set farther apart, or
  both."*
- Ware Pt I widens the pycnostyle to 1¼ D *"to avoid crowding"*.
- Vitruvius's own angle solution widens the end metope.

The canonical repeat is stretched routinely. It is a preference with a named fallback, not a structural
rule.

**Consequence:** a hard constraint that real precedent violates. Combined with F1 it makes runs infeasible.

### F3. Sullivan is cited for the opposite of what he says — CONFIRMED

The claim (§5.1, then table rule 7, then T4 "facade/interior: DECOUPLED in typical zone [cited]"):
*"the American office building had already stated the licence in 1896"*, filed under
`Typical zone: DECOUPLED — the facade shows a repeated cell, whatever the floor contains (Sullivan; Koolhaas)`.

**What Sullivan says** (archive.org `tallofficebuildi00sull`, *Lippincott's* p. 404–405):

> *"the size of this standard office room as naturally predetermines the standard structural unit, and,
> approximately, the size of window-openings. In turn, these purely arbitrary units of structure form in
> an equally natural way the true basis of the artistic development of the exterior."*

and *"make them look all alike because they are all alike."* That is coupling: the facade expresses the
cell because the floor *is* cells. It is "form ever follows function", a few paragraphs later.

The Koolhaas half of the rule is [snippet] from a book the document says it did not read. So rule 7 has
no read source except August's reproduction of "Bigness".

**Consequence:** an architect will catch this on first read. It is the one place the document's
scholarship would be dismissed.

The rest of the Sullivan material checks out. The five zones are verbatim, and the column analogy is
named. "Rejects" overstates his tone: he *"shall, with however much of regret, dissent from them … I
regard them as secondary only"*. The document's quotation joins two passages about 100 lines apart with
"— whereas —". That is acceptable as an ellipsis, but it should be marked.

### F4. The Vitruvius systyle "mismatch in the source" is a translation error — CONFIRMED

The claim (§1.1, §12, §10): *"The systyle (monotriglyphic) case does not close … the text says 23 … it is
another instance of … the canonical numbers do not always close."*

Evidence (review script R1):

- **Latin, IV.3.7** (LacusCurtius `Thayer/L/Roman/Texts/Vitruvius/4*.html`): *"si tetrastylos erit,
  dividatur in partes XVIIII S, si hexastylos erit … XXVIIII S"*. That is 19½ and 29½.
- **Morgan 1914** (archive.org `vitruviustenbook00vitruoft`, OCR l. 4611–4613): *"nineteen and a half
  parts; if hexastyle, into twenty-nine and a half parts."*
- Gwilt's *"twenty-three … thirty-five"* is the translator's error.

The author's reconstruction is exactly Vitruvius. The practical advice ("use 19.5") was right. The
finding was wrong.

The check script cannot catch this class of error, because the "text" value is the author's own reading
(F11). The August document already used Morgan via Perseus for Book V, so a second translation was one
fetch away.

### F5. The superposition batter is decimetres, not millimetres — CONFIRMED

The claim (§1.4, handed to the massing track): *"a small per-storey inward batter of the wall plane —
real, but millimetre-scale, not a setback."*

Palladio I.11 (Ware OCR l. 2078): walls of the second storey *"half a brick thinner"*. The document's own
T1 figures (London 1774: 2½ bricks ≥ 1'-9½") give 1 brick ≈ 8.6 in. Half a brick is therefore ≈ 109 mm
per storey, about 0.33 m over three upper storeys (review script R8).

**Consequence:** the sibling track would discard a visible step that Palladio says is covered by *"a
fascia and a cornice"*, which is the string-course rule this same section derives.

### F6. Palladio's window size comes from a 5:3 reference room, not the principal room — CONFIRMED

The claim (§1.11): *"the **principal room sets the window width for the whole storey**."*

Ware 1738 Book I ch. 25 (OCR l. 3505–3509): *"To take the dimensions of the said windows, I like those
rooms very much whose length is two thirds more than the breadth … and according to the largeness of these
I make those of the other rooms."*

The reference is a 5:3 room, Palladio's preferred mid-size proportion, not the sala. In a villa whose sala
is 30 ft wide, a generator keyed on the principal room gives 6.7 ft windows instead of 4 ft.

Everything else in §1.6 is verbatim and correct (see the "Checked and correct" section).

### F7. Marks rise between body and summary; two attributions are wrong — CONFIRMED

- **21 ft bay at 860–880.** It is [trade] in §3.1 and §10, but "[cited; ratios derived]" in Summary
  item 1 and "[cited]" in T9.
- **T11** labels *"second grid pivoted 3.5°–5°; 45° reserved for circulation [cited]"*. That is the
  author's generalisation, and the document's own §4.2 table lists the High Museum *auditorium* at 15°,
  which is not circulation (review script R11).
- **⅚ superposition attributed to "Vignola / Ware"** (§1.4, §9.3, table rule 13). The rule is Ware's:
  *"It is usual, accordingly…"* (Pt I, OCR l. 3218). Ware's Pt II preface says the chapters on
  *"Intercolumniation and Superposition"* were **added** to Vignola's material.
- **§13:** *"Nothing in this document paraphrases a work listed here as unread."* It does:
  - *Delirious New York* in §5.1 (lobotomy and vertical schism, [snippet]);
  - Longstreth in §6.4 (via THC);
  - Quatremère, Argan and Rossi in §6.2 (via Moneo);
  - Caniggia in §6.3 (from memory).

  Each is marked inline, so the blanket sentence is the only false part.
- **Summary item 2:** *"Vitruvius contracts the corner intercolumniation … (and calls it a false
  method)"*. Vitruvius does not contract it. He reports that others do, and calls that false. §1.3 has
  this right.

### F8. The A-B-B-A pane formula is wrong by half a mullion — CONFIRMED (small)

§3.3 gives `pane_A = p − t − c/2` and calls the rule "exact". The quoted source says the mullions are
*"mounted on top of plates covering the columns"*, so mullion and cover overlap and the obstruction at
the column is c/2. The correct form is `pane_A = p − t/2 − c/2`. The document under-sizes A by t/2,
2.0 in at t = 4 in (review script R7).

### F9. Durand is not a third reduction rule — CONFIRMED

The *Précis* (archive.org `prcisdesleon01dura`), Partie II: *"Les colonnes supérieures doivent être
moins hautes que les inférieures; quelquefois, d'un quart de la hauteur de celles-ci; quelquefois, d'un
diamètre seulement."*

"D'un quart" is Vitruvius's ¾. The document counts it as a separate third rule (§9.3: *"at least three
rules"*) and drops Durand's second option, minus one diameter.

### F10. Three of the six "source mismatches" are misdiagnosed — CONFIRMED

The six are:
1. systyle tetrastyle;
2. systyle hexastyle;
3. Palladio Doric parts vs ¼;
4. Palladio taper table non-monotonic;
5. Modulor 958;
6. Modulor 12.

| Mismatch | Reviewer's finding | Status |
|---|---|---|
| 1, 2: Vitruvius systyle 19½ vs 23, 29½ vs 35 | Gwilt's mistranslation. The Latin and Morgan agree with the reconstruction (F4) | **Misreading — wrong edition** |
| 3: Palladio Doric parts 3⅔ vs ¼ of column | The arithmetic is right. But the 1⅙-module cornice is the one Palladio calls *"the dimensions of the cornice, according to Vitruvius; from which I have deviated … making them somewhat larger"* (Ware OCR l. 2574–2576). Against the free column the chapter opens with (7½ D = 15 modules) the gap is −2.2 %. Only against the pilaster-backed 17⅓-module column is it −15 % (review script R3). "Do not trust the headline fraction" is overstated | **Partly a misreading** |
| 4: Palladio taper table non-monotonic | The 1570 Venice edition (archive.org `qvattrolibridel00pall`, OCR l. 763–767) has the same figures: 6½ → 5½; 7 → 6½; 8 → 7. Ware is faithful. The document's suspicion of a transcription error is wrong, and the inconsistency is Palladio's own | **Genuine, in the source** |
| 5, 6: Modulor mixed rounding | Recomputed from 113, 226 and φ. On sourced values alone, 958 = 2 × 479 (not round(957.35)) and 33 = round(32.97) (not 2 × 16). The mix is real. The "12" case rests on an unsourced intermediate value, as the document admits | **Genuine** |
| Not one of the six: Palladio Corinthian "five modules and a half" | Ware's 1738 errata (OCR l. 1176): *"P. 21. l. 6. r. nine modules and an half"*. 1570: *"moduli noue e mezo"*. The value 9½ is right. The cause is a printer's error, not OCR. §10 and §13 Tier 1 #1 can drop it | **Resolved** |

### F11. The check script proves arithmetic consistency, not source fidelity — CONFIRMED

Review script R6 parses the script:
- 48 `check` call sites (53 executions);
- 9 `compare` call sites (11 executions), which by design can never fail.

**Genuine closures.** About 24 executed checks close two or more independently stated source figures:
- the Ware arch axes against pitch;
- Seagram 333 in / 55.5 in = 6;
- Crown Hall 3 × 60 + 2 × 20 = 220;
- Frankfurt 17.60 / 16 = 1.10;
- Ware's ⁶⁄₅ superposition consequences.

These are real.

**Definitional or tautological.** About 14:
- "Vignola entablature 10/4 = 2.5"; "pedestal = 12/3 = 4";
- "H/W = 13/6" after defining H from W;
- 86 + 140 = 226, checked twice;
- "120/10 = 12"; "24/2 = 12";
- "3 × 6.60 = 19.80";
- two inch-to-cm conversions.

**A self-comparison:**
`compare("Palladio at 15 ft equals Vitruvius 15-20 band", F(11, 13), F(11, 13))` prints "agrees".

**A pass that contradicts its own quotation.** `check("modern eustyle 3 1/3 D = 5 modillions")` prints OK.
The Ware sentence quoted beside it says *"every alternate one just under a Modillion"*. With 3⅓ D centres
and ⅔ D modillions, every column is under a modillion. Either Ware's sentence or the spacing needs a
note. The script silently confirms the arithmetic and hides the contradiction.

**"FAILURES: 0"** therefore means the author's arithmetic is self-consistent. It does not mean the
sources say what the author read, and F4 got through for exactly that reason.

### F12. The TYPE records are honest but cannot generate what §6.7 says they can — CONFIRMED

Schema range fields: `frontage_m`, `plot_depth_m`, `plan_depth_m`, `bay_m`, `module_m`,
`bays_per_front`, `storeys`, `storey_h_m`. Eight fields × 11 types = 88 slots. About 12 hold a number.

Except for T3 (storeys 2–4) and T9 (n ∈ {4, 6}), each filled value is **one building's dimension, not a
type range**: T10's Crown Hall and Farnsworth, T8's Unité. The records are also written in free-text
lines that do not use the schema's field names, against the schema's own test, *"No field is free text"*.

Traced in full:
- **T2.** Every value is a Palladio ratio and verifies (F6 aside). There is no absolute dimension at
  all, so nothing can be generated without authored room sizes.
- **T8.** 135 × 24 × 56 m, 36 pilotis, levels 7–8 and E2 3.66 × 24 m all verify in the Cité fact
  sheet. Two corrections:
  - "337 dwellings": the sheet says *"321 appartements (337 avec les chambres d'hôtel)"*.
  - "bay: 3.66 m" is the apartment's interior width. The structural axis spacing must exceed it by the
    wall/frame thickness; a search summary of a McGill essay gives a grid of about 4 m. PLAUSIBLE.
- **T9.** All figures trace. The 21 ft bay is marked [cited] but is [trade] (F7).

Mark tally inside the T1–T11 blocks: 67 lines, of which 37 carry [cited], 2 [snippet], 2 [UNVERIFIED],
1 [trade], 1 [derived], and about 24 are unmarked. The unmarked lines are mostly "—" placeholders,
continuations and authored enums.

**No invented numbers were found.** The finding is the claim *"T2, T8, T9, T10, T11 can be generated
from what is sourced here"*. None of them has storeys, frontage and storey height together.

### F13. "The switch between the Corbusian and the Miesian facade families" — PLAUSIBLE distortion

The reduction of Point 5 to `facade_offset > 0` is fair: the Five Points text does say the floors
project beyond the pillars. As a switch between families it fails on the document's own examples:

- The Unité has a free facade, yet its brise-soleil grid *is* the apartment grid (§2.5), so it is
  bay-bound.
- At Seagram the LPC says the first storey is *"recessed to reveal the outermost row of bronze-clad
  columns"*, which implies the curtain wall above is in front of them. It is still bay-bound (6 modules).

An outboard facade *permits* ignoring the bay. It does not predict a family. I did not confirm
Seagram's column/curtain-wall section from a drawing.

### F14. Assertions with no evidence — PLAUSIBLE

- *"A generator that distributes misfit evenly across all bays is **the single commonest reason**
  procedural facades look wrong"* (Summary 2, §1.8). No study, sample or survey is cited. It is stated
  as fact in bold.
- *"the 'Miesian grid' is partly a retrospective drawing convention"*, generalised from one
  conference paper about one building.

---

## What I checked and found correct (attempted to refute, could not)

- **Palladio's window rule, I.25** (Ware OCR l. 3500–3530). Every value is verbatim:
  - width between ¼ and ⅕ of the room breadth;
  - *"two squares and a sixth part of their breadth more in height"*;
  - breadth in 4½ parts;
  - all windows in one storey equal;
  - *"a sixth part less in the height of the void"* for each storey up;
  - void over void;
  - jambs ⅙–⅕.

  The corner distance is in I.11: *"so much space must be left between the aperture and the angles as
  the width of the opening"* (l. 2094). The derived 4 ft × 8⅔ ft is right.
- **Bay increments.** Doric 1¼ D, Ionic ⅙ D, Corinthian ⅔ D and Vignola's Composite ¼ D are stated
  explicitly by Ware:
  - Pt I, p. 43–44: *"the distance of the Columns on centers must needs be a multiple of one and
    one-fourth Diameters"*; Composite dentils *"one-fourth Diameter on centers"*.
  - Pt II, p. 4: *"the distance of the Ionic pilasters on centers, must be a multiple of one-sixth of a
    diameter, and of the Corinthian, a multiple of two-thirds"*.

  They follow from triglyph ½ D + metope ¾ D, dentil ⅙ D and modillion ⅔ D exactly as stated. The
  Summary's "Ware is explicit" holds, for arcades and pilasters.
- **⅚ vs ¼.** Ware: lower diameter of each shaft = upper diameter of the shaft below, scale ⅚ (verbatim).
  Vitruvius: *"upper columns … one-fourth less than those below"*, stated for the forum (V.1.3) and
  applied to the basilica *"as herein above described"* (V.1.5), *"both in respect of height and
  thickness"*. Both documents report their sources correctly. Choosing ⅚ as the default is a
  preference, not a correction of August.
- **Seagram** (LPC LP-1664, p. 6–7). All of the following are in the text, verbatim:
  - *"columns on 27'-9" centers … a 4'-7.5" module"*; 6 × 4'-7½" = 27'-9" exactly;
  - 52 % of the site, 100 ft back, three risers;
  - the flagpole as *"the only asymmetrical feature"*;
  - blinds at 45°, the 20 ft luminous band;
  - the 1961 zoning revision;
  - *"four-and-one-half by six inch bronze I-beam extrusions"*.
- **860–880 and Crown Hall.** The Spaeth passage is verbatim in the Crown Hall NHL nomination (5'-3"
  centres, A-B-B-A, *"signify the phenomenon of the structure"*). The Crown Hall table (10 ft module,
  60 × 120 ft bay, 6'-3" girder, 18 ft and 12 ft clear, 6 ft above grade, 27'-5") and the IIT 24 ft
  unit and "serrated" corner quotation match. The 21 ft bay is corroborated by trade sources only
  (Wikipedia, ArchDaily), so the body's [trade] mark is right. The Chicago landmark PDF still returns 403.
- **Getty 30 in module.** Corroborated (Wikipedia; Enclos project page) [trade-level].
- **Meier Frankfurt.** The 1.10 m square grid is corroborated by an independent search summary. The
  17.60/16 chain and 3.5° rest on Cannon-Brookes alone; I could not open it.
- **Vitruvius.** Eustyle 11½ / 18 / 24½, the diminution bands and the Ionic architrave bands are
  verbatim in Gwilt. The diastyle 27 / 42 front closes.
- **Durand.** The axis algorithm, *"l'élévation n'est que le résultat de l'un et l'autre"*, façade walls
  *"directement d'un angle à l'autre"*, walls corresponding to exterior columns, and the recursive
  division of the square are all verbatim in the 1802 OCR.
- **Ware quotations.** *"admirable standard … to be departed from"*, *"did not himself adhere closely"*,
  the 19-part division (4 / 12 / 3) and 5-part division, and Greek vs Roman entablature are all
  verbatim.
- **Longstreth via THC.** Eleven types, correctly named and counted. The storey ranges match the THC
  PDF.
- **Modulor arithmetic.** The red and blue series from 113 / 226 × φᵏ reproduce; the maximum deviation
  is 0.65 cm.
- **The August disagreements:**
  - #1: the Modulor is now [cited], and splitting method from signature is reasonable.
  - #2: downgrading "Corbusier read Vitruvius" is right. I found no evidence either; the documented
    reading is Choisy (search summary).
  - #3: see ⅚ vs ¼ above.
  - #4: not a real disagreement — the new document agrees with August's line 1721.

## What I did not check

The Farnsworth nomination, the Cannon-Brookes article, Moneo's *On Typology*, the *Modulor 2* PDF, the
Five Points course page, Newton (ACSA 2003), the 1774 Act text, the Haussmann règlement and the
Archinect interview. Claims resting only on those carry the document's own marks, unaudited.

## Sources the reviewer read

- Vitruvius IV.3 (Latin and Gwilt), III.3, V.1 — penelope.uchicago.edu/Thayer/{L,E}/Roman/Texts/Vitruvius/
- Vitruvius, Morgan 1914 — archive.org/download/vitruviustenbook00vitruoft
- Palladio 1570 — archive.org/details/qvattrolibridel00pall
- Palladio, Ware 1738 — archive.org/stream/gri_33125011569684
- W. R. Ware, *American Vignola* Pt I — archive.org/download/americanvignola01wareuoft; Pt II —
  archive.org/download/TheAmericanVignolaPartII
- Sullivan 1896 — archive.org/download/tallofficebuildi00sull
- Durand 1802 — archive.org/download/prcisdesleon01dura
- NYC LPC LP-1664 — s-media.nyc.gov/agencies/lpc/lp/1664.pdf
- NPS Crown Hall NHL — npgallery.nps.gov/NRHP/GetAsset/NHLS/01001049_text
- THC *Commercial Architecture* — thc.texas.gov/public/upload/preserve/survey/survey/Commercial Architecture.pdf
- Cité de l'architecture, *La Cité radieuse* — citedelarchitecture.fr/sites/default/files/documents/2017-09/fo_citeradieuse_def_0.pdf
- Search summaries (marked as such above): en.wikipedia.org/wiki/860–880_Lake_Shore_Drive;
  archdaily.com/59487; en.wikipedia.org/wiki/Getty_Center; enclos.com/project/getty-center;
  museumangewandtekunst.de/en/museum/architecture; fifthcolumn.library.mcgill.ca/article/view/325/315
