<!-- draft: drafted 2026-11-25 — refresh of the 2023 Google Doc "How to Install the Houdini Engine Plug-In for Unreal Engine"
- Versions: Houdini 19.5.368 / UE 5.0 → Houdini 22.0 and UE 5.7 / 5.8. Latest plug-in release on GitHub is v4.0.4 (20 Nov), built against Houdini 22.0.508 for UE 5.8 and 5.7 (Windows + Apple Silicon macOS). The previous line, v3.0.x, targets Houdini 21.0.
- Paths updated to the current SideFX docs: plug-in ships under `Side Effects Software\Houdini Engine\X.Y.Z\U.E` (new Houdini Installer, "Unreal Plug-in" option) or `Houdini X.Y.Z\engine\unreal\U.E` (old installer); copy to `...\Plugins\Runtime\HoudiniEngine` in either the engine or the project.
- Kept Jordan's recommendation (per-project install is best) — SideFX now recommends the same for Epic Launcher builds of Unreal.
- Fixed the headings, which said "Installing Unreal Engine" where they meant installing the plug-in.
- Added: matching the plug-in to the Houdini build, Start Session / Installation Info checks, the Use Custom Houdini location setting, and the free Houdini Engine for Unreal licences.
- Runtime section rewritten against SideFX's Packaging page: Houdini Asset Actors can be cooked into a packaged build (plug-in built into the runtime), only their outputs are visible, and baking removes the dependency. The 2023 wording implied more than that.
- houdini.env section: corrected example (2023 had `D::\`), added the `;&` default-path token and the houdini.env location.
-->

# How to Install the Houdini Engine Plug-In for Unreal Engine

Houdini Engine is what lets you use a Houdini Digital Asset (HDA) inside Unreal: drop it in a level, change its parameters, and Houdini rebuilds the geometry in the background. Installing it comes down to one decision — do you install the plug-in once for the whole engine, or inside each project? — plus making sure the plug-in matches your Houdini version. Here is how I set it up, updated for Houdini 22 and Unreal Engine 5.7 / 5.8.

## Match the plug-in to your Houdini build

The plug-in is built against one specific Houdini build, and it has to match the Houdini you have installed. This is the cause of most "it won't connect" problems.

As of November 2026, the latest release on the Houdini Engine for Unreal GitHub page is **v4.0.4**, built against **Houdini 22.0.508**, with binaries for **UE 5.8 and UE 5.7** on Windows and Apple Silicon Macs. If you are still on Houdini 21.0, the v3.0.x releases are the ones built for it.

You can get the plug-in two ways:

- **With Houdini.** In the Houdini Installer, turn on **Unreal Plug-in** in the Preferences window before you install. It lands in `C:\Program Files\Side Effects Software\Houdini Engine\X.Y.Z\U.E\HoudiniEngine`, where `X.Y.Z` is your Houdini version and `U.E` the Unreal version. (With the old-style installer it is under `Houdini X.Y.Z\engine\unreal\U.E` instead.)
- **From GitHub.** Download the zip from the releases page of `sideeffects/HoudiniEngineForUnreal` that matches your Houdini build and Unreal version. This is the route on macOS.

Either way, what you want is the folder called `HoudiniEngine`.

## Option 1: install for the whole engine

There are really only two good reasons to install the plug-in this way. One, you are working on a single machine on personal projects. Two, you use Houdini Engine on every project.

Copy the `HoudiniEngine` folder into the engine's runtime plug-ins folder:

```
C:\Program Files\Epic Games\UE_5.7\Engine\Plugins\Runtime\HoudiniEngine
```

Every project opened with that version of Unreal now has Houdini Engine available. The downside is that the plug-in lives outside your project — nobody else who opens the project gets it, and when you update Houdini you have to remember to update the engine copy too.

## Option 2: install per project (recommended)

This is the best option, and SideFX now recommends it too if you use Unreal from the Epic Games Launcher rather than building it from source. It is also simple.

1. Open your Unreal project folder (the one with the `.uproject` file).
2. If there isn't one already, create a `Plugins` folder, and inside it a `Runtime` folder.
3. Paste the `HoudiniEngine` folder in, so you end up with:

```
MyProject\Plugins\Runtime\HoudiniEngine
```

The plug-in now travels with the project. Put it in source control with everything else, and everyone on the team opens the project with the same version.

## Check that it works

1. Open the project. You should see a **Houdini Engine** menu in Unreal's main menu bar.
2. Choose `Houdini Engine > Start Session`. A "Houdini Engine session connected" message appears in the bottom-right corner.
3. If the session fails, open `Houdini Engine > Installation Info` and compare the Houdini version the plug-in was **built with** against the one it is **running with**. If they don't match, install the matching plug-in or Houdini build.
4. If you have more than one Houdini installed, go to `Houdini Engine > PluginSettings`, turn on **Use Custom Houdini location**, and point it at the right version's `bin` folder, for example `C:\Program Files\Side Effects Software\Houdini 22.0.508\bin`. Restart Unreal after changing it.

On licences: SideFX gives commercial customers Houdini Engine for Unreal and Unity licences for free — up to 10 per studio from the SideFX website.

## Can I keep HDAs in a packaged game?

It used to be that the plug-in couldn't be part of a runtime build, so everything had to be baked out to regular Unreal assets before you packaged. That is no longer the case.

If your levels contain Houdini Asset Actors, the plug-in can be built as part of the runtime build. The Houdini Asset Actors are cooked and packaged with the level. In the game they are invisible — only their outputs (the meshes, instances and so on) are there.

To be clear about what that means: it does **not** mean your game can run Houdini and rebuild an HDA at runtime. What it means is that you can leave your world-building assets as HDAs. You don't have to bake everything to `.uasset` files and lose the procedural setup just to make a build. Imagine working on a project that has already shipped and is still in development: you can keep developing with your HDAs, build the executable, and keep your HDAs.

Baking is still there when you want it. Baking replaces the Houdini assets with native Unreal actors, which removes the dependency on the plug-in entirely. The trade-off is that baked content is no longer procedural, so I only bake when the content is final.

## Keeping track of your HDAs with houdini.env

If you work across machines or over a network, use the `houdini.env` file to tell Houdini where your HDAs live, so every machine finds the same library.

The file is in your Houdini user folder — on Windows, `%HOME%\houdini22.0\houdini.env` (usually under `Documents`). Add your folder to `HOUDINI_OTLSCAN_PATH`. Put `&` at the end: it stands for Houdini's default search path, so you add your folder without losing the built-in ones.

```
HOUDINI_OTLSCAN_PATH = "//MyServerName/HDA_Library;&"
```

or, for a local drive:

```
HOUDINI_OTLSCAN_PATH = "D:/HDA_Library;&"
```

I always recommend full network paths (`//server/share`) over the drive letter of a mapped network drive. Both will work, but a mapped letter can be different — or missing — on another machine. Whether the Houdini Engine session that Unreal starts reads the same `houdini.env` as your Houdini session depends on your setup; check it once with `Installation Info` and a test HDA [check].

---

All of the AssetBash tools are HDAs set up this way: installed once, found through the scan path, and usable in Houdini or in Unreal through Houdini Engine.

## Sources checked (Nov 2026)

- SideFX, Install Houdini Engine for Unreal (Houdini 22.0 docs): https://www.sidefx.com/docs/houdini/unreal/install_houdiniengine.html — installer "Unreal Plug-in" option; default paths; `Plugins\Runtime\HoudiniEngine` in engine or project; project directory recommended for Epic Launcher builds; Start Session, Installation Info, Use Custom Houdini location.
- GitHub, sideeffects/HoudiniEngineForUnreal README: https://github.com/sideeffects/HoudiniEngineForUnreal — plug-in version must match the Houdini version; source targets UE 5.8 / 5.7 / 5.6; binaries for the latest two UE5 releases, linked to the latest production Houdini build.
- GitHub releases: https://github.com/sideeffects/HoudiniEngineForUnreal/releases — v4.0.4 (20 Nov, Houdini 22.0.508, UE 5.8 + 5.7, Windows and macOS arm64); v3.0.7 (28 May, Houdini 21.0.729).
- SideFX, Packaging (Houdini Engine for Unreal): https://www.sidefx.com/docs/houdini/unreal/packaging.html — plug-in built into the runtime build; assets invisible except for outputs; baking removes the dependency.
- SideFX, Houdini Engine plug-ins: https://www.sidefx.com/products/houdini-engine/plug-ins/ — free Unreal/Unity licences for commercial customers, up to 10 per studio.
- SideFX, Setting environment variables: https://www.sidefx.com/docs/houdini/basics/config_env.html — houdini.env locations; `&` = the default path (`/mypath;&;`).
- SideFX, Environment variables: https://www.sidefx.com/docs/houdini/ref/env.html — `HOUDINI_OTLSCAN_PATH`.
- Epic, Unreal Engine 5.8 release (June 2026): https://www.unrealengine.com/news/unreal-engine-5-8-is-now-available
