# AssetBash release audit, Part B: readiness for January 2027

Audit date 2026-11-23. 156 latest-version tools (internal type names), extracted offline with `hotl -X`. Companion: `third_party_audit.md`. **Static audit only — nothing was cooked.** "Ready" would mean a tool cooks correctly with defaults; that needs a Houdini session and is not measured here. Rows marked "memory" come from earlier session notes and were not re-checked.

## Headline

- **Ready: 0.** Not one tool has a real help card: 140 have an empty `Help` section or none, 6 have the unedited SideFX help template (`"Explanation of the node's purpose"`), 5 sign tools share one stale "Sign Maker" card from before the 8/14 split, and 5 utilities have one line. Help is the shared gap across the whole library.
- **Needs polish: 118** · **Not ready: 38**.
- Library-wide release items, not repeated per row: ship `$AB_TEX` (40 files), `config/` (signs CSV, material JSONs), `$AB_SIGNS` and a `houdini.env`/package that sets `AB_TEX`, `AB_SIGNS` and `ASSETBASH`; declare the SideFX Labs dependency; add a SideFX notice if `SubdivideLots` ships.

## Best January launch candidates

Jordan rates signage, finished city props and doors/windows highest. In each group these tools have no blocker, a real parameter interface, and few or no other authors' node stamps (DoorsCreateCopies 8%, WindowsCreateCopies 9%, both USC collaborator hosts). Every one still needs a help card; other remaining work is listed.

| Rank | Tool | Category | Parms | Remaining work |
|---|---|---|---|---|
| 1 | SignPlate | Signs | 21 | Help card. |
| 2 | SignLibrary | Signs | 19 | Help card. Ship `config/signs_library.csv` + `$AB_SIGNS`; remove the 3 trademark glyphs; 36 traced profiles still fall back to rectangles (memory). |
| 3 | StreetSignGenerator | Signs | 26 | Replace the stale shared "Sign Maker" help. `PoleWithStand` inside is WIP (memory) — hide or finish it. |
| 4 | HighwaySignGenerator | Signs | 67 | Change the two `U:/` absolute paths in `HwyStyle_02` to `$ASSETBASH`/`$AB_SIGNS`; commit the working copy; replace the stale help. |
| 5 | FireHydrantGenerator | City props | 5 | Help card. Labs dependency. |
| 6 | TrashCanGenerator | City props | 13 | Help card. |
| 7 | MailBoxGenerator | City props | 16 | Help card. |
| 8 | BusStopGenerator | City props | 24 | Help card. |
| 9 | ElectricBoxGenerator | City props | 20 | Help card. |
| 10 | StreetLightGenerator | City props | 100 | Help card; commit the 9/21 working-copy change. |
| 11 | UtilityPoleGenerator | City props | 41 | Help card. |
| 12 | DoorGenerator | Doors/Windows | 54 | Standardise default size (1.0 x 2.5 m now, memory); replace the SideFX template help; fix help icon. |
| 13 | WindowGenerator | Doors/Windows | 75 | Standardise default size (2.31 m tall, memory); replace the SideFX template help; fix help icon. |
| 14 | DoorsCreateCopies / WindowsCreateCopies | Doors/Windows | 17 | Help cards. Ship with Door/WindowGenerator. Building tools nest stale 1.0/1.1 copies. |
| 15 | DoorHardware / HardwareMaker | Doors/Windows | 49 | Help cards. HardwareMaker is nested in 16 other tools, so ship it regardless. |

Next tier, roof-top and building props, same "help only" state: AirConCondeser (filename v1.0 vs type v3.0), Antenna (same), SateliteDish (same, plus misspelt name), RoofVent, SolarPanel, WaterTank, StairwayTops, RooftopMechanicals, Awning, Balcony, FireEscape, Ladder, Handrail, Tower. **Avoid for January:** CommercialSignGenerator (NC copy), BridgeGenerator (60% other authors), SkylightGenerator (broken texture `opdef`).

## Per-tool verdicts

Polish items: **help** = help-card state · **abs path** / **$JOB read** / **broken opdef**: see Part A §3c · **stale nested** = embeds an older AB version than the latest · **name/version** = filename disagrees with the internal type · **Labs dep** = needs SideFX Labs.

### Signs (10: 9 needs polish, 1 not ready)

| Tool | Ver | Verdict | Blockers | Polish items | Parms | Notes (memory) |
|---|---|---|---|---|---|---|
| BillboardGenerator | 2.1 | **Needs polish** | - | help: empty; Labs dep (declare) | 43 |  |
| GraphicSigns | 2.0 | **Needs polish** | - | help: empty | 36 |  |
| HighwaySignGenerator | 5.0 | **Needs polish** | - | help: shared stale "Sign Maker" card; absolute path; uncommitted working-copy changes; Labs dep (declare) | 67 | memory: rebuilt on SignLibrary 8/14 (5.0) |
| PoleGenerator | 1.0 | **Needs polish** | - | help: shared stale "Sign Maker" card | 15 |  |
| RoofTopSignGenerator | 4.8 | **Needs polish** | - | help: shared stale "Sign Maker" card | 65 | memory: lettering/neon tool, not on SignLibrary |
| SignHighway | 2.0 | **Needs polish** | - | help: empty; uncommitted working-copy changes | 20 |  |
| SignLibrary | 1.0 | **Needs polish** | - | help: empty | 19 | memory: shipped 8/14; needs `$ASSETBASH/config/signs_library.csv` + `$AB_SIGNS` (1,383 PNGs) shipped with it; traced profiles pending |
| SignPlate | 1.0 | **Needs polish** | - | help: empty | 21 | memory: shipped 8/14, rebuilt from `build_signplate.py` |
| StreetSignGenerator | 3.0 | **Needs polish** | - | help: shared stale "Sign Maker" card | 26 | memory: rebuilt on SignLibrary 8/14 (693 -> 180 nodes); `PoleWithStand` inside is WIP; 36 traced profiles still pending (falls back to rectangle) |
| CommercialSignGenerator | 4.8 | **Not ready** | working copy is NON-COMMERCIAL (hotl warning); committed 67e52d8 is commercial | help: shared stale "Sign Maker" card; uncommitted working-copy changes | 108 | memory: lettering/neon tool, not on SignLibrary |

### City props (39: 35 needs polish, 4 not ready)

| Tool | Ver | Verdict | Blockers | Polish items | Parms | Notes (memory) |
|---|---|---|---|---|---|---|
| AirConCondeserGenerator | 3.0 | **Needs polish** | - | help: empty; name/version: file v1.0 vs type v3.0 | 7 |  |
| AntennaGenerator | 3.0 | **Needs polish** | - | help: empty; name/version: file v1.0 vs type v3.0 | 7 |  |
| ArchitecturalPlantOns | 2.0 | **Needs polish** | - | help: empty; unlocked $JOB file read | 3 |  |
| AwningGenerator | 2.0 | **Needs polish** | - | help: empty | 20 |  |
| BalconyGenerator | 2.0 | **Needs polish** | - | help: empty | 29 |  |
| BuildingLightGenerator | 2.1 | **Needs polish** | - | help: empty; uncommitted working-copy changes | 26 |  |
| BusStopGenerator | 2.0 | **Needs polish** | - | help: empty | 24 |  |
| DomeGenerator | 1.0 | **Needs polish** | - | help: empty | 11 |  |
| ElectricBoxGenerator | 2.0 | **Needs polish** | - | help: empty | 20 |  |
| ElectricalPropGenerator | 2.0 | **Needs polish** | - | help: empty | 16 |  |
| FireEscapeGenerator | 2.0 | **Needs polish** | - | help: empty | 28 |  |
| FireHydrantGenerator | 2.0 | **Needs polish** | - | help: empty; Labs dep (declare) | 5 |  |
| HandrailGenerator | 3.0 | **Needs polish** | - | help: empty | 10 |  |
| HangingClothGenerator | 1.5 | **Needs polish** | - | help: empty; weak labels: newparameter | 26 |  |
| HayBaleGenerator | 1.0 | **Needs polish** | - | help: empty | 8 |  |
| LadderGenerator | 2.0 | **Needs polish** | - | help: empty | 11 |  |
| LowWalls | 1.1 | **Needs polish** | - | help: empty | 7 |  |
| MailBoxGenerator | 2.0 | **Needs polish** | - | help: empty | 16 |  |
| ModernLightGenerator | 1.0 | **Needs polish** | - | help: empty | 3 |  |
| PlantOnsFuturistic | 2.0 | **Needs polish** | - | help: empty; absolute path; Labs dep (declare) | 3 | memory: baked plant-on model library, kept deliberately |
| PlanterGenerator | 2.0 | **Needs polish** | - | help: empty | 5 |  |
| RoofVentGenerator | 3.0 | **Needs polish** | - | help: empty | 40 |  |
| RooftopMechanicals | 3.0 | **Needs polish** | - | help: empty; Labs dep (declare) | 20 |  |
| SateliteDishGenerator | 3.0 | **Needs polish** | - | help: empty; name/version: file v1.0 vs type v3.0 | 7 |  |
| ShippingContainers | 4.0 | **Needs polish** | - | help: empty | 1 |  |
| SkylightGenerator | 2.0 | **Needs polish** | - | help: empty; broken opdef ref | 24 |  |
| SmallBridgeGenerator | 1.0 | **Needs polish** | - | help: empty; name/version: file v0.5 vs type v1.0 | 8 |  |
| SolarPanelGenerator | 3.0 | **Needs polish** | - | help: empty | 16 |  |
| StairwayTops | 3.0 | **Needs polish** | - | help: empty | 43 |  |
| StreetLightGenerator | 2.2 | **Needs polish** | - | help: empty; uncommitted working-copy changes | 100 |  |
| TowerGenerator | 1.0 | **Needs polish** | - | help: empty | 16 |  |
| TrashCanGenerator | 2.0 | **Needs polish** | - | help: empty | 13 |  |
| UtilityPoleGenerator | 3.0 | **Needs polish** | - | help: empty | 41 |  |
| WaterTankGenerator | 2.0 | **Needs polish** | - | help: empty; Labs dep (declare) | 27 |  |
| WoodenPierGenerator | 1.0 | **Needs polish** | - | help: empty | 3 |  |
| BridgeGenerator | 2.0 | **Not ready** | 60% of nodes authored by others - confirm provenance | help: empty; Labs dep (declare) | 16 |  |
| CeramicPotGenerator | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| LargeWalls | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| StairGenerator | 1.0 | **Not ready** | missing types: `AOD::connect_and_partition::1.0` | help: empty | 9 |  |

### Doors/Windows (7: 6 needs polish, 1 not ready)

| Tool | Ver | Verdict | Blockers | Polish items | Parms | Notes (memory) |
|---|---|---|---|---|---|---|
| DoorGenerator | 4.0 | **Needs polish** | - | help: SideFX template only; default sizes (memory) | 54 | memory: default cooks 1.0 x 2.5 m (real door ~0.9 x 2.0 m); default sizes to be standardised |
| DoorHardware | 2.0 | **Needs polish** | - | help: empty | 49 |  |
| DoorsCreateCopies | 1.2 | **Needs polish** | - | help: empty | 17 |  |
| HardwareMaker | 2.0 | **Needs polish** | - | help: empty | 26 |  |
| WindowGenerator | 3.1 | **Needs polish** | - | help: SideFX template only; default sizes (memory) | 75 | memory: default cooks 1.298 x 2.310 m; default sizes to be standardised |
| WindowsCreateCopies | 2.0 | **Needs polish** | - | help: empty | 5 |  |
| ModuleAssembler | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 | memory: orphan, used by 0 tools |

### Roads & city layout (9: 6 needs polish, 3 not ready)

| Tool | Ver | Verdict | Blockers | Polish items | Parms | Notes (memory) |
|---|---|---|---|---|---|---|
| CityGenerator | 2.5 | **Needs polish** | - | help: SideFX template only | 67 |  |
| CityGridGenerator | 1.4 | **Needs polish** | - | help: SideFX template only; unlocked $JOB file read; Labs dep (declare) | 40 |  |
| RoadSimpleGenerator | 3.4 | **Needs polish** | - | help: empty; uncommitted working-copy changes | 59 |  |
| SidewalkProcessor | 1.0 | **Needs polish** | - | help: empty | 1 |  |
| SingleBlockGenerator | 2.0 | **Needs polish** | - | help: empty; stale nested: StreetSignGenerator 2.0<3.0 | 8 |  |
| UtilityPoles | 2.0 | **Needs polish** | - | help: empty; name/version: file name `UtilityPolesGenerator` vs type `UtilityPoles`; uncommitted working-copy changes | 59 |  |
| BlocksRGB | 1.0 | **Not ready** | missing types: `AOD::BlockSingle::1.3` | help: SideFX template only; absolute path | 26 |  |
| RoadTerrainGenerator | 2.9 | **Not ready** | missing types: `AOD::MOD::UtilityPoleKaker::2.5`, `AOD::connect_and_partition::1.0` | help: empty | 15 |  |
| SubdivideLots | 2.0 | **Not ready** | 68% of nodes authored by others - confirm provenance | help: empty; Labs dep (declare) | 15 |  |

### Buildings (18: 9 needs polish, 9 not ready)

| Tool | Ver | Verdict | Blockers | Polish items | Parms | Notes (memory) |
|---|---|---|---|---|---|---|
| ApartmentRow | 1.2 | **Needs polish** | - | help: empty; stale nested: DoorsCreateCopies 1.0<1.2, BuildingLightGenerator 2.0<2.1 | 60 |  |
| DowntownBuilding | 3.6 | **Needs polish** | - | help: empty | 76 |  |
| FuturisticBuildings | 2.2 | **Needs polish** | - | help: empty; unlocked $JOB file read | 23 |  |
| IndustrialBuildings | 2.1 | **Needs polish** | - | help: empty | 38 |  |
| ModulesCyberPunk | 2.0 | **Needs polish** | - | help: empty; absolute path; Labs dep (declare) | 2 |  |
| ResortGenerator | 3.0 | **Needs polish** | - | help: empty | 41 |  |
| RetailBuildings | 3.2 | **Needs polish** | - | help: empty | 45 |  |
| SkyscraperGenerator | 2.1 | **Needs polish** | - | help: empty; stale nested: DoorsCreateCopies 1.1<1.2 | 65 |  |
| VictorianHouses | 1.1 | **Needs polish** | - | help: empty; stale nested: DoorsCreateCopies 1.0<1.2, BuildingLightGenerator 2.0<2.1 | 58 |  |
| BuildingFootprintGenerator | 1.0 | **Not ready** | memory: footprint work PARKED (rollback tag `pre-footprint-rewrite`) | help: empty | 10 |  |
| DestructionBuilding | 1.0 | **Not ready** | memory: 103 cook errors, Jordan ruled "totally broken" (out of scope) | help: empty; stale nested: DowntownBuilding 3.5<3.6 | 72 |  |
| MModulesArtDeco | 2.0 | **Not ready** | no promoted parameters | help: empty; name/version: file name `ModulesArtDeco` vs type `MModulesArtDeco` | 0 |  |
| ModulesBrutalist | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| ModulesClassical | 1.0 | **Not ready** | missing types: `AOD::MOD::FireEscapeMaker::1.5` | help: empty; name/version: file v2.0 vs type v1.0 | 4 |  |
| ModulesGothic | 2.0 | **Not ready** | missing types: `AB::GT_rosette_window_001::1.0`, `AB::gt_rampart_mod_01`, `AOD::arch_creator::1.0`, `AOD::connect_and_partition::1.0`, `AOD::fancy_curves::1.0`, `AOD::stair_generator::1.0` | help: empty; unlocked $JOB file read | 10 | memory: 21 MB model library (93 hard-locked nodes = the product); stock icon |
| ModulesModernist | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| ModulesSkyscrapers | 2.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| RooftopProcessor | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |

### Natural (9: 8 needs polish, 1 not ready)

| Tool | Ver | Verdict | Blockers | Polish items | Parms | Notes (memory) |
|---|---|---|---|---|---|---|
| CrystalGenerator | 1.0 | **Needs polish** | - | help: empty; Labs dep (declare) | 13 | memory listed unresolved `AOD::hero_crystal`; no longer present in this expansion |
| FloatingIslands | 1.0 | **Needs polish** | - | help: empty; absolute path; broken opdef ref | 65 |  |
| FlowerDesigner | 1.0 | **Needs polish** | - | help: empty | 13 |  |
| FlowerGenerator | 1.0 | **Needs polish** | - | help: empty; 35% nodes by others - confirm provenance | 13 |  |
| LowPolyTrees | 2.0 | **Needs polish** | - | help: empty; Labs dep (declare) | 34 | memory: qLib `bend_ql` removed 8/15 (re-verified: no qLib types) |
| RockClumps | 2.0 | **Needs polish** | - | help: empty; Labs dep (declare) | 16 |  |
| RockMaker | 2.0 | **Needs polish** | - | help: empty | 46 |  |
| RocksArched | 2.0 | **Needs polish** | - | help: empty | 14 |  |
| GrassGenerator | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |

### Utility (64: 45 needs polish, 19 not ready)

| Tool | Ver | Verdict | Blockers | Polish items | Parms | Notes (memory) |
|---|---|---|---|---|---|---|
| ArchGenerator | 2.0 | **Needs polish** | - | help: empty | 10 |  |
| BarbwireGenerator | 2.0 | **Needs polish** | - | help: empty; 23% nodes by others - confirm provenance; Labs dep (declare) | 19 |  |
| ButtonPanels | 1.1 | **Needs polish** | - | help: empty | 14 |  |
| CameraPathToUE | 1.0 | **Needs polish** | - | help: empty | 27 |  |
| ChainGenerator | 3.0 | **Needs polish** | - | help: SideFX template only | 7 |  |
| ColorByVelocity | 1.0 | **Needs polish** | - | help: empty; weak labels: ramp2, ramp1, ramp3 | 9 |  |
| CreateCircuitCurves | 2.0 | **Needs polish** | - | help: empty | 7 |  |
| CreateLODs | 2.0 | **Needs polish** | - | help: empty | 1 |  |
| CreateRGBNoise | 1.0 | **Needs polish** | - | help: empty | 21 |  |
| CycGenerator | 1.0 | **Needs polish** | - | help: empty | 9 |  |
| DroopyWires | 1.0 | **Needs polish** | - | help: empty | 23 |  |
| ElectricalParts | 2.0 | **Needs polish** | - | help: empty | 3 |  |
| ElectronicComponentGenerator | 1.0 | **Needs polish** | - | help: empty | 7 |  |
| EngineAttributes | 1.0 | **Needs polish** | - | help: one-line | 9 |  |
| EqualizerGraph | 1.0 | **Needs polish** | - | help: empty | 9 |  |
| ExportPack | 1.0 | **Needs polish** | - | help: one-line | 10 |  |
| ExtendedSweep | 2.0 | **Needs polish** | - | help: empty | 14 |  |
| Flocking | 1.0 | **Needs polish** | - | help: empty | 13 |  |
| GrowthFromPoints | 1.0 | **Needs polish** | - | help: empty | 10 |  |
| HudMaker | 2.0 | **Needs polish** | - | help: empty | 16 |  |
| LightningMaker | 1.5 | **Needs polish** | - | help: empty | 56 |  |
| ManhattenDistance | 2.0 | **Needs polish** | - | help: empty | 4 |  |
| MaterialBinding | 1.0 | **Needs polish** | - | help: one-line | 6 |  |
| MaterialLibrary | 1.0 | **Needs polish** | - | help: one-line; absolute path | 9 |  |
| MetalExtrusionMaker | 2.0 | **Needs polish** | - | help: empty | 13 | memory: VEX rewrite installed 8/15, 270-case verification passed |
| MultiAxisPointScatter | 1.0 | **Needs polish** | - | help: empty | 7 |  |
| NeonRainbows | 1.0 | **Needs polish** | - | help: empty | 14 |  |
| NoisyGrid | 1.0 | **Needs polish** | - | help: empty | 21 |  |
| PhylotaxisScatter | 1.0 | **Needs polish** | - | help: empty; name/version: malformed `AB..PhylotaxisScatter.1.0.hda` | 2 |  |
| PipeCreator | 2.0 | **Needs polish** | - | help: empty | 10 |  |
| PipesAndEnds | 1.0 | **Needs polish** | - | help: empty | 4 |  |
| PythonScripter | 1.0 | **Needs polish** | - | help: empty; weak labels: parm | 2 |  |
| RadialFalloff | 1.0 | **Needs polish** | - | help: empty | 2 |  |
| RadialScatter | 1.5 | **Needs polish** | - | help: empty; 35% nodes by others - confirm provenance | 13 |  |
| RadialScatterVex | 1.0 | **Needs polish** | - | help: empty | 4 |  |
| RandomArcs | 1.0 | **Needs polish** | - | help: empty | 5 |  |
| SpaceFillingCircuit | 1.0 | **Needs polish** | - | help: empty; 33% nodes by others - confirm provenance | 7 |  |
| SuperFormula | 1.0 | **Needs polish** | - | help: empty | 3 |  |
| UnrealTerrainWrite | 1.0 | **Needs polish** | - | help: empty | 2 |  |
| ValveGenerator | 2.0 | **Needs polish** | - | help: empty | 1 |  |
| VentGenerator | 2.0 | **Needs polish** | - | help: empty | 27 |  |
| WallDestructionSystem | 1.0 | **Needs polish** | - | help: empty | 20 |  |
| WiresWithRings | 1.0 | **Needs polish** | - | help: empty; name/version: malformed `AB.WiresWithRings.1.0.1.0.hda` | 9 |  |
| WoodPlankGenerator | 1.0 | **Needs polish** | - | help: empty; name/version: malformed `AB.WoodPlankGenerator.1.0.1.0.hda` | 12 |  |
| ZoneAudit | 1.0 | **Needs polish** | - | help: one-line | 4 |  |
| CameraFrustrum | 1.0 | **Not ready** | 96% of nodes authored by others - confirm provenance | help: empty | 55 |  |
| CircularNoise | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| CliffordAttractor | 1.0 | **Not ready** | 95% of nodes authored by others - confirm provenance | help: empty; weak labels: a, b, c, d, e | 6 |  |
| CopyByDensity | 1.0 | **Not ready** | no promoted parameters | help: empty; name/version: malformed `AB.CopyByDensity.1_0.hda` | 0 |  |
| CopyWithRotation | 1.0 | **Not ready** | no promoted parameters; 96% of nodes authored by others - confirm provenance | help: empty | 0 |  |
| FancyCurves | 2.0 | **Not ready** | inconsistent styles (memory) | help: empty | 50 | memory: six styles inconsistent (crown has zero controls), 3 dead parms, typo parm names; used inside 8 tools |
| FlangeGenerator | 2.0 | **Not ready** | 95% of nodes authored by others - confirm provenance | help: empty | 16 |  |
| GroupWalls | 2.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| MaterialAssignments | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| PanelGenerator | 2.0 | **Not ready** | 50% of nodes authored by others - confirm provenance | help: empty | 10 |  |
| PointBlends | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| RadialPointSort | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| RadialSmoothNoise | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| SimplePipe | 2.0 | **Not ready** | 89% of nodes authored by others - confirm provenance | help: empty | 11 |  |
| SplashTool | 1.0 | **Not ready** | 88% of nodes authored by others - confirm provenance | help: empty | 7 | memory: qLib `pc_gapfiller` removed 8/15 (re-verified: no qLib types) |
| VDBooleans | 1.0 | **Not ready** | no promoted parameters | help: empty; name/version: file `VDBBooleans` vs type `VDBooleans` | 0 |  |
| VexBrancher | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| VisTools | 1.0 | **Not ready** | no promoted parameters | help: empty | 0 |  |
| WoodFractue | 1.0 | **Not ready** | 97% of nodes authored by others - confirm provenance | help: empty | 20 |  |

`Utility` holds Modeling, Parts, Curves, Scatters, MotionGraphics, VFX, CopyTools, Panels, Utilities, BuildingHelpers and the OBJ tools. Several 0-parameter utilities (`GroupWalls`, `MaterialAssignments`, `ModuleAssembler`) are internal helpers rather than products; they ship as dependencies but are not sold on their own.

## Method notes

- Latest version = highest internal type version from `hotl -B` over 208 files (excluding backup/_bak/_Archive/OLD); the filename was not trusted.
- Help = the `Help` section text (template detected by SideFX boilerplate strings) and the DialogScript `help {}` block (empty on all 156).
- Parameter interface = visible, non-separator `parm`/`multiparm` blocks in DialogScript. A label is weak if it is empty, a default such as `newparameter`, or a raw short name (`a`–`e`, `ramp1`).
- Missing types = every `.init` `type =` with an `AB::`/`AOD::` namespace that matches no definition in the 208 files (excluding the root node's own lineage name). Built-in and Labs types were checked against `$HFS/houdini/otls`, `help/nodes.zip` and the installed Labs 22.0 otls.
- Not checked: cook errors, orphan literals (see `analysis/orphan_literals.csv`, 8/15), MaterialStyle coverage (memory: works in 3 of 31), icons (memory: 152/155 installed 8/15).- **Caveat on "no promoted parameters" for `Sops/Modules`:** memory says every tool in `Sops/Modules` is a model Library. `MModulesArtDeco`, `ModulesBrutalist`, `ModulesModernist` and `ModulesSkyscrapers` may expose content only through outputs, by design. Confirm before treating them as broken; as products they still need a way to choose a module.
- **`PlantOnsFuturistic` and `ModulesGothic`** carry baked models whose source folders (`Z:/BGEO/KitBashing/...`, `$JOB/bgeo/arch/gothic/...`) need a provenance answer before sale (Part A §1 #6). They are marked "Needs polish" here only because no tool-level defect was found.
