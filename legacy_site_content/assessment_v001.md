# assetbash.com legacy Drive folder — assessment v001

Compiled 2026-11-25 from a read-only pass over the Google Drive folder **assetbash.com** (`1U00J1wjct9LYRAUbfJ_sbRxJNUE5LmkW`). Companion: `inventory_v001.md` (full tree, dates, sizes, links). Plain-text copies of tool pages and course/lesson docs are in `text/` (50 files).

Reading coverage: every tool page (9 individual + 9 category pages + the tools hub), every course (9), lesson (13) and free tutorial (8), the landing page, the pitch deck (2021 and 2023 slides plus the pitch-deck doc and explainer-video script), both Research docs, and 32 more (Pages, News, Medium, Topical-Authority, Keyword Research, ChatGBT, Business-Plan, Concepting, Data, AWS). Titles only for: 3D Models Kits (8 docs; one sampled, it is a stub), the 7 thin Pages stubs, 4 News stubs, the 2 ChatGBT articles, `Asset Bash FINNANCIALS` and `Emails` (deliberately not opened), and the 2019 **Assets/** archive.

---

## Executive summary

- **It is much bigger than ~220 items, but most of it is not website material.** The website writing is 136 files (Writing = 100 Google Docs). The rest is a 2019 photogrammetry/production archive under **Assets/** (≥711 folders, ≥1,235 files seen: TIFF source photos, cache files, bakes), plus about 57 GB of RAR backups.
- **Most of the writing is drafts or empty templates, not finished copy.** About 40% of the Writing docs are stubs (a heading plus empty Title/Meta/Excerpt blocks). All 4 Dieter Rams lessons, 2 of 4 Billboard lessons, 3 of 9 courses and 3 of 8 free tutorials have little or no body text.
- **The most useful copy is the owner's own technical writing:** *All About UVs*, *Is Learning 3D Modeling with Houdini Hard?*, *What Is Important to Understand When First Learning 3D in Houdini*, *How to Install the Houdini Engine Plug-In for Unreal*, *3D Modeling for Unreal Engine with Houdini* (LODs, lightmaps, packed prims, terrains), and the Rooftop Mechanicals spec list. These are written in the first person by a professor and are accurate. They are good for the new site after a Houdini-version refresh.
- **The positioning ideas still hold:** "We don't build kitbash kits, we build tools to kitbash"; category → typology → numeric parameters, inside a namespace; "built on architectural standards"; one tool feeding the next (city → block → building → props). These match the current AB thesis and the Preset/Typology work.
- **The individual tool pages are ChatGPT output and are off-brand.** Rooftop Sign and Commercial Sign still contain the full SEO prompt, including the instruction "to evade detection by AI analysis tools". Highway, Billboard and Street Sign contain the "Can you write me a website landing page…" prompt. Keep the fact bullets from these pages and drop the prose.
- **What the pitch deck says the business is.** 2023 deck: "Procedural World-Building Generators" sold as an ecosystem of typology tools, sized XL world / L city / M building / S object. It is data-driven and LLM-promptable ("AI, make me a billboard that is ten meters long…"), and aimed at VR/AR/XR, games, archviz and film. Credits: Jordan Halsey and Shaoyu Su (Ganek Immersive Studio). The site copy sells it as a **monthly subscription that unlocks every HDA, plus courses** (first two lessons free). The FAQ sets out the tiers: Indie = `.hdalc`, Commercial = `.hda`, Studio = site-wide. **No prices appear anywhere** except the 2019 business-plan forecast. That forecast is flagged below and its figures are not reproduced here.
- **Claims that need checking before reuse:** the client list "Netflix *Robot Brothers*, Mercedes, TimeLifeVR, Jack in the Box", "since 2010/2011 (CryEngine)", "Web 3 / NFT / Metaverse", Unreal Engine 4 vs 5 mix-ups, and "free Houdini licence lets you use the tools in Unreal/Unity".
- **Tool coverage matches the January launch list closely.** Legacy pages exist for 5 of the 10 current Signs tools (Billboard, Commercial, Highway, RoofTop, Street), plus Awning, Skylight, RooftopMechanicals and CreateCircuitCurves. **There is no legacy copy for SignPlate, SignLibrary, doors/windows, or the city-prop generators** (FireHydrant, TrashCan, MailBox, BusStop, ElectricBox, StreetLight, UtilityPole), which are the current top launch candidates.
- **Sensitive files:** the AWS doc `Policies`, the `Asset Bash FINNANCIALS` sheet, `Asset-Bash-Business-Plan`, the `Emails` sheet, `Asset Bash-Tutorials` (DNS nameserver list at the end) and `Asset Bash Terms of Service` (company street address) are flagged by name only. No passwords, API keys or access keys were found in the docs that were read.
- **Old tool versions:** `back_up/000_AOD_modular_kits.part01–12.rar` (2020-05-02, about 51.5 GB total) and `AOD_HDA_BackUp_08.08.23.rar` (2.7 GB, 2023-08-08; an identical copy is in both HDA_Backups/ and Assets/). They were not downloaded or opened.

---

## 1. What each area holds

| Area | Files | What it is | Value now |
|---|---|---|---|
| **Writing/Houdini Digital Assets** (+ Individual-tool-pages/Signs, Rooftop, BuildingProps, MotionGraphics) | 18 | 9 category pages (City, Building, Sign, Road, Natural, Architectural Detail, Street Prop, Rooftop Prop, Motion Graphic) and 9 tool pages (Billboard, Commercial, Highway, Rooftop, Street Sign; Skylight, Rooftop Mechanicals; Awning; Circuit Curves) | **High as a list of facts and a site structure, low as prose.** The category structure maps onto today's library. |
| **Writing/Pages** (+ Legal-Pages) | 17 | Homepage, About, Products, Tutorials hub, HDA hub, "The Ultimate…", "Unlock the Power…", Courses hub, "Asset Bash The 3D Modeling Procedural Tools for World Building", FAQ, ToS; 7 one-line stubs (Support, News, 3D Model Kits, Learn…) | Medium. Good facts are buried in marketing language. The toolbox breakdown in *Asset Bash The 3D Modeling Procedural Tools…* is the best single list of capabilities. |
| **Writing/Courses** | 9 | Course landing blurbs: Houdini From The Ground Up, Procedural Modeling With Houdini, Billboard Generator, Open World (heightfields → UE), Cyberpunk World, Dieter Rams/Solaris, plus 3 empty ones (Motion Graphics, USD/MaterialX/Solaris, CHOPs for music) | High as **course outlines**. Lesson-level detail survives for Billboard (L1, L3), Landscapes (L1–L2), Dieter Rams (L1–L2), Cyberpunk (L1), Ground Up (L1–L2). |
| **Writing/Lessons** | 13 | Per-lesson SEO pages for the same courses | Medium. About half have a real paragraph; the rest are headings only. |
| **Writing/Free Tutorials** | 8 | Point Transformations (point morph + Cd), Landscapes for UE/Unity, Alembic → Maya, MaterialX in Solaris; 4 title-only docs | Medium. Point-morph, Alembic and MaterialX are reusable. |
| **Writing/Landing Pages** | 1 | "Master the Art of Procedurally Creating 3D Models with Houdini" | Low. It repeats the course page in heavier SEO style. |
| **Writing/Asset-Bash-News** | 13 | Articles. 8 have substance: UVs, Is Houdini Hard, First Learning 3D, HE plug-in install, Unity HDAs, Sign Generators release, Beginning Game Designer, Metaverse | **Highest-value prose** (first 4 of these). Metaverse is mostly ChatGPT filler about Horizon Worlds and Microsoft Mesh. |
| **Writing/Guest Articles/Medium** | 2 | Medium versions of "Is Houdini Hard" and "Getting Started with 3D Geometry" | Low. ChatGPT-styled rewrites of the News originals ("grab your creativity hats"). |
| **Writing/Topical-Authority** | 2 | "3D Modeling for Unreal Engine with Houdini" (LODs, lightmaps UV1, packed prims, heightfield terrains) + an Untitled stub | High. Owner's own technical text. |
| **Writing/Keyword Research** | 3 | Keyword list, CTA lines, "Bullet Points" (facts + ChatGPT expansion) | Low. The fact bullets are useful; the keywords are 2023 SEO. |
| **Writing/ChatGBT** | 3 | The SEO/"evade AI detection" prompt + 2 generated "Mastering…" guides | **Do not reuse.** |
| **Writing/3D Models Kits** | 8 | Stubs: Gothic, Street Props, Urban Props, Signage, Rooftop, Cyber Punk Alley, Architectural, Alley Way "3D Models and Modules" | Shows a planned kit line that was never written. |
| **PitchDevelopment** | 4 | 2021 deck (2 slides), 2023 deck (about 9 slides, unfinished: "GOING TO FINISH THIS GRAPHIC… IN THE MORNING"), pitch-deck doc, explainer-video outline + ChatGPT script | High for positioning (section 4). |
| **Research** | 2 | Buyer Persona (age 16–40, worldwide English, students to mid-level); outreach list (Lester Banks, 80.lv, Kotaku, CG Channel, Reddit subs, Domestika affiliates, Medium) | Medium. The persona and outreach list are still a reasonable start. |
| **Business-Plan** | 4 | 2019 business plan, 2018 "General Thoughts", FINNANCIALS sheet, **Asset Bash List of Tools** (2023-08-17, the most complete tool taxonomy) | List of Tools = **high**. The plan is history (and sensitive, see section 7). |
| **Data** | 3 | URL list of the live 2023 course/tutorial slugs, `Asset-Bash-Data` sheet (2019), `Emails` sheet | The URL list is useful for **301 redirects**. |
| **Concepting** | 4 | 2018 concept lists (urban level kits, architecture, street, electrical, salvage; desert and Spanish-mission scan trips; HDRI packs) + a 15 MB PDF of boards | Historical. It confirms the urban hard-surface focus from the start. |
| **AWS** | 1 | `Policies` (S3/CloudFront bucket-policy JSON) | Sensitive infrastructure detail. Do not publish. |
| **Assets** | 5 loose + bulk archive | Photogrammetry asset lists (`AB-Photogrammetry-Asset-List`, `AOD-Pano-Asset-List`, `AOD-Modeled-Asset-List`), HDA backup RAR, plus the 2019 scan/bake archive | The scan library could become a future "photogrammetry kits" line. Licensing and quality would need review first. |
| **HDA_Backups / back_up** | 13 | RAR archives (see section 6) | Version history only. |

---

## 2. Reusable for the new assetbash.com

### 2a. Tool page copy → current tool names (`release_audit_2026-11/readiness.md`)

| Legacy page (text/ copy) | Current tool(s) | Readiness (Part B) | What to reuse |
|---|---|---|---|
| Billboard Generator | `BillboardGenerator` 2.1 | Needs polish (help, Labs dep) | Excerpt ("single or double billboards… any size… customize the structure and add detail") + the 8 fact bullets. Drop the prose. |
| Highway Sign Generator | `HighwaySignGenerator` 5.0 (+ `SignHighway` 2.0) | Launch rank 4 | The fact bullets only. The page was written before the 8/14 SignLibrary rebuild, so add the SignLibrary-driven faces. |
| Street Sign Generator | `StreetSignGenerator` 3.0 | Launch rank 3 | Feature headings (resolution control, detail toggles, Stop/Wrong Way/Parking/Speed). Needs rewriting for the SignLibrary version. |
| Rooftop Sign Generator | `RoofTopSignGenerator` 4.8 | Needs polish | Fact bullets. Strip the embedded SEO prompt. The sign-generators news piece adds a useful line: "customize the size, structure, and metal extrusion style". |
| Commercial Sign Generator | `CommercialSignGenerator` 4.8 | **Not ready** (NC working copy), avoid for January | Hold. When it ships, reuse "storefront, free-standing, and pole-mounted… neon, bolts, or lights" (from the news piece). |
| *(none)* | `SignPlate`, `SignLibrary`, `GraphicSigns`, `PoleGenerator` | Launch rank 1–2 | **No legacy copy. Write new.** |
| Procedural 3D Rooftop Mechanicals Generator | `RooftopMechanicals` 3.0 | Next tier | **Best tool page.** Real spec list (bevel/bolt toggles, pipe resolution, colour-ramp randomness, pipe-size range). |
| Skylight Generator | `SkylightGenerator` 2.0 | Avoid for January (broken opdef) | The doc is a header stub. Use the one-liner on the Rooftop Prop category page instead. |
| Awning Generator | `AwningGenerator` 2.0 | Next tier | Header stub only. |
| Circuit Curves Generator | `CreateCircuitCurves` 2.0 | Needs polish | The doc body is a pasted Awning stub with no content. Use the Motion Graphic category page ("circuit board style curves… input from a curve or pre-defined shapes"). |
| Motion Graphic category page | `CreateCircuitCurves`, `SpaceFillingCircuit` 1.0, `HudMaker` 2.0 | Needs polish | One line each: Circuit Curves, Space-Filling Curves ("point cloud → straight lines with angle changes"), Hud Maker ("heads-up display animated graphics"). |
| City Generators category + List of Tools | `CityGridGenerator` (Create Blocks), `BlocksRGB` (Blocks From Maps: "two maps… one defines the city grid, the other the neighborhood's category"), `SingleBlockGenerator` (Block Single), `CityGenerator` (City Maker) | Needs polish / BlocksRGB not ready | Good short functional descriptions. |
| Building Generators category | `DowntownBuilding`, `SkyscraperGenerator`, `ResortGenerator`, `RetailBuildings` ("Commercial"), `IndustrialBuildings`, `ApartmentRow` | Needs polish | One-line style descriptions. |
| Road Generators category | `RoadSimpleGenerator` ("instantly add utility poles with wires… guard rails… everything instanced… UV mapped"), `RoadTerrainGenerator` (heightfield + curve inputs) | Needs polish / not ready | Reuse the Simple Road lines. |
| Rooftop Prop category | `SkylightGenerator`, `StairwayTops` ("where the stairways join the roof"), `WaterTankGenerator` | Next tier | StairwayTops line. |
| Architectural Detail / Street Prop / Natural categories | `AwningGenerator`, `BalconyGenerator`, `BuildingLightGenerator`, `DoorGenerator`, `WindowGenerator`; street props; natural | — | Headings only, no copy. Doors/windows and street props need **new** pages. |
| "Asset Bash The 3D Modeling Procedural Tools for World Building" (Pages) | library-wide | — | **Library-wide capability bullets:** multiple resolutions; UV styles (UDIM, 0–1, lightmap UVs); native materials (MaterialX / Unreal / Unity); material IDs for Substance/Mari; building generators feed the rooftop prop generator. Check each bullet against the current MaterialStyle contract (`Principled|Unreal|USD`) before publishing. |

### 2b. Course and lesson outlines (owner's own, all in `text/`)

- **Master 3D Procedural Modeling: Billboard Generator** (the most complete course). It teaches polygons vs NURBS, procedural UVs and UDIM layouts, HDAs for UE/Unity, expressions and global variables, and the Add SOP for profiles. L1: poly vs NURBS build, Carve SOP, instancing, Solaris. L3: Carve + For-Loop bolts, Bound SOP platform, randomisation. L2 and L4 have no body.
- **Open World Building / Houdini Landscapes for UE or Unity.** L1: HF noise, masks by feature, HF flow, write terrain to disk and wrap it as an HDA. L2: UE project setup (Sun & Sky, height fog, PPV, exposure), landscape material master + instance from Houdini layers, foliage.
- **3D Procedural Modeling & Rendering in Solaris, inspired by Dieter Rams.** A good teaching hook: "Nothing that is not needed. Our Houdini networks should be simple, clean, and easy to read." L1: import to Solaris, name-attribute partitioning, MaterialX Standard Surface, area lights, camera/DoF. L2: brushed metal via MaterialX noise × position, rough transmission, textures.
- **Houdini From The Ground Up.** L1: interface, channel refs, groups, PolyExtrude. L2: curves (Bezier/Poly/NURBS), resample, procedural bevel via groups + PolyBevel.
- **Building a Cyberpunk World (Houdini + UE).** Modular architecture. L1: attributes, For-Each Point/Primitive, expression randomisation, Geometry Spreadsheet.
- **Procedural Modeling With Houdini.** Packed prims, randomised attributes, loops, USD-ready HDAs.
- **Free tutorials:** Simple 3D Point Transformations (scatter, point morph, Cd blend, Solaris render); Alembic export to Maya (name attribute + packing); MaterialX in Solaris (Standard Surface, the 4 MaterialX 3D noises, ramp + displacement).
- **Courses that exist only as empty titles:** Houdini and Motion Graphics; Exploring USD, MaterialX and Solaris; CHOPs: Visuals for Music.
- The live 2023 URL slugs are in `Data/Asset Bash URL List` (9 course URLs and 8 free-tutorial URLs). Use them for redirects.

### 2c. Articles worth keeping (refresh versions and screenshots)

- *All About UVs: How to Master UV Mapping in Houdini.* Covers UV Unwrap vs Maya automatic mapping, procedural UVs at the end of the network, UV Texture vs UV Project ("hit a button every time. Forget it."), UV Flatten, point vs vertex UVs, and UDIM tiles. Note a factual slip to fix: "The first UV Channel will be uv2…".
- *Is Learning 3D Modeling with Houdini Hard?* A strong first-person piece: Maya vs Blender vs new users, "Houdini is a quality-of-life tool", the 1,000-FBX export example.
- *What Is Important to Understand When First Learning 3D in Houdini.* Points, prims, vertices, float vs vector, point vs vertex normals. Unfinished at the end.
- *How to Install the Houdini Engine Plug-In for Unreal.* Engine-wide vs per-project install, runtime HDAs, `HOUDINI_OTLSCAN_PATH`. The paths are 19.5/UE 5.0 and need updating.
- *3D Modeling for Unreal Engine with Houdini* (Topical-Authority). LODs, lightmap UV1, packed primitives, heightfield terrains.
- *Access Houdini Digital Assets that Work with Unity.* Fine as a short platform page. Check the free-licence claim.
- *Procedural Modeling in Houdini for the Beginning Game Designer.* A course round-up. Its links are the 2023 slugs.

---

## 3. Outdated or off-brand (do not carry forward as is)

- **ChatGPT SEO filler.** `ChatGBT/ChatGBT Prompt` asks for "1200-word… SEO-optimized, Human-Written" text and says "to evade detection by AI analysis tools… bypasses AI detection software". The same prompt is pasted into the Rooftop and Commercial sign pages. Strip it out wherever it appears. Similar style shows up in the "Mastering…" guides, the Medium rewrites, the Metaverse article (Horizon Worlds, Microsoft Mesh, Meta Interaction SDK), the second half of *Exploring MaterialX*, Products, HDA hub, "The Ultimate…", "Unlock the Power…", the Bullet Points expansion and the explainer-video "CHAT GBT SCRIPT".
- **Era language.** Web 3 / NFT / Metaverse / "AIGC… N-dimensional Hypergraphs (HyperGCN…)" (2023 deck); "Unreal Engine 4… UI4" inside a UE5 heading; Houdini 19.5 and UE 5.0 paths; TouchDesigner courses that were promised but never made.
- **Overclaims to verify or remove.** "Developed by university professors and researchers" (the site presents Ganek/USC staff as the company); client names (Netflix *Robot Brothers*, Mercedes, TimeLifeVR, Jack in the Box); "since 2010 / 2011 / 2019", which the docs give inconsistently; "works with Maya, 3DS Max, Cinema 4D" (true only via Houdini Engine plug-ins and licence tiers); "all parameters accept numeric input"; "infinite variety".
- **Business-model drift.** The 2019 plan is a model/texture marketplace with points-based memberships, high-res Alembic/UDIM film assets and photogrammetry. The 2023 site is HDA subscription plus courses. The new plan (assetbash.com + Patreon) differs again. Treat both older models as history.
- **Placeholder and broken copy.** Circuit Curves page = Awning stub. The Dieter Rams free-tutorial L2 body describes heightfields. The Lesson metas all say "Lesson Four". The *Open World* course "Title" field says "Rendering in Houdini Solaris". The FAQ says "Ass Bash was created…" (typo). The 2019 business plan has template text about the **nutritional-supplement market** (GNC, Rexall).
- **ToS.** It is a generic Shopify-style template naming "The AOD Group, LLC" and "An Orange Door, LLC" inconsistently, and its governing-law clause names a street address instead of a jurisdiction. It needs proper legal drafting, not reuse.

---

## 4. What the pitch deck says the business is

- **Product:** "Procedural World-Building Generators: 3D Tools as a Set of Typologies." The 2021 deck tagline: "We don't build kitbash kits we build tools to kitbash." Tools are organised by scale: **XL** world generators, **L** city generators (OpenStreetMap, RGB maps, algorithmic grids), **M** building generators (Downtown, Skyscrapers, Resorts, Commercial, Industrial), **S** object generators (signs, skylights, mechanicals, street and architectural details). "City grids create blocks, blocks create buildings, buildings create objects."
- **Differentiators:** built on "accepted international architectural standards"; category → typology → numeric parameters, inside a namespace; data-driven and LLM-promptable; 100% procedural with user-set resolution and detail toggles; USD / glTF / MaterialX; named packed primitives exported as USD, UE static instanced meshes, Alembic or FBX; UDIM or single-UV with lightmaps.
- **Audience:** VR/AR/XR, real-time games, architectural visualisation, film CGI. The Buyer Persona narrows this to students up to mid-level professionals, aged 16–40, English-speaking worldwide, interested in Houdini/UE/Unity/VR/Web3. The explainer script targets a "general audience" first and then a technical tier.
- **Team (as credited in the deck):** Jordan Halsey (USC SCA Professor of Practice; Director, Ganek Immersive Studio) and Shaoyu Su (Technical Director, Ganek). The 2019 plan named a different co-owner. See section 7.
- **Offer and pricing:** the deck has **no pricing slide**. The site copy offers one **monthly subscription** giving "unlimited access" to all HDAs, project files, photogrammetry models, Unreal examples and materials, and tutorials, with the first two lessons of every course free. The FAQ tiers are **Indie** (`.hdalc`, Limited Commercial), **Commercial** (`.hda`) and **Studio** (Commercial + site-wide). The homepage drafts a free "Basic" tier (first two lessons, free tutorials with `.hipnc` files, free models). The 2019 business plan had three points-based membership levels plus pack and single-model sales. No dollar prices are given in any 2023 doc.
- **Explainer video plan** (Aug 2023): City → Blocks → Buildings mind-map animation, a typology explainer, team intro, a technical breakdown (resolution, namespace, packed prims), and an all-AB Unreal render to end. It is still a usable brief for a launch trailer.

---

## 5. Taxonomy and structure worth keeping

`Business-Plan/Asset Bash List of Tools` (2023-08-17, copied to `text/`) and the category pages give a site information architecture that still fits: **City generators & helpers → Buildings → Building props → Rooftop props → Street props → Signs → Roads → Natural → Motion graphics**. The Rooftop Mechanicals page shows the shape of a good tool page: a one-line purpose, "Technical Specifications" bullets, then UV/material notes.

---

## 6. Older tool versions (names and dates only; not downloaded)

| File | Folder | Date | Size |
|---|---|---|---|
| `000_AOD_modular_kits.part01.rar` … `part11.rar` | back_up/ | 2020-05-02 | 4.0 GB each |
| `000_AOD_modular_kits.part12.rar` | back_up/ | 2020-05-02 | 4.0 GB (4,255,048,504 B) |
| `AOD_HDA_BackUp_08.08.23.rar` | HDA_Backups/ | 2023-08-08 (uploaded 2023-08-18) | 2.7 GB (2,871,723,181 B) |
| `AOD_HDA_BackUp_08.08.23.rar` (duplicate) | Assets/ | 2023-08-08 (uploaded 2023-08-08) | same size |

The 12-part set is about 51.5 GB of 2020 "AOD modular kits" (pre-AB-namespace AOD:: era). The 2023 RAR is probably the AOD::/AB:: HDA library snapshot taken just before the August 2023 site push. It could be useful for provenance questions (e.g. the "missing types" `AOD::connect_and_partition`, `AOD::MOD::UtilityPoleKaker`, `AOD::fancy_curves` in readiness.md). Opening it needs a download, which this pass did not do.

---

## 7. Sensitive files (flagged by name only; nothing copied)

| File | Folder | Why |
|---|---|---|
| `Policies` | AWS/ | S3 bucket-policy JSON for the streaming bucket, including a CloudFront origin-access identity and bucket name. No access keys or secrets, but it is infrastructure detail. Keep private. |
| `Asset Bash FINNANCIALS` | Business-Plan/ | Financial spreadsheet. Not opened. |
| `Asset-Bash-Business-Plan` | Business-Plan/ | Ownership, investor-return terms, break-even and revenue forecasts, a named former co-owner. Keep private. Do not quote. |
| `Emails` | Data/ | Probably a contact/mailing list (personal data). Not opened. |
| `Asset Bash-Tutorials` | Writing/Pages/ | Ends with the domain's AWS Route 53 nameserver list. Not secret, but strip it before any reuse. |
| `Asset Bash Terms of Service` | Writing/Pages/Legal-Pages/ | Contains the company street address and LLC names. |
| `Asset-Bash-Data`, `Asset-Bash-Data ` (two sheets) | Data/, Assets/ | Not opened. Contents unknown. Check before sharing. |

No passwords, API keys or IAM access keys were found in any document that was read.
