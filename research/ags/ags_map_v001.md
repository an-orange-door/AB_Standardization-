# Architectural Graphic Standards, Student Edition (12th ed., Wiley 2017) — map pass v001

**Date:** 2026-12-01. **Source:** `U:/Research/GraphicStandards/` (PDF, 689 pages; the owner also has the hard copy).
**Status:** MAP ONLY. Every content page has been looked at and classified. No dimensions have been extracted or
verified yet.

**Not for publication.** This folder is a working index. It holds figure titles and one-line descriptions in our own
words, not the book's text, tables or drawings. It is outside the dev-log build. The rendered page images
(`_sheets/`, `_pages/`) are git-ignored and must never be committed or published.

## How the map was made
- The book's figure titles, labels and dimensions are drawn outlines, not text. Only running heads and loose table
  numbers can be extracted as text. So the book was rendered as 161 contact sheets, four pages each
  (`ags_render.py`), and read as images.
- Seven reader agents each mapped one page range and wrote `map_parts/map_<first>_<last>.md`, one row per page:
  topic, figure and table titles, kind, tool family, what could be extracted, priority.
- Checked by script: 644 rows, PDF pages 20 to 663, none missing. Printed page = PDF page − 19.
- Spot-checked by me: PDF 463 (the gate valve table and valve types) is as its row describes.
- **Limits.** The readers worked at contact-sheet scale. Titles are reliable; small dimension text is not. Every
  number quoted in the part files is "as read" and must be re-read from a larger render before it goes into a
  catalog. Relevance grades are judgements by seven separate readers and are not perfectly consistent between slices.

## What the book holds, by chapter

| Chapter | PDF pages | Pages | H | M | L |
|---|---|---|---|---|---|
| 1 Functional Planning | 20–49 | 30 | 8 | 13 | 9 |
| 2 Environment | 50–71 | 22 | 0 | 6 | 16 |
| 3 Resilience in Buildings | 72–95 | 24 | 0 | 8 | 16 |
| 4 Construction Documentation | 96–111 | 16 | 0 | 2 | 14 |
| 5 Concrete | 112–125 | 14 | 0 | 8 | 6 |
| 6 Masonry | 126–143 | 18 | 9 | 3 | 6 |
| 7 Metals | 144–159 | 16 | 8 | 2 | 6 |
| 8 Wood | 160–183 | 24 | 5 | 6 | 13 |
| 9 Glass | 184–193 | 10 | 1 | 4 | 5 |
| 10 Substructure | 194–221 | 28 | 2 | 5 | 21 |
| **11 Shell** | 222–381 | 160 | **75** | 61 | 24 |
| 12 Interiors | 382–445 | 64 | 19 | 21 | 24 |
| 13 Services | 446–535 | 90 | 29 | 25 | 36 |
| 14 Equipment and Furnishings | 536–583 | 48 | 5 | 18 | 25 |
| 15 Special Construction | 584–599 | 16 | 6 | 5 | 5 |
| **16 Sitework** | 600–645 | 46 | **24** | 14 | 8 |
| Appendices | 646–663 | 18 | 4 | 6 | 8 |
| **Total** | 20–663 | 644 | **195** | 207 | 242 |

H = directly feeds a tool family with dimensions or rules. `ags_map_high_v001.md` lists all 195 H pages by chapter.

## The best material, by tool family
Page numbers are PDF pages. Everything here is the readers' description of what is on the page.

### Roofs (the richest area: PDF 343–379, plus 271–274)
- **Framing by roof form** (271–273): gable, gambrel, hip, mansard, shed, flat; valley framing; overhang limits.
- **Truss catalog** (274): about 16 named web layouts with typical spans.
- **Coverings** (346–349, 364): sizes and exposure by slope for shingles, shakes, tile, slate; standing-seam profiles.
- **Minimum slope by covering**: scattered over 343, 347, 350, 356, 364, 365. No single table exists; building one,
  with page citations, is a first extraction target.
- **Edges and parapets** (353–355, 371): coping, gravel stop, minimum base-flashing height, walkway pads, pavers.
- **Drainage** (345, 367–369, 470): flat-roof drainage layouts with crickets; gutter profiles, downspouts, bracket
  spacing; scupper sizing; drain size from roof area served.
- **Terraces** (360–362): green-roof depths, plaza deck layers, pavers on pedestals.
- **Rooftop equipment** (374–378, 486, 528): support height from equipment width; hatches, smoke vents, skylights; a
  railing rule for hatches near the edge; condenser clearances; lightning rod spacing from the roof outline.
- ⚠ **"Pitch" trap** (350): the book defines pitch as rise over SPAN, so "1/4 pitch" is 6 in 12. The roof tools must
  store slope as rise:run or an angle.

### Openings: windows, doors, storefront
- **Windows** (321–323): configurations, part names, ten operation types. **No standard window size table.**
- **Storefront and curtain wall** (329–334): the storefront elevation pattern, mullion sizes, vision and spandrel
  bands, and separate outside- and inside-corner mullions.
- **Doors and frames** (339, 342, 414–423): entrance door stiles; coiling door limits; steel door style codes; frame
  profiles; handing; standard sizes; hinge count and positions; hardware heights; lock backsets; panic bars.
- **Accessibility at doors** (43–44): clear widths, hardware height band, latch-side clearance, door-to-door spacing.
- **Louvers** (319–320), **awnings and canopies** (379).

### Buildings: bays, storeys, cores
- **Wall assemblies** (283, 285): thickness and unsupported height for about 20 wall types.
- **Floor and roof systems** (229–235, 241–242): depth and span per system, typical bay sizes by building type.
- **Masonry module** (127–128, 390–391, 100): brick and block sizes with coursing; wall-length arithmetic; the
  8 inch masonry increment.
- **Cladding module** (288–291, 301–303, 308–311): tilt-up and precast panel sizes; rainscreen joints; stucco
  control-joint rules; panels one bay wide by one storey high.
- **Elevators** (447–453): travel height → elevator type → machine room location; shafts from building type and
  area; shaft size from load. This chains floor plate → core → rooftop bulkhead.
- **Building types** (589–595): metal building systems (bay spacing, frame type to width to roof slope), space
  frames, fabric structures.

### Street and site
- **Parking** (611–613): stall and module table by angle; special stalls; loading lengths; grade limits.
- **Streets and vehicles** (607–609): street types with curb radius and parking; design vehicles and turning.
- **Accessibility on site** (36–41): sidewalk clear width, headroom, projections; five curb-ramp types; accessible
  parking counts and stall sizes; ramp landings and handrails.
- **Paving** (615–618): paver sizes; about 19 named bond patterns; curb and walk sections.
- **Slopes, stairs, ramps** (606, 619–620, 644): slope limits by surface; exterior stair rule; ramp bands; handrails.
- **Walls** (630–634): retaining wall proportions from height; garden walls; coping; stone coursing patterns.
- **Planting** (638–640), **site lighting** (645), **transformers and loading docks** (512–513, 537–538).
- **Not in the book:** dimensioned bollards, fences, tree grates, manhole and inlet castings, playground equipment.

### Structure and parts
- **Steel sections and pipe** (149–153): W shapes, angles, channels, tees, bars, tube, round pipe by weight.
- **Fasteners** (180–183): nails, anchors, bolts, head and drive types, turnbuckles, screws.
- **Masonry surface** (132–135, 142): bond patterns, joint profiles, stone coursing.
- **Lintels** (140–141): size against span, minimum bearing.
- **Decorative and perforated metal** (154–156).
- **Stairs** (246, 255–256, 278–279): riser, tread, headroom, landings, railings, stringer types.

### Pipes and valves (for the fire-line backflow preventer tool)
- **Gate valve dimension table, 2 to 12 inch** (463), with globe, check and ball valve envelopes.
- **Water service entry** (455): the order of parts from the main to the building; the four preventer types.
- **Backflow preventer** (460): one above-ground assembly in an enclosure, with clearances. No sizes.
- **Fire protection risers and pump train** (506–510): the order valves stack in; fire department connection height.
- **Pipe sizes** (153, 457–458).
- **Thin.** No dimensioned backflow preventer, flange, tie rod or test cock anywhere in the book. Flange and
  preventer dimensions must come from the flange standards and manufacturer data.

### Mouldings and classical elements
- **Orders** (649): column heights in diameters, entablature and pedestal as fixed fractions of the column.
- **Column spacing types and arch set-out rules** (651); **window proportions** (652).
- **Interior trim** (395, 397): the vertical stack of wall-panel parts; casing and base part names.
- **Not in the book:** a catalog of moulding profiles (ovolo, cyma, cavetto, scotia, torus). The moulding grammar
  needs another source.

## Three things the book confirms about how the tools are built
- **Style is separate from size.** Steel door codes, wood door styles, entrance stile types, stair stringer types and
  rainscreen joints all change appearance while a separate table holds the dimensions.
- **Convex and reflex corners matter beyond roofs.** Curtain walls have different outside- and inside-corner
  mullions; an L plan concentrates stress at its inside corner. The shared outline classifier already finds these.
- **Several rules can be computed from an outline**, not looked up: flat-roof drainage to a drain, lightning rod
  spacing, drain size from area served, scupper size, chimney crickets.

## Cautions before extracting anything
- **Conflicts inside the book.** Residential stair limits differ between the metal-stair and wood-stair pages.
- **Out-of-date sources.** The live load table is from the 2006 code.
- **Several standards on one page.** Accessibility dimensions are drawn for two or three editions at once. A catalog
  needs a column for which standard a value comes from.
- **Book errors.** One figure number is used twice (16.87); one truss name is used for two different trusses.
- **Use the primary source where one exists.** Steel shapes from the steel institute's own data, stairs and
  accessibility from the codes, flanges from the flange standard. The book tells us what to look for and gives the
  page to check against.

## What a real study would take
The map is done. Extraction is the work: render each H page at reading size, read the numbers, write a catalog table
in our own layout with a page citation per row, and write a check script.

| Pass | Family | H pages (about) |
|---|---|---|
| 1 | Roofs | 43 |
| 2 | Openings | 34 |
| 3 | Street and site | 35 |
| 4 | Structure and parts | 30 |
| 5 | Buildings | 45 |
| 6 | Pipes and valves | 10 |
| 7 | Classical elements and trim | 8 |

That is six to eight focused passes. They are independent, so several can run at once. The pipes-and-valves pass is
the smallest and is needed first, for the valve tool.

## Files
- `map_parts/map_*.md` — the seven page-by-page maps (644 rows).
- `ags_map_high_v001.md` — the 195 H pages in one list.
- `ags_structure.json`, `ags_extract_structure.py` — text-layer structure (running heads only; of limited use).
- `ags_render.py` — renders contact sheets and single pages for reading.
