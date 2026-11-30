# Pass 2 — group D summary (Modeling, Curves, Natural, MotionGraphics, Scatters, Panels, CopyTools, Utilities, VFX, Volume, Obj)

2026-11-30. 62 studies written (28 full, 34 short), one file per tool in `studies/<Tool>.md`. Inputs: `networks/<Tool>.md`
and `networks/<Tool>.check.md` as generated today; no extractor/checker/Houdini runs. Evidence is node paths in those
files; "inferred" marks reasoning not read directly. The grammar file was not edited — proposals are in section (ii).

## (i) Tool table

Class: G generator · C component (nested elsewhere or designed to be) · P processor (needs input) · S scatter/points ·
M motion graphics (animated by design) · V VFX/sim rig · U pipeline utility. "Worst fragility" = the single most
important live defect.

| tool | nodes | class | dominant patterns | worst fragility |
|---|---|---|---|---|
| FancyCurves | 283 | C | A4 point chains, C1/C2, A3 normalise, proxy-sphere regroup | `colStyle` dead: `/CreateColumnCurves` has no output node → always `_03`; crown = hand curves + Edit SOP |
| ExtendedSweep | 90 | C | A1 as operator, C1, legacy copy-stamp loop | not nested anywhere; "Reference Points" input unused; group-based naming, no `s@name` |
| ArchGenerator | 138 | G | A4, A6, A7 (FancyCurves, HardwareMaker), name=`opname` | arch size typed in `add1` (4.4/2 m), casing `scale 0.614`; hinges dead; Door unnamed |
| PipeCreator | 139 | G | A1, D2 fillet skeleton, B4 attach rings, E tail, demo fallback | lip `+.02`, bolt count 10 typed; `FlangeHeight` dead |
| ChainGenerator | 43 | G | unit-normalise × pscale, VEX parallel transport, packed copies | multi-curve input: only first curve gets `orient` (inferred) |
| BarbwireGenerator | 63 | G (other author) | labs spiral, legacy sweep | hand-drawn barb + 2 Edit SOPs (live); `labs::spiral` |
| DroopyWires | 153 | G | scatter pairing, middle-point sag, Vellum option | keyframed `windy` inside the HDA; `PackGeo`, `MaterialStyle`, `divs`, `input` dead |
| WiresWithRings | 102 | G | sweep-and-carve rails, legacy polyextrude ladder | R9 `../../select*` climbs out of HDA; fixed 292.7 m path |
| WoodPlankGenerator | 44 | G | noise-spaced breakpoints, colorid ramp | Blast prim 65 + Edit prim 64 (live hand trim) |
| ButtonPanels | 49 | G | A3 inset→fillet→extrude, D1 `EdgeBev*`, D2 | grid rows/cols typed (always 9 buttons); zone typo `Kitchen/ButtonPlatsic` |
| PanelGenerator | 20 | G (other author) | recursive feedback clip | `@Frame` in noise → geometry changes every frame |
| CycGenerator | 22 | G | A4 + D2 fillet cove, extrude/revolve | none live (group `cyc`, no `s@name`) |
| RockMaker | 150 | G | noise stacks + VDB round-trips, HR/LR two outputs, A7 CreateRGBNoise | operator namespace typo `AB:RockMaker`; Agate remesh typed |
| RockClumps | 91 | G+S | blurred boundary mask, curvature-driven scatter, engine attribs | `@rand` never authored → all instances = asset[0]; `orient` deleted; Megascans paths; labs |
| RocksArched | 101 | G | spheres-on-spine → VDB, LOD chain, embedded FBX ROPs | absolute `/mat/DS_RockArch_01`; `ty 0.4578` hand value |
| CrystalGenerator | 188 | G | fracture-and-pick, VDB round-trip | live path reads **no** promoted parm; keeps literal `crystal2`; ×100 |
| FloatingIslands | 171 | G | blob cloud → VDB, ramps over uv, staged viewer, Geometry ROPs | LR output default = absolute client path named `_HR`; Final always LR |
| FlowerDesigner | 242 | G (AOD::) | design-in-uv + KineFX pose, index mask, fixed-frame Vellum | rig pose parms not promoted; `4-13` copy targets |
| FlowerGenerator | 323 | G (other author) | L-system, golden angle | flower parms all dead (internal designs unreachable); hand leaf curve |
| LowPolyTrees | 136 | G | A2 section stacking + skin | typed ring heights; 6 parms all "Uniform Scale"; labs AO |
| HudMaker | 436 | M | unit-normalise + ratios, CHOP-driven carves, copy-stamp | 2D Grid / Hex folders empty; checker false-dead on chops |
| LightningMaker | 126 | V (Obj) | feedback branching with ramp×range | `popsolver::2.0` not in 22.0.368; hand-placed targets |
| WallDestructionSystem | 96 | V (Obj) | A7 LowWalls inside RBD rig | Edit SOP on collider (live); no interface at all |
| MaterialBinding | 3 | U (campaign) | Python SOP + JSON config | code reads backend keys `houdini/unreal/usd` that the shipped JSON does not contain |
| MaterialLibrary | 4 | U (campaign) | button-built shaders, bulk attrib writes | `texture_root` default `U:/Textures/...` |
| EngineAttributes | 3 | U (campaign) | backend switch + strip foreign | strips prim attribs only |
| ExportPack | 6 | U (campaign) | pack + contract check | `SwitchPromote input = 0` typed → `promote_payload` dead |
| ZoneAudit | 3 | U (campaign) | audit-only Python | synonym map hard-coded (second source of truth) |
| CameraFrustrum | 96 | U (Obj, other author) | camera intrinsics → guides | default camera path `../../cam1` |
| CameraPathToUE | 34 | U (Obj) | CHOP path + FBX ROP, ×100 at export | scene-specific default paths |
| WoodFractue | 38 | V (Obj, other author) | shelf RBD; fracture in stretched space | keyed destroyer; dangling shelf `ch()`s |
| CopyWithRotation | 25 | S (other author) | Euler→orient | no promoted parms; ignores its input |
| CreateCircuitCurves | 31 | M | sweep-and-carve rails, carve length as attribute, demo fallback | none live |
| NoisyGrid | 38 | G | blurred edge mask, Center World YMIN | `ground` group + material branch unwired; `edge_fall_off`, `mat_path` dead |
| SuperFormula | 3 | S | single detail wrangle | points only; `m` typed |
| VexBrancher | 30 | M | SOP solver growth | seeds by point number `200 7900 4000`; no parms |
| EqualizerGraph | 26 | M | skin-and-carve bars | animation speed typed |
| GrowthFromPoints | 69 | M | seed/food solver, demo fallback | tube branch behind constant switch |
| NeonRainbows | 42 | M | sweep-and-carve rails, per-iteration timeshift | typed extrude/bevel absolutes |
| PointBlends | 60 | M | VDB scatter, blend VOP | **no promoted parms; 8 `ch("../../…")` read from outside the asset** |
| RandomArcs | 3 | M | VEX ring segments | precedence bug in `rings_step` |
| SpaceFillingCircuit | 24 | M (other author) | solver growth + shortest path | `startpts` default `0-3` literal |
| ManhattenDistance | 61 | C | L1 Voronoi, unit-normalise × FinalSize, 3 outputs | keyframed `carve2` inside a nested component |
| CliffordAttractor | 44 | S (other author) | VOP while-loop attractor | parm `f` labelled "b" |
| Flocking | 38 | S/M | boids solver | `orient` written as a 3-vector; display flag off-output |
| MultiAxisPointScatter | 25 | M | cluster time-ramp VEX | dragged-value defaults; internal sphere only |
| PhylotaxisScatter | 3 | S | golden-angle VEX | `phi` and `tau` both wrong → not phyllotaxis; file name `AB..` |
| RadialScatterVex | 3 | S | polar VEX | `rand(ptnum*seed)` collapses at seed 0 |
| CircularNoise | 32 | P | masked noise + VOP smoothing | no parms; duplicate of RadialSmoothNoise |
| ColorByVelocity | 22 | P | fit/pow/ramp VOP | anonymous ramp names/labels |
| CreateLODs | 47 | P | halving polyreduce chain, ROPs | `object_name` dead; output = one fixed LOD |
| CreateRGBNoise | 35 | C | moss-by-normal + noise mask, blur | stock parm names; group `AddDTopMoss` leaks |
| MaterialAssignments | 12 | C | name-group → material table | reads `MaterialStyle` from `../../../` (works only nested) |
| PythonScripter | 2 | U | button `exec()` | arbitrary code execution from a string parm |
| RadialFalloff | 2 | C | distance → `Cd.r` | fixed origin; overwrites `Cd` |
| RadialPointSort | 13 | P | centroid + atan sort | no parms |
| RadialScatter | 20 | S (partly other author) | radial density ramp → scatter | defaults outside ranges |
| RadialSmoothNoise | 32 | P | = CircularNoise on a grid | duplicate; no parms |
| UnrealTerrainWrite | 2 | U | ROP wrapper | writes bgeo, no landscape-size check |
| VisTools | 17 | G | gnomon | four literal face lists (H3) |
| SplashTool | 49 | V (other author) | shelf FLIP | no inputs |
| VDBBooleans | 15 | P (demo) | feedback SDF difference | no parms/inputs; operator `VDBooleans` ≠ file |

## (ii) Proposed grammar additions / changes (with evidence)

New construction / placement idioms (candidate ids for Jordan's grammar; all from tools whose author is Jordan
or unattributed):
1. **A8 Proxy-geometry regroup** — carry a point selection across join/resample/convert by copying tiny spheres onto
   the selected points and regrouping by bounding object. FancyCurves `/cornice/cornice_01_create/delete1 →
   copytopoints1 → BevelPointsFn`; `/CreateDoorTrim/MoldingStyle_02/sphere1 → group4 → delete5`. Index-free.
2. **A9 Sweep-and-carve rails** — sweep a point/line/circle cross-section along a path, then `carve` at
   breakpoints to get N parallel or helical rails. WiresWithRings `sweep1 → skin1 → carve1`; CreateCircuitCurves
   `sweep1 → carve1`; NeonRainbows `sweep1 → carve3`; EqualizerGraph `skin2 → carve3`.
3. **A10 Unit-normalise then scale by measure** — `scale = 1/max(bbox X,Y,Z)` (or `1/$SIZEX`) then a ratio or the
   copy point's `pscale`. ChainGenerator `/link_01/transform3` + `transform4 1.58`; HudMaker
   `/CarvedCircles/xform12`, `/HexPattern_01/xform5`; ManhattenDistance `transform1/2 × FinalSize`; FancyCurves
   column `transform4`. Extends A3 to repeated parts.
4. **A11 Natural mass = primitives → VDB → noise → VDB** — RockMaker (`LargeRock_02` two VDB round-trips),
   RocksArched (spheres on a spine curve → `vdbfrompolygons1`), FloatingIslands (box blob cloud → `create_HR`),
   CrystalGenerator (fracture → VDB).
5. **B8 Demo geometry when the input is empty** — `switch input = npoints("../IN")==0` (or `fit01(npoints)`):
   PipeCreator `switch_check_input`, ChainGenerator `switch4`, CreateCircuitCurves `switch4`, GrowthFromPoints
   `switch4`, NeonRainbows `switch4`.
6. **B9 Mask by blurred boundary** — interior vs boundary colour, `attribblur`, use as amplitude/density:
   RockClumps `color1/color2/attribblur1`, NoisyGrid `floor_int/attribblur1`.
7. **B10 Ramp × range along a parameter** — `fit(chramp(..., u or curveu), 0, 1, min, max)` for width/probability/
   scale along a curve or surface: LightningMaker `/sim_lightning/initial_parms`, FloatingIslands `attribvop1`
   (`pscale_mult_ramp`), RocksArched `ArchedSplineNoise` (`NoiseMult`), FlowerDesigner `AdjustTop/AdjustDepth`.
8. **B11 Iteration → id → seeded ramp colour** — `i@id = detail(1,"iteration")`, `Cd = chramp(rand(id*seed))`:
   PipeCreator `attribwrangle3/4`, ChainGenerator, BarbwireGenerator, WoodPlankGenerator, ButtonPanels, DroopyWires.
   (Seed is a spare on the wrangle in every case — promote it.)
9. **B12 Index mask** — `fit(copynum, 0, N-1, 0, 1)` as a 0–1 series parameter for ramps: FlowerDesigner `IDToMask`.
10. **B13 Golden angle as a proportional constant** (137.5°): FlowerDesigner `copyPetals ry 137.5`,
    FlowerGenerator `lsystem1 rule1 /(137.5)`. (PhylotaxisScatter computes it wrongly — see its study.)
11. **C7 Fixed-frame simulation inside a modeling tool** — read the sim through `timeshift` at a constant frame:
    FlowerDesigner `timeshift1 frame 80` (good); contrast DroopyWires (no frozen frame, keyframed wind).
12. **C8 HR/LR as separate outputs** — RockMaker `output0` HR / `output1` LR; ManhattenDistance `output0..2`.
13. **E addition — `s@name` from node name** — `attribcreate string1 = opname(".")`: ArchGenerator `/Arch`,
    `/Wall`, `/DoorPlane`. C4 applied to zones.

Changes / contradictions to record:
- **C4 lives on in `groupcreate`, but zones differ:** ButtonPanels uses path-style names `Kitchen/ButtonRim`;
  WiresWithRings/FlowerGenerator lowercase (`hose`, `flower_stem`); ArchGenerator PascalCase (`Arch`). MaterialBinding
  sanitises `/` → `_`; ZoneAudit does not flag it. Record as a contradiction in E.
- **C3 constant switches** are common and hide dead options (ArchGenerator `switch3/4/5`, DroopyWires `switch7`,
  ExportPack `SwitchPromote`, GrowthFromPoints `switch1`, NoisyGrid output wiring). Add a rule: a promoted toggle must
  drive its switch.
- **Unit contract:** ×100 m→cm appears inside modeling tools (CrystalGenerator `transform10`, WallDestruction
  `/RBD/transform1`, RocksArched none, CameraPathToUE in CHOPs at export). Grammar should say: metres always;
  conversion only at export (ExportPack/engine side).
- **Duplicate tools:** CircularNoise ≡ RadialSmoothNoise; RadialScatter vs RadialScatterVex.

Checker (`tools/check_procedural.py`) improvements — evidence-backed false positives/negatives:
- **H1 empty `.gdelta`**: files of 4 bytes containing `[\n]\n` are empty — ExtendedSweep `uvtransform1/2`,
  ChainGenerator, CycGenerator, WiresWithRings `uvtransform1`. Downgrade to INFO; but still FAIL an Edit SOP whose
  *parms* carry a transform (WoodPlankGenerator `/edit1` has an empty delta and a real `t/s` edit).
- **H5 `kinefx::` is stock SideFX** (FlowerDesigner ×16, FlowerGenerator ×9). Whitelist SideFX built-in namespaces;
  keep `labs::` as FAIL.
- **R9 ramp instance names**: a ramp parm whose name ends in a digit has instances `<name>_1pos` (ButtonPanels
  `ButtonRampColor1_1pos` ×10, HudMaker `ramp2_1pos` ×15). Map `_N` suffixes before flagging.
- **Reachability**: follow `chop("…")` references (HudMaker `/chops`, LightningMaker `/chops` read by
  `geom_source ty`) and treat `rop_*`/`filmboxfbx` as roots (RocksArched, CreateLODs, CameraPathToUE).
- **New rules worth adding**: Curve 2.0 `savedstashgeo` blobs (FlowerDesigner `curve1`); `@Frame`/`$F` in
  modeling tools outside MotionGraphics/VFX (PanelGenerator `set_clip_pos_and_direction`); literal point lists in
  **interface defaults** (SpaceFillingCircuit `startpts "0-3"`); legacy `polyextrude lt/inset` and legacy `delete`
  range patterns (WiresWithRings `HOSE_RINGS`); `delete @name=<literal>` picks (CrystalGenerator `delete4
  @name=crystal2`); promoted parm referenced by nothing (dead parms — found in 15+ tools here); subnet with no
  `output` node whose switch is bypassed by the display flag (FancyCurves `/CreateColumnCurves`); `@rand` read but
  never written (RockClumps `attribwrangle10`).

## (iii) Component contracts

**FancyCurves 2.0** (`AB::FancyCurves::2.0`; nested by ArchGenerator ×1, DomeGenerator ×2, DoorGenerator ×1,
DowntownBuilding ×3)
- Inputs: none read.
- Drive: `CurveStyle` 0 Molding / 1 Column / 2 Crown / 3 Cornice / 4 Base / 5 Mid Flr Trim; `planeSet` 0 XY / 1 XZ
  (default) / 2 YZ; `ctrWorlTog` centre. Consumers seen: Molding 01 (`ncy`, `center_main_width`, `return_len`),
  Molding 02 (`SecondReturnSize`), Column (`divs5`, `scale6` — both dead), Cornice (`LowerFaceDepth` etc.), Mid Floor Trim.
- Emits: curve primitives only (no surface). Molding 01 and Mid Floor Trim closed; Crown = 3 unjoined open polylines;
  Cornice open curve ending at the origin. Point `uv` (Cornice, Molding 01). Groups: Cornice `BevPts1`, `BevPts2`,
  `BevelPointsFn` (when bevelled). No `s@name`, no materials. Consumers re-orient/scale and sweep themselves.

**ExtendedSweep 2.0** (`AOD::extended_sweep::2.0` in DialogScript; inventory says `AB::ExtendedSweep::2.0`;
nested by none in the extracted set)
- Inputs: 0 cross-section curve(s) (open ones are force-closed; their prim **group names** become output names);
  1 backbone curve(s); 2 "Reference Points" — unused.
- Emits: polygon sweep per profile × path + end caps; point→vertex `uv` (arclength-matched), vertex `N`; prim groups
  `<profilegroup>` / `<profilegroup>_CAP_` or `<name>_###` / `<name>_CAP_###`; deletes `closed`, `bev_pts`. No `s@name`.

**ManhattenDistance 2.0** (nested by CityGridGenerator ×3)
- Inputs: none. Drive: `ScatterPoints`, `divsu`, `FinalSize`, `GF_signGraphic` ramp.
- Emits: output0 blocks + lines (`uv`, point `Cd`), output1 `@name=RoadLines` only, output2 inset faces (group `Block`);
  prim `s@name` `Block`, `RoadLines`. Unit-normalised then × `FinalSize`. **Animated** `carve2` (keyed).

**RadialFalloff 1.0** (nested by CityGridGenerator ×3): consumes points; emits `Cd = (normalised distance from world
origin clamped to min/max, 0, 0)`.

**CreateRGBNoise 1.0** (nested by RockMaker ×4): consumes any mesh; emits point `Cd` as an RGB blend mask (top-facing
"moss" group by normal 58.5°, two flow-noise layers, blurred); leaves group `AddDTopMoss`.

**MaterialAssignments 1.0** (nested by RoadSimpleGenerator ×2): consumes prim `s@name` ∈ {`RoadBottom`, `RoadSides`,
`RoadMain`, `RoadConcrete`, `RoadMainEnds`, `SideSupportPost`, `SupportBeam`, `SupportColumn`}; reads
`../../../MaterialStyle` from its host; emits `shop_materialpath` (internal `../mats/Road_*`) or `unreal_material`
(`/Game/Material/MaterialInstances/MI_Freeway*`).

**CrystalGenerator 1.0** (nested by FlowerGenerator ×1, on a dead branch): emits one ×100 mesh named `crystal2`, point
`unreal_nanite_*`, `Cd`, `uv/uv1/uv2`. The `color_ramp` override FlowerGenerator sets is dead inside it.

**Pipeline chain (campaign-built, intended order):** modeling tool (`s@name`) → **ZoneAudit** (reads `s@name`,
writes detail `zone_report`, `zone_count`) → **MaterialBinding** (reads `source_attrib`=`s@name`, writes
`s@ab_zone`, `s@ab_material`; refuses volumes) → **MaterialLibrary** (reads `s@ab_zone`, writes
`shop_materialpath` to internal `AB_<zone>` shaders built from JSON key `material`) or **EngineAttributes** (reads
`ab_material`, `name`; writes `unreal_material`, `unreal_output_name`, `unreal_nanite_enabled`; strips other backends'
prim attribs) → **ExportPack** (packs by `name_attribute`, checks transfer list and prototype sharing). Known break:
MaterialBinding reads keys `houdini/unreal/usd` absent from `config/material_bindings.json` (172 bindings with
`material/family/source/license/maps/shader_spec/fill/note`), so `ab_material` stays empty (inferred, not cooked).

Other nested HDAs consumed by group-D tools: `AB::HardwareMaker::2.0` (PipeCreator `FinalScale 0.1`; ArchGenerator
`HardwareStyle 3`, `HingeSwitch 1` — dead branch), `AB::LowWalls::1.1` (WallDestructionSystem, defaults; uses outputs 0
and 1 and groups `post*`).

## (iv) Other authors (do not fold into Jordan's grammar)

- **BarbwireGenerator** — `labs::spiral`, hand-drawn barb + Edit SOPs, float32-printed constants, `updatenmls`
  overrides, `BW_` partitions, typo node names, `VHDA` section.
- **PanelGenerator** — stock Copy SOP parms promoted wholesale, detail-attribute + `spare_input` wrangle/clip
  communication, compile blocks, `@Frame` noise, no output tail.
- **FlowerGenerator** — L-system grammar strings, `lsys` groups, packed-fragment output, no `output0`.
- **SpaceFillingCircuit** — tutorial-style commented solver growth, literal `startpts`.
- **CliffordAttractor** — VOP `while` loop textbook attractor.
- **CopyWithRotation** — teaching comment on the VOP, test geometry switch, no parms.
- **WoodFractue**, **SplashTool** — Houdini shelf-tool scaffolding (RBD / FLIP) wrapped as HDAs.
- **CameraFrustrum** — object-level asset keeping the full stock render interface.
- **RadialScatter** (parts) — stock Scatter/Triangulate parm blocks promoted verbatim.
- Probably tutorial-derived (inference, not on the lead's list): ChainGenerator parallel-transport VEX comments;
  Flocking boids `initial_state` comments; FlowerDesigner's KineFX rig wrangles. The surrounding networks are in
  Jordan's style, so only the snippets are borrowed.
- Older Jordan (AOD namespace, not another author): ExtendedSweep and FlowerDesigner (`AOD::` operators).

## (v) Could not determine

- **CrystalGenerator stash:** the lead mentions a bypassed Stash SOP whose data was cleared; no `stash` node exists in
  this extraction (only `vdbsmooth1` is bypassed). Either removed in the working tree or elsewhere.
- **Solver internals** not present in the extractions of VexBrancher, GrowthFromPoints, Flocking and (partly)
  SpaceFillingCircuit — the growth/boid rules could not be read.
- **ExtendedSweep consumers:** none found by type name (`extended_sweep`, `ExtendedSweep`) in any extracted network;
  the "used by many tools" expectation is not borne out in this set.
- **Cooked effects** stated as inferred: FancyCurves `transform12` malformed expression result; RockClumps all-instances
  = asset[0]; MaterialBinding error on default config; PhylotaxisScatter/RandomArcs bug magnitudes (computed by hand);
  ChainGenerator multi-curve `orient`; ArchGenerator door boolean orientation.
- **HardwareMaker / LowWalls `s@name` values** in PipeCreator, ArchGenerator, WallDestructionSystem output — those HDAs
  are locked nested instances, not expanded here.
- **Author attribution** beyond the lead's list is inference from style only; node author stamps were not available in
  the network files.
