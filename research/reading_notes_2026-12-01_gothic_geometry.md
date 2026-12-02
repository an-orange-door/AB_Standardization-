# Reading notes: six papers on Gothic geometry

**Date read:** 2026-12-01. **Sources:** `U:/Research/GothicArchitecture/` (five PDFs, 55 pages, all read in full
except Bork's endnotes and reference list).
**Check script:** `gothic_geometry_check_v001.py` in this folder (standard library; exit 0). It re-derives every
number quoted below that is marked `[checked]`.

**Marks:** `[read]` = stated in the paper; `[checked]` = re-derived by the script; `[mine]` = my inference or my
application to the tools; `[recalled]` = from memory, not from these papers, so unverified.

| File | Paper | Kind | Use to us |
|---|---|---|---|
| `ah-7473-bork.pdf` | R. Bork, "Dynamic Unfolding and the Conventions of Procedure: Geometric Proportioning Strategies in Gothic Architectural Design", *Architectural Histories* 2(1):14, 2014, 20 pp. DOI 10.5334/ah.bq | Peer-reviewed, open access | **High.** The method. |
| `ah-7483-bork.pdf` | R. Bork, "The Geometry of Bourges Cathedral", *Architectural Histories* 2(1):24, 2014, 4 pp. DOI 10.5334/ah.bz | Position paper; the analysis itself is in online slides | Medium: a pointer |
| `inglis_kaplan_2012_b.pdf` | T. Inglis and C. Kaplan, "Circle patterns in Gothic architecture", *Bridges 2012*, pp. 133–140 | Conference paper, computer science | **High** for tracery |
| `vol62_no2_8.pdf` | S. Ren, "Mathematical formulation of the basic arch structures of Gothic architecture", *Parabola* 62(2), 2026, 15 pp. | School mathematics magazine; the author is a high-school student | Low authority, but clean formulas |
| `bridges2005-385.pdf` | J. Barrallo and S. Sanchez-Beitia, "Mathematical Models of Gothic Structures", *Bridges 2005*, 8 pp. | Conference paper, structural restoration | Low for generation |
| `Huerta_Art_001.pdf` | S. Huerta, "Geometry and equilibrium: The gothic theory of structural design", *The Structural Engineer*, 17 January 2006, pp. 23–28 (James Sutherland History Lecture) | Lecture paper by a structures professor (Madrid); scanned, OCR text | **High** for sizing rules (added later the same day, §7) |

---

## 1. Bork 2014: Gothic design is a procedure, not a set of proportions

### 1.1 The thesis `[read]`
- Classical design fixes the proportions of the finished building. Gothic design fixes "conventions of procedure,
  governing the dynamic unfolding of successive geometrical steps". Because the rules govern the steps, "the spatial
  relationships between building components varied far more widely in Gothic than in classical architecture".
- The process starts from the **ground plan** and pulls the elevation out of it. German sources call this *Auszug*,
  "pulling out": "the elevation of the pinnacle was then determined by stacking up a series of modules based on the
  ground plan".
- It is **self-similar**: "details such as pinnacles echo the forms of larger elements such as spires".
- Geometry and modules work together. Toker's term is **pseudo-modular**: dimensions are set by a geometric
  construction, then rounded to a convenient count of feet or blocks.
- Design as "architectural topiary": "geometry provides the quasi-random growth factor, while artistic judgment
  guides the pruning process".

### 1.2 The late-medieval handbooks `[read]`
- **Roriczer, 1486, on pinnacles.** Start with a square base; inscribe "a series of progressively smaller rotated
  squares" (quadrature); permute these with compass and straightedge to get the whole plan, including the footprint
  of the shaft; then stack modules taken from the plan to get the elevation.
- **Lechler, c. 1516, rules of thumb**, with the free span of the main vessel as the module:
  - side aisle span = one half of the module;
  - wall and pier thickness = one tenth of the module;
  - capitals of the main vessel at 1 or 1.5 modules above the floor;
  - small and large window mullions 5 and 7 units long, which approximates 1 : √2 (7/5 is 1.0 % low) `[checked]`.

### 1.3 Worked examples `[read; numbers checked]`
**Ulm tower plan** (unit = centre line to buttress axis).
- Walls and buttresses are one quarter as wide as the opening between them, so a buttress projects 0.2 units beyond
  its axis: Lechler's one-tenth rule.
- An octagon set by that module sits at 0.800; a second, geometric one sits at 0.765 = 2 sin 22.5°. The 3.5 % gap
  between them is real and visible in the drawing. Bork: the relationship "can only be understood by considering the
  interaction of modular and geometrical design strategies".
- A circle of radius 1.2 cuts the diagonals and the octagon rays at 0.849 and 1.109. Those are the buttress edges one
  storey up, so the buttress axis moves in to 0.979. The tower "pinches" as it rises, and the amount comes from the
  plan.

**Freiburg tower base** (unit = 6.19 m, centre line to the forward buttress axis).
- A 30° line and a 45° line from the same point meet at 1.268 = 2 / (1 + tan 30°). That is the corner of the masonry
  box: 2 × 1.268 × 6.19 = 15.70 m against 15.71 m surveyed.
- Mouldings stack in whole units above 1.15 (= 2 tan 30°). The first buttress setback is at 1.793 = 1.268 × √2.
- In the related drawing the spire fits a stack of squares 1.268 on a side, with tracery roundels at the box
  boundaries, to a tip at 19.21 units = 118.9 m.
- The upper tower plan is a twelve-pointed star made by fitting 30° wedges and equilateral triangles into the
  45° wedges of an octagon.

**Church cross-sections on one great octagon** (S = main vessel span between arcade axes = one facet).

| Level | Height | Where it is used |
|---|---|---|
| lower corners | S/√2 = 0.707 S | tops of the arcade capitals, Altenberg |
| equator | (1 + √2)/2 S = 1.207 S | top of the aisles, Reims and Clermont; triforium base |
| corner-ray on the inscribed circle | 1.669 S | high-vault capitals, Altenberg |
| upper corners | (1 + 1/√2) S = 1.707 S | main capitals, Prague (in units of the paired aisles) |
| top facet | (1 + √2) S = 2.414 S | vault keystones as first planned at Reims |

- Prague and Clermont use a main vessel exactly twice the aisle width.
- **Pseudo-modularity, measured:** at Altenberg the arcade capitals are at 9 column diameters = 9 × 0.830 m =
  7.470 m; the octagon gives 10.56/√2 = 7.467 m. The column diameter is itself 2.5 feet of 33.2 cm.

### 1.4 Two places where the paper's wording does not match its numbers
- **Freiburg spans.** The text calls 12.39 m "the span across the outer faces" and 6.19 m "the span between the axes".
  The construction, the 15.71 m box and the 118.91 m spire only work if both are measured from the centre line.
  `[mine, checked]`
- **Freiburg belfry in the drawing.** Said to be a square "twice the 1.268 dimension" (2.54), but given as heights
  5.48 to 9.07 (3.59 = twice 1.793). One of the two is a slip; the figure would settle it. `[checked]`

### 1.5 Limits of the paper
- These are fits found by the author, tested for precision in CAD but not against alternatives. Bork's own account of
  the method is "trial lines" kept when they match. He is answering exactly that criticism (Hecht, Frankl).
- All examples are great churches and towers in France and the German lands. Nothing on parish-scale work, secular
  buildings, or Gothic Revival practice.
- Windows, tracery, mouldings and vault ribs are mentioned, not analysed.

## 2. Bork, Bourges: a pointer
Four pages introducing an analysis that lives in online slides (DOI 10.5334/ah.bz.s1, not in the folder). Claims
`[read]`: the plan divides the east end in five; the elevation is pulled from it; the main vault height comes from
equilateral triangles; the whole section with its roof fills a square. So *ad quadratum* and *ad triangulum* can be
combined. Piers' plinths, not only their axes, serve as fixed points. No numbers are given in the PDF.

## 3. Inglis and Kaplan 2012: a small grammar for rose windows

### 3.1 The construction `[read; checked]`
- **Ring `R(n)`**: n equal circles inside a unit circle, each tangent to it and to its two neighbours.
  Radius r = sin(π/n) / (1 + sin(π/n)); centres at distance 1 − r, spaced 2π/n.
- ⚠ **The paper prints r = 1/(1 + sin θ). That is a misprint**: for n = 4 it gives 0.586, more than half the outer
  radius. Its own equation sin θ = r/(1 − r) gives the form above, which the script confirms makes neighbours tangent.
- **Recursion**: any circle may hold its own ring. Notation `R(4,4,4,4) = R(4⁴)`; alternating contents `R((3,5)³)`.
- **Central circle**: `R(n;1)` adds a circle of radius 1 − 2r in the middle, which may hold a ring too: `R(4;4)`.
  For n = 6 the centre circle equals the ring circles: seven equal circles. `[checked]`
- **Gap filling**: for each three mutually tangent circles add the Apollonian circle, but only the one that does not
  enclose the three.

### 3.2 Which nestings line up `[read; checked]`
The useful result. For nested rings to meet cleanly, the inner rings of two touching circles must touch at the same
point. The smallest inner count m for an outer ring of n:

| n | without centre, m_R(n) | with centre, m_C(n) |
|---|---|---|
| odd | 4n | 4n |
| ≡ 0 or 4 (mod 8) | 2n | 2n |
| ≡ 2 (mod 8) | n | n |
| ≡ 6 (mod 8) | n/2 | n |

Both tables equal 4n / gcd(n + 2, …), verified for n = 3 to 199. Examples: 7 → 28; the chain 3 → 12 → 24; a ring of 6
with centres nests in itself for ever.

### 3.3 Limits
- This is a generative model **inspired by** windows, not a survey of them. No historical window is reproduced or
  measured; the photographs are stock images with circles traced over them.
- It gives centres and radii only. Real tracery is a moulded bar with cusps and foils; that step is not here.

## 4. Ren 2026: arch formulas

### 4.1 What is usable `[read; checked]`
A pointed arch of half-span a from two arcs of radius R centred on the springing line at ±(R − a):

**rise h = √(2aR − a²)**

| Name in the paper | R | Rise / span |
|---|---|---|
| circular | a | 0.500 |
| low pointed | 1.5 a | 0.707 |
| equilateral | 2 a (radius = span) | 0.866 |
| lancet | 3 a | 1.118 |

So one number, R/a, spans round to lancet. Multifoil: n equal circles of radius R sin(π/n)/(1 + sin(π/n)) round a
circle, the arch being the upper half; the same ring as Inglis and Kaplan's, here with the formula printed correctly.

### 4.2 Caution
- A school magazine article by a high-school student. Two citations are unresolved ("[?, ?]").
- The 3-D "elliptical paraboloid" model of an archway is not how a splayed Gothic opening is formed; ignore it.
- The ogee and trefoil formulas are garbled in the PDF's text layer; I did not reconstruct them.
- Its attributions of arch types to periods and buildings are unsourced. In particular it calls the lancet "late
  Gothic", whereas the lancet is usually associated with early Gothic `[recalled]`.

## 5. Barrallo and Sanchez-Beitia 2005: structure, not form
A teaching paper on restoring Gothic churches: survey the building, measure stresses, run finite elements. Little
that generates form. Two points worth keeping `[read]`:
- "The making of a computer model is similar to the physical creation of the Cathedral. First, the columns and arches
  are constructed, followed by the vaults, piers and flying buttresses, and finally the walls, windows and ornaments."
- A real Gothic building is deformed and heterogeneous (long campaigns, changed designs, settled vaults), so an ideal
  model never matches it exactly.

---

## 6. What this offers the tools `[mine]`

These are proposals. Nothing here has been built or tested in Houdini.

### 6.1 The fit with how the AssetBash tools are already built
Bork's account of Gothic method is close to the house method: start from a plan outline, derive everything from it by
measurement, extrude, and let small parts repeat the logic of large ones. Three specific matches:
- **Plan, then pull out the elevation.** The building tools already go footprint → extrude → bands. Gothic adds that
  the *heights* come from the plan too (stack plan-derived squares), instead of being typed storey heights.
- **Pseudo-modular = geometry first, catalog second.** A construction gives 0.707 S; the built thing is 9 column
  diameters. That is the catalog pattern: compute the ideal, then snap to a row of real sizes and report the error.
- **Self-similarity = one generator at several scales.** A pinnacle generator, called at spire scale and at finial
  scale, is the Gothic rule and also the nested-HDA pattern.

### 6.2 Candidate generators, smallest first
1. **Pointed arch profile, one parameter (R/a).** A curve tool: span, R/a, optional stilt. Covers round to lancet. It
   would give Gothic and Gothic-Revival heads to the door and window tools. The window tool already has a
   round-top shape beside its rectangular and bay shapes (per its modeling study); a pointed head is the same idea
   with R/a above 1.
2. **Ring tracery, `R(...)` notation as the input string.** Parse the notation, emit circles with their nesting
   depth, add Apollonian fillers. The tangency table becomes a validity check that warns when a nesting will not line
   up. Output is centre lines; a moulding profile swept along them is the existing trim mechanism.
3. **Pinnacle by quadrature (Roriczer).** Square base → rotated squares → shaft footprint → stacked modules → spire.
   One generator, reused for buttress pinnacles, spire corner pinnacles and finials.
4. **Section by great octagon.** Given the nave span S, emit the level table in §1.3 as named heights (arcade capital,
   aisle top, triforium, vault spring, keystone), with Lechler's rules for aisle width (S/2) and pier thickness (S/10).
   This is a *preset generator* for a church massing, not a building tool.

### 6.3 Where it meets the Gothic material already in the library
The library has a Gothic module set and Gothic photogrammetry models. I have not measured either against these
constructions. A cheap first test before building anything: take one photogrammetry window or pinnacle, fit the
constructions above to it (arch R/a, ring counts, quadrature ratios), and see how close a few numbers get. If the fit
is poor, the scans are a better source than the theory.

### 6.4 What these papers do not give
- **Tracery bars, cusps, foils, mouldings**: the actual stonework of a window. Inglis and Kaplan stop at circles.
- **Vault rib geometry** and **flying buttress profiles**: named, not constructed.
- **Parish-church and secular Gothic, and Gothic Revival**, which is what a city tool mostly needs.
- **Any period-accurate dimensions** beyond the four buildings in Bork's examples.

### 6.5 Follow-up reading, all cited in these papers
- Bork, *The Geometry of Creation: Architectural Drawing and the Dynamics of Gothic Design* (Ashgate, 2011): the
  larger study these figures come from. Book; USC.
- L. Shelby, *Gothic Design Techniques: The Fifteenth-Century Design Booklets of Mathes Roriczer and Hanns
  Schmuttermayer* (Southern Illinois University Press, 1977): Bork's source for the pinnacle procedure. Book; USC.
- Bork's supplements, free at the DOIs above: the Bourges slides (10.5334/ah.bz.s1) and the Notre-Dame chevet plan
  (10.5334/ah.bq.s1).
- U. Coenen, *Die spätgotischen Werkmeisterbücher in Deutschland* (Scaneg, 1990): edition of the late-Gothic
  masters' booklets including Lechler's *Unterweisungen*. German.
- F. Toker, "Gothic Architecture by Remote Control: An Illustrated Building Contract of 1340", *Art Bulletin* 67
  (1985): 67–95: the source of "pseudo-modular".

---

## 7. Huerta 2006: the masters' sizing rules (added 2026-12-01, evening)

Read in full from the OCR text (6 pages). The formulas are images and came through the OCR damaged, so each one below
is rebuilt from the paper's own worked examples and marked. The figures were not read as images.

### 7.1 The thesis `[read]`
Gothic masters had no statics but did have a theory: rules of geometry that record stable shapes. Most rules are
**proportional** (a part is a fraction of the span, at any size). Huerta argues this is correct for masonry, because
masonry fails by losing balance, not by crushing, and balance depends on shape, not size. One late-Gothic Spanish
master, Rodrigo Gil de Hontanon (treatise c. 1544–1554), wrote **non-proportional** rules, where parts get relatively
slimmer as the building grows. Huerta argues these are a finer fit, not errors.

### 7.2 Proportional rules, as fractions of the span s `[read]`
| Part | Rule | Source named by Huerta |
|---|---|---|
| Wall thickness t | s/10 | German masters' booklets (Lechler and two others, 15th c.) |
| Buttress depth | 3 t = s/3.33 at the base; breadth = t; steps back with height | same |
| Cross (diagonal) rib depth | t/3 = s/30; width = half the depth | Lechler |
| Transverse arch | one third larger than the cross rib (he writes "s/22 nearly"; 30 ÷ 4/3 = 22.5) | Lechler |
| Tower wall thickness | height/20 | two of the booklets; Durer 1525 uses it (300 ft tower, 15 ft wall) |
| Tower counterfort | depth = wall thickness, breadth = 2/3 of it | same |
| Rib depths (Rodrigo Gil) | transverse s/20, diagonal s/24, tierceron s/28, wall rib s/30; for a rectangular bay s = mean of the two sides | Rodrigo Gil |
| Safe semicircular arch ring | thickness = s/18 (Huerta's own modern example) | Huerta |
| Buttress outer face | mean slope about 1:20 | Ungewitter 1890 |

Alberti's Renaissance tower rule is thicker than the Gothic one; the OCR reads 1/16 in the text and 1/15 in a figure
label, so the exact fraction is **unread**.

### 7.3 Two geometric buttress rules `[read]`; consequence `[mine]`
- **Rule 1** (Derand 1643; Martinez de Aranda c. 1590). Divide the transverse arch's curve into three equal parts.
  Drop a perpendicular from the first division point to the springing line. Its distance from the springing is the
  buttress thickness.
- **Rule 2** (Hernan Ruiz, 16th c.; Ungewitter 1859). Draw half the arch with its thickness. Draw the chord of the
  half arch, then a parallel line touching the outer curve. Where that line meets the springing line gives the
  buttress thickness.
- `[mine]` For a semicircular arch Rule 1 gives exactly s/4 (the division point is at 60 degrees; 1 − cos 60 = 1/2
  of the radius). A pointed arch gives less, a flattened arch more. So the rule turns the arch shape straight into a
  buttress size, which is how thrust really behaves. It pairs with the one-parameter pointed arch in §6.2.

### 7.4 Rodrigo Gil's arithmetic rules `[read]`; formulas `[rebuilt from his examples, arithmetic checked]`
All work only in Castilian feet (0.28 m); they are not unit-free.
- **Pier diameter** d = half the square root of (bay width + bay length + pier height). His example: 40 + 30 + 40 =
  110, root 10.49, d = 5.24 ft. Huerta reports a perfect match at the church of Villacastin.
- **Buttress.** Add the lengths of the half-ribs that land on the buttress; take off one third; add the buttress
  height; take the square root. One third of the root is the breadth, two thirds the depth (wall included), measured
  at the vault springing.
- **Tower wall** t = half the square root of the height. Checks: 120 ft gives 5.48 (he built 5); Segovia cathedral
  tower, 322 ft, gives 8.97 ft = 2.5 m against 2.8 m built, where the h/20 rule would ask for 4.5 m.
- **Tower counterfort** and **keystone weight** formulas: **unread** (OCR lost them). The keystone rule subtracts the
  ribs "that are sustained" from those "that sustain".
- Why non-proportional is right `[read]`: late Spanish vault webs have a fixed minimum thickness, so vault weight
  grows with the square of size while buttress weight grows with the cube; and wind on a tower grows with area while
  its weight grows with volume.

### 7.5 Construction order of a rib vault `[read]`
Platform at the springing; draw the vault plan on it; set the keystones on timber posts; build centring between
keystones; build the ribs; fill the webs from the edges inward. The heavy central keystone holds the rib skeleton down
while the webs load its haunches.

### 7.6 What this adds for the tools `[mine]`
- It fills two gaps listed in §6.4: **buttress size** and **rib sizes**. With §1.3 (heights from the plan) a church
  bay could be sized end to end from one number, the span: wall, buttress depth and breadth, pier, rib sections,
  tower wall.
- These are thicknesses, not shapes. Buttress steps, pinnacles and rib moulding profiles still need other sources.
- The data shape is the catalog pattern again: a small table of "part, fraction of span, source", with the rule set
  (German proportional, Spanish arithmetic) as a menu. Like the pitch trap in the standards book, the Spanish rules
  need a unit column: they are only valid in Castilian feet.
- The vault construction order is a ready build order for a vault generator: plan on a plane, keystones as points
  lifted to height, ribs as arcs between points, webs as skins between ribs. That is the skeleton-then-sweep pattern
  the library already uses.
- **Caution.** These are rules for churches with stone vaults. They say nothing about city buildings, and one
  lecture paper is a summary; Huerta's 2004 book and Sanabria 1982 are the full treatments.

### 7.7 Follow-up reading cited here
- S. Huerta, *Arcos, bovedas y cupulas* (Instituto Juan de Herrera, Madrid, 2004). Spanish; the author has made it
  freely available `[recalled]`.
- S. L. Sanabria, "The mechanisation of design in the 16th century: the structural formulae of Rodrigo Gil de
  Hontanon", *J. Soc. Architectural Historians* 41 (1982): 281–293. USC.
- J. Heyman, *The Stone Skeleton* (Cambridge, 1995). Book; USC.
- L. R. Shelby and R. Mark, "Late gothic structural design in the 'Instructions' of Lorenz Lechler", *Architectura* 9
  (1979): 113–131.

