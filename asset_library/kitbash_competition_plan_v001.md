# AssetBash pre-made asset library: Kitbash3D teardown and product plan (v001)

2026-11-25. Research + plan only: nobody was contacted, nothing was bought, signed up for or downloaded.
**[EST]** marks my estimates. Everything else cites a page I read on 2026-11-25 (URLs inline and in §7).
Where a vendor page and a third-party page disagree, both are shown. Kitbash3D product pages
(`/products/*`) returned HTTP 429 to automated reads, so **per-kit prices, model counts and download
sizes are not verified first-hand**. Check them in a browser before quoting any of them publicly.

---

## Executive summary

1. **Kitbash3D (KB3D) is a library business, and its pricing keeps changing.** In Sept 2025 Cargo was $995/yr Individual and $3,995/yr Business ([Digital Production](https://digitalproduction.com/2025/09/23/kitbash3d-cargo-2-0-lands-with-houdini-solaris-importer-and-350-free-assets)). Today (a Cyber Month sale) the Individual library is $36/mo or $425/yr, listed as "was $119 / $708" ([pricing](https://kitbash3d.com/pages/pricing)). Perpetual kits are priced by company size: Individual, Small Business (2–50) and Enterprise (51+). Subscription access ends on cancellation, and AI training and redistribution are banned.
2. **KB3D's specs are mid-to-high poly, tiling-texture world kits:** 5–20 M polys per kit and roughly 50–100k per structure, quads, tileable PBR at a "consistent texel density" (no number given), 2K/4K, and about 15 GB per kit ([tech specs](https://help.kitbash3d.com/en/articles/6449661-what-are-the-tech-specs-of-your-kits-polycount-pbr-materials-real-time)). They ship USD and MaterialX through Cargo 2.0, including a Solaris importer built with SideFX ([SideFX](https://www.sidefx.com/community/kitbash3d-gets-an-upgrade/)). **"No USD" is not an opening.**
3. **The complaints are real and they point at the same few things:** polycount too high for real-time, buildings that are not modular, baked or hard-coded looks, UV quality that varies by kit, the Cargo app, and churn in subscriptions and download caps ([Trustpilot, 2.0/5, 22 reviews](https://www.trustpilot.com/review/kitbash3d.com)). KB3D conceded the real-time gap by **rebuilding 12 kits** as "Gameplay Ready", with average kit size cut from 2.9 GB to 0.39 GB plus new collision, atlases and Nanite ([blog](https://kitbash3d.com/a/blog/introducing-gameplay-ready-kits-built-for-real-time-performance-in-unreal-engine)). **None of these complaints is about architectural proportion or real-world accuracy.** That is Jordan's critique, and the market has not voiced it.
4. **Where AssetBash wins:** real-world-accurate **street furniture, signage and building components**. That means MUTCD-grounded signs, real door and window dimensions, and poles, hydrants and lights at true scale. Each SKU is generated as **dozens of consistent variants** from one HDA, with an identical naming, `s@name` zone and pivot contract across the whole library, and with LODs and collision as pipeline output rather than a rebuild. **Do not compete on "worlds" or hero cities.** KB3D has a 20,000-asset head start, and one person cannot match the volume.
5. **The first kits should not be skylines.** Kit 1 = **US Street Signage** (built on SignPlate, SignLibrary, StreetSign 3.0 and Highway 5.0). Kit 2 = **US Street Furniture** (hydrants, trash cans, mailboxes, bus stops, electric boxes, streetlights, utility poles). Kit 3 = **Doors and Windows** (Door, Window, Hardware). All three are on the January readiness list (`readiness.md` ranks 1–15).
6. **Positioning:** "the props and parts layer" that sits *under* anyone's KB3D, Fab or Megascans city. It complements their buildings rather than replacing them. AB-made streets and facades still read as real at close range.
7. **Pricing [EST]:** $49–$79 per kit (Personal), ×3 for Studio (2–50 people), and an enterprise quote above that. This sits well below KB3D's perpetual-kit band and roughly in line with Synty POLYGON packs at $75–$190 ([Synty store](https://syntystore.com/)). Kits also go into the planned **$19.99/mo AssetBash All Access** tier. Keep the licence **perpetual for what was downloaded during the subscription**. That is a direct counter to KB3D's most-hated term.
8. **Pipeline:** Houdini → a **USD component per SKU** (variant set = the generated variants; payload; MaterialX + UsdPreviewSurface; `proxy`/`render` purposes) is the master. FBX, OBJ, a Blender .blend and an Unreal project are derived from it by script. Textures are **own-made or Poly Haven CC0 only**, and nothing Megascans ever enters the build (standing rule: memory `texture-licensing-polyhaven-only.md`).
9. **Effort [EST]:** about 6–9 working weeks for the export pipeline + QA tooling + Kit 1, then about 3–5 weeks for each later kit. **Texturing and QA, not modelling, set the pace.** The library currently has **0 release-ready tools** and 140 empty help cards (`readiness.md`), and MaterialStyle works in only 3 of 31 tools (memory). Fix that before promising a kit calendar.
10. **Biggest risks:** texture authoring capacity (metal and glass are absent from the CC0 set), the trademark and provenance list (AASHTO shields, the 3 logo glyphs, the PlantOns/Gothic baked sources), support load across 5 DCCs × 4 renderers, and KB3D's ability to cut prices. **Decide** whether the pre-made kits are the product, or a funnel into the HDAs and All Access.

---

## 1. Kitbash3D teardown

### 1.1 Product line (as of 2026-11-25)

| Line | What it is | Source |
|---|---|---|
| **World Kits** | Themed environment kits, e.g. Hong Kong, Every City, Storefronts, Retail Stores, Neighborhood Shops, CyberPunk, Enchanted, Medieval Market. A typical kit has "10 large, 10 medium, 10 small structures and 50–100 props and components" (third-party summary of a KB3D page, not verified first-hand). | [search summary of Retail Stores page](https://kitbash3d.com/products/retail-stores) |
| **Interiors, Vehicles** | Formerly Cargo-exclusive. Now sold individually, with vehicles sold as single assets. | [blog "More Ways to Build"](https://kitbash3d.com/a/blog/more-ways-to-build-big-updates-to-our-products-and-plans) |
| **Gameplay Ready Kits (UE5)** | 12 kits rebuilt for real time: Packed Level Instances, collision under 255 tris, Nanite-safe split of translucent parts, prop atlases. Free to previous owners of those kits. | [blog](https://kitbash3d.com/a/blog/introducing-gameplay-ready-kits-built-for-real-time-performance-in-unreal-engine), [product page](https://kitbash3d.com/pages/gameplay-ready-kits) |
| **Cargo** (app) | Desktop asset manager with one-click import into Blender, UE 5.2+, C4D, Maya, 3ds Max, Unity and Houdini/Solaris. **Cargo 2.0 (Sept 2025): all content in USD, MaterialX in Solaris.** Free "Cargo Basic" = 364 free assets, personal use only. | [Digital Production](https://digitalproduction.com/2025/09/23/kitbash3d-cargo-2-0-lands-with-houdini-solaris-importer-and-350-free-assets), [SideFX](https://www.sidefx.com/community/kitbash3d-gets-an-upgrade/) |
| **Greyscalegorilla** | Same group. Its materials, HDRIs and C4D tools are bundled into the "Everything Bundle". | [pricing](https://kitbash3d.com/pages/pricing) |
| **Envato Elements** | Some KB3D kits (City Streets, Manhattan, City Cars, Storefronts) are inside Envato's subscription. | [Digital Production, Mar 2025](https://digitalproduction.com/2025/03/20/kitbash3d-assets-now-on-envato-worlds-for-sale/) |
| Library size claim | "20,000+ textured models, 2,000+ game-ready assets, 300+ hero props and vehicles, 200+ Substance materials" | [pricing](https://kitbash3d.com/pages/pricing) |

**Credits:** none found. No current KB3D page I read mentions a credit system.

### 1.2 Pricing: a moving target

| Date / source | Offer |
|---|---|
| Sept 2025 ([Digital Production](https://digitalproduction.com/2025/09/23/kitbash3d-cargo-2-0-lands-with-houdini-solaris-importer-and-350-free-assets)) | Cargo Individual **$995/yr**; Business **$3,995/yr** |
| "Unlimited" era (blog, undated; reseller [Motion Media](https://www.motionmedia.com/kitbash3d-unlimited-small-business-annual-subscription/)) | KitBash3D Unlimited replaces Cargo Personal/Pro/Teams. Licensed by company size, with Small Business = up to 50 employees. Small Business Unlimited is **$3,995/yr** at a reseller. A search snippet also showed "$39/mo or $468/yr" (not verified). |
| **Today, 2026-11-25** ([pricing](https://kitbash3d.com/pages/pricing), Cyber Month) | Individual library **$36/mo or $425/yr** (list $119/mo, $708/yr) · Everything Bundle **$48/mo or $569/yr** (list $159/$948) · Teams **$48/seat/mo, annual only**. The FAQ on the same page says Teams starts at "$99/user/month", so the page contradicts itself. Enterprise is quote-only. |
| Perpetual kits | Tiered by headcount: Individual / Small Business (2–50) / Enterprise (51+) ([help](https://help.kitbash3d.com/en/articles/10715523-what-s-the-difference-between-purchasing-a-kit-and-a-subscription)). The blog says "more than half of our Kits now at a lower price". A third-party site gives examples of **City Bus $75, Storefronts Kit $145** ([fitgap](https://us.fitgap.com/products/008619/kitbash3d), unverified). Historically about $150–$400 per kit for individuals **[EST, from memory, verify]**. |

Takeaways: KB3D has shifted repeatedly between monthly, annual-only and monthly-again plans, and between seat-based and headcount-based licensing. Trustpilot reviewers complain about exactly this (§1.6). The deep discounting suggests price pressure. AB should not try to undercut a company that can run a 70% sale. Compete on what the assets are.

### 1.3 Licence terms ([licenses page](https://kitbash3d.com/pages/licenses), [help](https://help.kitbash3d.com/en/articles/10715523-what-s-the-difference-between-purchasing-a-kit-and-a-subscription))

- Commercial use in film, games, advertising, viz, social and client work. You may modify, retexture and combine.
- **Not allowed:** reselling, sublicensing or redistributing; **training AI/ML/generative models**; claiming ownership.
- Tiers are set by **total headcount including contractors and related entities**, not by active users. Exceeding the tier "invalidates" the licence. This has irritated buyers since 2019 ([UE forum](https://forums.unrealengine.com/t/kitbash-3d-thoughts/125433)).
- **Subscription:** no use in *new* projects after cancellation. Existing projects stay licensed. **Perpetual kit:** does not expire.
- Enterprise adds indemnity, publicity exemptions and transfer of works to clients.

### 1.4 Formats, renderers, engines

- **Delivery:** through Cargo into Blender 3.0+, UE 5.2+, C4D 2023+, Maya 2020+, 3ds Max 2021+ (Windows), Unity 2021.3+ and Houdini (Solaris importer). **USD for all content. MaterialX in Solaris** ([Digital Production](https://digitalproduction.com/2025/09/23/kitbash3d-cargo-2-0-lands-with-houdini-solaris-importer-and-350-free-assets)).
- **Renderer logos:** Arnold, Cycles, Karma, Octane, Redshift, V-Ray ([pricing](https://kitbash3d.com/pages/pricing)).
- **Textures:** PNG/JPG. Unreal gets .uasset in 2K or 4K. ARM/MADS packed maps for Unity and Unreal ([tech specs](https://help.kitbash3d.com/en/articles/6449661-what-are-the-tech-specs-of-your-kits-polycount-pbr-materials-real-time)). 4K UE kits now default to 2K through texture LOD bias 1 ([help](https://help.kitbash3d.com/en/articles/11698511-structural-updates-to-kits-for-unreal-engine)).

### 1.5 Geometry and material spec ([tech specs](https://help.kitbash3d.com/en/articles/6449661-what-are-the-tech-specs-of-your-kits-polycount-pbr-materials-real-time))

| Item | KB3D statement | Comment |
|---|---|---|
| Polycount | 5–20 M per kit; about 50–100k per structure | "Mid-to-high", explicitly not a mobile or VR budget |
| Topology | Mostly quads, a few tris, "N-gons excluded" | Their 2020 blog claims "zero ngons" and non-overlapping UVs ([blog](https://kitbash3d.com/a/blog/kitbash3d-is-making-world-building-bigger)) |
| Materials | **Tileable** PBR, texture-driven: BaseColor, Roughness, Metalness, Normal, Height (+Opacity/Emissive) | Tiling = cheap and consistent, but also the generic, repetitive look Jordan objects to |
| Texel density | "Consistent", **no number published** | AB can publish one |
| Resolution | 2K/4K | |
| UVs, LODs, scale, pivots | **Not specified** | Neither page states units, pivot convention or LODs. The Gameplay Ready rebuild relies on Nanite "instead of traditional LODs" |
| Disk | About **15 GB per kit** (Retail Stores tech requirements, via search snippet). Gameplay Ready average went from 2.9 GB to 0.39 GB of mesh memory. | |

### 1.6 What customers praise and complain about

**Praise:** time saved, a polished "AAA" look for concept art and stills, breadth of themes, and the one-click import. Pixomondo used KB3D for *Halo* environments and said newer kits are "very clean in topology" ([fxguide](https://www.fxguide.com/?p=285376), [KB3D blog](https://kitbash3d.com/a/blog/pixomondo-uses-kitbash-for-halo); vendor-adjacent). G2 has only 3 reviews: "expensive yet worth it" ([G2](https://www.g2.com/products/kitbash3d/reviews)).

**Complaints** ([Trustpilot](https://www.trustpilot.com/review/kitbash3d.com), 2.0/5 from 22 reviews, 73% one-star. The profile is unclaimed, so the sample is small and self-selected):
- **Real-time unsuitability:** "the polygon counts are way, way too high!" (Dec 2022). Buildings are not modular and textures are baked (Sep 2023). Assets were questioned for real-time use (Aug 2025). KB3D's own Gameplay Ready rebuild confirms the problem: draw calls, memory, translucency blocking Nanite, and missing collision.
- **UV quality varies:** a request on KB3D's own feature board asked for "proper UVs for improved usability across applications" (the page now returns 404; seen in search results). Assets without clean UVs are hard to retexture, which is the core of "little artist control".
- **Cargo app:** slow, missing basics, failed imports. One reviewer called it "terrible" (Apr 2024), another spent "multiple hours" on C4D troubleshooting (Jun 2026). It was Windows-only until roughly 2025.
- **Subscription churn:** monthly plans removed (Apr 2025), download caps on "unlimited" plans (Jan–Feb 2025), lost access to previously downloaded assets, and refund refusals after download.
- **Headcount licensing** is resented (UE forum, 2019).
- **Not found:** any public complaint about architectural proportion, inaccurate signage or wrong real-world scale. Jordan's critique ("weird proportions", "do not look like real architecture") is an **expert's** objection. It is a real difference, but **AB has to teach buyers to see it**, for example with side-by-side comparisons against real dimensions. It is not a pain they already feel. (Reddit itself returned nothing usable: reddit.com was not indexed and a mirror returned 403.)

### 1.7 Who buys it

Concept art and key art (the core audience: C4D, Octane and Blender artists), previs and VFX environments (Pixomondo/*Halo*), motion design (shown by the Greyscalegorilla merger), indie and AA games (hence the Gameplay Ready line), and virtual production and visualization (Unreal). **[EST]** Revenue skews toward individuals and small studios buying stills and look-dev content, where polycount barely matters. That is also why KB3D's quality problems hurt it least where it earns most.

---

## 2. Other competitors (brief)

| Competitor | Positioning | Price point | Relevance to AB |
|---|---|---|---|
| **Quixel Megascans on Fab** | Photoscanned surfaces, plants and props. Free until the end of 2024, paid since 2025, and content acquired stays usable forever ([Fab launch blog](https://www.unrealengine.com/blog/fab-content-marketplace-launches-in-october-publishing-portal-opens-today)). | Per asset or pack | Sets the realism bar for *surfaces*. **Cannot be redistributed inside AB products**. Treat it as the buyer's complement, never our ingredient. |
| **Fab (marketplace)** | Epic's marketplace. Standard licence with **Personal (≤ $100k revenue) and Professional** price tiers set by the seller. Sellers get **88%** ([Epic docs](https://dev.epicgames.com/documentation/en-us/fab/licenses-and-pricing-in-fab)). | Seller-set | **Best third-party channel for AB kits**: 88% share, real-time audience, revenue-tiered pricing built in. |
| **Big Medium Small** | Handcrafted collections: characters, vehicles, buildings and props (Chiba City, Tokyo Back Alleys, Industrial Zone…). Blender/OBJ/FBX/UE 5.5 project. | Not shown on homepage ([bigmediumsmall.com](https://bigmediumsmall.com/)) | Strong at characters and story. Not a street-furniture or signage specialist. |
| **Evermotion** | Archviz model collections (Archmodels/Archinteriors) for 3ds Max/V-Ray/Corona | Site blocked automated reads (403) | Archviz furniture and interiors. AB's street props overlap only slightly. |
| **TurboSquid / CGTrader** | Huge open marketplaces with very uneven quality | Seller royalty: TurboSquid 40% base, up to 80% exclusive ([agreement](https://www.turbosquid.com/help/en/articles/9937319-publishing-agreement)); CGTrader **55–80%** by sales level from 15 Sep 2026 ([forum](https://www.cgtrader.com/forum/general-discussions/payout-rate-update-effective-september-15-2026)) | Secondary channels for single SKUs. The poor share makes them discovery venues, not the main business. |
| **Poly Haven** | CC0 models, textures and HDRIs. 15 model categories, including Architecture and Industrial & Infrastructure ([models](https://polyhaven.com/models)) | Free | Our **texture source**. The free props raise the floor, so AB must beat "free" on accuracy and variety. |
| **Synty (POLYGON)** | Stylised low-poly game packs, Unity and Unreal | **$75–$190 per pack** on sale, one bundle at $499.99 ([store](https://syntystore.com/)) | Different look, but **proves the $75–$190 price band** for a themed game kit. |
| **City generators** | **CityEngine**: subscription only since June 2025 through ArcGIS Professional at about **$2,200/yr**, or Professional Plus at about $4,200/yr ([Digital Production](https://digitalproduction.com/2025/07/01/cityengine-2025-0-street-designer-arrives-perpetual-licensing-leaves/)). Houdini city tools (SideFX Labs + city HDAs on Gumroad/Orbolt) **[EST: $20–$300]**. | | Generators sell *layout*, not finished props. AB's kits can feed their placement systems: CityEngine and Houdini scatter AB props by `s@name`. |
| **KitBash-alikes** on Superhive/Blender Market, CGTrader, ArtStation | One-person city kits. Example: Future City = 44 models, 7 × 4K materials, 762k polys, .blend/.obj/.fbx ([Superhive](https://blendermarket.com/products/future-city---futuristic-skyscrapers-buildings--assets-blender-3d-kitbash)) | **[EST] $20–$100** | The real peer group for a one-person studio. Most lack published specs. **A published spec sheet is a differentiator in itself.** |

---

## 3. Where AssetBash can win, and what is hard

### 3.1 Advantages that hold up

1. **Real-world accuracy you can verify.** Signs follow MUTCD sign codes, sizes and colours (FHWA MUTCD and Standard Highway Signs are US federal publications, generally treated as public domain; **confirm before relying on it**). Hydrants, mailboxes, poles and lights are built to true dimensions, and doors and windows to real rough-opening sizes. Every product page can carry a **"dimensioned against" note**. KB3D publishes no scale or units statement (§1.5).
2. **Variants at no extra modelling cost.** One HDA turns out dozens of distinct, mutually consistent SKUs, such as 40 sign faces × 3 plate sizes × 2 wear states, or 12 hydrant variants. KB3D builds each variant by hand. **AB's cost is texturing and QA, not modelling.**
3. **One contract across the library:** metres, Y-up for USD and Z-up for UE through export, a pivot at ground-contact centre, PascalCase names, and the canonical `s@name` zone vocabulary ([[ab-zone-name-standard]]). A user can re-material *every* AB asset by zone name. That answers "little artist control" directly.
4. **Generated real-time deliverables.** LODs come from the same procedural chain (reduce on a part basis, or a lower-segment re-cook of the HDA: a fewer-sided pole beats a decimated one). UCX collision comes from part bounding shapes. Lightmap UVs are part of the generation. KB3D had to rebuild 12 kits by hand to get this.
5. **USD done as a Houdini person would do it:** a component-builder layout, a variant set per SKU family, payloads, purposes, and MaterialX + UsdPreviewSurface fallback. Then **Lunaris** (USD into TouchDesigner) is a channel KB3D does not have: live events and immersive work. Parity with KB3D's USD is the baseline. The wins are variant sets and the TD path.
6. **Upsell to the tool.** Every kit buyer can see that the HDA behind it exists, which leads to All Access ($19.99/mo) and the tool store. KB3D cannot offer this.

### 3.2 What is hard for a one-person studio (honest list)

- **Volume:** KB3D claims 20,000+ assets. AB should launch with roughly 150–400 SKUs across three kits **[EST]**. Present it as *specialist depth*, never as a library-size contest.
- **Texturing is the bottleneck.** The CC0 set has strong masonry and concrete coverage but **no glass and about 2 metal sets** ([[texture-licensing-polyhaven-only]]). Street furniture is mostly painted metal, galvanised steel and plastic, so **Jordan must author the metal, paint and wear materials** in Copernicus or Substance Designer (own graphs only). MaterialStyle works in 3 of 31 tools today.
- **QA across a matrix:** 5 DCCs × 4–6 renderers × 2 engines. Without automated checks this does not scale. Restrict the supported matrix for v1 (§4.3).
- **Support:** every format promised becomes a support ticket. Charge for, or decline, the long tail (3ds Max/V-Ray, Octane, C4D-native).
- **Marketing and imagery:** KB3D sells with key art. AB needs about 10 hero renders per kit plus turntables, and that takes days per kit.
- **Readiness debt:** 0 tools are release-ready, 140 help cards are empty, and the CommercialSign 4.8 working copy came from a non-commercial session (`readiness.md`). The kits do not need help cards, but **the cooks behind them still have to be verified by actually cooking**. The audit was static only.

---

## 4. Product plan

### 4.1 First three kits

| # | Kit | Built from (readiness rank) | Contents **[EST counts]** | Why first |
|---|---|---|---|---|
| **1** | **AB US Street Signage, Vol. 1** | SignPlate (1), SignLibrary (2), StreetSignGenerator 3.0 (3), HighwaySignGenerator 5.0 (4, after the U:/ path fix), PoleGenerator | About 120 regulatory, warning and guide signs (MUTCD R/W/D series) as sign-plus-post assemblies and as **loose plates**. Street-name blade assemblies (10 pre-lettered + 1 blank template + a font licence note: Lato is OFL). 6 overhead/gantry highway sign structures. 3 post types (U-channel, square tube, round). 2 wear states (clean, weathered). **Exclude** Interstate/US route shields (AASHTO trademark question) and the 3 logo glyphs. | Jordan's top-rated tool, already rebuilt. Signage is a gap at KB3D, which has no sign kit, and the most checkably real-world category. |
| **2** | **AB US Street Furniture, Vol. 1** | FireHydrant (5), TrashCan (6), MailBox (7), BusStop (8), ElectricBox (9), StreetLight (10), UtilityPole (11) | 8–12 variants per family, about 60–80 SKUs: hydrants (3 styles × colours), litter bins, USPS-style collection boxes (**generic, no USPS marks**), bus shelters (3 sizes, with ad panels as material slots), utility cabinets, cobra-head and decorative streetlights, wood utility poles with crossarms and transformers. Plus a **"street kit" USD assembly**: a 30 m dressed sidewalk example built with SidewalkProcessor. | Finished props whose proportions are easy to show in side-by-side comparisons. They complement any KB3D city. |
| **3** | **AB Doors & Windows, Vol. 1** | DoorGenerator (12), WindowGenerator (13), Door/WindowsCreateCopies (14), DoorHardware/HardwareMaker (15) | About 40 doors (residential panel, storefront aluminium, steel service, double) and about 40 windows (double-hung, casement, storefront, industrial steel sash), each at real rough-opening sizes, with frames, sills and hardware variants. Delivered as **modular facade inserts**, with a pivot at the opening's bottom centre so they drop into anyone's wall. | Jordan says it is the cheapest framework to extend. It goes straight at "does not look like real architecture". |

Not v1: buildings and skylines (complexity is the named gap and footprints are parked), roof-top props (next tier, as Kit 4 "Rooftops"), billboards (BillboardGenerator 2.1 has a live Labs `measure_curvature` on the output path; fix it, then fold it into a later "Commercial Signage" kit with CommercialSign *after* the NC issue is resolved).

### 4.2 Export pipeline from Houdini

```
HDA (pinned version) ──► PDG/TOPs wedge over variant parms ──► per-SKU SOP cook
   └─► AB::ZoneAudit (fail on unknown s@name) ──► MaterialBinding (zone → material, by style)
   └─► LOD chain (LOD0 hero / LOD1 ~50% / LOD2 ~15% / LOD3 card or box where size warrants) [EST ratios]
   └─► UCX collision (convex parts, < 255 tris to match the UE habit) + UV1 lightmap channel
   └─► Component Builder (LOP) per family: variant set "sku", purposes render/proxy, payload
        ├─► USD master  (.usd + MaterialX + UsdPreviewSurface fallback)    ← source of truth
        ├─► FBX per SKU (LODs as _LOD0.._LOD3, UCX_ collision)            ← Unreal/Unity/Maya/C4D
        ├─► OBJ per SKU (LOD0 only)                                      ← universal fallback
        ├─► Blender .blend (built by script from USD: asset-browser marked, Principled BSDF)
        └─► Unreal project (Interchange import of FBX/USD, MI per material, Nanite on LOD0 option)
```

Renderer materials: **MaterialX (Karma)** is master. **UsdPreviewSurface** for Omniverse/TD/Lunaris. **Principled BSDF** (Cycles/Eevee) generated from the same texture set. **Unreal Material Instances** from one AB master material with packed ORM ([[substance-texture-naming]]). **Redshift/Octane**: ship the texture set + a PBR mapping table in v1 instead of native scenes **[decision, see Q4]**. All of this is scriptable (hython + Blender `--background` + UE Python). The cost is building it once.

### 4.3 Quality spec sheet (publish this on every product page)

| Item | AB spec v1 **[proposed]** |
|---|---|
| Units / scale | Metres, real-world. USD `metersPerUnit = 1`, `upAxis = Y`. FBX exported in cm for UE with scale 1.0 on import (verified per release). |
| Pivot | Ground-contact centre. Signs: post base. Doors/windows: bottom centre of rough opening, facing +Z. |
| Naming | `AB_<Kit>_<Family>_<Variant>_v###` PascalCase ([[naming-convention-pascalcase]], [[vfx-versioning-convention]]). Parts and zones use the canonical `s@name`. |
| Topology | Quads/tris, no n-gons over 4 in FBX. No lamina or degenerate faces, no unwelded seams on hard surfaces. Bevels per [[feedback-houdini-finish-chain]]. |
| Polycount tiers [EST] | Small prop (sign plate, mailbox) LOD0 ≤ 5k tris. Medium (hydrant, bin) ≤ 15k. Large (bus shelter, gantry, streetlight) ≤ 40k. LOD1 ≈ 50%, LOD2 ≈ 15%, LOD3 = card or box for anything over 3 m. |
| UVs | UV0: non-overlapping where unique textures are used. Tiling channels are allowed for trim and paint. **UV1 = lightmap**, non-overlapping, padded. |
| Texel density | **Published number:** 1024 px/m (10.24 px/cm) for street props at LOD0; 512 px/m for large structures [EST, decide after test renders]. |
| Textures | 2K default, 4K hero option. PBR: BaseColor (sRGB), Normal (OpenGL in USD and Blender, DirectX for UE, flipped by export), ORM packed, Height optional. EXR/PNG master, JPG preview. **Shared trim sheets and atlases per kit** instead of per-asset UDIMs. UDIM only for hero items (gantry) **[decision]**. |
| Materials | Zone-driven. Every asset is re-materialable by zone name. 2 wear states minimum. |
| Collision | UCX convex hulls, < 255 tris each. Simple-and-complex in UE. |
| USD | Component layout (geo/mtl/payload), variant set per family, `proxy` purpose = LOD2, thumbnails for the Houdini Asset Catalog. Validated with `usdchecker`. |
| Licence hygiene | Every texture carries a source record (own / Poly Haven CC0 URL) in `LICENSES.json`. Zero Megascans. |

### 4.4 Licensing tiers

Simpler and friendlier than KB3D, framed against its pain points:
- **Personal / Indie:** individuals and companies under $100k gross revenue a year. This mirrors Fab's threshold, so one definition covers both channels.
- **Studio:** any organisation over $100k, unlimited seats *within one legal entity*, priced at **3× Personal** **[EST]**. Headcount is not policed.
- **Enterprise / indemnity:** quote only.
- **All Access subscription ($19.99/mo, planned):** **assets downloaded during an active subscription stay licensed perpetually** for Personal use. Studio All Access [EST $59/mo]. This open D3 question should be decided this way, because it is KB3D's most-hated term.
- All tiers: commercial use in renders, films, games and interactive work. **No redistribution as assets, no AI/ML training** (match the industry). Games must ship assets compiled/packaged, not as source.

### 4.5 Pricing [EST]

| Product | Personal | Studio |
|---|---|---|
| Kit 1 Street Signage | $59 | $179 |
| Kit 2 Street Furniture | $69 | $199 |
| Kit 3 Doors & Windows | $59 | $179 |
| 3-kit bundle | $149 | $449 |
| Kit + source HDA bundle | Kit + $40 | Kit + $120 |

Rationale: these sit below KB3D perpetual kits (examples of $75–$145 per asset/kit are third-party; verify) and within Synty's $75–$190 band. On Fab at 88%, a $59 sale nets about $52. Direct sales through a merchant of record (Paddle, Lemon Squeezy or similar) net roughly 90–95% **[EST]**.

### 4.6 Delivery through assetbash.com

Account-based downloads: storefront through a merchant of record that handles VAT/GST, files on S3 behind CloudFront signed URLs (same AWS stack as jordanhalsey.com), and a "My Library" page listing licence tier, version and changelog. **No desktop app.** Cargo is KB3D's most-complained-about piece. Give per-DCC zips plus a USD master zip, and optionally a Houdini package that registers the USD into the Asset Catalog. Mirror on **Fab** (real-time audience) and possibly **Superhive** (Blender). Skip TurboSquid and CGTrader for v1.

### 4.7 Production estimate [EST, one person, focused weeks]

| Phase | Work | Weeks |
|---|---|---|
| P0 | Pipeline: PDG wedge, ZoneAudit gate, LOD/UCX/UV1 chain, USD component export, FBX/OBJ/Blender/UE converters, QA scripts | 3–4 |
| P1 Kit 1 Signage | Cook verification of 4 tools, fixes (U:/ paths, PoleWithStand), SKU list, materials (retroreflective sheeting, galvanised steel, wear), export, QA, 10 hero renders, page | 3–4 |
| P2 Kit 2 Street Furniture | 7 tools; **metal/paint/plastic material authoring is the bulk**; variants; LOD tuning on high-node tools (FireHydrant 1,183 nodes, StreetLight 1,235) | 4–5 |
| P3 Kit 3 Doors & Windows | Default-size standardisation, glass shader strategy, hardware, inserts | 3–4 |
| Ongoing | Support, updates, marketing | ~20% of time |

So **Kit 1 ships about 6–8 weeks after start**, and all three take about **13–17 weeks** if nothing else competes. The January 2027 launch is about HDAs, tutorials and Patreon. **Realistically the pre-made kits are a Q2 2027 product.** At most, Kit 1 could appear as a January preview.

### 4.8 QA checklist (per SKU, automated unless marked manual)

- [ ] HDA version pinned, cooked from a commercial session, no hand edits on the output path (`check_procedural.py`)
- [ ] ZoneAudit: every prim has a canonical `s@name`, and no unbound zone
- [ ] Bounding box inside the expected real-world range (per-family min/max table); pivot at origin per §4.3
- [ ] No n-gons, lamina, zero-area, non-manifold or unwelded faces (Houdini Clean/Check)
- [ ] UV0 inside 0–1 where unique; UV1 non-overlapping; texel density within ±15% of target
- [ ] Triangle count inside the tier; LODs reduce monotonically; LOD screen sizes set
- [ ] UCX present, convex, < 255 tris
- [ ] Textures: every file in `LICENSES.json` with source = own or Poly Haven URL; no Megascans naming patterns; colour space tagged
- [ ] USD passes `usdchecker`; variants switch; payload loads; opens in usdview, Solaris, Blender and UE (manual smoke test per kit)
- [ ] FBX imports into UE at scale 1.0 with collision and LODs auto-detected (UE Python check)
- [ ] Blender .blend: asset browser entries present, materials render in Cycles (headless test render)
- [ ] Turntable render per family, compared by eye against reference photos (manual)
- [ ] No trademarks: no AASHTO shields, USPS eagle, brand logos or real business names
- [ ] Changelog + version bump; download zips checksummed

---

## 5. Risks and open questions for Jordan

**Risks**
1. **Texture capacity:** without own-made metal, paint, glass and retroreflective materials, Kits 2–3 look generic, which is the same failing he criticises in KB3D.
2. **Proportion is not a felt pain:** no public complaint about KB3D's architecture was found. AB has to *demonstrate* accuracy (dimension overlays, photo-matched comparisons) or it will not sell on that point.
3. **Price war:** KB3D can drop to $425/yr for 20k assets. AB must not position on price per asset.
4. **IP:** MUTCD public-domain status (verify), AASHTO shield trademark, USPS trade dress for mailboxes, brand-like fonts on signs, and the provenance of baked PlantOns/Gothic content (keep both out of kits).
5. **Support matrix creep:** each renderer or DCC promised adds permanent work.
6. **Cannibalisation:** if the HDAs are sold or included in All Access, a kit is "just the cooked output". The pricing has to make **kit = convenience, HDA = power** clear.
7. **Readiness debt:** nothing has been cooked in this audit. A cook failure in the HDAs moves every date.
8. **Platform rules:** Fab/Epic and the merchant-of-record terms on AI-training clauses and refunds need reading before listing.

**Open questions**
- Q1. Are pre-made kits **a product** or **a funnel** into All Access and the HDAs? This decides how much polish they get.
- Q2. Inside All Access ($19.99/mo), or sold separately, or both?
- Q3. Confirm the first three themes, or swap Doors & Windows for Rooftops (14 "help only" tools)?
- Q4. Supported matrix for v1: USD + FBX + OBJ + Blender + UE only, with Redshift/Octane/V-Ray as texture sets plus a mapping table?
- Q5. UDIM vs trim sheet/atlas default, and the texel density target (needs one test render pass).
- Q6. Who authors materials: own Substance Designer graphs, Copernicus, or both? Is the Substance concrete PNG provenance (audit question) settled?
- Q7. Licence: adopt the $100k revenue split (Fab-aligned) and "keep what you downloaded" for subscribers?
- Q8. Channel: assetbash.com-first with Fab mirror, or Fab-first for discovery?
- Q9. Should a KB3D-compatible import (zone → material remap) be a feature? It would make AB props drop into KB3D scenes cleanly.
- Q10. Timing: accept that the kits are Q2 2027, with only a Kit 1 preview in January?

---

## 6. Method / limits

- Read live 2026-11-25: KB3D pricing, licences, help centre, blog and tech-specs pages; Cargo 2.0 coverage; Trustpilot; UE forum; Fab, Synty, Poly Haven, Big Medium Small, CityEngine, TurboSquid and CGTrader pages.
- **Blocked:** KB3D product pages (429), Evermotion (403), Reddit (not indexed; mirror 403), KB3D Canny post (404). So **per-kit prices, model counts and file sizes are unverified**, and the Reddit sentiment is missing.
- Local inputs (read only): `ab-product-thesis-and-priorities.md`, `assetbash-launch-2027.md`, `texture-licensing-polyhaven-only.md`, `U:/AB_Standardization/release_audit_2026-11/readiness.md`, `U:/AB_Standardization/modeling_study/inventory.md` + `grammar/modeling_grammar.md`.

## 7. Sources

- KB3D pricing: https://kitbash3d.com/pages/pricing
- KB3D licences: https://kitbash3d.com/pages/licenses
- KB3D kit vs subscription: https://help.kitbash3d.com/en/articles/10715523-what-s-the-difference-between-purchasing-a-kit-and-a-subscription
- KB3D tech specs: https://help.kitbash3d.com/en/articles/6449661-what-are-the-tech-specs-of-your-kits-polycount-pbr-materials-real-time
- KB3D UE structural updates: https://help.kitbash3d.com/en/articles/11698511-structural-updates-to-kits-for-unreal-engine
- KB3D "More Ways to Build": https://kitbash3d.com/a/blog/more-ways-to-build-big-updates-to-our-products-and-plans
- KB3D Gameplay Ready: https://kitbash3d.com/a/blog/introducing-gameplay-ready-kits-built-for-real-time-performance-in-unreal-engine
- KB3D 2020 worldbuilding blog: https://kitbash3d.com/a/blog/kitbash3d-is-making-world-building-bigger
- Cargo 2.0: https://digitalproduction.com/2025/09/23/kitbash3d-cargo-2-0-lands-with-houdini-solaris-importer-and-350-free-assets · https://www.sidefx.com/community/kitbash3d-gets-an-upgrade/
- KB3D on Envato: https://digitalproduction.com/2025/03/20/kitbash3d-assets-now-on-envato-worlds-for-sale/
- Reseller Unlimited SB: https://www.motionmedia.com/kitbash3d-unlimited-small-business-annual-subscription/
- Third-party kit prices: https://us.fitgap.com/products/008619/kitbash3d
- Trustpilot: https://www.trustpilot.com/review/kitbash3d.com
- G2: https://www.g2.com/products/kitbash3d/reviews
- UE forum (licensing): https://forums.unrealengine.com/t/kitbash-3d-thoughts/125433
- Pixomondo/Halo: https://www.fxguide.com/?p=285376
- Fab licences: https://dev.epicgames.com/documentation/en-us/fab/licenses-and-pricing-in-fab
- Fab launch / 88% / Megascans: https://www.unrealengine.com/blog/fab-content-marketplace-launches-in-october-publishing-portal-opens-today
- TurboSquid agreement: https://www.turbosquid.com/help/en/articles/9937319-publishing-agreement
- CGTrader payout 2026: https://www.cgtrader.com/forum/general-discussions/payout-rate-update-effective-september-15-2026
- Synty store: https://syntystore.com/
- Poly Haven models: https://polyhaven.com/models
- Big Medium Small: https://bigmediumsmall.com/
- CityEngine licensing: https://digitalproduction.com/2025/07/01/cityengine-2025-0-street-designer-arrives-perpetual-licensing-leaves/
- Future City (Superhive): https://blendermarket.com/products/future-city---futuristic-skyscrapers-buildings--assets-blender-3d-kitbash
