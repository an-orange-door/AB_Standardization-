# Jordan Halsey's procedural modeling grammar — v002 (2026-11-30)

Supersedes v001 (2026-11-23, 7 exemplars; kept beside this file). v002 merges pass 2: **125 further studies**
covering every non-building AssetBash tool (133 in all). Buildings, Modules and BuildingHelpers are not yet
studied. Evidence for each line = tool + node path in `studies/<Tool>.md` and `networks/<Tool>.md`; the four
group summaries (`studies/_pass2_group{A,B,C,D}_summary.md`) hold the full citations.

**How to read it.** Patterns are what Jordan's networks actually do. "Counter" lines are places his own tools
break the pattern. Everything here was read offline from extracted networks, not cooked; where a claim needs a
cook it is marked *(inferred)*.

**Whose habits these are.** Excluded from the grammar: (1) nodes built with an assistant — the 2026-08 campaign
(SignPlate, SignLibrary, StreetSign 3.0 sign half, MetalExtrusion `ProfileVEX`, the five pipeline utilities) and
the 2026-11-30 release prep (`ZoneNames*`, `LensZones`, `ZoneNamesLegal`, `ScaleToHeight`, `AB_Mat*`); they show
the target style. (2) Tools that read as other authors' work: Barbwire, PanelGenerator, FlowerGenerator,
SpaceFillingCircuit, CliffordAttractor, CopyWithRotation, WoodFractue, SplashTool, CameraFrustrum, parts of
RadialScatter. `AOD::` operators are older Jordan, not another author.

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

## No-hand-edits rule list (`tools/check_procedural.py`) — v001 rules H1–H6, R1–R9 stand

Known checker defects from pass 2, **not yet fixed** — until they are, failure counts are indicative only:
- *False "dead"*: reachability ignores node references inside expressions (`bbox`, `centroid`, `point`,
  `detail`, `ch("../X/parm")`, `chop`), backtick object-merge paths (all of StairGenerator reported dead) and
  export ROPs as roots.
- *False FAIL*: 4-byte empty `.gdelta` on non-Edit nodes (H1); `kinefx::` flagged as third-party (H5); ramp
  instance names `name_1pos` flagged as dangling (R9); `scale 0` collapse/flatten idioms (R1, the largest
  false-positive class); stash-only content libraries.
- *Missed*: traps T1–T10 above; R9 does not cover missing nodes, `chs()` or `chsop()`.

Extractor caveats: a Name SOP's "name from groups = on" is hidden by the inferred-default display; sticky-note
text and SOP-solver internals are not extracted; `usetokenvalue` menus can be mis-rendered.

## Open questions for Jordan

1. C5 — is "prototype parked beside the procedural version" practice to keep, or clutter to strip at release?
   Proposed release rule: no constant switch, no unwired subnet.
2. A7 — which copied recipes become nested HDAs (pole, cobra-head lamp, ElectricalParts)?
3. B7/B8 — which typed absolutes are real-world standards and which should scale?
4. B8 — one normalisation convention (axis and unit) for all library parts?
5. H — one zone-stamping method going forward (node-named attribcreate vs Name from groups)?
6. Duplicates — CircularNoise ≡ RadialSmoothNoise; RadialScatter vs RadialScatterVex: keep which?
