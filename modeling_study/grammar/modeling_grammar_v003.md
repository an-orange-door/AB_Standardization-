# Jordan Halsey's procedural modeling grammar — v003 (2026-11-30)

Supersedes v002 (same day; kept beside this file). v003 adds pass 3: the **22 building tools** (10 building
generators, 4 building helpers, 8 module libraries), so the grammar now rests on **155 studies** — every
latest-version AssetBash tool. New in v003: section **J. Buildings**, section **K. Module libraries**, traps
**T15–T21**, and the winding problem recorded as an open design issue. Sections A–I and T1–T14 are unchanged
from v002. Evidence = tool + node path in `studies/<Tool>.md` and `networks/<Tool>.md`; the group summaries
(`studies/_pass2_group{A,B,C,D}_summary.md`, `_pass3_group{E1,E2,F}_summary.md`) hold the full citations.

**How to read it.** Patterns are what Jordan's networks actually do. "Counter" lines are places his own tools
break the pattern. Everything was read offline from extracted networks, not cooked, unless a line says
*(verified live)*; claims that need a cook are marked *(inferred)*.

**Whose habits these are.** Excluded from the grammar: (1) nodes built with an assistant — the 2026-08 campaign
(SignPlate, SignLibrary, StreetSign 3.0 sign half, MetalExtrusion `ProfileVEX`, the five pipeline utilities,
BuildingFootprintGenerator's classifier) and the 2026-11-30 release prep (`ZoneNames*`, `LensZones`,
`ZoneNamesLegal`, `ScaleToHeight`, `AB_Mat*`); they show the target style. (2) Tools that read as other
authors' work: Barbwire, PanelGenerator, FlowerGenerator, SpaceFillingCircuit, CliffordAttractor,
CopyWithRotation, WoodFractue, SplashTool, CameraFrustrum, parts of RadialScatter. `AOD::` operators are older
Jordan, not another author.

Core rule (Jordan): *"99% of the time I try to model only using nodes that require no human intervention."*

---

## A. Construction — how a part is made

| id | pattern | where |
|---|---|---|
| A1 | **Skeleton curve → sweep a profile** (tubes, gantries, welds, steel members) | Highway `CreateMainTube`, Billboard `sweep4` |
| A2 | **Section stacking + skin**: copies of one section scaled/moved about their own centroid, merged, skinned. Close a cone or dome with a scale-0 last section | Pole `CreateRoundPole`, WaterTank `transform36` |
| A3 | **2D profile → normalise → treat corners → fit → extrude** | SignPlate, CommercialSign casings |
| A4 | **Profile from explicit points chained by expressions** (`pt3y = ch("pt2y") - ch("../thick")`) | MetalExtrusion `add1..9`, DoorHardware `add1` |
| A5 | **Text → skeleton → wire** (neon) | CommercialSign `CreateNeonText` |
| A6 | **Mirror**: transform + join, Mirror SOP, or four-fold mirror + copy; also used to count (single → quad door banks) | Highway `join2`, Balcony `mirror1`, Door `createDoorBanks` |
| A7 | **Nested library HDA for a recurring part** (HardwareMaker ×27 in 17 tools, MetalExtrusion, SignLibrary→SignPlate). **Counter:** recurring parts are more often *copied*: the pole recipe ×3, the cobra-head lamp ×4 across 3 tools, ElectricalParts is UtilityPole's `CreateElectricalParts` copied out. Nesting by type version goes stale; an *unlocked* nested HDA stops receiving fixes (CityGrid ×4) | |
| A8 | **Lathe**: profile → revolve → carve v-bands into zones. A 3-CV order-3 NURBS is an exact parabola | DoorHardware knob, ModernLight `revolve3`, SateliteDish |
| A9 | **Frame-and-panel by knife lines**: cut one sheet with knives at parm/bbox offsets, extrude each region, name regions by role. Knife pairs linked by `ch()` make a band (strap, colour zone) | Door `CreateDoorParts/knife1..9`, Window `knife3..8`, HayBale, WoodenPier. Counter: typed knives in RooftopMechanicals, absolute bands in GraphicSigns |
| A10 | **Features from isoparms**: ribs, hoops, mullions, rivet rows are carved isoparms, so counts follow divisions | Dome, WaterTank `carve10`, Door MultiLight, Skylight |
| A11 | **Guide hull → derived members**: a coarse guide surface from parms; carve its edges/faces for members and attach points | Tower `BaseTowerOut`, UtilityPole `NURBS_POLE_OUT` |
| A12 | **Wireframe then thicken**: members as polylines (carved diagonals, or `addprim` by index arithmetic on parm-driven counts), then sweep/polywire | Tower `polywire1`, Bridge wrangles |
| A13 | **Measured grid + alternate strips + scaled extrude** (corrugation, louvres) | ShippingContainers, Vent |
| A14 | **Segment-and-shrink boards**: resample → carve all breakpoints → scale each piece about its centroid by a ratio → extrude | SmallBridge, WoodenPier, HangingCloth, GraphicSigns |
| A15 | **Sweep-and-carve rails**: sweep a cross-section, carve at breakpoints for N parallel/helical rails | WiresWithRings, CreateCircuitCurves, NeonRainbows |
| A16 | **Build in NURBS, UV by row/col, convert to polygons late** | SimplePipe, Handrail, UtilityPole pole |
| A17 | **Natural mass = primitives → VDB → noise → VDB** | RockMaker, RocksArched, FloatingIslands |
| A18 | **Sim-to-rest**: procedural rest state + derived pins → sim → `timeshift` to a fixed frame | HangingCloth, FlowerDesigner. Counter: DroopyWires (keyframed wind, no frozen frame) |
| A19 | **Proxy-geometry regroup**: carry a point selection across join/resample/convert by copying tiny spheres onto the points and regrouping by bounding object (index-free). Variant: carry it in `Cd` → promote → group by expression | FancyCurves cornice, Awning |
| A20 | **Overshoot, then knife or boolean** to a measured plane | Awning, WaterTank, SolarPanel legs |

## B. Placement — what drives positions, sizes and counts

| id | pattern | where |
|---|---|---|
| B1 | **Measure, don't type**: `bbox()`, `centroid()`, `$XMIN`, `$CEX` | everywhere |
| B2 | **Stack by bbox** half-heights plus spacing | Highway `transform3` |
| B3 | **Carve fractions as placement** along a curve, or by (u,v) on a NURBS-converted face | Highway, Billboard, ElectricBox |
| B4 | **Attach points as data**: collapse a face/part to a point (`scale 0` about `$CE*` → fuse) with `@N`; publish as an `*AttachPtOut` null, a second output, or a *bus* subnet of named point nulls. Faces are filtered by normal first | Pole, Highway, TrashCan, MailBox, ElectricalProp `main_elbow_attach_pts` |
| B5 | **Count + 1 on a centred line** | Billboard `line1` |
| B6 | **Ground and centre at the end** (`ty = -$YMIN`, `-$CEX/-$CEZ`) | Highway, MetalExtrusion |
| B7 | **Proportional constants**: typed values are usually ratios of a parm-driven size. Typed absolutes beside them are the inconsistency | Pole caps, bolts |
| B8 | **Normalise the finished part to unit size, then scale by one parm** — makes every typed sketch value proportional. State the axis and unit: three conventions exist (`1/$SIZEX`, `1/$SIZEY`, max of bbox). Counter: Dome Renaissance mixes a parm radius with typed heights *(inferred drift)* | Dome, BuildingLight, HardwareMaker `FinalScale`, Chain, library plant-ons |
| B9 | **Chain by measured endpoint**: keep the last point, start the next segment at its centroid | SimplePipe, Handrail |
| B10 | **Stretch by moving a bounding-box point group** (taper, raise) | Balcony, RoofVent, StairwayTops roof slope |
| B11 | **Measure one sample piece to size the next level** | SolarPanel, Awning |
| B12 | **Seat on a curved surface with Ray** | WaterTank hatch |
| B13 | **Ramp × range along a parameter** (`fit(chramp(u), 0, 1, min, max)`) | Lightning, FloatingIslands, FlowerDesigner |
| B14 | **Per-piece variation from loop metadata**: `i@id` = iteration → `Cd = chramp(rand(id*seed))`; `aanoise` jitter. The seed is a spare on the wrangle in every case and is never promoted | Ladder, PipeCreator, Chain, WoodPlank |
| B15 | **Mask by blurred boundary** (interior vs edge colour → blur → amplitude/density) | RockClumps, NoisyGrid |

## C. Network structure

| id | pattern |
|---|---|
| C1 | **Named null + relative `object_merge`** (`../PartOut`, never absolute). Usually one subnet per part ending in `*Out`; but the same idiom runs in flat networks too (Tower 118 nodes, Handrail, ShippingContainers, Billboard 438). Driver geometry is also published as nulls (`MAIN_LINE_OUT`, `CIRCLE_MAIN`) |
| C2 | **Mode/variant switch at the top** driven by a menu |
| C3 | **Optional stage as switch-around** (`node → Switch(bypass, node)`) driven by a toggle. **Counter:** constant switches that ignore their promoted toggle are common (Arch, DroopyWires, ExportPack) |
| C4 | **Named after the node**: `groupname = `opname(".")`` for groups, and `attribcreate string1 = $OS / opname(".")` for zones — the node is named what the group or zone should be (`MainPole`, `WinCasement`, `FireHydrantBody`, `Arch`) |
| C5 | **Hand prototype parked beside the procedural version** — unwired subnet or constant switch. **Counter:** in Valve and Planter the hand version *is* the live branch; DoorHardware's root `switch2 0` hides 527 dead findings |
| C6 | **Control null** with spare parms as an internal panel. Live in BuildingLight, Electrical, Ladder, LowWalls; mostly unread in the sign tools |
| C7 | **MASTER node + reference copies** ("Referenced from …") keep parallel nodes identical. Trap: copied from outside the asset they climb above the root (LargeWalls ×78) |
| C8 | **Input-or-default**: `switch input = npoints("../IN") == 0` → demo/fallback geometry (a 1000 m line in RoadSimple) |
| C9 | **Stage labels**: sticky notes "Create Pieces / Assemble / Clean-Up"; `*_clean_up` subnets |
| C10 | **Merge path from own number**: `` ../ASSEMBLE_OUT`opdigits(".")` `` (Stair) |
| C11 | **Multiple outputs as products**, each a contract: CityGrid 0–3 (preview / lots / blocks / curves), RoadSimple `output1` curves, RockMaker HR/LR, a cutter beside the part (ElectronicComponent) |

## D. Hard-surface treatment

- **D1 Edges by angle, then bevel**: edge group by dihedral angle (usually 88–91°, also min 66 / min 81 / max 105)
  → `polybevel`, shape/size/divisions exposed or derived.
- **D2 Bevel or fillet the 2D profile** before extrude/sweep so everything downstream inherits it.
- **D3 Normals**: vertex normals with a cusp angle (33–60) after assembly.
- **D4 UVs per part** (`uvunwrap`, `uvflatten` with seam groups by normal direction), one UV tile per part
  (`uvtransform t = 1..6`), optional global `uvlayout`.
- **D5 Engine collision proxies per piece**, named for Unreal (`collision_geo_simple_box_N`,
  `collision_geo_ucx_box*`) — Ladder, Stair.

## E. Assembly — one tool using another (new in v002)

| id | pattern | where |
|---|---|---|
| E1 | **Attribute-driven nested cook**: write per-instance variation as point attributes, for-each over points, the nested HDA's parms read `point("../foreach_begin", 0, attr, 0)`, copy the result to the point. One HDA cook per instance | UtilityPoles, SingleBlock, BlocksRGB |
| E2 | **Measure the slot → fill it**: a placeholder is measured into `Width`/`Height` (or `TopWidth`/`TopDepth`) point attributes and a nested generator builds to fit; a toggle picks placeholder or real part | StairwayTops `CreateDoor`, Rooftop fan, DoorsCreateCopies, DowntownBuilding windows |
| E3 | **Manual/Script twin parms** chosen by `WorkMode`, so a parent drives presence per instance | UtilityPole `Assembley`. Counter: `switch18` reads the wrong toggle |
| E4 | **Parms as an API for the parent**: prefix namespaces (`CM_*`, `SK_*`), `ToolModeOn`, integer selectors. Renaming is a breaking change | Door ← StairwayTops, Window ← buildings |
| E5 | **Parent reads the child's parms** for ratios (`ch("../MetalExtrusionMaker1/width") * 0.98`) | RoofTopSign, SignHighway |
| E6 | **Reference null as assembly spine**: one null every part measures | SignHighway `SignIn` |
| E7 | **Profile groups → derived rails**: build a cross-section from named segments, sweep once, recover any longitudinal line by deleting the other groups + carve, then place parts along it | RoadSimple Freeway |
| E8 | **Attach-point graph wiring**: nested part publishes grouped attach points (`curvePoint*`, `A`, `B`); the assembler groups them per instance and connects i→i+1; spans sag by dropping the midpoint | UtilityPoles wires |

## F. Decorating — dressing a run or an area (new in v002; from SidewalkProcessor)

1. **Run → candidate points**: explode edges (`carve` all breakpoints) + `f@length`; threshold groups by length;
   shrink ~0.9 about the centroid to clear corners; `resample` at the spacing.
2. **Facing**: extrude the run upward, take point normals, keep the ground row,
   `orient = quaternion(lookat(N, 0, up))`.
3. **Sparse random pick**: shuffle (`sort` by seed) + `grouprange` 1-of-N. Area variant: `measure` →
   area filter → seeded sort → every Nth → `attribrandomize` ranges (RooftopMechanicals).
4. **Area decoration**: big grid − boolean of the inputs − a bounding mask → `scatteralign`.
5. **Asset choice as data**: a string array indexed by a random attribute → `s@unreal_instance`.
   The random attribute must be authored in the tool (see trap T6).

Its producer is CityGridGenerator output 3 (group `OutsideCurve`); this is the pattern to generalise to
facades, roofs, alleys and plazas.

## G. Layout (new in v002)

Recursive split with seed × iteration (SubdivideLots) · density → scatter → Voronoi blocks · Manhattan-metric
nearest point for grid-like blocks (CityGrid) · **colour as class id** (`partition` by `rint(Cd*255)`; six lot
colours pass from SubdivideLots to CityGenerator with no wire between the tools) · area thresholds → class
groups with per-class min/max ranges (CityGenerator) · classify-then-build along a curve (RoadTerrain).

## H. Output contract

- `s@name` per zone; `groupdelete *` and `attribdelete` cleanup; optional `pack` by name with `name` in
  Transfer Attributes; `*Out`/`OUT` null then `output0`.
- **Zones are selectors, not only material tags.** Tools delete, split and build attach points by `@name=`
  (UtilityPole `Assembley`, StreetLight `delete5 @name=AttatchEnd`, DowntownBuilding `delete7/9`,
  DoorsCreateCopies `delete5`, RooftopMechanicals, Highway). **Renaming a zone needs a before/after cook of
  every tool that nests the producer**, and a nested tool only sees a change once its definition is saved.
- **Three ways zones get stamped**: node-named `attribcreate` (C4); one Name SOP "name from groups"
  (HardwareMaker, RoofVent, StairwayTops) — fragile when groups are not curated (Bridge); the city-prop
  template `SP_<part>` material groups → local `mats` shaders, now mapped to zones by `ZoneNames`.
- **Counters:** 9 of 22 building props emit no zones; naming styles collide (`Kitchen/ButtonRim`, lowercase
  `hose`, PascalCase); `MaterialStyle` has at least five menu variants and four wirings, and WaterTank's token 0
  means *None*; six spellings of the UV-layout toggle; the 7-parm boilerplate is dead in seven props.
- **Units**: metres. ×100 conversions inside modeling tools (CrystalGenerator, WallDestruction) are a defect —
  convert at export only. Imperial literals survive (3.048, 1.09728, a 0.1016 grid); US door sizes are deliberate.

## I. Interface conventions

PascalCase names with spaced labels (newer); snake_case (older); camelCase (Stair); leftover promoted defaults
(`dist2`, `newparameter`). Sections by label + separator with hide-when; folders for repeated groups. Variant
parms namespaced by prefix. Menus append-only. **Variant choice should be a menu**: integer selectors whose
range exceeds the variant count are a recurring defect (PipesAndEnds `end_style 0–10` for 3).

## J. Buildings (new in v003)

Jordan's own verdict (2026-11-30): the core mechanics are sound — corners can be isolated, modules are
consistent and can be non-square, WindowsCreateCopies and DoorsCreateCopies produce the data the door and
window generators need, and ground / middle / top floors can be treated differently. The studies agree: the
pipeline below works; what is missing is everything that decides *what* to build with it.

**The pipeline, as built** (DowntownBuilding is the fullest example):

| id | stage | how | where it diverges |
|---|---|---|---|
| J1 | **Footprint** | Add-SOP polylines chained by `ch()` (A4): fixed-size corner pieces + wall runs, colour-classed (red corner / yellow wall), grouped by node name; centred. Or an input curve whose own vertices become corners by proxy-sphere regroup (A19) | Retail: one 9-point outline. Industrial: a section profile skinned along depth. Skyscraper: hand-drawn unit curve, bowed walls, circle |
| J2 | **Module division** | `resample` each run at the module width, edge mode → equal modules no wider than the width (**module width is a maximum**) | Apt / Vic / Resort resample by exact length and leave a short remainder module; Industrial by count |
| J3 | **Storeys** | extrude the outline per band (GF, MF, TF, top band); mid floors by `copyxform` of one storey or `polyextrude divs`; next band lifted by `bbox(prev, D_YMAX)` | every band uses the SAME outline — no setbacks anywhere |
| J4 | **Face roles** | GroupWalls: groups `x1 x2 y1 y2 z1 z2` from normals; **front = +Z (`z1`)**, sides `x1 x2`, back `z2`; corners by colour partition; solid bays by every-other `grouprange` | exact-axis only (T18) |
| J5 | **Openings** | WindowsCreateCopies / DoorsCreateCopies rebuild each module with knife-cut jambs, sill, head and a recess (A9); zones `WindowWalls`, `WindowPlanes` | Industrial, Retail, Resort cut with local knives |
| J6 | **Fill openings** | collapse each opening to a centre point carrying measured `width`, `height`, `N` (B4); for-each point cook WindowGenerator / DoorGenerator sized from `point(foreach, …)` (E1 + E2); copy to point. Generator pivots are centred on purpose | "measure the first module, stamp it everywhere" in Industrial, Retail, Resort and ApartmentRow's mid floors — one size for all, wrong for remainders |
| J7 | **Trim** | FancyCurves profile swept along a trim line that the footprint stage publishes as a second output (cornice, floor trim copied per storey) | |
| J8 | **Corners** | projecting piers; quoins by re-gridding a corner face and extruding every other row | Downtown, Apt, Vic only |
| J9 | **Roof** | inset parapet + recessed field; gable by collapsing a bounding point group (Vic) or raying the outline onto a raised grid (Apt) | one roof form per tool; parapet typed 0.5 × 1 m |
| J10 | **Roof / facade props** | area-zoning decorator: inset clearance → brick divide → area classes → seeded every-Nth → nested props (F applied to roofs); door attach points published left / right / above for lights | RooftopProcessor duplicates Downtown `ProcessRoofs`; fixed to two props, unseeded |
| J11 | **Names / materials** | node-named `attribcreate` (C4) or Name-from-groups; a consolidation pass at the end in Victorian (`CleanUp`); zones as UDIM tiles in Retail / Industrial. **Zones are the routing keys between stages** | Industrial, Retail and Resort stamp no `s@name` at all |

Shared helper worth knowing: the quad-measuring **`magic` wrangle** (width / height from corner distances +
up vector; groups square / horizontal / vertical) is copied verbatim into five or more tools — it should be
one HDA or snippet. Also **centre → process → restore** (`xform addattrib` … `xformbyattrib`) for per-piece work.

**Structural limits — why the buildings read as simple** (ranked; all traceable to the networks):
1. **One facade rule per floor band, the same on every side.** One module width per building, one window
   design per band, bay rhythm limited to all / every other / 1-of-N, a single door bay at a fixed place
   (Downtown: a box at the world origin). All mid floors share one storey height, in whole metres.
2. **No variation with height.** Every storey is built from the same outline: no setbacks, podiums or tapers.
3. **Footprints are few and axis-aligned, and the options are mostly dead.** `BuildingShape` has 5 entries
   over a 3-input switch (Downtown); the Square / L / Arced switches are typed to Square and the input-curve
   path is complete but unconsumed (ApartmentRow, Victorian); Resort's footprint parms have no readers.
   With a curve input Downtown loses quoins and the door bay. BuildingFootprintGenerator's classifier is
   unfinished and nothing consumes it.
4. **Detail is thrown away between tools.** Downtown's window branches keep only `WindowGlass`, `WinCasement`,
   `WindowFrame` behind a switch typed to the filtered branch, so sills, trims and mullions from
   WindowGenerator never reach the output *(inferred)*. DoorsCreateCopies `delete5` keeps only the commercial
   and industrial door parts; residential panels and glass, roll-up and speciality doors are destroyed
   *(the delete is verified live: with the list short by one zone a building lost 15,552 polygons)*.
5. **Copies drift.** VictorianHouses is a fork of ApartmentRow (door walls, base walls, attach-point and
   footprint subnets identical; corners, steps and per-floor subnets drifted). Skyscraper is four copied style
   subnets, one with no Output node. DestructionBuilding is an earlier Downtown with no destruction nodes.
   ApartmentRow's five floor copies have drifted from each other.
6. **Stale and unlocked nested helpers.** DoorsCreateCopies 1.0 unlocked in ApartmentRow and Victorian, 1.1 in
   Skyscraper (library: 1.2); BuildingLightGenerator 2.0 where 2.1 exists.
7. **Typed geometry where parms or ratios belong**: mezzanine cut 5.3089994659423825, parapet 0.5 / 1, door
   height 3 m and 6 m, module scale 10.

**Zone-standard violations traced to their source nodes:** `WinCasement` — WindowGenerator, consumed by
Downtown · `RoofPlane`, `RoofParapet` — Downtown `ProcessRoofs/attribcreate5`, `/attribcreate6` (and
RooftopProcessor *consumes* the exact name `RoofPlane`, so renaming it to `Roof` needs both changed
together) · `BuildingWalls`, `BuildingRoof` — Skyscraper `CreateBuilding_LR` · `WindowsLit` / `WindowsUnlit` —
Skyscraper's MR stage · `WindowGlassLit` — Futuristic FT 01 · `WindowPlanes` — WindowsCreateCopies
`attribcreate1` · `WindowWall` (singular) — WindowGenerator round-top and bay branches; Skyscraper only looks
for it · class names `small / medium / large` in `s@name` on Downtown output 1.

**Who nests whom** (versions): Downtown 3.6 → WindowsCreateCopies 2.0 ×8, WindowGenerator 3.1 ×4, GroupWalls
2.0 ×4, FancyCurves 2.0 ×3, DoorsCreateCopies 1.2, BuildingLight 2.1 · Skyscraper 2.1 → WindowsCreateCopies
×3, DoorsCreateCopies **1.1** ×2, BuildingFootprintGenerator (unwired), GroupWalls · ApartmentRow / Victorian →
WindowsCreateCopies ×8 / ×11, DoorsCreateCopies **1.0 (unlocked)**, BuildingLight **2.0** · Futuristic 2.2 →
ModulesCyberPunk 2.0, GroupWalls · DoorsCreateCopies 1.2 → DoorGenerator 4.0 · **GroupWalls 2.0 is nested 66
times in 15 tools** · RooftopProcessor → Antenna, WaterTank; nested by nothing.

## K. Module libraries (new in v003)

Eight tools in `Sops/Modules`. **Only one building nests any of them** (Futuristic FT 02 → ModulesCyberPunk),
and ModuleAssembler is used by nothing. The blocker is that there is **no shared module contract**:

| | Classical family (ArtDeco, Brutalist, Classical, Modernist) | Unit panels (CyberPunk, Skyscrapers) | Gothic |
|---|---|---|---|
| size | 10 m bay; GF 6 m, MF 4 m, TF 10 m | 1 × 1 unit, scaled ×10 by the consumer | native (2.7–13.4 m walls) |
| pivot | none — where it was modelled | panel centre | centre x / z, base on y = 0 |
| shading | groups, no `s@name` | `Cd` colour classes; `s@name` is a piece id | `s@unreal_material` per UDIM tile |
| delivery | whole bays, elevations or towers, by display flag | one module per output | one item per menu choice |

Patterns worth keeping: **library sheet → piece by group** (Gothic `WallStyle_01`) · category menu → variant
sub-switch · **tier groups `GF* / MF* / TF*` as the assembly API** (ModuleAssembler's input contract) ·
**attach points inside baked content** (`win_pts*`; Classical's unused `AttachWidth / AttachHeight` slots) —
the same slot idea as J6 · ModuleAssembler itself: footprint → tier extrude → per-face collapse → copy module ·
hero / LOD / proxy outputs per module (CyberPunk).

What a library would need to plug into any building: per-piece access; one size / pivot / facing convention;
a module index the parent can drive per point, with the count published; slot data so WindowGenerator and
DoorGenerator can fill bays; zones in the standard vocabulary. Baked geometry here is **content**, not a
hand-edit failure — but its source paths (`$JOB/bgeo/arch/…`) are a provenance question for release.

---

## Traps found in the library (check for these before trusting a tool)

| id | trap | examples |
|---|---|---|
| T1 | **Fused-literal expressions**: `ch("../x")0000000000000002` — text after the closing parenthesis. 17 instances in 13 tools, present in the raw channel files. Whether they still evaluate needs a live check | BusStop `transform3`, Dome ×2, Window, SmallBridge, GraphicSigns |
| T2 | **Subnet with no Output node** returns whatever holds the display flag, bypassing its own switch | FancyCurves `/CreateColumnCurves` (Column style always returns `_03`); UtilityPole `parts_01_clean_up` *(inferred: straps, hand holds, brackets missing)* |
| T3 | **Reference to a missing node or parm** silently evaluates to 0 or nothing | Balcony `MD_metal_extrusion_maker1`; BusStop `chsop("../../objpath1")` (real parm `sign_object`) — why Add Sign does nothing |
| T4 | **References that climb above the asset root** work only under one node name | RoofTopSign `../../../../RoofTopSigns2/…`, PointBlends (8 values from outside the asset) |
| T5 | **Menu with more entries than its switch has inputs**; promoted parms nothing reads (15+ tools) | FancyCurves `colStyle`, `MaterialStyle` "Unity", UtilityPole `AddTransformerScript` |
| T6 | **Attribute read but never written** — VEX returns 0 | `@rand` in RockClumps and SidewalkProcessor (every instance = asset 0) |
| T7 | **`v@orient` written as a 3-vector** (orient is a quaternion) | UtilityPoles, SingleBlock |
| T8 | **Hand-dragged bounding-box group** with literal size/centre; long decimal tails from dragged handles | SmallBridge `group1`, ElectricalParts, Valve, FireHydrant stem |
| T9 | **Hand-drawn `curve::2.0`** stored in the node — not caught by the checker yet | BuildingLight, ModernLight, HardwareMaker lock |
| T10 | **Animation inside a modeling tool**: keyframes or `@Frame` | ManhattenDistance `carve2` (nested by CityGrid), DroopyWires, PanelGenerator |
| T11 | **Duplicate group strings in material slots** | pole `material1` group4 = group5 → main pole wood unassigned in Principled |
| T12 | **Scale applied twice** | HardwareMaker bolts = `FinalScale`² *(inferred)* |
| T13 | **Live third-party nodes on the output path** | `labs::measure_curvature` in FireHydrant ×2 (result deleted), Billboard, Rooftop; SubdivideLots Labs colour nodes |
| T14 | **Hand models kept as node history** | LargeWalls (all, 70 live FAIL), Door `Speciality_02` (186 of 189), WoodPlank `blast2 65` + `edit1 64` |
| T15 | **Name or group read that no producer writes** (T6 for zones) | Apt / Vic `@name=BuildingTop`; Retail `door_handle`, `door_glass`, `door_style_*` (not in DoorGenerator 4.0); Skyscraper `@name=WindowWall` |
| T16 | **Keep-list on `@name` behind a constant switch** silently deletes every zone added later. Rule: route by name and pass the rest through; delete only by explicit list | Downtown window streams; DoorsCreateCopies `delete5` |
| T17 | **Selector offset between parent and library** | Futuristic `int(rand($PT)*12)` vs CyberPunk `MastertModuleSwitch - 1`: module 1 double-weighted, 12 and 13 never chosen |
| T18 | **GroupWalls spread angle 0**: any face not exactly on an axis gets no role and drops out *(inferred)*; 66 instances | every building |
| T19 | **Style variants as copied subnets drift** (missing Output, constants replacing toggles, parms reaching one copy only) | Skyscraper `/Skyscraper_02`; ApartmentRow floor copies; Victorian vs ApartmentRow |
| T20 | **Delivery by display flag decides the product**, and an Output SOP with a non-zero index as the only output | ArtDeco, Brutalist, Modernist, Classical (`outputidx 3`) |
| T21 | **Unconditional Reverse nodes assume one input winding.** Whether an input curve runs clockwise or counter-clockwise flips the moulding side and the window inset direction (Jordan, 2026-11-30: long-standing, usually patched with another Reverse). Reverse SOPs per tool: Skyscraper 58, RoadSimple 32, CityGenerator 29, DoorGenerator 25, WindowGenerator 20, Downtown 14 | planned fix: canonicalise winding and start vertex at every curve input, carry an explicit outward vector, flip only when a face disagrees with it |

## No-hand-edits rule list (`tools/check_procedural.py`) — v001 rules H1–H6, R1–R9 stand

Checker **v002** (2026-11-30) fixed the pass-2 defects: reachability now follows node references inside
expressions, backtick merge paths and chained constant switches; empty geometry deltas, `kinefx::` nodes, ramp
key names and the scale-to-zero collapse idiom no longer raise false findings; new rules R10 (fused literal),
R11 (no Output node, display flag mid-chain), R12 (menu longer than its switch), R14 (`$JOB` path), R15
(typed bounding-box group), I2 (unread interface parms); hand-drawn Curve 2.0 nodes are H1. Totals over 155
tools: FAIL 5,693 (live 3,934), REVIEW 4,106 (live 2,789). Still not covered: T6 / T15 (reads with no
writer), T7, T16–T21; content inside a locked *subnet* is counted live; parms bound through VOP `parameter`
nodes are reported unread; a hand-dragged knife origin is not flagged.

Extractor caveats: on Windows `hotl -X` overwrites nodes whose names differ only in case (Downtown
`GroupRanges/grouprange1/2`, Skyscraper `RN_bld_001`) — the extract shows self-wired nulls, not a real defect;
a Name SOP's "name from groups = on" is hidden by the inferred-default display; sticky-note
text and SOP-solver internals are not extracted; `usetokenvalue` menus can be mis-rendered.

## Open questions for Jordan

1. C5 — is "prototype parked beside the procedural version" practice to keep, or clutter to strip at release?
   Proposed release rule: no constant switch, no unwired subnet.
2. A7 — which copied recipes become nested HDAs (pole, cobra-head lamp, ElectricalParts)?
3. B7/B8 — which typed absolutes are real-world standards and which should scale?
4. B8 — one normalisation convention (axis and unit) for all library parts?
5. H — one zone-stamping method going forward (node-named attribcreate vs Name from groups)?
6. Duplicates — CircularNoise ≡ RadialSmoothNoise; RadialScatter vs RadialScatterVex: keep which?
7. Buildings — is Downtown's unwired `WindowTrim` and the window keep-list deliberate (polygon budget) or a
   regression? Are the parked pieces to be finished or deleted: `BaseFromCurve` (Apt / Vic), Resort's lot-input
   path and access shafts, Industrial's empty medium / high-res tiers?
8. Module libraries — one contract (size, pivot, facing, zones) for all, and which libraries are worth
   bringing to it?
