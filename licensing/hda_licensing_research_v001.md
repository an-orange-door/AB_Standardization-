# Selling black-boxed HDAs on a fixed-term licence: research v001

Date: 2026-11-25. Research only. I did not contact any vendor, sign up for anything, or download any SDK.
Builds on `codemeter_research_v001.md` (same folder), which I have not repeated here.
Every web claim has a URL. Claims from my own local tests are marked **[LOCAL TEST]**: Houdini FX 22.0.368 on ANM012, with throwaway dummy assets; the scripts are in `U:/AB_Standardization/licensing/blackbox_tests_v001/`. Anything I could not confirm is marked **UNVERIFIED**.

---

## Executive summary

1. **SideFX offers no licensing programme for third-party HDAs today.** `hou.hdaLicenseType` (Execute/Read/Full) is a bare enum with no documented API behind it ([doc](https://www.sidefx.com/docs/houdini/hom/hou/hdaLicenseType.html)). The HDK header that would switch on "encrypted/licensed assets" ships with that switch commented out: `// #define ENABLE_LICENSED_ASSETS` ([UT_Experimental.h](https://sidefx.com/docs/hdk/_u_t___experimental_8h_source.html)). In H22, `hotl -l` means "collapse a VCS directory", not licensing ([hotl](https://www.sidefx.com/docs/houdini/ref/utils/hotl.html), [LOCAL TEST]). There is nothing to apply for.
2. **Orbolt was the only SideFX route that issued per-asset licences, and it is effectively abandoned.** Paid copy-protected assets needed a licence file downloaded at purchase ([forum 2013](https://www.sidefx.com/forum/topic/29647/lofi/)). The newest news on the site is from 2022 ([orbolt.com](https://www.orbolt.com/)), and users report login failures with no staff reply as late as Nov 2026 ([forum](https://www.sidefx.com/forum/post/435612/)). It supports no expiry or term model, and no successor is announced. **Don't build on it.**
3. **A black box hides the network from the UI and from HOM, but it is not encryption.** [LOCAL TEST] Asking a black-boxed node for its children, unlocking it, or reaching an inner node all raise `hou.PermissionError`, and `hotl -x/-V` refuses the file. However, the network is stored as an ordinary **gzip** stream inside the file, and **VEX snippets and Python SOP code are in plain text** after a one-line decompress. The PythonModule, HelpText and DialogScript (the parameter interface) sections are readable with `hou.HDADefinition.sections()`.
4. **Any licence check written in an HDA's PythonModule can be bypassed in seconds**, even when the HDA is black-boxed. [LOCAL TEST] I replaced the PythonModule of a shipped black box with `return True`, and the gated asset then cooked without a licence. The check must live in **compiled code** (an HDK DSO or a compiled Python extension), and the code that calls it must sit **inside the black-boxed network**.
5. **The gate pattern does stop users from deleting the gate node in the UI.** [LOCAL TEST] A Python SOP inside a black box that raised an error when no licence was found blocked the cook, and the user could not reach or remove it. **The limits:** the inner network can be read from the gzip, so a skilled attacker could rebuild an open HDA without the gate (UNTESTED by design). A pass/fail gate can also be faked by shadowing the compiled module. **Treat it as a deterrent against casual sharing, not as uncrackable DRM.**
6. **Use a compiled *Python extension*, not an HDK SOP.** HDK plugins must be rebuilt per Houdini production build: Redshift and Axiom ship per-build plugins, and Axiom does not support daily builds ([Redshift](https://help.maxon.net/r3d/houdini/en-us/Content/html/Houdini%2BPlugin%2BConfiguration.html), [Axiom snippet](https://theoryaccelerated.notion.site/Houdini-2298a7f321f881e1aa49c30251e6aa9d)). A CPython Stable-ABI (`abi3`) extension built once for Python 3.11 runs on 3.11, 3.13 and later ([Python docs](https://docs.python.org/3/c-api/stable.html)). That covers H20.5 through H22, whose default Python is now 3.13 ([H22 notes](https://www.sidefx.com/docs/houdini/news/22/platforms.html)), with **one binary per OS/architecture**.
7. **Ship one `.hda` file to every Houdini tier and let the gate enforce the price tier.** Lower-tier licences can run assets made with higher tiers ([HAPI licensing](https://www.sidefx.com/docs/hengine/_h_a_p_i__licensing.html)). The gate can call `hou.licenseCategory()`, which returns Commercial/Indie/Education/Apprentice/ApprenticeHD ([doc](https://www.sidefx.com/docs/houdini/hom/hou/licenseCategory.html), [LOCAL TEST]). An "Indie" licence key would then work only inside Indie, Apprentice or Education sessions. This avoids building `.hdalc` files, which an FX seat can't author and which SideFX converts only through Orbolt ([staff, forum](https://www.sidefx.com/forum/topic/62411)).
8. **Fixed-term pricing: use the market-standard "1 year of updates, then keep what you have" model**, as MOPs+ does ([MOPs+](https://www.motionoperators.com/info/mopsplus)) and Axiom does ([Axiom](https://www.theoryaccelerated.com/purchase)). The licence file carries `maintenance_until`, and each HDA build embeds its own build date. The rule is: allowed if `build_date ≤ maintenance_until`. Keygen implements exactly this rule as `MAINTAIN_ACCESS` ([Keygen policies](https://keygen.sh/docs/api/policies/)).
9. **Backend:** use the existing Cognito accounts as the identity. Cognito supports the authorization-code flow with PKCE and an `http://localhost` callback, which suits a "Sign in" button inside Houdini; it has no built-in device-code flow ([Cognito](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html), [AWS blog](https://aws.amazon.com/blogs/security/implement-oauth-2-0-device-grant-flow-by-using-amazon-cognito-and-aws-lambda)). Issue **signed, offline-verifiable licence files**, either from Keygen (free Dev tier up to 100 active users, offline licences on every tier: [pricing](https://keygen.sh/pricing/)) or from a small Lambda of your own on the AWS account you already have.
10. **Effort and risk:** about 3–5 focused weeks for one person, including Mac signing ($99/yr Apple Developer Program: [Apple](https://developer.apple.com/programs/)) and USC lab/offline testing. That is tight but possible for 12 Jan if scope stays small. The biggest risks are a support burden from false lockouts (lab re-imaging, farms, clock changes) and false confidence: **the network can still be recovered, so the EULA plus the value of updates remains the real protection.**

---

## 1. SideFX's native asset licensing

### 1.1 What exists in the API today
- **`hou.hdaLicenseType`** is documented only as "Enumeration of digital asset license permission levels" with values `Execute`, `Read` and `Full`, and has no usage text ([doc](https://www.sidefx.com/docs/houdini/hom/hou/hdaLicenseType.html)). [LOCAL TEST] In H22.0.368, nothing on `hou.HDADefinition`, `hou.NodeType` or `hou.hda` takes or returns it. The only licence-related HOM names are `hou.LicenseError`, `hou.hdaLicenseType`, `hou.licenseCategory`, `hou.licenseCategoryType` and `hou.releaseLicense`.
- **HDK:** `UT_Experimental.h` contains "// Uncomment the following line to enable encrypted/licensed assets." followed by `// #define ENABLE_LICENSED_ASSETS` ([source](https://sidefx.com/docs/hdk/_u_t___experimental_8h_source.html)). My reading is that a licensed-assets code path exists in SideFX's source but is compiled out of shipping builds. That interpretation is an **inference**.
- **`hotl`:** the H22 options are -x/-X/-t/-p/-c/-C/-l/-b/-m/-M/-e/--chmod. `-l` collapses a `-t` VCS-format directory ([hotl doc](https://www.sidefx.com/docs/houdini/ref/utils/hotl.html), [LOCAL TEST] `hotl.exe` help). `hotl` metadata still prints an empty `License:` field ([doc](https://www.sidefx.com/docs/houdini/ref/utils/hotl.html); [LOCAL TEST] shows `License:` blank on a black box). That field looks like a leftover of the old asset-licence system (**inference**).
- **Licensing public API (H20):** "Introduced the public api allowing studios to integrated their 3rd party applications (eg. ShotGrid) with our licensing system" ([H20 licensing notes](https://www.sidefx.com/docs/houdini/news/20/licensing.html)). This is for studio integration. **No source says third parties can mint their own product licences through it** (UNVERIFIED: ask SideFX).
- **Conclusion:** I found no current SideFX programme for third-party asset licensing ("licensed HDAs", Engine asset licensing, a Labs marketplace) in the H20–H22 docs or the forum. The SideFX **Content Library** lists HDAs, but I found no seller terms or third-party sales ([content library](https://sidefx.com/contentlibrary); forum users ask whether it replaces Orbolt and get no answer: [forum](https://www.sidefx.com/forum/topic/72800/)).

### 1.2 How the Orbolt era worked
- Orbolt sold HDAs with "protected" or "open" status. "Protected assets prohibit users from diving into the network" ([forum 2012](https://www.sidefx.com/forum/topic/26836/)). Authors could lock some tiers and leave others open: "more expensive versions can be left open while everything below that gets locked" (same thread).
- A SideFX developer (oleg) said in 2012: "The actual contents of the networks, nodes, parameters, etc. is compiled, so that is protected. … the Python/scripts section is uncompiled for now, meaning it is easily readable" ([forum](https://www.sidefx.com/forum/topic/26555/)). **My H22 test shows the Python section is still readable in 2026** (§2).
- "If asset is a copy protected, it requires a license that gets download at the time of purchase. Free assets can be copied just like any Houdini otls". Assets lived in an `asset_store` folder that `HOUDINI_ASSET_STORE_PATH` could relocate ([forum 2013](https://www.sidefx.com/forum/topic/29647/lofi/)). Licence errors ("Invalid License signature file") still appear in 2023-era threads ([forum](https://sidefx.com/forum/topic/89873/lofi)).
- Orbolt advertised a "Studio version" with "embedded licensing" for farms and multiple workstations, and Standard and Editorial *usage* licences ([orbolt.com](https://www.orbolt.com/), [FAQ](https://www.orbolt.com/faq)). The FAQ answers about "Asset license versions and copy protection" are titles only on the live page. **No time-limited, rental or expiry option is documented** (UNVERIFIED whether one ever existed).
- **Indie→commercial conversion:** SideFX staff said that assets uploaded to Orbolt are converted to commercial format ([staff, forum 62411](https://www.sidefx.com/forum/topic/62411)). Orbolt's FAQ also says it converts Apprentice-made assets to commercial on upload (quoted in search results, not fetched; **UNVERIFIED**).
- **Status (Nov 2026):** the site is up, but its newest news item is from 2022 ([orbolt.com](https://www.orbolt.com/)). The "Hello Orbolt… is anybody there?" thread runs from 2023 to Nov 2026 with login failures and no staff reply, including "Kill Orbolt Now! It's doing more harm than good" (Oct 2026) ([forum](https://www.sidefx.com/forum/post/435612/)). A July 2026 seller thread says Orbolt "is really not suited for packages tools" and "nobody uses it" ([forum](https://www.sidefx.com/forum/topic/104151/?page=1)). **There has been no shutdown announcement and no replacement** (I found none).
- **Verdict:** Orbolt has no fixed-term model, a 2012-era licensing client, no visible support, and a 2022-era storefront. It is not a fit for AssetBash.

---

## 2. Black-boxed HDAs: what is and is not protected

### 2.1 Documented behaviour
- Assets menu: "Converts the selected asset node into a 'black box' asset that cannot be unlocked or edited. The black box asset is a new asset type with a different name." ([menus](https://www.sidefx.com/docs/houdini/ref/menus.html))
- HOM: `HDADefinition.save(file_name, template_node=None, options=None, black_box=False, create_backup=True)`. With `black_box=True`, "the asset is saved as a 'black box' asset that cannot be unlocked or edited". This "only applies if the template_node parameter is not None", and "The contents of the template node are compiled and saved into the black box asset." ([HDADefinition](https://www.sidefx.com/docs/houdini/hom/hou/HDADefinition.html))
- Forum: Python and expressions that try to look inside get permission errors ([forum 56367](https://www.sidefx.com/forum/topic/56367), [252624](https://www.sidefx.com/forum/post/252624/)). Black boxing errors on VOP or MaterialX assets in H20.0.625 ([forum 95722](https://www.sidefx.com/forum/topic/95722/)) and crashes with APEX HDAs ([forum 101274](https://www.sidefx.com/forum/topic/101274/)). Black boxes "should work in Houdini Engine as it does in Houdini proper" ([forum 44089](https://www.sidefx.com/forum/topic/44089/?page=1), member post, 2016).

### 2.2 What I measured [LOCAL TEST], H22.0.368, `blackbox_tests_v001/`
Test asset: a subnet containing a Box, an Attribute Wrangle with the marker comment `// SECRET_VEX_MARKER`, and a Python SOP named `LICENSEGATE` that raises `hou.NodeError` unless `hdaModule().check()` returns True. The PythonModule section held a marker comment and the `check()` function. The asset was saved open and as a black box, then loaded **in a separate hython process with only the black-box file installed**.

| Item | Protected? | Evidence |
|---|---|---|
| Network view and inner nodes (`children()`, `node('LICENSEGATE')`, `allowEditingOfContents()`) | **Yes**: `hou.PermissionError` | bb_user.py output |
| `hotl -x`, `hotl -X`, `hotl -V` section list | **Yes**: "Cannot expand library: the library is black boxed." | hotl.exe |
| **PythonModule** section | **No.** Plain text through `definition().sections()['PythonModule'].contents()` and visible in the raw file bytes | bb_user.py, raw_scan.py |
| **DialogScript** (parameter interface, labels), **HelpText**, CreateScript, ExtraFileOptions | **No.** Readable through HOM | bb_test.py |
| **Contents.gz** (the network itself) | **No.** A standard gzip stream inside the file. After decompression, the VEX snippet text, the constant `12.345`, the Python SOP source and the node names are all plain text | raw_scan.py |
| Patching the PythonModule on the user's copy | **Allowed.** `setContents("def check(): return True")` on the installed black box, then reload: **the gate passed with no licence** | bb_user.py |
| `copyToHDAFile(new_name=...)` (re-namespacing the asset) | **Allowed** | bb_user.py |
| Error text when the gate fails | Shows the **inner node path** (`…/gate1/LICENSEGATE`) | bb_user.py |
| Saved file | Still reports "black boxed" to `hotl` after the PythonModule patch | hotl -V |

**Bottom line:** in H22, "compiled" in practice means stored so the UI and HOM refuse access. It does not mean encrypted. I deliberately did **not** try to turn the decompressed contents back into an editable asset. The data needed to do so is all there, so **assume a moderately skilled user can recover the network** (UNVERIFIED that it re-imports cleanly). Icons and other binary sections are presumably also readable (UNVERIFIED; not tested).

### 2.3 Other properties
- **Version compatibility:** the black-box contents use the same container as a normal HDA (above), so the usual HDA rules should apply: newer Houdini loads older assets, and older Houdini may not load newer ones. **UNVERIFIED** for black boxes in particular. Test an H22-made black box in H20.5 and H21, or build on the oldest supported version.
- **Licence tiers:** "lower tier licenses *can* run assets created with a higher tier license", while "non-commercial assets cannot run with a commercial license" and "limited commercial assets cannot run with a commercial license" ([HAPI licensing](https://www.sidefx.com/docs/hengine/_h_a_p_i__licensing.html)). Houdini Engine for Unity/Unreal "WILL NOT open the .hdalc assets created by Houdini Indie" ([SideFX FAQ](https://www.sidefx.com/faq/question/why-cant-i-use-assets-created-in-houdini-indie-with-houdini-engine-for-unityunreal-licenses)). **An `.hda` authored on Jordan's FX seat therefore loads in FX, Indie, Education and Apprentice**, and in Engine Indie or commercial Engine. Whether black-boxing behaves the same in every tier is **UNVERIFIED** (only tested on Commercial).
- **Houdini Engine (Unreal/Unity):** the user edits only the exposed parameters ([Unreal plugin docs](https://sidefx.com/docs/houdini/unreal/intro.html)). **Baked outputs no longer need Houdini Engine** (same page), so any licence gate only governs *cooking*. Baked or exported geometry is always free of the licence. This is unavoidable and fine.
- **Teaching value:** black-boxing removes the "open it up and learn" value that AssetBash is known for. Keep the few "open" HDAs open on purpose, and sell the open versions as a higher "source" tier if wanted (Orbolt's cascade idea).

---

## 3. The gate pattern: compiled licence check inside a black box

### 3.1 Does it work?
- **Yes, as a UI-level lock.** [LOCAL TEST] The Python SOP gate inside a black box blocked the cook, and the user could not reach it to delete or bypass it through Houdini (`PermissionError`).
- **Weak points (all [LOCAL TEST] or direct inference from it):**
  1. **Logic in PythonModule** → editable. Never put the check there. Use the PythonModule only for UI callbacks.
  2. **The Python SOP code is readable** (gzip) → it must contain nothing secret. It should only call `abcore.cook_gate(...)`.
  3. **Shadowing:** a user can put a fake `abcore` module earlier on `sys.path`, or a fake same-named HDK SOP on `HOUDINI_DSO_PATH` ([HDK plugin loading](https://www.sidefx.com/docs/hdk/_h_d_k__intro__creating_plugins.html)), and return "OK". **Mitigation:** make the compiled module *produce something the network needs*, not just a yes/no. For example, the signed licence file carries a per-product content key. `abcore` uses it to decrypt a small but essential data blob shipped in a section of the asset (profile tables, preset/zone tables, sign-library index, or a lookup string a wrangle reads as a detail attribute). A fake module has no key and returns garbage. **This is the only part that makes the gate more than a speed bump.**
  4. **Network recovery from the gzip** (§2.2) → an attacker can rebuild the asset without the gate. Point 3 limits the damage, because the decrypted data is then missing, but it can't stop someone who extracts the data at runtime from a licensed session. **No route makes this impossible.**
  5. **Clock rollback** → check against the last-seen time stored in the licence cache. Cryptlex describes the same feature: it "detects system clock tampering" ([LexActivator](https://cryptlex.com/docs/sdks-and-apis/lexactivator)).

### 3.2 HDK DSO vs compiled Python extension
| | HDK C++ SOP | Compiled Python extension (C/Cython, `abi3`) |
|---|---|---|
| Rebuilds | When the ABI changes. `HDK_API_VERSION` is "typically … set on every major release and only occasionally on releases within a X.Y version" ([HDK compatibility](https://www.sidefx.com/docs/hdk/_h_d_k__intro__compatibility.html)). In practice vendors ship per production build: Redshift says "you need will need to match the versions of Houdini and the Redshift plugin target Houdini version" ([Redshift](https://help.maxon.net/r3d/houdini/en-us/Content/html/Houdini%2BPlugin%2BConfiguration.html)), and Axiom says "Daily builds are not supported" and you must reinstall for each new production build ([Axiom snippet](https://theoryaccelerated.notion.site/Houdini-2298a7f321f881e1aa49c30251e6aa9d)) | One build per OS/architecture. "An extension compiled for Stable ABI 3.x is ABI-compatible with Python 3.x and above" ([Python](https://docs.python.org/3/c-api/stable.html)). H22 defaults to Python 3.13 and also offers a 3.11 build ([H22 platforms](https://www.sidefx.com/docs/houdini/news/22/platforms.html)). Caveat from the same page: the Stable ABI "is _not_ a complete guarantee". Test on each Houdini version you support |
| Toolchain | Must match SideFX's compiler on each platform | Ordinary CPython extension toolchain |
| Indie/Apprentice | Commercial HDK plugins exist for Indie (Axiom sells an Indie licence that "Can only be used with Houdini Indie": [Axiom](https://www.theoryaccelerated.com/purchase)). Apprentice is **UNVERIFIED** | Python SOPs run in every tier (**UNVERIFIED** for Apprentice) |
| Houdini Engine | Custom DSOs supported (forum, [post 188127](https://www.sidefx.com/forum/post/188127)) | Python SOPs cook in Engine (**UNVERIFIED**; test in UE) |
| macOS | dylib must be signed and notarized for Gatekeeper. Apple says notarized software has its quarantine flag removed ([Apple forum](https://developer.apple.com/forums/thread/706379)). The Developer Program costs $99/yr ([Apple](https://developer.apple.com/programs/)). How Houdini loads unsigned dylibs is **UNVERIFIED** | The same signing applies to the `.so` |
| Verdict | Only worth it if the value is a C++ algorithm (Axiom, Redshift) | **Recommended for AssetBash** |

### 3.3 Real vendors and what they actually do
- **MOPs+:** an account-based purchase; FX `.hda` at $220/yr and Indie `.hdalc` at $100/yr; floating server "currently for Linux only"; one licence covers "both a workstation and a home computer". "When you pay for MOPs+, the software is yours to use, forever"; "you can continue using any version of MOPs released before the end of your subscription period"; it needs Python 3.9 or later ([MOPs+](https://www.motionoperators.com/info/mopsplus)). The check mechanism is not disclosed. The Python ≥3.9 requirement *suggests* a Python-side check (**inference**).
- **Axiom (Theory Accelerated, HDK GPU solver):** Indie $99 and Commercial $199 node-locked, "2 devices at a time", "One year of maintenance that renews annually" plus a perpetual licence for builds released during maintenance; floating by quote ([purchase](https://www.theoryaccelerated.com/purchase)). Node-locked activation contacts "theoryaccelerated.net" and needs "the renew button" to update local licences ([Node-Locked page, search snippet](https://theoryaccelerated.notion.site/Node-Locked-eae8f4ac94824f868a25dc827d2d2e1e); the Notion pages do not render on fetch). Floating uses its own server on a default port of 8086 ([snippet](https://theoryaccelerated.notion.site/Floating-c4c31bb5fd8e44ceb5b282833fd8cd07)).
- **ZibraVDB:** a licence key file pointed to by the `ZIBRAVDB_LICENSE_KEY` setting in `houdini.env`; the core library downloads on first use ([Zibra setup, search snippet](https://zibra.notion.site/ZibraVDB-for-Houdini-a1ee4658596d41e583c749e3d474fe36)).
- **Redshift:** Maxon-managed activation, per-build plugins (above). Node-locked licences are released by deactivating ([Maxon](https://help.maxon.net/r3d/houdini/en-us/Content/html/Legacy+Perpetual+Node-Locked+Licenses.html)).
- **Pure-HDA sellers (Gumroad/Patreon, Entagma, tumblehead, etc.):** no public evidence of DRM; they rely on an EULA and gated delivery (see the v001 CodeMeter report, §C). The SideFX forum's 2026 "Commercializing HDAs" thread shows sellers still improvising ("blackboxing the hda with a python module that checks for license on install", with no follow-up: [forum](https://www.sidefx.com/forum/topic/104151/?page=1)). **My test shows that idea fails if the check sits in the PythonModule.**
- **No HDA vendor found that uses SideFX's own asset-licence system** for time-limited licences.

### 3.4 Activation, offline use and limits
- **Keygen:** licence `expiry` = "time.now + policy.duration" at creation and renewal ([licenses](https://keygen.sh/docs/api/licenses/)). `maxMachines` "must be equal to 1 for non-floating policies"; heartbeats are optional; floating policies allow multiple machines; `checkInInterval` from day to year; `overageStrategy` up to 2x ([policies](https://keygen.sh/docs/api/policies/)). Offline licence files are "cryptographically signed using Ed25519 or 2048-bit RSA, and optionally encrypted using AES-256-GCM", and can be carried to air-gapped machines ([offline](https://keygen.sh/docs/choosing-a-licensing-model/offline-licenses/)). Dev tier is free: "up to 100 active licensed users (ALUs) and 10 product releases". Paid Std tier prices did not render; a self-hosted CE edition is free ([pricing](https://keygen.sh/pricing/)).
- **Cryptlex:** C/C++ and Python SDKs; offline activation by request/response file; a configurable grace period after failed syncs (`LA_GRACE_PERIOD_OVER`); clock-tamper detection; trials ([LexActivator](https://cryptlex.com/docs/sdks-and-apis/lexactivator)). Starter costs $100/mo for 1,000 activations, with no free plan ([pricing](https://cryptlex.com/pricing)). macOS arm64 is **UNVERIFIED**.
- **LicenseSpring:** Free $0 for up to 100 licences, including node-locked and offline. The page is ambiguous about whether floating and user-based licensing are in Free. Business Starter is $199/mo ([pricing](https://licensespring.com/pricing)).
- **Own server (AWS, already in use):** API Gateway + Lambda + DynamoDB + a signing key. Cognito user pools support PKCE and allow `http://localhost` callbacks; RFC 8628 device flow requires a custom Lambda build ([Cognito endpoint](https://docs.aws.amazon.com/cognito/latest/developerguide/authorization-endpoint.html), [PKCE](https://docs.aws.amazon.com/cognito/latest/developerguide/using-pkce-in-authorization-code.html), [AWS blog](https://aws.amazon.com/blogs/security/implement-oauth-2-0-device-grant-flow-by-using-amazon-cognito-and-aws-lambda)). Cost at this scale should be small (**UNVERIFIED**; not priced).

---

## 4. Fixed-term licences with updates

| Model | Who does it | How expiry is enforced per route |
|---|---|---|
| **A. "1 year of updates, use forever"** (perpetual fallback) | MOPs+ ([link](https://www.motionoperators.com/info/mopsplus)), Axiom ([link](https://www.theoryaccelerated.com/purchase)) | **Gate:** the licence file holds `maintenance_until`; each HDA build embeds `build_date`; allow if `build_date ≤ maintenance_until`. Keygen: `MAINTAIN_ACCESS` returns `valid=true` with code `EXPIRED`, "commonly used for perpetual-fallback licenses" ([policies](https://keygen.sh/docs/api/policies/)). **Black box only:** enforced purely by stopping downloads at expiry. **SideFX native:** not available. |
| **B. Hard subscription** (stops working at expiry) | — (rare among HDA sellers) | **Gate:** allow if `now ≤ expiry` (plus offline grace). Keygen `REVOKE_ACCESS`. Users will be angry if their old scenes stop cooking. **Not recommended.** |
| **C. Annual maintenance on a perpetual purchase** | Axiom wording ("maintenance that renews annually") | Same mechanism as A, with a higher upfront price and a cheaper renewal. MOPs+ gives a 15% renewal discount ([link](https://www.motionoperators.com/info/mopsplus)). |

**Recommendation: model A.** It is what Houdini users expect, and it keeps old `.hip` files cooking after expiry. That matters for USC students, whose coursework must keep opening.

---

## 5. Recommendation for AssetBash

### 5.1 Architecture
1. **One `.hda` build for every tier, authored on the FX seat.** The gate maps licence SKU to allowed `hou.licenseCategory()` values: Indie SKU → {Indie, Apprentice, ApprenticeHD, Education}; Commercial SKU → all categories; Edu/Site SKU → {Education, Apprentice, and Commercial on lab machines if needed}. This drops the `.hdalc` build entirely. MOPs+ instead sells separate `.hdalc` builds and lets SideFX enforce the tier; that is an alternative if Jordan has an Indie seat, but it doubles the builds.
2. **Black-box about 140 sellable HDAs** with a build script around `HDADefinition.save(..., black_box=True)`, keeping the editable sources in git. Keep the open teaching HDAs open (perhaps as a "source" SKU). Test VOP, MaterialX and APEX-containing assets first (known black-box failures, §2.1).
3. **`abcore`: a compiled Python extension**, Stable-ABI 3.11+, built for win-x64, linux-x64 and macOS universal2 (signed and notarized). It contains: the Ed25519 public key; licence-file parsing and verification; a machine fingerprint; the model-A expiry logic; the clock-rollback guard; and `decrypt_payload(product_id, blob)`.
4. **Inside each black box:** a neutrally named Python SOP near the start of the chain calls `abcore.cook_gate(product, build_date)` and puts the decrypted essential data into a detail attribute that the downstream wrangles need. If the licence is missing, it raises a clean `hou.NodeError("AssetBash licence: sign in via AssetBash ▸ Account")`. Nothing secret goes in the PythonModule (§2.2).
5. **Identity and activation:** the existing Cognito accounts. A Houdini shelf tool or Python panel "AssetBash ▸ Sign in" opens the browser to the Cognito Hosted UI (auth code + PKCE, `http://localhost` loopback) → POST `/activate {fingerprint, houdini_category}` → receives a **signed licence file** (account ID, SKU, `maintenance_until`, `offline_until` = now + 30 days, machine fingerprint, content keys). The file is stored in `$HOUDINI_USER_PREF_DIR/assetbash/`. It refreshes silently when online and works fully offline until `offline_until`.
6. **Machine limits:** two active machines per seat (workstation + home, as MOPs+ and Axiom allow), self-service deactivation on the account page, and one free reset per month.
7. **Offline / USC labs:** a **site licence file** that is *not* machine-bound but bound to a site ID, is time-boxed to the academic year, and is placed on a share by IT via an `ASSETBASH_LICENSE` env var (no per-seat activation, nothing for re-imaging to break). Fully offline individuals use a request/response file exchanged through the account web page.
8. **Render farm / hython / Engine:** non-GUI sessions accept any valid licence for the same account, or a separate 30-day "farm token" file that is not machine-bound and is stamped with the account ID. Watermarking deters casual sharing. This is a policy choice for Jordan.
9. **Backend choice:** **Keygen hosted** if launch volume stays under 100 active users (free) and the Std price is acceptable. Otherwise use **your own Lambda + DynamoDB on the existing AWS account**, which is roughly the same effort because licence signing is simple. In either case Cognito stays the identity provider and the shop webhook creates or extends the entitlement.
10. **Legal layer:** the EULA (per seat, no redistribution, education terms, licence-gate tampering clause). This stays the main protection.

### 5.2 Effort (estimates, not measured)
| Item | Estimate |
|---|---|
| `abcore` extension + licence format + verification + tests | 5–7 days |
| Build/black-box pipeline for ~140 HDAs + payload encryption | 3–5 days |
| Activation service (Lambda or Keygen glue) + Cognito PKCE + account page | 4–6 days |
| macOS signing/notarization, Linux build | 1–3 days (plus the Apple account) |
| Test matrix (§5.4) | 3–5 days |
| **Total** | **≈ 3–5 weeks** |

### 5.3 Costs (public figures only)
- Apple Developer Program: $99/yr ([Apple](https://developer.apple.com/programs/)).
- Keygen Dev tier: free up to 100 active users; Std price not public on fetch ([Keygen](https://keygen.sh/pricing/)). LicenseSpring Free: 100 licences ([link](https://licensespring.com/pricing)). Cryptlex: from $100/mo ([link](https://cryptlex.com/pricing)).
- Own AWS backend: usage-based, likely small (**UNVERIFIED**).
- SideFX: $0. There is no programme to pay for.

### 5.4 Risks
- **False lockouts** (re-imaged lab PCs, fingerprint drift, clock changes, firewalled studios). These cost refunds and reputation. Mitigate with long offline grace periods, site files and manual reset.
- **Black-box bugs** (MaterialX/VOP/APEX), plus a support burden because users can't debug inside. Mitigate with clear error messages and a debug mode that is unlocked by licence.
- **Network recovery from the gzip:** the IP is not truly protected. Only the encrypted-payload trick and the EULA limit it.
- **Python ABI:** a future Houdini (free-threaded Python 3.14+?) may need a new build (**UNVERIFIED**).
- **Tier enforcement through `hou.licenseCategory()`:** an Indie user with access to an FX machine could use an Indie key there only if the check is wrong. Test every category.
- **Timeline:** 12 Jan is tight. Fallback: launch with black box + EULA + subscription-gated downloads (model A enforced only by delivery), and turn the gate on in a 1.1 update.

### 5.5 Test plan (prove it before launch)
1. **Black-box survey:** black-box all ~150 HDAs in batch; list failures (VOP/MaterialX/APEX); diff cook output against the open versions (point count and bounding box).
2. **Tamper tests on our own assets:** for each defence, confirm the outcome. (a) PythonModule patch → no effect, because no logic lives there. (b) Fake `abcore` on `sys.path` → the cook produces an error or garbage, not valid output. (c) Delete or swap the licence file → clean error. (d) Clock set back → blocked. (e) Copy the licence file to a second machine → fingerprint mismatch.
3. **Tier matrix:** FX, Core, Indie, Education, Apprentice, Engine Indie, Engine commercial (UE). Check that each SKU behaves as specified and that `.hda` loads in every tier.
4. **Version matrix:** H20.5, H21 and H22 (Python 3.11 and 3.13 builds); Windows, Linux and macOS ARM; a black box made in H22 loading in older versions.
5. **Houdini Engine for Unreal:** cook, then bake; confirm the gate runs inside the Engine session and baked output needs nothing.
6. **Offline:** unplug the network for the full grace period, check expiry behaviour at the boundary, and run the request/response flow.
7. **USC lab:** deploy the site licence via the share on a re-imaged lab image, with a firewalled network.
8. **Farm:** hython/HQueue cook on ANM012's two-machine farm using a farm token.
9. **Expiry model A:** a licence with `maintenance_until` set in the past must still cook older builds and refuse newer builds.

---

## Unverified / ask SideFX
1. Is `hou.hdaLicenseType` / `ENABLE_LICENSED_ASSETS` a dead legacy path, or is a third-party asset-licensing programme planned? Is there any way today to issue Execute-only licences for one's own HDAs?
2. Is Orbolt being retired? Does it still issue copy-protected asset licences, and with what term or expiry options?
3. Can the H20 licensing public API ([notes](https://www.sidefx.com/docs/houdini/news/20/licensing.html)) be used by vendors to host their own product licences on the SideFX licence server?
4. Black boxes: is the gzip-plaintext network storage intended? Is there any plan to encrypt black-box contents and the PythonModule? Are black boxes made in H22 loadable in H20.5 and H21? Are the black-box failures with MaterialX/VOP/APEX fixed?
5. Do Apprentice, Education and Indie behave the same as FX with black-boxed `.hda` files and Python SOPs? Can Apprentice load third-party HDK DSOs?
6. EULA: may a vendor with an FX licence sell `.hda` assets that Indie/Apprentice users then load? Is a vendor-enforced tier check (via `hou.licenseCategory`) acceptable? May a vendor produce `.hdalc` builds?
7. macOS: does Houdini refuse unsigned or quarantined `.so`/`.dylib` Python extensions or DSOs, or does it inherit Gatekeeper behaviour?
8. Does a Python SOP gate cook inside Houdini Engine for Unreal/Unity sessions, and with outbound network access?

Other unverified items: the MOPs+ check mechanism; Axiom's licensing SDK and offline flow (Notion pages don't render); Keygen Std pricing; Cryptlex macOS arm64; whether CPython abi3 holds for Houdini's own Python builds; and whether the recovered gzip network re-imports as an editable asset (not attempted by design).
