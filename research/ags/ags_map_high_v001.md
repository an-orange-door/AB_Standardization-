# Architectural Graphic Standards (Student Edition, 12th ed.) — high-priority pages

Working index, generated from `map_parts/*.md` by the map pass of 2026-12-01. Figure titles and one-line descriptions only.
Printed page = PDF page - 19. NOT for publication (not on the dev log).


## 1 Functional Planning

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 36 | 17 | Reach ranges; accessible routes; curbs and parking; passenger loading  | Openings; Street and site (signs) | mounting-height band for controls, buttons, hardware and tactile signs (15 to 48 in, tactile sign band 48 to 60 in); placement rule for SignLibrary/HardwareMaker |
| 37 | 18 | Accessible route widths; level changes; protruding objects | Street and site; Buildings | sidewalk/route clear widths (36 / 60 in), 80 in headroom, max 4 in projection for wall-mounted objects between 27 and 80 in, 1/4 and 1/2 in level-change rules: direct checks for sidewalk props, signs and thresholds |
| 38 | 19 | Curb ramp types | Street and site | curb ramp geometry: 1:12 ramp, 1:10 flares, 1:48 landings, top landing depth, 6 in curb giving 72 in ramp; five ramp typologies as presets for a curb/sidewalk tool |
| 39 | 20 | Curb ramps (cont.); accessible parking; loading zone | Street and site | parallel-ramp geometry; loading-zone dimensions; count rule for accessible stalls by lot size (catalog table for a parking-lot generator) |
| 40 | 21 | Parking layout; ramps | Street and site; Structure and parts (ra | accessible stall 96 in + aisle 60 in, van aisle 96 in; sign/aisle arrangements at curb; ramp slope 1:12 to 1:20, handrail 34 to 38 in with 12 in extensions |
| 41 | 22 | Ramp landings, cross sections, handrails | Structure and parts (railings); Street a | landing length, edge protection, handrail diameter (1-1/4 to 2 in round) and wall clearance (1-1/2 in): a handrail profile catalog row and ramp rule set |
| 43 | 24 | Accessible doors | Openings | 32 in min clear width, 80 in min door height, hardware 34 to 48 in, smooth bottom 10 in, threshold max; pull-side latch clearance gives a rule for how close a door may sit to a corner in a wall module |
| 44 | 25 | Accessible toilet and bathing rooms (intro) | Openings; Buildings | push-side clearances; minimum vestibule depth for two doors in series (storefront/lobby airlock rule) |

## 6 Masonry

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 127 | 108 | Clay masonry units; brick sizes | Buildings | Modular brick catalog: nominal and specified W×H×L, joint thickness and coursing (e.g. 3 courses = 8 in for modular). This sets wall modules and opening heights. |
| 128 | 109 | Nonmodular brick; CMU shapes | Buildings | Nonmodular brick sizes (standard, king, queen) and a CMU shape vocabulary (bond beam, pilaster, split-face, ribbed, screen block), the basis for a block-wall and screen-wall catalog |
| 132 | 113 | Stone masonry patterns; veneer | Buildings | Stone coursing pattern typology (uncoursed rubble, ledge, fieldstone, coursed and random ashlar) plus the one-, two- and three-height ashlar mixes with height percentages. That is close to a generative rule set. |
| 133 | 114 | Stone details; mortar specs | Openings | Stone joint widths by work type; slip sill vs lug sill geometry under windows (sill projection and drip) |
| 135 | 116 | Grout placing; mortar joints; anchorage intro | Buildings | Mortar joint profile vocabulary (concave, V, raked, struck, flush, beaded, weathered, extruded, grapevine), ready to use as a brick-wall joint profile menu |
| 140 | 121 | Lintels | Openings | Steel angle lintel size vs opening span, plus minimum bearing length (e.g. 4 in and 8 in values shown). This sets lintel geometry over window and door openings in masonry walls. |
| 141 | 122 | Reinforced lintels | Openings | Lintel depth vs clear span for CMU and precast lintels, and brick soldier/beam lintel depths by wall width, giving a rule for head depth above openings |
| 142 | 123 | Unit masonry bond patterns | Buildings | Brick bond vocabulary (running, 1/3 running, common with header every 6th course, Flemish, English, Flemish cross, stack, Dutch and English corners), a small generative bond grammar |
| 143 | 124 | Columns, pilasters, masonry stairs | Buildings; Street and site | Brick column sizes (12 in and 20 in square); pilaster projection in block walls; brick site stair with cheekwall, rowlock tread and riser/tread dimensions |

## 7 Metals

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 149 | 130 | W steel shapes | Structure and parts | Wide-flange section catalog (designation, depth, flange width and thickness, web thickness) for W8 to W36, which feeds MetalExtrusionMaker directly |
| 150 | 131 | Angles and channels | Structure and parts | Equal and unequal angle size × thickness × weight; C-channel C5 to C15 section dimensions |
| 151 | 132 | Structural tees | Structure and parts | WT section catalog (depth, flange, stem thickness) |
| 152 | 133 | Misc. bar shapes; rectangular tubing | Structure and parts | Small bar-size angles, tees, zees and channels (railing and fence scale) plus available rectangular tube sizes by wall gauge |
| 153 | 134 | Tubing and pipe | Structure and parts; Pipes and valves | Steel pipe nominal size to outside diameter and inside diameter for standard, XS and XXS weights; square tube size by gauge. Core catalog for pipes, railings and bollards. |
| 154 | 135 | Decorative metal | Structure and parts | Flat and round bar sizes for ornamental iron; bar-end finial vocabulary (pointed, spear, scroll, hook) and crossing-joint types for fences and railings |
| 155 | 136 | Decorative connections; perforated metal | Structure and parts | Scroll/collar/rivet connection vocabulary for wrought-iron fences; perforated hole-size, centres and open-area catalog (IPA numbers) for screens and grating |
| 156 | 137 | Perforation patterns | Structure and parts; Roofs | Perforation pattern catalog (round staggered, square, slot, hex) with open-area %, for screen walls, mechanical-unit screens and stair treads; a texture/alpha generator |

## 8 Wood

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 162 | 143 | Moisture movement; lumber sizes; siding | Buildings; Mouldings and trim | Nominal-to-finished lumber thickness table (1 in nominal to 3/4 finished) plus horizontal siding, vertical T&G and board-and-batten siding details. Siding profiles feed Victorian and wood-frame walls. |
| 173 | 154 | Subflooring; plywood soffits and roofs | Roofs | Open vs closed soffit construction at eaves (rafter tails exposed vs boxed, vent strip), gable-roof rake sheathing, max soffit spans by panel thickness. Feeds the eave/soffit roof-trim operator. |
| 180 | 161 | Nails | Structure and parts | Penny size to length, gauge and head diameter; nail-type shape vocabulary (common, ring, spiral, roofing, cut, finishing), giving a fastener catalog for HardwareMaker |
| 182 | 163 | Screws, bolts, turnbuckles | Structure and parts | Available length ranges per diameter for cap screws, machine, carriage and lag bolts; head-type vocabulary (round, flat, oval, pan, fillister, truss, hex, washer); turnbuckle body dimensions with hook, eye and clevis ends |
| 183 | 164 | Toggle bolts; wood screws | Structure and parts | Wood-screw gauge to decimal diameter and length range; drive types (slotted, Phillips, Frearson, Robertson); toggle wing spans |

## 9 Glass

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 191 | 172 | Glazing installation | Openings | Glazing pocket section profiles (stop, gasket, setting block, pressure plate, cap). A small vocabulary of mullion/sash sections for window and curtain-wall profile sweeps. |

## 10 Substructure

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 212 | 193 | Slab joints | Street and site; Buildings | Slab joint layout rule (joints on column lines, diamond or round isolation around columns, sawcut depth = 1/4 slab), giving a procedural jointing pattern for garage, warehouse and plaza slabs |
| 213 | 194 | Floor flatness; slab types; cracking | Buildings; Street and site | Plain-slab joint spacing rule (24–36 × slab thickness, 18 ft max) for jointing; crack types by cause (crazing, plastic shrinkage, settlement), which is a VARIATION-axis vocabulary |

## 11 Shell

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 229 | 210 | Superstructure: long-span and tensile structures | Buildings (structural bays, industrial,  | Span ranges and span/depth ratios for joists, trusses, space frames, rigid frames, folded plates, vaults, arches, domes, cables and tents. Example: steel joist about 24. A tool can take member depth from span and check it |
| 231 | 212 | Floor assemblies | Buildings (storey height, bay spans) | Floor depth and span range for each floor system. Floor depth plus clear height gives floor-to-floor, so this feeds storey-height presets for each building type |
| 233 | 214 | Floor assemblies (cont.) | Buildings (structural bays) | Concrete and precast floor depths and spans (pan and dome form sizes; double tee widths 4–10 ft). Feeds structural grid and slab-edge thickness for concrete frames |
| 235 | 216 | Roof assemblies | Roofs (flat and pitched) | Roof structure depth and span for each system. Sets roof slab and fascia thickness and how far a roof can span before it needs columns |
| 241 | 222 | Concrete construction | Buildings (structural grid) | Typical bay sizes drawn for each concrete system (about 20–25 ft for flat plate, 25–30 ft for flat slab and banded slab, 30–40 ft for joist slabs). Structural grid presets; drop panels sized at a fraction of the span |
| 242 | 223 | Concrete systems (cont.) | Buildings (structural grid, typology) | More typical bay sizes, plus which building type uses which slab (flat plate for hotels and apartments, flat slab for warehouses and parking, waffle slab for exposed-ceiling buildings). Maps typology to grid and ceiling look |
| 245 | 226 | Precast decks and slabs | Buildings / Roofs (parking, warehouses) | Double and single tee widths (4–15 ft), depths (16–40 in.), spans up to about 80 ft; hollow core plank widths and spans. Double tees are the defining geometry of parking structures and warehouse roofs, so this is a small parametri |
| 246 | 227 | Tee decks; concrete stairs | Stairs | U-stair rules: 7 in. max riser, 11 in. min tread, 6'-8" min headroom, 12'-0" max rise between landings, handrail clearances, waist slab about span/26. Gives the U-stair layout rules and a waist-thickness rule |
| 249 | 230 | Open-web joists; cold-formed joists; space frames | Structure (metal sections), Roofs (indus | List of common C-joist depths, plus a table pairing flange width with return length. Directly usable as a C/track section catalog for the metal section tool (MetalExtrusionMaker) |
| 250 | 231 | Space frames | Roofs (atria, canopies), Structure | Space frames are fully generative. Inputs: module (typical 4/5/8/12 ft), depth from depth-to-span ratio (about 1:18 column-supported, 1:20 wall-supported), span of 6–36 modules, cantilever about 15–30% of span. Grid patterns and f |
| 253 | 234 | Metal floor deck profiles | Structure (metal sections), Roofs, Build | Profiles with rib pitch, depth (about 1-1/2, 2 and 3 in.), sheet width and maximum length. Fits the grammar pattern: each deck profile is a short list of trapezoid elements. Also useful for soffits seen from below |
| 255 | 236 | Metal roof deck; metal stairs | Roofs (metal deck), Stairs, Railings | (a) Roof deck profiles: rib widths and depths, usually 36 in. cover width. (b) Stair and rail rules in one list: stair widths 36 / 44 / 48 in., riser limits, tread minimum, guard 36/42 in., 4 in. sphere, handrail 34–38 in., 12 in. |
| 256 | 237 | Metal stairs (cont.) | Stairs, Railings, Fire escapes | Pan-stair build-up (channel stringer, pan, concrete fill, nosing). Rail layouts: 42 in. guard with 34–38 in. handrail, horizontal rails about 5-1/8 in. apart, 12 in. extension. A ready parameter set for a metal stair and rail gene |
| 257 | 238 | Wood framing: members and beams | Buildings (residential), Structure | Rule picking the wood member type from span: under 24 ft dimension lumber, up to about 60 ft I-joists and trusses, up to about 100 ft metal-web joists. Notes give actual sizes for each engineered product (multiples of 1-3/4 or 1-1 |
| 262 | 243 | Wood framing: posts, balloon frame, openings | Openings, Buildings (Victorian) | Rough-opening rule (add a small allowance each side to the door width; head height tied to door height) and header sizing by opening width (above about 3'-0" the header steps up). Balloon framing explains the two-storey studs of V |
| 271 | 252 | Fasteners/treatment/bracing; roof framing types | Roofs (pitched + flat) | One framing diagram for each of six roof forms, naming the members of each (gambrel purlin and knee, mansard hip and valley, flat-roof lookout rafter). Members are named but not dimensioned, and no pitches are given. Checks the ro |
| 272 | 253 | Roof framing details | Roofs (pitched; eaves, valleys) | Valley framing (valley rafter, valley cripple jacks) is the built version of a reflex corner in the straight skeleton. Overhang about 2'-0" max; ridge strap needed above about 7:12. These give eave and overhang limits for the roof |
| 273 | 254 | I-joist rafters; fly rafter; trusses | Roofs (gable rake overhang, trusses) | Gable rake overhang via outriggers or a ladder truss, about 2'-0" max (shown with an "equal" back-span). Truss anatomy defines the parameters (span, overhang, cantilever, heel, rise, slope). Camber rule of thumb in the prose |
| 274 | 255 | Truss catalog | Roofs (trusses), Structure | A ready catalog: about 16 named truss web layouts, each with a typical maximum span (king post about 37 ft, Fink about 27 ft, scissors about 45 ft, mono-pitch about 23 ft, bowstring about 30 ft, ...), a minimum slope of 1.75:12, a |
| 278 | 259 | Glulam columns; timber roof decking; wood stairs | Stairs, Railings | Residential wood stair rules: 36 in. min width, headroom (6'-8" min, 7 ft recommended), 12 ft max rise between landings, riser 4–7 in., tread 11 in. min, 3/16 in. max variation between adjacent steps and 3/8 in. across a flight, n |
| 283 | 264 | Exterior wall assemblies | Buildings (wall modules), Openings (reve | Nominal wall thickness for each assembly, e.g. a CMU + air + brick wall at about 4+2+4 to 4+2+8 in. This sets wall depth and therefore window reveal depth for each building type, and the unsupported height caps the storey height f |
| 285 | 266 | Exterior wall assemblies (cont.) | Buildings (wall modules) | Thickness and weight for concrete, precast, rainscreen and EIFS walls (e.g. precast 2–4+ in., rainscreen 12+ in., EIFS about 8 in.). Completes the wall-depth catalog for commercial and high-rise types |
| 288 | 269 | Tilt-up concrete | Buildings (industrial/warehouse), Roofs  | Tilt-up panel rules: thickness 6–14 in., full-height widths about 20 ft, spandrel spans about 30 ft, 10–15 ft cantilevers. A small set of panel types plus three parapet conditions. Enough for a warehouse facade generator |
| 290 | 271 | Precast panel variations | Buildings (downtown/office facades) | A short list of precast panel types with typical widths (about 8'-0", 4'-0") and thicknesses (about 10–12 in. sandwich). Gives facade typologies for 1960s–80s office and civic buildings; joint profiles (recessed, quirk) belong on  |
| 291 | 272 | Precast panel anchorage and composition | Buildings (facade composition), Openings | Three ways to divide a precast facade (horizontal spandrel bands, vertical panels, full storey-high panels) and where the joints fall relative to floor lines and columns. A rule for where facade joints go |
| 301 | 282 | Rainscreen panels | Buildings (contemporary facades) | Panel module sizes (about 4 × 8 ft to 5 × 12 ft), thickness 5/16–1/2 in., 1 in. air space; a named list of joint types. Panel size is a dimension; joint type is pure STYLE (same panel, different joint). A good example of the style |
| 303 | 284 | Stucco | Buildings (stucco facades: LA, Spanish R | Stucco control-joint layout rule: no run of wall longer than about 18 ft, panel area limits (about 144 sq ft on walls, about 100 sq ft on horizontal surfaces), joints at opening corners and height changes. A procedural facade pane |
| 304 | 285 | Plywood siding | Bldg | plywood siding profile vocabulary (T1-11, reverse board-and-batten, channel groove, V-groove) with groove spacing (4/8 in o.c.) and the 4×8 ft panel module; joint types (butt, batten, shiplap) |
| 305 | 286 | Wood siding sections; stone panels on steel framing | Bldg, Roof, Mould | six board-siding section profiles (a natural grammar set); stone coping-over-parapet section with drip |
| 308 | 289 | Stone veneer and stone walls | Bldg, Struct | stone course height range (12–15 in) and veneer thickness (4–8 in); bonding-unit rule; lintel typology (solid stone, flat arch on concrete, steel) |
| 309 | 290 | Stone wall sections; cast stone | Roof, Mould, Bldg | cast stone coping section (drip, overhang *(sheet-scale)*, slope); list of cast-stone trim items (belt course, sill, lintel, quoin, cornice, coping) as a trim vocabulary |
| 310 | 291 | Panelized wall cladding | Bldg, Mould | rule: cladding panel = one structural bay wide × one storey high (or spandrel-only); drip/reglet and coping/header/return shapes |
| 311 | 292 | Insulated metal wall panels | Bldg | factory metal panel module (24–36 in wide, up to ~40 ft long); panel span between girts; vertical vs horizontal orientation for industrial buildings |
| 319 | 300 | Louvers | Struct, Roof | louver grammar: blade pitch (5–6 in), blade depth (4/6 in), blade angle (45°), mullion exposed vs hidden; plenum behind louver |
| 320 | 301 | Louver blade types | Struct | blade-profile catalog: depth, spacing, angle (37–45°) and free area % per blade type — one row per type |
| 321 | 302 | Exterior windows (intro, basics) | Open, Bldg | window configuration typology (ribbon, clerestory, internal dormer, dormer, bay, bow, oriel, window wall, borrowed light, skylight, window seat) with glossary definitions |
| 322 | 303 | Window parts; performance | Open | canonical part names (frame, sash, stile, top/bottom rail, mullion, muntin) → zone-name vocabulary; AAMA/WDMA 101 performance class names (R, LC, C, HC, AW) as a typology tag |
| 323 | 304 | Window operation types | Open | operation-type enum (awning, casement, dual action, greenhouse, hopper, slider, jalousie, vertically/horizontally pivoted, single/double hung) with max opening %, screen side, egress suitability |
| 324 | 305 | Window frame types | Open | frame cross-section per material → frame-profile style set; nailing-flange presence |
| 326 | 307 | Residential wood window details | Open, Mould | residential trim stack: exterior trim, interior casing, stool, apron, head flashing — trim-around-opening grammar |
| 329 | 310 | Storefront | Open, Bldg | storefront elevation grammar: door, transom, intermediate horizontal; entrance door height 7'0" typ, 10 in min bottom rail/toe kick; standard door leaf widths |
| 330 | 311 | Storefront systems; glazing | Open | storefront mullion section (1-3/4 × 4-1/2 in typ); centre vs butt glazed; limits such as max vertical span for butt glazing |
| 331 | 312 | Glazed curtain wall (prose) | Open, Bldg | mullion face width (2–3 in) and depth range; unitized panel width (5–10 ft); stick vs unitized; spandrel/shadowbox definitions |
| 333 | 314 | Curtain wall glazing systems | Open, Bldg | curtain-wall elevation per floor: vision band + spandrel band + operable sash option; two-sided SSG vs captured look |
| 334 | 315 | Four-sided SSG unitized | Open, Roof | unitized grid with spandrel/vision layout; distinct outside- vs inside-corner mullions (a per-vertex convex/reflex case); coping at roof |
| 338 | 319 | Exterior doors | Open | door/frame type list (hollow metal, residential prehung, aluminium/glass entrance, specialty); frameless and aluminium glass door maximum sizes |
| 339 | 320 | Glass entrance doors | Open | stile/rail style catalog (plain, narrow stile, medium, wide, uneven/even rails, custom; all-glass with continuous/bottom patch); door height 7'0" standard, 9'0" max; head/sill/jamb sections |
| 342 | 323 | Astragals; coiling doors and grilles | Open | coiling door catalog bounds: standard opening up to 20'0" H × 24'6" W, hood 16–27 in, guide depth 6–12 in, grille vs slat curtain, vision panels |
| 343 | 324 | Roofing design considerations | Roof | steep vs low slope threshold (3 in 12) and low-slope minimum (1/4 in 12); five-form steep roof typology |
| 345 | 326 | Low slope system design | Roof | plan-level drainage schemes: ridges, crickets, sumps, overflow scuppers — four-way slope to a drain is a straight skeleton of the drain cell; 1/4 in 12 min |
| 346 | 327 | Wood shingles and shakes | Roof | shake/shingle lengths (16/18/24 in) and max exposure by slope band → course spacing; valley and starter course |
| 347 | 328 | Asphalt shingles | Roof | shingle type catalog (3-tab, 2-tab, laminated, random edge; 36×12 / 36×14 in; 5 in exposure); normal vs low slope bands (4:12 up / 3:12–4:12) |
| 348 | 329 | Shingle application; tile | Roof | hip/ridge cap exposure; open vs closed valley; tile profiles (flat, barrel, S) with size ranges and 3 in head lap; Spanish tile part names (field, eave closure, rake, ridge) |
| 349 | 330 | Tile; slate | Roof | barrel tile pan/cover construction; valley conditions; slate thickness grades and colour names; slate service-life classes |
| 350 | 331 | Slate; BUR intro | Roof | slope ↔ "pitch" ↔ degrees conversion and slate head-lap by slope band; BUR not above 3 in 12 (aggregate) |
| 353 | 334 | Mod-bit parapet | Roof | parapet top: metal cap sloped to roof, cleat, cant, base flashing; coping drop below blocking (1 in min) |
| 354 | 335 | Mod-bit roof edge | Roof | gravel-stop roof-edge trim (no parapet) with ~4 in flange — profile for the roof trim tool |
| 355 | 336 | Mod-bit base flashing | Roof | 8 in minimum base flashing height; cant; reglet and counterflashing on masonry wall |
| 360 | 341 | Protected membrane; vegetated roofs | Roof | green-roof build-up depth by planting category (2–4, 3–6, 4–8, 6–24 in); ballast/pavers-on-pedestal protected membrane |
| 361 | 342 | Green roof categories; horizontal waterproofing | Roof, Street | green-roof category typology (extensive → intensive with trees); plaza deck layer stack (wearing surface → structural slab) |
| 362 | 343 | Plaza deck waterproofing | Roof, Street | plaza/terrace rules: min structural slope (1/8 in 12), pavers on pedestals (2 ft square typ), joint widths |
| 364 | 345 | Expansion joint; metal roofing | Roof | metal roof typology (standing seam, Bermuda, batten seam, corrugated); five seam profiles A–E with seam heights (~1/2–1-1/2 in) → seam profile catalog; standing seam ok down to 1/4 in 12 |
| 365 | 346 | Bermuda and batten seam; roof detailing | Roof | slope floors (Bermuda >2-1/2 in 12; batten ≥3 in 12) and batten spacing ≤20 in; flat-roof rules: drain sumps 3–4 ft square, area dividers at 200–300 ft, crickets behind curbs |
| 366 | 347 | Roof edges, scuppers, drains, curbs | Roof | rooftop prop set: roof drain dome, scupper, vent pipe boot, equipment curb (14 in standard manufactured height) |
| 367 | 348 | Penetrations; gutters and downspouts | Roof, Pipe, Mould | gutter profile catalog (rectangular, beveled, half-round, quarter-round, cove mold, ogee; 4–10 in wide); downspout catalog (rect 3×4/4×6, round 3–5 in); brackets ≤5 ft o.c.; downspout spacing 20–50 ft; penetration clearance 12 in |
| 368 | 349 | Scuppers; chimney flashing | Roof | scupper sizing by weir formula (computable from roof area + rain intensity); scupper/conductor-head geometry; chimney-at-ridge flashing |
| 369 | 350 | Chimney flashing and crickets | Roof | rule: cricket required when chimney dimension parallel to ridge exceeds 30 in; cricket height as a fraction of width depending on slope; step flashing per course |
| 370 | 351 | Valleys, ridges, roof edges, counterflashing | Roof, Mould | valley flashing width and V-crimp rule below 6/12; ridge cap flashing; drip-edge profile — pitched-roof trim vocabulary |
| 371 | 352 | Base/counterflashing; walkways; ballast pavers | Roof | base flashing height 8–12 in typ; walkway pads routed from hatch/stair to equipment; ballast paver sizes (18–36 in, 2–3 in thick) and pedestal pavers |
| 374 | 355 | Equipment supports | Roof | support typology (curb, rails, dunnage); table mapping equipment width → support column height (clearance under units) — a direct rule for rooftop equipment placement |
| 375 | 356 | Roof openings; skylights | Roof | dome skylight size range (2'0"–6'0" × 2'0"–8'0" typ) and rise *(sheet-scale)*; skylight-to-roof-area % by light zone → scatter density rule |
| 376 | 357 | Unit and framed skylights | Roof, Open | curb-mounted vs curbless unit skylight; flat-panel roof window sizes (2'–4' × 1'–4'… *(sheet-scale)*); framed skylight types (structural/skin) |
| 377 | 358 | Framed skylight assemblies | Roof, Open | pyramid and single-pitch skylight typology with size range (10'–40') and slope range (10°–60°) |
| 378 | 359 | Skylight head; hatches; awnings intro | Roof | roof hatch catalog: 2'6" for ladder, larger for alternating-tread stair and stair; 16 sf clear opening min; railing if within 10'0" of edge; smoke vent 4'–6' × 4'–8' |
| 379 | 360 | Awnings and canopies | Bldg, Street | awning shape typology (dome, standard stationary, convex, concave, elongated bullnose, retractable, arched marquee, gabled marquee); tube-frame construction |

## 12 Interiors

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 390 | 371 | CMU dimensioning | Buildings; Structure and parts | **Generative rule**: CMU wall length = N blocks ± joints depending on corner type; 8"x16" nominal module, 3/8" joint. Openings and wall lengths snap to it |
| 391 | 372 | CMU wall sections | Buildings | Nominal vs actual CMU widths catalog (nominal minus 3/8"), plus furred variants: wall depth catalog |
| 392 | 373 | CMU reinforcement; glass block intro | Buildings; Openings | Openings placed on the CMU module (12.26); glass block nominal/actual sizes catalog (6, 8, 12 in.); glass block panel size limits (prose) |
| 395 | 376 | Wood paneling | Mouldings and trim | **Grammar**: vertical stack of classical wall elements (cornice/frieze/architrave → rail/panel → chair rail → base cap/base/shoe), named in order. Maps onto the moulding grammar |
| 397 | 378 | Interior trim; ceramic tile | Mouldings and trim; Openings | Casing width/thickness range (2-1/2"–5-1/2" wide, as read); window trim part names (stool, apron, stops); door trim parts (plinth block, rosette, base cap, shoe) |
| 410 | 391 | Mirrors; fire-rated glass; interior glazing code; door terminology | Openings | **Checkable rule**: where safety glazing is required (glazing in doors; panes over a size threshold near doors and floor). Plus a door terminology glossary |
| 411 | 392 | Door parts and openings | Openings | Canonical part names (head/jamb/stop/threshold/transom/sidelight); rough-opening framing members; sidelight common widths (10"–18", as read); stop types; jamb conditions |
| 412 | 393 | Wood door standards | Openings | Wood door **style** preset list (six types). Same dimensions, different articulation |
| 414 | 395 | Frames in masonry; SDI steel doors | Openings | **Catalog key**: SDI letter codes (F, T, E, N, NL, G, GL, L, LL, V, VL, FG, FG3, FL, D) are a ready-made style enum; gauge by duty level |
| 415 | 396 | Hollow metal frames | Openings | HM frame parametric section (face 2" typ., backbend, stop 5/8", rabbet by door thickness); hinge/strike/closer reinforcement locations; anchors per jamb |
| 416 | 397 | Frame profiles | Openings; Mouldings and trim | Frame profile catalog: four profiles × wall condition; dim "A" tied to door thickness (1-3/8 vs 1-3/4) |
| 417 | 398 | Anchors; handing; door action | Openings | **Rule**: handing defined from the outside/corridor side by hinge side + swing direction. This is the hardware tool's handing logic. Door bevel standard (prose) |
| 419 | 400 | Door cores; stile & rail; sizes | Openings | **Catalog**: standard widths/heights/thicknesses for interior, exterior, storm doors; stile/rail/muntin/lock-rail naming; hinge count; hardware centreline height |
| 420 | 401 | Accessible and glass doors | Openings | **Checkable rules**: min clear width, hardware height band, maneuvering clearance, threshold max, kick plate; all-glass door rail/patch/pivot geometry |
| 421 | 402 | Door hardware terms; finishes; locks | Openings (hardware) | BHMA finish code ↔ US code ↔ base metal table, which maps straight onto material presets; lock backsets (2-3/8, 2-3/4) and case dims |
| 422 | 403 | Handles, locks, hinges | Openings (hardware) | **Placement rules**: hinge positions (top/bottom offsets, middle hinge centred), hinge count by door height; lock/strike/panic centreline height band; hinge type vocabulary (full/half mortise, surface, olive knuckle, continuous, s |
| 423 | 404 | Pivots, closers, exit devices | Openings (hardware) | Panic device typology (5 types) with projection, min stile width, mounting height (as read, verify); concealed closer types (in frame, in door, in floor) |
| 440 | 421 | Stone ceilings; railings | Structure and parts | **Checkable rules** (prose + section): guard required above a drop threshold, minimum guard height, 4-in. sphere opening limit; glass guardrail section with handrail height band |
| 443 | 424 | Interior signage; fireplaces | Openings; city signage (SignPlate/SignLi | **Placement rules**: tactile sign at latch side of door, mounting heights for ADA sign / directory / overhead sign min clearance. These feed SignPlate placement relative to a door |

## 13 Services

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 447 | 428 | Conveying intro; elevators | Buildings; Roofs | **Rule**: elevator type chosen by travel height, and type decides whether there is a rooftop machine room / overrun (traction) or a base machine room (hydraulic) |
| 448 | 429 | Elevator planning; traffic; lobbies | Buildings | Lobby width rules (fixed minimum for single bank; multiple of car depth for facing banks); max cars per row; type-by-use matrix |
| 449 | 430 | Egress; facility sizing | Buildings | **Generative rule**: number of shafts per building type (per units / rooms / floor area), which turns a floor plate into a core size; refuge space at stair |
| 450 | 431 | Traction elevators | Buildings; Roofs | **Catalog**: hoistway/car A–E dimensions by rated load (2000–4500 lb); machine-room penthouse, overhead and pit in the section |
| 451 | 432 | Geared traction; holed hydraulic | Buildings; Roofs | Hydraulic hoistway catalog by load; clear overhead (~12'-3"±, as read) and pit depth (4'-0") → rooftop bulkhead height; machine room approx 5'×7' |
| 452 | 433 | Holeless hydraulic; machine room; freight | Buildings; Roofs | Freight hoistway catalog by capacity (2500–20,000 lb); machine room min clear height (7'-0"? as read) |
| 453 | 434 | Escalators | Buildings; Street and site (transit entr | **Generative rule**: 30° incline → horizontal run = 1.732 × rise; wellway opening, truss depth, pit depths per manufacturer; headroom min |
| 455 | 436 | Backflow prevention; water distribution | Pipes and valves | **Sequence**: public main → corporation cock → curb valve → meter (pit or house) → building shutoff → backflow preventer; BFP typology (air gap, RPZ, double check, vacuum breaker) and where each applies |
| 456 | 437 | Pressure; pumps; tanks | Roofs; Pipes and valves | Rooftop gravity tank (house tank) typology and its piping/valves (float valve, overflow, fire reserve); upfeed vs downfeed as a rule for when a roof tank appears |
| 457 | 438 | Fixture pipe sizes; sanitary waste | Pipes and valves | **Catalog**: per fixture → DFU, trap, vent, WFU, hot/cold supply size, flow. Drives pipe diameter under each fixture |
| 458 | 439 | Drainage and vents; cleanouts | Pipes and valves; Street and site | Building drain capacity by diameter × slope; cleanout types (wall/floor/in-line) and cleanout-to-grade at the building line; slope rule |
| 459 | 440 | Stacks; traps; vents | Roofs; Pipes and valves | **Roof rules**: vent stack minimum height above roof, distance from windows/openings and property line (prose), and the flashed roof penetration detail. RooftopProcessor can apply these directly |
| 460 | 441 | Floor drains; BFP; water heaters | Pipes and valves | RPZ assembly in heated enclosure with min clearances above grade (30" and 18" mins, as read); floor-drain body dims; water-heater tank capacity → height/diameter catalog |
| 462 | 443 | Pipe materials; fittings; joints; valves | Pipes and valves | Material → designation vocabulary (copper types, schedule vs SDR) and valve-type taxonomy (gate, globe, plug, check, butterfly, ball) for the valve tool's typology menu |
| 463 | 444 | Valves; shock absorbers; insulation | Pipes and valves | **Catalog**: gate valve A–E dimensions by nominal size 2"–12"; globe and ball valve height/handle envelopes; check-valve sub-types; pipe-jacket types |
| 470 | 451 | Storm drainage piping sizing; roof drains; rainwater harvesting | Roofs (drains, leaders, downspouts); Pip | Gives leader diameter from the roof area each drain serves. Example: a 4 in vertical leader serves about 3,460 sq ft at 4 in/hr. The tool can derive the area from the roof outline. Roof drain anatomy (dome, flange, flashing ring,  |
| 481 | 462 | Heat generation; boilers; breechings, chimneys, stacks | Roofs (chimneys, stacks) | A rule a tool can check on the roof: the chimney extends at least 3 ft above its roof penetration and 2 ft above any ridge within 10 ft. Clearance to combustibles by inside-diameter band. Firing-rate formula. |
| 486 | 467 | Heat pump; condensing unit; packaged chiller; absorption cycle | Roofs; Street/site props | Residential condensing unit envelope (about 36 in plan, 48 in high) with maintenance and installation clearance zones drawn. Goes straight into a condenser prop and its clearance check. |
| 487 | 468 | Water chillers; cooling towers | Roofs (rooftop equipment) | Labelled cooling tower anatomy: fan cylinder, gear-driven fan, fill, hot water basin, cold water basin, inlet louvers, ladder or handrail, support on two steel beams. Capacity ranges in tons. No overall dimensions. |
| 506 | 487 | Sprinkler system types | Pipes/valves | Valve stacking order at the riser: water supply, check valve, OS&Y gate valve, dry pipe valve, inside a heated enclosure. FDC tee joins through its own check valve; also main drain, local alarm, inspector's test connection, and th |
| 507 | 488 | Sprinkler system types (cont.) | Pipes/valves | Preaction riser order from the bottom up: check valve, OS&Y gate, preaction valve. FDC with check valve; detectors. A second assembly recipe. No dimensions. |
| 508 | 489 | Sprinkler connection; FDC; standpipes | Pipes/valves; Street/site props (facade  | Floor take-off from the standpipe riser: valve, water flow indicator, sprinkler test connection, 1-1/4 in union, drain riser. Wall FDC: siamese through a wall plate, ball drip valve, mounted 18–48 in above grade. Prose gives FDC i |
| 509 | 490 | Standpipe pumping | Pipes/valves | Full fire-pump train order: break tank, suction OS&Y gate, reducer, pump (air release, gauges, casing relief), increaser, check, test tee, butterfly. Also jockey pump loop, bypass line with butterfly valves and flow meter, control |
| 511 | 492 | Fire hose and extinguisher cabinets; pull stations; distribution of ex | Buildings (wall props); Street/site prop | Ready-made catalog of six cabinet types with rough box sizes (e.g. 2'-9" x 2'-9" x 8-1/2"); recessed, semi-recessed and surface mounting; mounting heights by extinguisher weight (5 ft, 3'-6"); pull station within 5 ft of exits |
| 512 | 493 | Extinguisher location; fire classes; electrical intro; transformers | Street/site props | Pad-mounted transformer pad size keyed to building floor area or dwelling count (from about 52 x 44 in up to 96 x 96 in): a catalog row the tool picks from the building's size. Fire-class letter symbols and colours for signage. |
| 513 | 494 | Transformer vaults; substations; motor starters; switchboards; busways | Buildings (service rooms); Street/site p | Vault and switchgear room sizes keyed to building floor area (e.g. 20 x 20 x 11 ft). Unit substation and switchboard envelopes with height and depth ranges; I could not read the exact switchboard figures on the sheet (guess). |
| 525 | 506 | PV module installation; BIPV; orienting and supporting arrays | Roofs | Rooftop array structure: collectors on angle frames over wide-flange beams with vertical support tubes and bracing. Prose gives tilt at about latitude plus or minus 10–15 degrees, facing roughly south, and covers ballasted versus  |
| 527 | 508 | UPS; packaged engine generators; exit signs | Street/site props; Buildings; Interiors | UPS cabinet width, depth, height and weight by kVA. Generator anatomy: muffler, exhaust thimble, flexible section, air intake louver, concrete base, vibration isolators. Exit sign envelopes, with and without emergency heads. |
| 528 | 509 | Lightning protection | Roofs | The tool can generate these from the roof outline: air terminals at least 10 in tall, at most 20 ft apart along the perimeter and ridge, and within 2 ft of ridge ends, corners and edges; mid-roof terminals at most 50 ft apart; gro |

## 14 Equipment and Furnishings

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 537 | 518 | Loading dock equipment; vehicle barriers intro | Street/site props (loading dock); Buildi | Bay at least 12 ft wide; sectional door about 9 x 10 ft; dock height about 4 ft; leveler sizes; bumpers; concrete-filled guard pipes (4 in dia x 2 ft at door tracks, 8 in dia x 4'-6" at stairs); 14'-6" canopy clearance; shelter he |
| 538 | 519 | Site security barriers | Street/site props | Bollard: Schedule 80 pipe, concrete fill, reinforced footing about 4 ft deep and 30 in wide. Security-control typology: gatehouse, turnstile, active vehicle barrier, sliding gate, anti-ram wall. |
| 539 | 520 | Revolving doors | Buildings (entries) | Table keyed by diameter giving 3- and 4-wing opening widths, wall lengths and maximum height, with standard sizes flagged. Fits the catalog pattern for storefront entry modules. |
| 540 | 521 | Vending equipment | Street/site props; Interiors | Vending envelope 27–36 W x 34–39 D x 68–72 H in; money changer 12 x 18 x 38 in; contents, power and weight by type |
| 558 | 539 | Athletic: basketball; billiards | Street/site props (courts, hoops) | Court length and width by league (e.g. 94 x 50 ft); three-point radius; backboard 6'-0" x 3'-6"; rim 10 ft. Feeds a playground or court prop. |

## 15 Special Construction

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 589 | 570 | Fabric structures | Buildings (typology); Street and site (c | Generative typology: cone, saddle/hypar, folded-plate, barrel — each a parametric surface |
| 591 | 572 | Space frames | Buildings (typology); Structure and part | Grid-pattern vocabulary + depth-to-span ratios (e.g. 1:15 / 1:20) + typical module 4–12 ft |
| 592 | 573 | Metal building systems | Buildings (typology) | Bay spacing / eave height definitions (bay 18–30 ft, 20–25 most common) |
| 593 | 574 | Metal building systems | Buildings; Roofs | Frame type -> clear width range -> roof slope catalog |
| 594 | 575 | Metal building components | Buildings; Structure and parts | Purlin/girt/rigid-frame member vocabulary for a PEMB generator |
| 595 | 576 | Metal panels; acoustic window | Buildings; Roofs | Corrugated/standing-seam panel profiles (rib pitch, depth) as sweepable sections |

## 16 Sitework

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 606 | 587 | Slopes, grades, spot elevations | Street and site | Max/min slope per surface (lawn, plaza, walk, street crown, parking) — rule set for a grade checker |
| 607 | 588 | Site improvements — thoroughfares, vehicles | Street and site (road generators) | Street typology table: design speed, curb return radius, ped cross time, parking, drainage per type (boulevard … path) |
| 608 | 589 | Design vehicles; trucks | Street and site | Vehicle L/W/H/wheelbase/overhang catalog (small car to WB-60) |
| 609 | 590 | Turning radius; truck lengths by state | Street and site | Turning templates for curb returns and loading docks; state length limits (regional variation) |
| 610 | 591 | Parking lots | Street and site | Stall/aisle module geometry and end-island radii |
| 611 | 592 | Parking stall and module dimensions | Street and site | Full parking-module catalog: angle x turnover -> stall width, depth, aisle, module |
| 612 | 593 | Parking (cont.) | Street and site | Remaining parking angles; special stalls (accessible, motorcycle, bicycle); curb-loading/bus zone lengths; lot grade limits |
| 613 | 594 | Accessible stalls; porous pavement intro | Street and site | Accessible-stall count rule by lot size; van stall + access aisle rules |
| 615 | 596 | Unit paving | Street and site (sidewalk processor) | Paver size catalog (rect/square/hex) + edge-restraint section |
| 616 | 597 | Pavers on aggregate; pedestrian paving | Street and site | Walk control-joint spacing/depth rules; slab thickness; edging |
| 617 | 598 | Paver patterns | Street and site (sidewalk processor) | ~19 named bond patterns = a pattern-grammar vocabulary for the paving tool |
| 618 | 599 | Flush curb; stone and grass pavers | Street and site | Flush-curb section (e.g. 1'-0" wide); grass-paver grid |
| 619 | 600 | Exterior stairs and ramps | Street and site | Exterior stair rule (2R + T = 26 in) with riser/tread table; ramp slope bands 1:20 / 1:15 / 1:12 |
| 620 | 601 | Ramps and handrails | Street and site | Handrail height band (34–38 in), 12 in extensions, landing every 30 in rise, 5 ft landing — checkable rules |
| 630 | 611 | Playground safety; retaining walls | Street and site (retaining walls) | Batter ratios, base width as fraction of H (L-type ~0.55–1.25 H), drain/weep spacing — profile rules |
| 631 | 612 | Cast-in-place retaining walls | Street and site | Height (3–22 ft) -> footing width, stem width, heel, toe, for level and sloping backfill — direct profile catalog |
| 632 | 613 | Garden walls; coping | Street and site (fences/walls); Moulding | Garden-wall H/T rule (stability), coping profiles; pier embedment vs wind/height |
| 633 | 614 | Site steps; site seating | Street and site (site furniture, stairs, | Bench seat height 1'-4"–1'-7"; seat-wall cap; stone wall batter 1:24; nosing rules |
| 634 | 615 | Stone wall patterns; urban tree rooting | Street and site (walls, trees) | Seven named stone coursing patterns (pattern grammar); tree-grate/structural-soil section |
| 638 | 619 | Soil; root ball sizes; urban planting | Street and site (trees) | Caliper -> tree height range -> root-ball size catalog (nursery tree sizes for a scatter/LOD preset) |
| 639 | 620 | Tree structure, soil volume | Street and site (trees) | Crown spread vs trunk DBH vs soil volume relation (chart); growth rates per year; trunk-flare zone for tree-pit sizing |
| 640 | 621 | Tree base protection; rooftop planting | Street and site (tree pits); Roofs (roof | Tree-base treatments (mulch, ground cover, stone dust, sand-set pavers, low fence); rooftop soil depths per plant type (trees 36 in, shrubs 24 in, lawn 12 in) |
| 644 | 625 | Porous paving systems | Street and site | Second slope table (grass, walks, streets, parking, channels); curb section with 6 in curb |
| 645 | 626 | Site lighting | Street and site (street lights) | Zone rule: roadway/lot poles 20–40 ft, pedestrian 10–16 ft, landscape low, building-mounted; fixture type vocabulary (arm mount, post top, bollard, floodlight, wall pack); 4 fc min walkway note |

## Appendices

| pdf | printed | topic | tool family | what could be extracted |
|---|---|---|---|---|
| 649 | 630 | The five orders | Mouldings and trim | Column heights 7/8/9/10/10 dia (Tuscan→Composite); entablature = 1/4 column, pedestal = 1/3 column in all five; entasis from 1/3 height — a complete parametric rule |
| 650 | 631 | Order details | Mouldings and trim | Profile silhouettes of base, pedestal, cornice for each order (drawn, not dimensioned in modules on page) |
| 651 | 632 | Intercolumniation and arches | Mouldings and trim; Buildings (facade) | Column-spacing vocabulary; arch rules (key width = impost height, key max height = 2x key width, impost height W/9–W/7, pier max 2/3 W); opening proportions per order |
| 652 | 633 | Windows; characteristics of classicism | Mouldings and trim; Buildings (facade) | Window aspect-ratio series as a preset axis; surround (architrave/pediment) variants as style layer |
