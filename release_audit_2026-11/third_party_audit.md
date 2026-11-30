# AssetBash release audit, Part A: third-party content

Audit date 2026-11-23. Read-only. Source: `U:/Git/AssetBashTools` **working copy** (HEAD `30766b4`, 2026-08-15, plus 6 modified + 1 untracked HDA, listed below). Extraction: `hotl -X` (Houdini 22.0.368) into `U:/AB_Standardization/release_audit_2026-11/extract/` — 156 tools, 218,017 files, 0 "Unable to create file" errors, longest path 270 chars (Windows LongPathsEnabled = 1, so the MAX_PATH trap did not bite). Scripts and intermediate JSON are in the session scratchpad, not in this folder.

**Scope.** 208 non-backup `.hda` files (excluding `backup/`, `_bak`, `_Archive`, `Sops/Modeling/OLD/`) hold 211 definitions; the highest version per type, chosen from the **internal type name** (not the filename), gives **156 tools** (151 SOP, 5 OBJ). `tools.csv` of 8/15 had 155; the new one is `AB::UtilityPoles::2.0` (untracked file `AB.UtilityPolesGenerator.2.0.hda`).

**Legend.** SEEN = read directly from extracted sections / parm files. INFERRED = my interpretation of names, folders, author stamps. Licences are stated only where a licence file or tool message says so.

## 1. Blockers and high-priority findings

| # | Finding | Evidence | Severity |
|---|---|---|---|
| 1 | **`AB::CommercialSignGenerator::4.8` working copy is a NON-COMMERCIAL definition** | `hotl -B/-V` prints `WARNING: This library contains non-commercial assets: AB::Sop/CommercialSignGenerator::4.8` (SEEN). File modified 2026-09-14 08:26, uncommitted. The committed LFS blob at `67e52d8` lists clean (no warning) — SEEN by smudging it from the local LFS cache. Its `Contents.gz` is protected: `hotl -X` could not expand it (no `Contents.dir`). | **Release blocker.** Do not commit the working copy; restore `67e52d8` or re-save from a commercial seat. |
| 2 | **Ten tools are mostly authored by other people** (node `author` stamps, ≥50% of nodes) | See §4. E.g. `CameraFrustrum` 92/96 nodes `Andrew_Lowell@birdofprey`; `CliffordAttractor` 42/44 `pclaes@pegasus.cinesite.co.uk`; `SplashTool` 42/49 `karl@VOXEL.forest.housespecial.com`; `WoodFractue` 37/38 `Administrator@VRPWS006.vrplayhouse.com`; `BridgeGenerator` 644/1078 `Lenovo@LAPTOP-90PKA79B` (SEEN in `.def` files). | **Blocker until Jordan confirms** each one is his, licensed, or rebuilt. Author stamps survive copy/paste, so they show where nodes came from, not who owns them (INFERRED). |
| 3 | **`SubdivideLots` is derived from SideFX GameDev/Labs Lot Subdivision** | DialogScript `script gamedev::sop_lot_subdivision`; embedded section `lotsubdivision.mp4`; 59/87 nodes `MAINGEAR@DESKTOP-P98C1VA` (SEEN). Labs ships `labs::Sop/lot_subdivision::2.0`. Labs `LICENSE.md` is BSD-style: redistribution allowed if the SideFX copyright notice is kept (SEEN). | Not a blocker if a SideFX notice is shipped; better: drop it and depend on the Labs node. |
| 4 | **Six tools still reference node types that exist nowhere on disk** | `BlocksRGB` → `AOD::BlockSingle::1.3`; `ModulesClassical` → `AOD::MOD::FireEscapeMaker::1.5`; `ModulesGothic` → 6 types; `RoadTerrainGenerator` → `AOD::MOD::UtilityPoleKaker::2.5`, `AOD::connect_and_partition::1.0`; `StairGenerator` → `AOD::connect_and_partition::1.0` (SEEN in `.init` files, checked against all 211 non-backup definitions). | Blocker for those six. `CrystalGenerator` (`AOD::hero_crystal`) is now clean. |
| 5 | **No qLib, no other studio namespaces** | 0 `qLib::`, `_ql` or foreign-namespace types in any of the 156 (SEEN). | Clear. The 8/15 qLib blockers stay fixed. |
| 6 | **Model geometry baked inside 6 tools came from `$JOB`/`Z:` project folders, one called `KitBashing`** | `PlantOnsFuturistic` locks 18 file SOPs from `Z:/BGEO/KitBashing/Futuristic/VerticalPlantsOns/FUT_VerticalPlantsOns_00NN.bgeo.sc`; `ModulesGothic` locks ~30 from `$JOB/bgeo/arch/gothic/...` (SEEN). The folder name `KitBashing` does not prove KitBash3D origin (INFERRED, low confidence), but these models ship inside the HDA. | **Ask Jordan** where the FUT_VerticalPlantsOns and gothic models came from. If any are KitBash3D/Megascans/Sketchfab-derived they cannot ship. |
| 7 | **Trademark-bearing glyphs in the sign symbol library** | `X06` set holds `CompactDiscDataStorageLogo_X06A38`, `CompactDiscDigitalAudioLogo_X06B35`, `VHSLogo_X06C18` (SEEN filenames). These are format logos owned by companies (INFERRED from general knowledge). `Highway_Signs_US` holds `InterstateShield20/123`, `ExitGuideInterstate20`; the Interstate shield is, as far as I know, a registered mark of AASHTO (INFERRED, check). | Remove the three format logos from the shipped set. Check the Interstate shield before shipping. |

## 2. Licence the HDA was saved under

| Result | Count | Evidence |
|---|---|---|
| Commercial (no hotl warning) | 155 | `hotl -V` on each file: no non-commercial warning. The `License:` field is blank on all 156 (SEEN). All files are `.hda`; no `.hdanc`/`.hdalc`/`.otlnc` anywhere in the repo (SEEN). |
| **Non-commercial** | **1** | `AB::CommercialSignGenerator::4.8` working copy (above). |

Indie-saved definitions normally use `.hdalc`; none exist. hotl reports non-commercial definitions only, so an Indie-only flag inside a `.hda` would not be caught by this method (INFERRED, low risk).

## 3. Embedded files and texture references

### 3a. Embedded sections that are files (not standard HDA sections)

| Tool | Section | Bytes | Likely origin | Confidence |
|---|---|---|---|---|
| CommercialSignGenerator | `HDA_SignMaker.svg` | 14,781 | Jordan's icon (Serif/Affinity SVG; source `W:/HDA/AOD_hda/IconDev/Icons/`) | high |
| CreateCircuitCurves | `HDA_CircuitCurves.svg` | 3,511 | Jordan's icon (Serif/Affinity SVG; source `W:/HDA/AOD_hda/IconDev/Icons/`) | high |
| FloatingIslands | `bake.svg` | 10,395 | SideFX-style Inkscape icon (`docname="baker.svg"`, source `Z:/app_developement_tools/houdini_icons/COMMON/bake.svg`); not identical to current `COMMON/bake.svg` | medium |
| FloatingIslands | `lsystem.svg` | 18,558 | SideFX Houdini icon — byte-identical to `icons.zip:SOP/lsystem.svg` | SEEN |
| HighwaySignGenerator | `HDA_SignMaker.svg` | 14,781 | Jordan's icon (Serif/Affinity SVG; source `W:/HDA/AOD_hda/IconDev/Icons/`) | high |
| RoofTopSignGenerator | `HDA_SignMaker.svg` | 14,781 | Jordan's icon (Serif/Affinity SVG; source `W:/HDA/AOD_hda/IconDev/Icons/`) | high |
| StreetSignGenerator | `HDA_SignMaker.svg` | 14,781 | Jordan's icon (Serif/Affinity SVG; source `W:/HDA/AOD_hda/IconDev/Icons/`) | high |
| SubdivideLots | `lotsubdivision.mp4` | 313,475 | SideFX GameDev/Labs Lot Subdivision help video (with `script gamedev::sop_lot_subdivision`) | medium-high |

`VHDA` (37 tools, `{"namespace": "branch"}`) and `Comment` (5 tools) are metadata, not content. **No embedded textures, HDRIs, fonts or geometry files remain** as sections — the 8/14 extraction to `$AB_TEX` holds (SEEN). Baked geometry lives in locked SOPs inside `Contents.gz` (see §1 #6).

### 3b. External texture references (`$AB_TEX` = `U:/Textures/AB_Embedded`, 40 files)

These must ship with the library. Origin evidence is from the files themselves (PNG tEXt/XMP, TGA footer) and the original source paths in `texture_provenance.json`.

| Material set (files) | Used by (latest tools) | Embedded metadata (SEEN) | Likely origin (INFERRED) |
|---|---|---|---|
| `AssetBash_StreetSigns_01–10.png` | PoleGenerator, RoofTopSignGenerator | XMP: Adobe Photoshop 24.5 | Jordan's atlases of MUTCD-style US signs (viewed: Stop, Yield, warnings, work-zone, speed limits, parking, one-way). MUTCD art is US federal = public domain. No brands seen. High. |
| `Concrete_Plain_baseColor/normal/roughness.png` | HighwaySignGenerator, PoleGenerator, RoofTopSignGenerator, StreetSignGenerator | XMP **CreatorTool = Substance Designer** | Substance Designer export: either Jordan's own graph or an Adobe Substance 3D Assets material. **Unknown — ask Jordan.** If it is a Substance Assets material, check its licence before shipping. |
| `Concrete_Plain_*.tga`, `Metal_Brushed_001_*`, `Metal_HexGrid_01_*`, `Metal_Rusty_02_*` | BillboardGenerator, DoorGenerator, StairwayTops, SkylightGenerator, PipeCreator, TowerGenerator, WaterTankGenerator, RooftopMechanicals | TGA, no metadata (TRUEVISION footer only) | Source folder `U:/AB-Modular-Kits/.../sourceimages/Textures/`. Origin unknown. Medium-low. |
| `Metal_WornAnvilIron_2k_alb/_n/_s.tga`, `Metal_RuggedIron_2k_s.tga` | BalconyGenerator, HighwaySignGenerator, StreetSignGenerator, PoleGenerator, RoofTopSignGenerator | none | `_2k_alb/_n/_s` suffix naming is not Jordan's usual scheme and suggests a downloaded set (INFERRED). Not Megascans naming. **Unknown — ask Jordan.** |
| `Metal_Galvanized_01_*.png`, `Galvanized_Metal_roughness1.png`, `Aluminum_Brushed_*.png` | SignLibrary, BalconyGenerator, HighwaySignGenerator, CommercialSignGenerator (HEAD), RooftopMechanicals, StairwayTops | ImageMagick `date:create 2021-10-07` | Converted 2021-10-07; origin unknown. |
| `RFX-gen-blocks-*.png` | (BlocksRGB lineage) | XMP: Photoshop 22.2 | Jordan's lookup maps. High. |
| `Sign_Interstate_01.tga` | **no latest tool** | none | Interstate shield (trademark note §1 #7). Unused — leave it out of the shipped `$AB_TEX`. |

Jordan ruled all 43 textures safe on 2026-08-14 (memory). The table above is what the files themselves say. The ruling should record a one-line source for the Substance Designer concrete and the `*_2k_*` iron sets before release.

### 3c. Other external references in parm values, contents and Python

| Tool | Reference (SEEN) | Kind | Risk |
|---|---|---|---|
| HighwaySignGenerator | `HighwaySigns/HwyStyle_02/PrimarySignLib` + `SecondarySignLib`: `LibraryFile = U:/Git/AssetBashTools/config/signs_library.csv`, `TracedDir = U:/Textures/SignsSymbols/_Traced` (HwyStyle_01 correctly uses `$ASSETBASH`/`$AB_SIGNS`) | absolute path | Breaks on buyer machines; leaks project names |
| MaterialLibrary | DialogScript default `U:/Textures/PolyHaven_Derived` | absolute path | Breaks on buyer machines; leaks project names |
| FloatingIslands | DialogScript default + `geo_outs/lr_out` = `D:/projects/014_MS_dragon_drive/.../fl_island_HR.bgeo.sc` (client project path) | absolute path | Breaks on buyer machines; leaks project names |
| BlocksRGB | `intake/process_grps/attribvop4` VOP default `D:/app_dev/RFX-dev/.../RFX-city-RGB_v005.png` | absolute path | Breaks on buyer machines; leaks project names |
| PlantOnsFuturistic | `Architectural/ArchitecturalSkins/ArchitecuralSkin_004/file4` UNLOCKED file SOP reading `Z:/BGEO/Urban/.../FT_ArchitecturalSkin_004.bgeo.sc` (23 other Z:/ file SOPs are hard-locked) | absolute path | Breaks on buyer machines; leaks project names |
| ModulesCyberPunk | `WallBase_003/SP_WallModule_003` (rop_fbx, export only) -> `Z:/FBX/Geometry/...` | absolute path | Breaks on buyer machines; leaks project names |
| ArchitecturalPlantOns | `ArtDecoPlantOns/ad_plant_on_001/subnet3/file1` ($JOB/bgeo/arch/plant_ons/...) | unlocked `$JOB` file read | Empty geometry for buyers if in the cook path (cook path not verified) |
| CityGridGenerator | `CreatePattern_003/file1`, `file2` ($JOB/bgeo/Honda_Accord_2002_v001.bgeo.sc, Jaguar_XJ6_1978_v001.bgeo.sc) | unlocked `$JOB` file read | Empty geometry for buyers if in the cook path (cook path not verified) |
| FuturisticBuildings | `WallMod_003/file1` ($JOB/bgeo/SC_Bld_tile_001.bgeo.sc) | unlocked `$JOB` file read | Empty geometry for buyers if in the cook path (cook path not verified) |
| ModulesGothic | 4 unlocked: `Columns/column_cathedral_001/file1`, `Windows/subnet2/file1`, two in `Windows/win_cath_upper_001` | unlocked `$JOB` file read | Empty geometry for buyers if in the cook path (cook path not verified) |
| SkylightGenerator | texture ref `opdef:/AB::Sop/SkylightCreator_::2.0?Metal_HexGrid_01_Trans_02.tga` points at a type that no longer exists | broken `opdef:` | Missing texture/icon |
| FloatingIslands | icon refs `opdef:/aod::Sop/floating_islands::0.5?bake.svg` | broken `opdef:` | Missing texture/icon |
| BlocksRGB, CityGenerator, CityGridGenerator, DoorGenerator, WindowGenerator | Help `#icon: opdef:.?AOD-HO-*.svg` — section not embedded | broken help icon | Cosmetic |
| SignLibrary, StreetSignGenerator, HighwaySignGenerator (HwyStyle_01), MaterialBinding, MaterialLibrary | `$ASSETBASH/config/signs_library.csv`, `material_bindings.json`, `zone_vocabulary.json`, `$AB_SIGNS/` | env-var path | OK if the `config/` folder and `$AB_SIGNS` ship and `houdini.env`/package sets them |
| ROP nodes in 9 tools (CreateLODs, RocksArched, ModernLightGenerator, ArchitecturalPlantOns, ModulesGothic, SidewalkProcessor, RoadTerrainGenerator, FuturisticBuildings, StairGenerator) | default outputs under `$JOB/...` | export path | Only when executed; better default `$HIP` |
| CityGridGenerator | `$JOB/bgeo/Honda_Accord_2002_v001.bgeo.sc`, `Jaguar_XJ6_1978_v001.bgeo.sc` (unlocked) | real-vehicle models referenced | Not shipped, but the files are named after real car models; origin unknown |
| 75 tools | `.OPfallbacks` lists absolute library paths (`U:/Git/AssetBashTools/...`, `C:/Users/jorda/Documents/houdini19.5/...`, `U:/TheAssetBashTools/...`) | Houdini metadata | Harmless; leaks local paths |
| 12 tools | `ExtraFileOptions` icon source paths (`C:/Users/jorda/Desktop/...`, `D:/app_dev/RFX-dev/...`, `W:/HDA/...`) | metadata | Harmless |

URLs: only SVG XML namespaces and one SideFX legal URL (SEEN). No web fetches, no hard-coded downloads.

### 3d. Fonts

Font SOPs: `RoofTopSignGenerator` (3, default Houdini `Typeface`). `CommercialSignGenerator` HEAD copy: 6 on default and one on `Lato Bold` (`SignShapes/InsetTopBottom/font1`). Lato is SIL Open Font Licence (general knowledge). The NC working copy could not be inspected. **No commercial fonts found.**

## 4. Node authorship (who created the nodes inside each tool)

Counted from `author user@host` in every node `.def` (SEEN). Jordan's own hosts (`jorda@AOD-AW-01`, `jorda@MSI`, `jhalsey@ANM012`, `jordanh@*`, `jordan@*`) are excluded. SideFX staff stamps (`jlait@andorra.sidefx.com`, `ndickson@yemen`, `jeff_wagner@lorient-3`, `nobody@nowhere`) usually mean nodes pasted from SideFX examples or presets (INFERRED, low risk). Who owns hosts like `Lenovo@LAPTOP-90PKA79B` or `MAINGEAR@DESKTOP-P98C1VA` is unknown; they could be Jordan's own machines. `Shaoyu@*`/`ssu@MSI.cntv.usc.edu`, `Luiz@*` look like USC collaborators (INFERRED).

| Tool | Nodes | Non-Jordan share | Other authors (nodes) | SideFX-staff stamps | Action |
|---|---|---|---|---|---|
| WoodFractue | 38 | 97% | `Administrator@VRPWS006.vrplayhouse.c` 37 | - | Confirm provenance / rights |
| CopyWithRotation | 25 | 96% | `jeff@Jeffs-MBP.home` 24 | - | Confirm provenance / rights |
| CameraFrustrum | 96 | 96% | `Andrew_Lowell@birdofprey` 92 | - | Confirm provenance / rights |
| CliffordAttractor | 44 | 95% | `pclaes@pegasus.cinesite.co.uk` 42 | - | Confirm provenance / rights |
| FlangeGenerator | 20 | 95% | `boxx1@BOXX1.vsquared.studio` 19 | - | Confirm provenance / rights |
| SimplePipe | 47 | 89% | `boxx1@BOXX1.vsquared.studio` 42 | - | Confirm provenance / rights |
| SplashTool | 49 | 88% | `karl@VOXEL.forest.housespec` 42, `Wolf_User@Admin-HP` 1 | - | Confirm provenance / rights |
| SubdivideLots | 87 | 68% | `MAINGEAR@DESKTOP-P98C1VA` 59 | - | Confirm provenance / rights |
| BridgeGenerator | 1078 | 60% | `Lenovo@LAPTOP-90PKA79B` 644 | - | Confirm provenance / rights |
| PanelGenerator | 20 | 50% | `matthewes@altruist.al.com.au` 10 | - | Confirm provenance / rights |
| FlowerGenerator | 326 | 35% | `jb@CTU` 115 | `nobody@nowhere` 3 | Confirm |
| RadialScatter | 20 | 35% | `Tomas@tsDell` 7 | - | Confirm |
| SpaceFillingCircuit | 36 | 33% | `Henry@LAPPY586` 10, `Shaoyu@MSI` 2 | `jlait@andorra.sidefx.com` 6 | Confirm |
| BarbwireGenerator | 62 | 23% | `Vsquared@Boxx-2` 13, `ssu@MSI.cntv.usc.edu` 1 | - | Confirm |
| ManhattenDistance | 61 | 20% | `Shaoyu@DESKTOP-CADF34V` 12 | - | Note |
| RockMaker | 150 | 19% | `mnu@DESKTOP-9NDTGCC` 28 | - | Note |
| RoadTerrainGenerator | 584 | 13% | `Lenovo@LAPTOP-90PKA79B` 68, `ssu@DESKTOP-N133USE` 9 | - | Note |
| HudMaker | 436 | 12% | `artist@iris` 27, `scott@control` 27 | - | Note |
| RooftopProcessor | 109 | 12% | `Shaoyu@DESKTOP-43MDCV6` 9, `quentin.marmier@YUL-WD-L0419.epicgames` 4 | - | Note |
| ArchGenerator | 138 | 11% | `tusi@demeisen` 15 | - | Note |
| CityGridGenerator | 979 | 10% | `MAINGEAR@DESKTOP-P98C1VA` 59, `Shaoyu@DESKTOP-CADF34V` 36 | - | Note |
| WindowsCreateCopies | 87 | 9% | `Shaoyu@DESKTOP-43MDCV6` 6, `ssu@MSI.cntv.usc.edu` 1, `Shaoyu@MSI` 1 | - | Note |
| DoorsCreateCopies | 135 | 8% | `Shaoyu@DESKTOP-43MDCV6` 9, `Shaoyu@MSI` 1, `ssu@MSI.cntv.usc.edu` 1 | - | Note |
| UtilityPoles | 251 | 8% | `ssu@DESKTOP-N133USE` 19, `Luiz@LAPTOP-LKBBB5D4` 1 | - | Note |
| CreateCircuitCurves | 31 | 6% | `Luiz@LAPTOP-LKBBB5D4` 2 | - | Note |
| SidewalkProcessor | 72 | 6% | `quentin.marmier@YVR-WD-F00115.epicgame` 4 | - | Note |
| NeonRainbows | 42 | 5% | `Luiz@LAPTOP-LKBBB5D4` 2 | - | Note |
| ChainGenerator | 43 | 5% | `Luiz@LAPTOP-LKBBB5D4` 2 | - | Note |
| GrowthFromPoints | 85 | 2% | `Luiz@LAPTOP-LKBBB5D4` 2 | `jlait@andorra.sidefx.com` 6 | Note |
| WoodPlankGenerator | 44 | 2% | `ssu@MSI.cntv.usc.edu` 1 | - | Note |
| ModuleAssembler | 93 | 2% | `Luiz@LAPTOP-LKBBB5D4` 2 | - | Note |
| FuturisticBuildings | 568 | 2% | `Tomas@tsDell` 5, `eetu@kulumio` 3, `Shaoyu@DESKTOP-43MDCV6` 2, `ssu@MSI.cntv.usc.edu` 1 | - | Note |
| DowntownBuilding | 1423 | 2% | `Shaoyu@DESKTOP-43MDCV6` 15, `quentin.marmier@YUL-WD-L0419.epicgames` 4, `Luiz@LAPTOP-LKBBB5D4` 3, `ssu@MSI.cntv.usc.edu` 1, `Shaoyu@MSI` 1 | - | Note |
| RoadSimpleGenerator | 2288 | 2% | `ssu@DESKTOP-N133USE` 37, `Luiz@LAPTOP-LKBBB5D4` 1 | - | Note |
| ApartmentRow | 1731 | 1% | `Shaoyu@DESKTOP-43MDCV6` 18, `Luiz@LAPTOP-LKBBB5D4` 2, `Shaoyu@MSI` 2, `ssu@MSI.cntv.usc.edu` 1 | - | Note |
| DestructionBuilding | 1269 | 1% | `Shaoyu@DESKTOP-43MDCV6` 9, `quentin.marmier@YUL-WD-L0419.epicgames` 4, `Luiz@LAPTOP-LKBBB5D4` 3 | - | Note |
| VictorianHouses | 1422 | 1% | `Shaoyu@DESKTOP-43MDCV6` 12, `Shaoyu@MSI` 2, `ssu@MSI.cntv.usc.edu` 1 | - | Note |
| PipesAndEnds | 214 | 1% | `Luiz@LAPTOP-LKBBB5D4` 2 | - | Note |
| ModulesGothic | 3915 | 1% | `tusi@demeisen` 30 | - | Note |
| WindowGenerator | 1025 | 0% | `Shaoyu@DESKTOP-43MDCV6` 3 | - | Note |
| CityGenerator | 2143 | 0% | `Mo@Mo-PC` 4 | - | Note |
| ModulesCyberPunk | 1014 | 0% | `scott@taber` 1 | `ndickson@yemen` 2 | Note |
| UtilityPoleGenerator | 1018 | 0% | `ssu@DESKTOP-N133USE` 1 | - | Note |
| CopyByDensity | 17 | 0% | - | `ndickson@yemen` 15 | Low risk |
| DroopyWires | 156 | 0% | - | `nobody@nowhere` 3 | Low risk |
| EqualizerGraph | 26 | 0% | - | `jeff_wagner@lorient-3.local` 4 | Low risk |
| Flocking | 50 | 0% | - | `jlait@andorra.sidefx.com` 6 | Low risk |
| FlowerDesigner | 245 | 0% | - | `nobody@nowhere` 3 | Low risk |
| HangingClothGenerator | 105 | 0% | - | `nobody@nowhere.sidefx.com` 4 | Low risk |
| SingleBlockGenerator | 502 | 0% | - | `nobody@nowhere` 3 | Low risk |
| VexBrancher | 41 | 0% | - | `jlait@andorra.sidefx.com` 6 | Low risk |

105 tools have only Jordan's stamps.

- **SubdivideLots**: DialogScript `script gamedev::sop_lot_subdivision` + embedded `lotsubdivision.mp4` = derived from SideFX GameDev/Labs Lot Subdivision (Labs licence is BSD-style: keep SideFX copyright notice) (SEEN).
- **FlangeGenerator**: DialogScript `script boxx1_flange_v01`; 19/20 nodes authored `boxx1@BOXX1.vsquared.studio` (SEEN).
- **FloatingIslands**: embeds `lsystem.svg` byte-identical to Houdini `icons.zip:SOP/lsystem.svg` and a SideFX-style `bake.svg` (docname baker.svg) (SEEN).

## 5. Dependencies on non-AB HDA types

| Dependency | Tools | Status |
|---|---|---|
| SideFX Labs `labs::align_and_distribute` | ModulesCyberPunk, PlantOnsFuturistic | Redistributable by reference; buyers install Labs. Declare it. All resolve in installed Labs 22.0 (SEEN). |
| SideFX Labs `labs::calculate_occlusion` | LowPolyTrees | Redistributable by reference; buyers install Labs. Declare it. All resolve in installed Labs 22.0 (SEEN). |
| SideFX Labs `labs::calculate_occlusion::2.0` | CrystalGenerator | Redistributable by reference; buyers install Labs. Declare it. All resolve in installed Labs 22.0 (SEEN). |
| SideFX Labs `labs::color_adjustment` | CityGridGenerator, SubdivideLots | Redistributable by reference; buyers install Labs. Declare it. All resolve in installed Labs 22.0 (SEEN). |
| SideFX Labs `labs::color_gradient` | CityGridGenerator, SubdivideLots | Redistributable by reference; buyers install Labs. Declare it. All resolve in installed Labs 22.0 (SEEN). |
| SideFX Labs `labs::delete_small_parts` | CityGridGenerator, SubdivideLots | Redistributable by reference; buyers install Labs. Declare it. All resolve in installed Labs 22.0 (SEEN). |
| SideFX Labs `labs::measure_curvature::3.0` | BillboardGenerator, BridgeGenerator, CrystalGenerator, FireHydrantGenerator, HighwaySignGenerator, RockClumps, RooftopMechanicals, WaterTankGenerator | Redistributable by reference; buyers install Labs. Declare it. All resolve in installed Labs 22.0 (SEEN). |
| SideFX Labs `labs::spiral::1.1` | BarbwireGenerator | Redistributable by reference; buyers install Labs. Declare it. All resolve in installed Labs 22.0 (SEEN). |
| SideFX Labs `labs::straight_skeleton_2D` | CommercialSignGenerator (HEAD) | as above |
| qLib | none | Clear (SEEN) |
| Missing `AOD::`/`AB::` internal types | BlocksRGB, ModulesClassical, ModulesGothic, RoadTerrainGenerator, StairGenerator | **Blocker** (§1 #4) |

Also SEEN: 11 tools whose root node still records a pre-rename type (`hdaroot.init`: `AB::AwningMaker::2.0`, `AB::BalconyMaker::2.0`, `AB::Pole_Creator::1.0`, `AB::SkylightCreator_::2.0`, `AB:RockMaker::2.0` with a single colon, etc.). Cosmetic, not a missing dependency.

## 6. Sign symbol library `U:/Textures/SignsSymbols`

Classified by folder and filename only; files not opened. Jordan ruled the whole set public domain on 2026-08-14 (memory). The folder has **no licence or readme file** (SEEN).

| Folder (prefix) | PNGs | Likely source (INFERRED) | Confidence | Notes |
|---|---|---|---|---|
| Highway_Signs_US (X01) | 302 | US MUTCD (FHWA) sign art — US federal work, public domain | high | Contains `InterstateShield*`, `ExitGuideInterstate20` — see §1 #7. Plus `Thumbs.db` |
| Highway_Signs_International (X02) | 210 | Vienna-Convention / European regulatory signs | medium | The designs are government standards; who drew these files is unknown. Plus `Thumbs.db` |
| Symbol_Signs_Transportation_01/02 (X04, X05) | 165 + 91 | AIGA/US DOT symbol signs (1974), public domain | medium-high | Names match the DOT set (Beverage Service, Helicopter, Elevator, Accessible) |
| Symbol_Signs_Recreational (X03) | 270 | US recreational / NPS-style symbols (MUTCD RS series) | medium | |
| International_Icons_Electronic_Labeling (X06) | 345 | IEC 60417 / ISO 7000 device glyphs | medium | IEC/ISO sell these symbol collections; check that the shapes are free to redistribute. **Contains `CompactDiscDataStorageLogo`, `CompactDiscDigitalAudioLogo`, `VHSLogo` — remove.** |
| _Traced | 0 | drop-in for hand-made profiles | - | empty |

The `X0nAnn` code scheme across all six sets suggests one commercial or clip-art collection as the common source (INFERRED, low confidence). If Jordan knows the collection, record its licence; "the underlying designs are public domain" does not automatically cover someone else's redrawn files.

## 7. Uncommitted working-copy state (audited as-is)

`git status`: modified `BuildingLightGenerator.2.1` (2026-09-11), `StreetLightGenerator.2.2` (09-21), `CommercialSignGenerator.4.8` (09-14, **NC**), `HighwaySignGenerator.5.0` (09-21), `SignHighway.2.0` (09-21), `RoadSimpleGenerator.3.4` (08-28); untracked `WorldBuilding/AB.UtilityPolesGenerator.2.0.hda`. The `U:/` absolute paths in HighwaySignGenerator are in this working copy; I did not check whether HEAD has them.
