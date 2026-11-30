# CodeMeter (Wibu-Systems) for Lunaris + AssetBash tools: research v001

Date: 2026-11-25. Research only: no vendor contact, no sign-ups, no SDK downloads.
Every factual claim has a URL. Anything not confirmed from a live page is marked **UNVERIFIED**.
Secondary sources (Capterra, forum posts, third-party mirrors) are labelled as such.

---

## Executive summary

1. **TouchDesigner uses CodeMeter, but only for two licence types: USB dongles (CmDongle) and Floating Cloud licences (CmCloud, builds 2020.28110 and 2021+).** Normal TD licences are Derivative's own software keys in the Key Manager, not CodeMeter. I found no announcement that all TD licensing is moving to CodeMeter. Jarrett's "will use" is **UNVERIFIED**. ([Floating Cloud](https://docs.derivative.ca/Floating_Cloud_Licenses), [Dongle](https://docs.derivative.ca/License_Dongle), [Licensing](https://derivative.ca/UserGuide/Licensing))
2. **Derivative already supports third-party CodeMeter locking of .tox content.** "Component Privacy" can lock a COMP to *your own* CodeMeter FirmCode/ProductCode on a dongle. Without the dongle the component does not cook. Setup needs TD Pro plus the CodeMeter Development Kit. End users need no Pro licence, and Derivative charges nothing extra. The docs describe **dongles only**. Whether it works with software CmActLicense or cloud licences is **UNVERIFIED**. ([Privacy](https://derivative.ca/UserGuide/Privacy))
3. **A plugin cannot assume the user has CodeMeter Runtime.** It is an optional checkbox in the Windows TD installer and a manual install on macOS. Lunaris would have to bundle or require the runtime. ([Installing CodeMeter](https://derivative.ca/UserGuide/Installing_Codemeter))
4. **CodeMeter pricing is quote-only.** Wibu publishes no prices. Registered companies get one SDK free, and the Protection Suite (AxProtector and the other protection tools) has needed a paid licence since v11.10. The only figure I found is "from €300", from a third-party listing. ([Order form](https://www.wibu.com/order-form-for-codemeter-software-development-kit.html), [Downloads](https://www.wibu.com/us/support/developer/downloads-developer-software.html), [Capterra](https://www.capterra.com/p/139011/CodeMeter/pricing/))
5. **I found no License Central shop connector for Shopify, WooCommerce, FastSpring or Paddle.** The named connectors are Digital River, Cleverbridge, Avangate, Magento and ERP systems (SAP and others). Anything else means writing your own glue code against the License Central API. ([License Central](https://www.wibu.com/products/codemeter-license-central.html))
6. **Lunaris C++ DLLs are the right target for CodeMeter.** The best checkpoint is a CodeMeter Core API check inside `LunarisCore.dll`, which every OP depends on. AxProtector can also encrypt DLLs on Windows, macOS and Linux. Whether an AxProtector-wrapped DLL behaves inside `TouchDesigner.exe` is **UNVERIFIED** and must be tested. ([AxProtector](https://www.wibu.com/products/protection-suite/axprotector.html), [Core API](https://www.wibu.com/products/codemeter/core-api.html))
7. **Python and GLSL are hard to protect.** AxProtector Python says it supports "all versions of Python 3.x" on Windows, Linux and macOS x86_64. No macOS ARM build is listed, and support for interpreters embedded in other programs (TD, hython) is **UNVERIFIED**. For TD Python, GLSL and networks, TD's own Privacy feature is the realistic option. ([AxProtector Python](https://www.wibu.com/products/protection-suite/axprotector-python.html))
8. **HDAs cannot really be DRM'd.** `hotl -X` decompresses any normal .hda. SideFX's "black box" asset compiles the contents so they "cannot be unlocked or edited", which is the strongest built-in option, but it is not a licence system. The HOM API exposes an undocumented `hou.hdaLicenseType` (Execute/Read/Full), with no documented way for vendors to issue licences. A CodeMeter check in an HDK SOP only protects that SOP's own maths. ([hotl](https://www.sidefx.com/docs/houdini/ref/utils/hotl.html), [menus](https://www.sidefx.com/docs/houdini/ref/menus.html), [HDADefinition](https://www.sidefx.com/docs/houdini/hom/hou/HDADefinition.html), [hdaLicenseType](https://www.sidefx.com/docs/houdini/hom/hou/hdaLicenseType.html))
9. **Comparable vendors mostly use subscriptions plus their own lightweight licensing, or plain gating.** MOPs+ sells "node-locked" .hda/.hdalc builds at $220/$100 per year, with its mechanism not disclosed. Axiom runs its own floating licence server. StreamDiffusionTD is a Patreon-gated .tox. Cheaper licensing services exist: Keygen (free tier up to 100 active users), LicenseSpring (free tier up to 100 active licences), Cryptlex (from $100/month) and Gumroad's built-in licence keys.
10. **Recommendation:** launch on 12 Jan with an EULA, Patreon/Gumroad delivery, separate .hda and .hdalc builds, and optional black-boxing for the HDAs. Add a licence check in `LunarisCore.dll` behind a small interface so the backend can be swapped: start with Keygen, LicenseSpring or Gumroad keys, and move to CodeMeter later only if Wibu's quote and the USC lab-machine tests come back acceptable. Biggest risks: unknown Wibu cost, installing a runtime service on locked-down USC lab machines, macOS ARM, and Wibu onboarding time before 12 Jan.

---

## A. Does Derivative / TouchDesigner use CodeMeter?

### What is confirmed
- **Floating Cloud licences use CodeMeter CmCloud.** The docs say: "TouchDesigner offers floating licenses using Wibu/CodeMeter's CmCloud licensing technology", available "for build 2020.28110 or any builds from 2021+". Derivative sends a `.wbc` credential file, which "does not contain any licenses itself". TD renews its licence every 9 minutes, a licence held by a crashed machine is freed after 20 minutes, and the service uses port 22350. CodeMeter Runtime 7.60+ is required. https://docs.derivative.ca/Floating_Cloud_Licenses
- **USB dongles are CodeMeter dongles.** "To use USB License Dongles or Floating Cloud licenses, Codemeter Runtime software is required". Dongle serials must start with 2- or 3-. Existing CodeMeter dongles "such as one that comes with Notch or Disguise" can hold a TD licence after buying a "CodeMeter Setup Fee". https://docs.derivative.ca/License_Dongle
- **Standard licences are Derivative's own software keys.** The main Licensing page describes keys created from your Derivative account and managed in the Key Manager ("A single license can only be used on one computer at a time"), with no mention of CodeMeter. https://derivative.ca/UserGuide/Licensing , https://derivative.ca/UserGuide/Key_Manager_Dialog
- **Installer.** On Windows the TD installer has an "Install Runtime for Dongle Licensing" option. On macOS you install "CodeMeter Control Center" from Wibu yourself. https://derivative.ca/UserGuide/Installing_Codemeter
- **Prices** (list, USD): Non-Commercial free (1280x1280 limit), Educational $300, Commercial $600, Pro $2,200. Floating Cloud costs $450, $900 and $3,300 respectively. https://derivative.ca/UserGuide/Licensing

### Not found / UNVERIFIED
- Any announcement that all TD licensing (software keys) is moving to CodeMeter. A search of the release notes and the 2025 official-release posts turned up nothing. **UNVERIFIED.** It could be private information Jarrett has. Ask licensing@derivative.ca.

### What this means for a third-party TD plugin vendor
- **Sharing the runtime:** CodeMeter Runtime is one system service, and one container can hold several vendors' licences. Derivative's docs show this: a Notch or disguise dongle can also carry a TD licence (https://docs.derivative.ca/License_Dongle), and a TD-Privacy dongle "can hold several FirmCodes and ProductCodes", so component licensing can share a dongle with a TD Commercial or Pro licence (https://derivative.ca/UserGuide/Privacy). So a Lunaris licence *could* sit next to a TD licence on the same dongle or runtime.
- **You cannot rely on it being installed.** Most TD users have software-key licences, and the runtime is optional on Windows and manual on macOS (Installing_Codemeter page above). Lunaris must ship the CodeMeter Runtime installer, or require it. Wibu describes the runtime as "an out-of-the-box package that you deliver along with your software", with a stand-alone installer and a merge module. https://www.wibu.com/products/codemeter/runtime.html. Redistribution terms are not stated on that page (**UNVERIFIED**, but presumably part of the SDK licence).
- **Derivative's third-party licensing route is Component Privacy with a CodeMeter dongle:**
  - It needs "a Firm Security Box (FSB) dongle and FirmCode" from Wibu. Your FirmCode is your vendor identity, ProductCodes identify each product or feature, and "All dongle setup is handled by the CodeMeter License Editor" (part of the CodeMeter Development Kit).
  - A Developer dongle (FirmCode + ProductCode + FeatureMap = 1) can open and edit the component. A Licence dongle (FirmCode + ProductCode) lets it run while "it still blocks access to the contents". "If the dongle is not present, the component will not cook."
  - Setting privacy "requires a Pro license". End users do not need Pro. Dongle-locked components "will work on all license types of TouchDesigner and TouchPlayer when the appropriate dongle is present". Derivative charges "no additional fees".
  - Caveats: a private COMP does not change the user's TD licensing tier. Components the user loads *into* a protected COMP "have full access to the hosting protected component's architecture and contents". Embedded media is not covered, so use the Virtual File System for that.
  - Source: https://derivative.ca/UserGuide/Privacy
  - **UNVERIFIED:** whether Privacy accepts a software CmActLicense or a CmCloudContainer instead of a physical dongle. The page only says "dongle". This matters a lot: physical dongles are a hard sell for a $-tier indie tool. Ask Derivative and Wibu.
- **Password Privacy:** the contents are hidden and the COMP "will run normally". Users can't view the networks, but there is no licensing behind it. https://derivative.ca/UserGuide/Privacy
- **No other "TD plugin licensing programme" was found.** The Custom Operators page covers loading only (`.dll` on Windows, `.plugin` folder on macOS, a `Plugins` folder next to the .toe). It says nothing about licensing or selling. https://docs.derivative.ca/Custom_Operators

---

## B. CodeMeter product pieces and costs

| Piece | What it is (per Wibu) | Notes for Jordan |
|---|---|---|
| **CodeMeter Runtime** | Client and licence-server service for Windows, Linux and macOS. "When running on a license server in a LAN or WAN, it also makes licenses ... available" to network clients. https://www.wibu.com/products/codemeter/runtime.html | The download page lists macOS ≥13/≥14 builds, 9.10a dated 2026-10-07, and 8.41a "free of charge". Apple Silicon is not named explicitly. https://www.wibu.com/support/user/user-software.html. Whether it needs admin rights to install is **UNVERIFIED** (it is a system service, so admin is very likely: a USC lab concern). |
| **CmActLicense** | "Signed, encrypted license file", bound by SmartBind (a hardware fingerprint of disk, motherboard, NIC and CPU; Tight/Medium/Loose tolerance). Activation is "online or via file sharing", so offline file exchange works. VM options exist. https://www.wibu.com/products/codemeter/cmactlicense.html | The natural fit for indie software sales. AxProtector Python lists "CmActLicenses with Universal Firm Code", which implies a Universal Firm Code is needed (cost **UNVERIFIED**). https://www.wibu.com/products/protection-suite/axprotector-python.html |
| **CmDongle** | USB hardware container. | The only container type Derivative documents for TD Privacy. |
| **CmCloudContainer** | Licences held on Wibu's cloud servers and accessed with a credential file. Needs "an Internet connection and a set of credentials". Supports licence borrowing for offline use, and counters in the cloud allow floating use. https://www.wibu.com/products/codemeter/cmcloudcontainer.html | This is the same technology as TD's Floating Cloud licences. Good for "home + office" use, but needs a connection. |
| **CodeMeter License Central** | Licence creation and entitlement system. Hosted (Basic/Professional/Enterprise, "operated for you in the cloud by our WIBU Operating Services team") or on-prem (Enterprise on-prem runs on Kubernetes). Users activate through WebDepot, including file-based offline activation. Connectors: ERP (SAP, MS Dynamics, Salesforce) and e-commerce (Digital River, Cleverbridge, Avangate, Magento), plus "other integrations ... through documentation and APIs". Pricing: quote form only. https://www.wibu.com/products/codemeter-license-central.html | **No Shopify, WooCommerce, FastSpring, Paddle, Patreon or Gumroad connector found.** A secondary source confirms only Cleverbridge. https://en.industryarena.com/wibu-systems/blog/e-commerce-and-software-entitlement-management-a-digital-success-story--18515.html. Linking assetbash.com sales to licences would need custom webhook code against the LC API. Whether the API is included in the Basic edition is **UNVERIFIED**. |
| **AxProtector** | Automatic encryption wrapper. "protects executables and libraries for Windows, macOS and Linux". "protected and unprotected modules can be operated conjointly". Can be combined with IxProtector and the Core API. https://www.wibu.com/products/protection-suite/axprotector.html | DLLs are in scope. A distributor describes it as a post-build step where AxEngine checks the licence and then decrypts the code (https://mono.ipros.com/product/detail/2000588003, secondary source). **How it behaves inside a host process (TouchDesigner.exe, houdini.exe), including load timing, licence-missing behaviour and crash safety, is UNVERIFIED and must be tested with the evaluation kit.** |
| **IxProtector** | "Individual Protection": per-function encryption driven by API calls in your code. Same AxProtector page. | Useful to encrypt just the valuable functions (for example USD/Hydra glue code). |
| **CodeMeter Core API** | Licence check, allocate and release (including floating), data access and crypto (AES, RSA/ECIES, ECDSA, SHA-256). Languages: C/C++, C#, Java, Python and others. Runtime on Windows, macOS (x86-64) and Linux. https://www.wibu.com/products/codemeter/core-api.html | The cleanest way to gate a C++ Custom OP: call it from `LunarisCore.dll` at OP construction and cook time. The Core API page lists macOS as x86-64 only; Apple Silicon is **UNVERIFIED**. |
| **AxProtector Python** | Encrypts Python methods, which "decrypt automatically during runtime"; without a licence "an exception would be thrown". "All versions of Python 3.x are supported." Platforms: Windows x86/x86_64, Linux x86/x86_64, **macOS x86_64** (no ARM listed). Containers: CmDongle or CmActLicense with Universal Firm Code, or CmCloudContainer. Optional "Code Moving" runs code inside a CmDongle. https://www.wibu.com/products/protection-suite/axprotector-python.html | **Embedded interpreters (TD's Python, Houdini's hython and Python panels) are not mentioned. UNVERIFIED.** The loading mechanism (import hook or native module) is not documented publicly. A press article gives a minimum of CodeMeter 7.30 and says no native code is generated. https://www.computer-automation.de/safety---security/codemeter-encrypt-python-applications.htm (secondary source) |
| **Network / floating** | The Runtime acts as a LAN/WAN licence server (Runtime page). CmCloud gives cloud floating (CmCloudContainer page). | Useful for USC labs **if** IT will run a CodeMeter server. |

### Cost (honest answer: quote-only)
- Wibu publishes **no price list** for the SDK, Protection Suite, firm codes, per-licence fees or License Central. The License Central page sends you to a quotation form. https://www.wibu.com/products/codemeter-license-central.html
- "Only registered companies are entitled to one CodeMeter SDK free-of-charge". The kit includes tools, a License Central demo edition, demo CmActLicenses and two CmDongles. https://www.wibu.com/order-form-for-codemeter-software-development-kit.html. **Whether an individual or sole trader qualifies is UNVERIFIED.** This matters if Jordan is not selling through a registered company.
- "CodeMeter Protection Suite included in the CodeMeter SDK requires a license since v11.10". https://www.wibu.com/us/support/developer/downloads-developer-software.html. Price **UNVERIFIED**.
- The only price found is from a third-party listing: "starting price €300 ... one time" (Capterra / Software Advice, quoted via search snippets; the Capterra page itself returned 403 on fetch). https://www.capterra.com/p/139011/CodeMeter/pricing/. This is **UNVERIFIED** as a real price for this use case.
- I found **no published "starter" or small-business tier**.

---

## C. Houdini HDAs: what can actually be protected

### Built-in SideFX mechanisms
- **A normal .hda is readable.** `hotl -X` "Decompresses the node definition into a Contents.dir subdirectory", and `-C` repacks it. The hotl page makes no mention of encryption or licensing. https://www.sidefx.com/docs/houdini/ref/utils/hotl.html
- **Black box assets.** Assets menu > Create Black Boxed Asset from Selection: "Converts the selected asset node into a 'black box' asset that cannot be unlocked or edited. The black box asset is a new asset type with a different name." https://www.sidefx.com/docs/houdini/ref/menus.html. In Python, `HDADefinition.save(..., black_box=True)`: "The contents of the template node are compiled and saved into the black box asset." https://www.sidefx.com/docs/houdini/hom/hou/HDADefinition.html
  - Limits, from forum reports rather than docs: expressions and Python inside the asset get permission errors. "Allowing an expression to look inside would essentially unblackbox it." https://www.sidefx.com/forum/post/252624/ , https://www.sidefx.com/forum/topic/56367. Black-boxed and normal assets reportedly can't share one HDA file (search snippet, **UNVERIFIED**). Black boxing reportedly fails on HDAs with Material VOPs or MaterialX: https://www.sidefx.com/ja/forum/post/420789 (title only; **UNVERIFIED** whether this is still true in H21/22). A forum reply says it works in Houdini Engine: https://www.sidefx.com/forum/topic/44089/
  - **How hard the compiled black-box data is to reverse engineer is UNVERIFIED.** Treat it as a strong deterrent, not encryption. It also blocks *customers* from looking inside, which goes against how AssetBash is taught and used (users expect to dive into networks).
- **`hou.hdaLicenseType`** ("Enumeration of digital asset license permission levels": `Execute`, `Read`, `Full`) exists in HOM with no further documentation. https://www.sidefx.com/docs/houdini/hom/hou/hdaLicenseType.html. The `/docs/houdini/assets/licensing.html` page returns 404. **I found no current, documented way for a third party to issue Execute-only licences for its own HDAs. UNVERIFIED:** ask SideFX whether this is legacy.
- **Operator Type Properties** offers "Editable Nodes" and "Save Cached Code" (compiled VEX), plus the advice that "Unlock New Nodes on Creation ... should always be off for assets you will give to users". None of these are licensing. https://www.sidefx.com/docs/houdini/ref/windows/optype.html
- **Licence-tier file formats matter more than DRM.** Indie saves `.hdalc`, and the Education edition uses `.hdanc` (https://sidefx.com/Support/licensing/indie , https://www.sidefx.com/forum/topic/104151/?page=1). Per a forum reply, using a `.hdalc` in a commercial session "downgrades" the scene to Indie (forum, not staff). A commercial Engine licence "will not be able to read the HDALC files" (SideFX Indie page). Indie is for artists earning under $100K or with under $1M funding (same page). **Consequence:** sell separate FX (.hda) and Indie (.hdalc) builds, as MOPs+ does. Producing the .hdalc build requires an Indie licence on Jordan's side, and whether the EULA allows that conversion is **UNVERIFIED**: check the SideFX EULA. Note that one SideFX forum answer says "the EULA does not allow mixing licenses for the same assets" (search snippet, **UNVERIFIED** in context).

### Can a CodeMeter gate meaningfully protect an HDA?
- **HDK C++ SOP with a Core API check:** this protects only what that SOP computes. Users can still unpack the surrounding SOP and VEX network (unless it is black-boxed) and rebuild it. It only makes sense if the valuable algorithm moves into C++. That means a rewrite, plus per-platform builds and a rebuild whenever `HDK_API_VERSION` changes, using the compiler that built Houdini. https://www.sidefx.com/docs/hdk/_h_d_k__intro__compatibility.html , https://www.sidefx.com/docs/hdk/_h_d_k__intro__getting_started.html. For ~150 mostly-SOP/VEX modelling HDAs, this is **not worth it**.
- **A Python check in the HDA's PythonModule:** in a normal .hda it is plain text (hotl -X) and removable in seconds. Inside a black box, it is unclear whether the Python sections stay hidden (**UNVERIFIED**). AxProtector Python inside Houdini's embedded Python is **UNVERIFIED** (Wibu lists no host-embedding support and no macOS ARM). One Indie seller proposed exactly this ("blackboxing the hda with a python module that checks for license on install") with no follow-up: https://www.sidefx.com/forum/topic/104151/?page=1
- **Verdict:** for AssetBash, use an EULA plus delivery gating (Patreon/Gumroad), with optional black boxing for any "secret-sauce" HDA. No CodeMeter.

### How other Houdini tool vendors license
- **MOPs+ (Motion Operators):** Node-locked FX .hda at $220/year and Indie .hdalc at $100/year. Floating is $250/$130 per seat per year, with the "server is currently for Linux only". "When you pay for MOPs+, the software is yours to use, forever", and the price includes a year of updates. One licence covers a workstation plus a home computer. The page does not say what licensing technology it uses (**UNVERIFIED**). https://www.motionoperators.com/info/mopsplus
- **Axiom (Theory Accelerated, GPU smoke/fire HDK plugin):** a floating setup with its own licence-server download for Windows, Linux and macOS, with clients configured by host and port environment variables (default port 8086). https://theoryaccelerated.notion.site/Floating-c4c31bb5fd8e44ceb5b282833fd8cd07 (the page did not render on fetch; details come from the search snippet). **Which licensing vendor or SDK it uses is UNVERIFIED.**
- **SideFX Labs and qLib** are free (not re-researched here). Orbolt (SideFX's store) can reportedly sell under different licence tiers but is "really not suited for packaged tools" (forum, https://www.sidefx.com/forum/topic/104151/?page=1).
- **Gumroad HDA sellers, Entagma, Rebelway, Aelib, tumblehead:** I found **no public evidence of DRM** on these. The norm appears to be an EULA or honour system plus file delivery (**UNVERIFIED** per vendor). An honour system with an EULA is also what the TD-business article recommends for unlocked sales: https://interactiveimmersive.io/blog/touchdesigner-business/licensing-your-touchdesigner-work/
- I found **no Houdini plugin confirmed to use CodeMeter** (search came up empty).

---

## D. TouchDesigner side specifics (Lunaris)

| Asset | Realistic protection | Source |
|---|---|---|
| C++ Custom OP DLLs (DAT ops, POP op, Storm TOP, OptiX denoiser TOP) + `LunarisCore.dll` | **Core API licence check inside `LunarisCore.dll`**, which all OPs call, ideally combined with IxProtector or AxProtector encryption of that DLL so the check can't be patched out with a one-byte edit. A check that returns only a yes/no is easy to patch out. Stronger: keep a key or constant the OPs genuinely need in the CodeMeter licence, so the OPs can't run without it. | Core API: https://www.wibu.com/products/codemeter/core-api.html ; AxProtector: https://www.wibu.com/products/protection-suite/axprotector.html |
| `LunarisCore.dll` loaded via **ctypes** from Python | The Python side can call into the DLL, so the check must happen in C++ and must not be exposed as `is_licensed()` that Python simply trusts. | design note |
| Private OpenUSD build (DLLs) | Leave it unprotected. It is open-source (Apache-style licence), so its licence and NOTICE files must ship with it anyway. **UNVERIFIED** which exact licence/notice obligations apply: check the OpenUSD LICENSE.txt. | (check repo) |
| Python extensions/modules | TD Privacy (password, or dongle with your FirmCode) hides the networks and DATs. AxProtector Python inside TD's embedded 3.11 is **UNVERIFIED**. | https://derivative.ca/UserGuide/Privacy |
| GLSL shaders | Only TD Privacy (DATs inside a private COMP). The compiled shaders are visible to GPU debuggers anyway. | same |
| .toe / .tox | Password Privacy (needs Pro to set) or dongle Privacy. Project privacy only applies in Perform Mode. Media should go in the VFS. | same |
| macOS | Lunaris is Windows-only today. A Mac port needs `.plugin` bundles (https://docs.derivative.ca/Custom_Operators). Wibu's AxProtector claims macOS, but Core API and AxProtector Python list macOS x86-64 only, so **Apple Silicon support is UNVERIFIED**. | as cited |

Also note: before loading any binary, "TouchDesigner will check if that binary has been loaded on that machine before" (https://docs.derivative.ca/Custom_Operators). Users already get a trust prompt for new DLLs, and a wrapped or encrypted DLL may look more suspicious to antivirus and to IT. Antivirus false positives on packed binaries are a known risk class (**UNVERIFIED** for AxProtector specifically).

---

## E. Alternatives (brief)

| Option | Price (public) | Notes |
|---|---|---|
| **Keygen** (keygen.sh) | Dev tier free: "up to 100 active licensed users (ALUs) and 10 product releases". Std tiers are priced by a slider (not readable on fetch). Third-party listings show $49–$399/month (**UNVERIFIED**). Self-hosted Community Edition is free. | Offline licences on all tiers; Relay for air-gapped machines. REST API, so the C++ side is simple (signed licence files verified with an embedded public key). https://keygen.sh/pricing/ , https://www.capterra.com/p/168916/Keygen/pricing/ |
| **Cryptlex** | Starter $100/month (1,000 active activations), Growth $300/month (hosted floating), Business $600/month (on-prem floating). 30-day trial, no free plan. | Native C/C++ and Python SDKs (**UNVERIFIED** here, check docs). https://cryptlex.com/pricing |
| **LicenseSpring** | Free $0 (1 product, 100 active licences); Business Starter $199/month; Business Plus $750/month. Startup programme gives up to 75% off. | Free and Starter include node-locked, offline and floating licences. Integrations: Stripe, FastSpring, Shopify (via a third party). https://licensespring.com/pricing |
| **Gumroad licence keys** | Built into Gumroad. Fees are 10% + $0.50 per sale plus card processing, and Gumroad is merchant of record. | `POST https://api.gumroad.com/v2/licenses/verify` with `product_id`, `license_key` and `increment_uses_count`. The usage counter is global, not per device. https://app.gumroad.com/help/license-keys , https://gumroad.com/help/article/66-gumroads-fees.html , https://www.mintlify.com/antiwork/gumroad/api/licenses/verify (third-party mirror) |
| **Patreon gating** | 10% platform fee for pages published after 4 Aug 2025, plus processing. | No licence keys. Downloads are gated by membership. StreamDiffusionTD is sold this way (a .tox per Patreon post). https://support.patreon.com/hc/en-us/articles/36426991446797 , https://www.patreon.com/dotsimulate/posts/streamdiffusiont-154561318 |
| **Plain EULA / honour system** | $0 | Common for HDAs and .tox files, and recommended for unlocked TD sales by the Interactive & Immersive HQ article (link in section C). |

Common practice among indie DCC tool vendors (from the evidence above): HDA and .tox sellers mostly use an EULA plus gated delivery, sometimes yearly subscriptions (MOPs+). C++ plugin vendors run their own or hosted licence servers (Axiom). CodeMeter shows up with larger AV/media-server vendors (Notch, disguise, Derivative itself) rather than indie DCC tool sellers. That last point is an inference, not a survey.

---

## F. Recommendation sketch for a one-person vendor

**Principle:** protect only the compiled code that is hard to rebuild (Lunaris C++). Leave everything readable (HDAs, Python, GLSL, .tox) to the EULA and delivery gating. Don't let DRM delay the 12 Jan launch.

1. **Before launch (December):**
   - Write the EULA covering per-seat use, education/USC lab use, no redistribution, and the OpenUSD notices.
   - Deliver through Patreon tiers and/or the assetbash.com shop (Gumroad if licence keys are wanted).
   - HDAs: ship separate FX .hda and Indie .hdalc builds (check the SideFX EULA on producing .hdalc builds). Black-box only the 2–3 most valuable HDAs, if any, and keep the editable source elsewhere. Note that black-boxing goes against AssetBash's "learn from the network" teaching value.
   - Lunaris: put an `ILicense` interface in `LunarisCore.dll` now, with a no-op or Gumroad-key backend, so a stronger backend can be dropped in later.
2. **After launch (Q1 2027):** request the Wibu evaluation kit and a quote. In particular ask about: the sole-trader eligibility, the Protection Suite licence price, the Universal Firm Code, per-licence or activation fees, the License Central edition with API, and any webhook route from Shopify, Patreon or Gumroad. Then test:
   - (a) an AxProtector-wrapped DLL loaded by TouchDesigner.exe;
   - (b) a Core API check from a Custom OP;
   - (c) whether TD Privacy works with CmActLicense (not just dongles);
   - (d) installing CodeMeter Runtime on a USC lab image.
3. **Decide:** CodeMeter only if the quote fits and (a) through (d) pass. Otherwise switch the `ILicense` backend to Keygen (free tier, self-host option) or LicenseSpring (free tier).

**Dealbreakers / flags**
- **Cost:** quote-only, with an annual Protection Suite licence. Unknown versus expected Lunaris revenue.
- **User friction:** a system service plus an activation step, on top of TD's own licensing. TD users mostly don't have CodeMeter installed.
- **USC lab machines:** installing a service probably needs admin rights (**UNVERIFIED**). SmartBind on re-imaged lab PCs may invalidate activations. Floating licences need either a CodeMeter server run by IT or internet access (CmCloud).
- **Offline:** CmActLicense supports file-based activation, which is good. CmCloud needs a connection or borrowing.
- **macOS:** TD and Houdini both run on Mac. Lunaris is Windows-only today, and Wibu's Core API and AxProtector Python pages list macOS x86_64 only, so Apple Silicon is **UNVERIFIED**.
- **Timeline:** Wibu onboarding (a registered company, firm code issuance, Protection Suite licence) is unlikely to finish and be tested before 12 Jan.

---

## Unverified / ask Wibu (and Derivative, SideFX)

**Wibu**
1. Price of the Protection Suite licence (needed since v11.10); any indie/starter tier; per-activation or royalty fees; License Central hosted Basic edition fee.
2. Can a sole trader or individual get the "one CodeMeter SDK free-of-charge" offer (stated for "registered companies")?
3. Universal Firm Code: required for CmActLicense? What does it cost?
4. Does an AxProtector-protected **DLL loaded by a third-party host process** (TouchDesigner.exe, houdini.exe) work? Behaviour when the licence is missing (error versus crash), DllMain/loader-lock issues, antivirus false positives.
5. AxProtector Python inside **embedded interpreters** (TD Python 3.11, Houdini hython 3.11): supported? Loading mechanism?
6. Apple Silicon (arm64) support for the Runtime, Core API, AxProtector and AxProtector Python.
7. License Central API or webhook route for Shopify, WooCommerce, Gumroad, Patreon or Paddle. Which edition includes the API?
8. Does installing CodeMeter Runtime need admin rights? Can it run per-user? CmActLicense behaviour on re-imaged lab PCs.
9. Redistribution terms for the CodeMeter Runtime installer.

**Derivative**
10. Is there a plan to move standard TD licensing to CodeMeter? (Jarrett's claim.)
11. Does dongle-based Component Privacy accept **CmActLicense / CmCloudContainer** with the vendor's FirmCode, or only physical dongles? Any FirmCode format requirement (Universal Firm Code)?
12. Are there policies or tools for third-party sellers of compiled Custom OPs (code signing, Mac notarization)?

**SideFX**
13. Is `hou.hdaLicenseType` (Execute/Read/Full) usable by third parties today, or legacy?
14. How strong is black-box protection (can compiled contents be recovered)? Are Python sections hidden in black-boxed HDAs? Does the MaterialX/Material VOP black-boxing limitation still apply in H21/22?
15. EULA position on a commercial-licence vendor producing and selling .hdalc builds.

**Other**
16. Which licensing technology MOPs+ (node-locked) and Axiom use.
17. Keygen Std tier prices (slider not readable on fetch); Cryptlex C++/Python SDK details.
18. TD feature table: which tiers can load C++ Custom OPs, and which column the Privacy "X" belongs to (not readable on fetch).
