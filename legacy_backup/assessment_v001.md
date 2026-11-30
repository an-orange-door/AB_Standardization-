# Asset-Bash-Master-Backup — assessment (v001)

Read-only review of Google Drive folder `Asset-Bash-Master-Backup` (id `11tlDTrO34y9gDvxf9Xj6X3kCGelU5DUP`), compared with local `U:/`. 2026-11-25.
Companion files in this folder: `inventory_v001.md`, `tutorials_and_videos_v001.md`, `hip_projects_v001.md`, `drive_only_files_v001.csv`, `drive_listing_raw.json`.

## Executive summary

1. **What it is:** a July–Aug 2023 upload of the whole `U:` drive (with June 2024 tool top-ups): **58,425 files, 8,098 folders, 3.0 TB**, file dates 2011 → 2025. About 1.1 TB is case-variant duplication (`processing/` ⊂ `Processing/`, `research/` = `Research/`, `website/` ⊂ `Website/`, `finals/` ≈ `FinalAssets/`), so the real unique volume is **≈ 1.9 TB**.
2. **Most of the bulk is already local:** `Processing/` (photogrammetry, 969 GB), `FinalAssets/`, `AB-Modular-Kits/` and `fonts/` are on `U:/` file-for-file.
3. **Only on Drive: 24,690 files / 488 GB** — `TutorialProjects/` (201 GB), `TutorialEdits/` (126 GB), `VideosPromotional/` (47 GB), `UnrealProjects/` (45 GB), the HDA library snapshots `TheAssetBashTools/`, `ToolsOLd/`, `AssetBashToolsHoudini20.5/` (25 GB together), `Website/` (17 GB), part of `Git/` (4 GB), `UnityProjects/`, `Research/`, `MarketingProduction/`. None of these top folders exist on U:. Full list: `drive_only_files_v001.csv`.
4. **(a) Tutorials/courses for assetbash.com — the most valuable Drive-only material.** 11 course series with **21 finished lesson renders (126 GB, in `TutorialEdits/Footage/`)** and **147 raw Camtasia recordings (157 GB)**: Billboard Creator / Procedural Modeling (Lessons 01–04, 06, 07; no render of Lesson 05), USD/MaterialX/Solaris "Dieter Rams" (3 lessons + MaterialX intro + Alembic→Maya), World Building Houdini+Unreal terrains (2), Cyberpunk Cities (1), Houdini Basics/Simple Point Transformations, Expressions & Variables, Houdini From The Ground Up – Curves, Houdini+TouchDesigner CHOPs, Telegraph Machine (raw footage only). Each comes with its project `.hip` files, website download packages and course thumbnails, so courses can be re-published or re-cut without re-recording.
5. **(b) Sellable `.hip` projects:** 2,374 `.hip` files (1,713 of them `_bak` autosaves). The strongest candidates are the **2018–2021 photogrammetry processing projects** (33 Prague-cemetery projects, Zadar ruins, Belgrade/Dubrovnik reliefs, LA curbs/hydrants/street details, downtown buildings), which are versioned and tied to finished assets — but those are also on `U:/Processing`. Drive-only `.hip` value is the **course scenes** (e.g. `WB_Landscapes_Lesson_01_Final.hip`, `HoudiniChops_lessonOne_Final.hip`, the Dieter Rams MaterialX scenes, `AB_CyberPunkCitiesNotTutorial_v001.hip`) and the `WebsiteAnimations` scenes.
6. **(c) Older tool versions:** four Drive-only snapshots of the AB:: HDA library — `ToolsOLd/TheAssetBashTools` (712 HDAs), `TheAssetBashTools` (729 HDAs, incl. 568 `backup/` versions), `AssetBashToolsHoudini20.5` (158) and the 2023 `Git/AssetBashTools` working copy. **28 tools have versions whose file names are not in today's `U:/Git/AssetBashTools`** (e.g. CommercialSignMaker 4.8, DoorCreator 4.0, WindowCreator 3.0/3.1, HighwaySignGenerator 4.10, RoofTopSigns 4.8, CityMaker 2.0, sop_AB.RoadSimpleGenerator 2.5), plus ~1,100 historic `backup/` HDAs — a complete version history for changelogs or "classic" tool releases.
7. **Sensitive files — flagged by name only, not opened or copied:** `Website/Wordpress/wp-config.php` and its copy `website/Wordpress/wp-config.php` (WordPress config normally holds the database password and auth salts), `Website/Technical/.htaccess` and `Website/Technical/.htaccess_BU_2024.08.04`, `Git/AssetBashTools/.git/config` (may contain a remote URL with credentials). No key/`.pem`/`.env`/password-named files were found. If the WordPress install is still live, consider rotating its DB password and salts.
8. **Check IP before selling** (details in `hip_projects_v001.md` §6): the `Processing/AB_models-photogram/mitch/` scans (a person's name — confirm they are yours), Patriot Hall, the Getty Greek statue and Terracotta Warrior scans, the Big Mac scan (trademark), Dieter Rams/Braun designs, the "USC_Kevin" character pipeline, and third-party content inside the Unreal/Unity projects (Quixel Megascans, Houdini Engine plugin, Epic StarterContent).
9. **Recommended next step:** download (owner action) only the Drive-only set that matters — `TutorialEdits/Footage/` (finished lessons), the `TutorialProjects/*/03_ProjectFiles|04_project_files` scenes, `Website/ProjectFilesUpload/`, and the three HDA library snapshots — **≈ 165 GB** (finished renders 126 GB, project scenes 0.5 GB, web packages 11.7 GB, HDA snapshots 26.3 GB); add `TutorialProjects/*/02_Edit|03_edit` (≈ 136 GB of raw Camtasia material) only if courses will be re-cut. The remaining Drive-only bulk is caches, Unreal/Unity intermediates and `_bak` autosaves.
10. **Caveats:** the `assetbash.com` subfolder (`1U00J1wjct9LYRAUbfJ_sbRxJNUE5LmkW`) was excluded as instructed; a few regenerable cache folders (Unity `Library`, two RealityCapture caches, Unreal `webcache`) were only partly enumerated; video durations are unavailable through the Drive connector, so videos are sized, not timed.

## Numbers behind the summary

| Measure | Value |
|---|---|
| Files / folders / bytes | 58,425 / 8,098 / 3.0 TB |
| Modified dates | 2011-04-19 → 2026-01-07 (2019 and 2023 are the largest years) |
| Upload (Drive createdTime) | 2023-07-10 → 2026-01-07 |
| On U: at the same path | 32,614 files |
| On U: elsewhere (name+size) | 1,121 files |
| Drive-only | 24,690 files, 488.4 GB |
| Videos | 252 files, 318.8 GB; plus 147 Camtasia `.trec` recordings, 156.9 GB |
| Houdini | 2,374 `.hip` (147 GB), 2,346 `.hda/.otl` (31 GB) |
| Other DCC | 158 Substance Painter (661 GB), 39 ZBrush, 4 Unreal projects, 1 Unity project, 5 TouchDesigner, 2 Maya |

## Method

- Listing: Drive search `'<root>' in ancestors`, ordered by modifiedTime, paged 1,000 at a time in parallel date windows (plus a folders-only pass); results merged and de-duplicated into `drive_listing_raw.json` (66,523 items under the root, of which 58,425 files and 8,098 folders after resolving the tree). Nothing was edited, moved, copied, shared, downloaded or opened.
- Local comparison: read-only walk of every top-level folder on `U:/` except `AB_Standardization`; a Drive file counts as local when its relative path matches (case-insensitive, `processing→Processing`, `finals→FinalAssets`) or when a file with the same name and exact byte size exists anywhere on U:.
