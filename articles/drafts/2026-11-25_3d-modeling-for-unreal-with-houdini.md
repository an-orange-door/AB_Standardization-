<!-- draft: drafted 2026-11-25 — refresh of the 2023 Google Doc "3D Modeling for Unreal Engine with Houdini: How to create versatile tools"
- Kept the four topics (LODs, lightmaps, packed primitives, terrains) and the terrain bullet list. Removed the SEO header block (title/meta/keywords).
- LODs: named the node (PolyReduce SOP) and the actual group convention the Unreal plug-in reads (`lod_` prefix, e.g. `lod_0`, `lod_1`) plus `lodX_screensize`. Added Nanite (UE5): Nanite static meshes need no authored LODs, but Nanite doesn't support VR stereo rendering, forward rendering or translucent materials, so LODs still matter there.
- Lightmaps: tied "UV1" to Houdini's `uv2` (Unreal counts channels from 0; see the UV article fix). Added Epic's advice to turn off Generate Lightmap UVs when not baking, and `unreal_lightmap_resolution`. The claim that Lumen "might not work" for VR/AR is kept as Jordan's caution but marked [check] — I could not confirm Lumen's VR support status on a live Epic page.
- Packed primitives: added what the plug-in does with them (instancers; attributes before packing go to the mesh, after packing to the component; keep LOD geometry unpacked).
- New short section on collision (group names the plug-in reads) — it is part of "optimizing for Unreal" and was missing.
- Terrains: added the plug-in's landscape layer attributes; recommended landscape sizes marked [check].
-->

# 3D Modeling for Unreal Engine with Houdini: How to Create Versatile Tools

When we build 3D models for Unreal Engine, we have to optimize the geometry — and "optimize" can mean several different things. The good news is that in Houdini, almost all of it can be built into the tool itself, so every model that comes out is already game-ready. Here are the things I set up in every Houdini asset that is going to Unreal, updated for Houdini 22 and Unreal Engine 5.7 / 5.8.

## Level of detail (LOD) models

Unreal understands level of detail models, or LODs: versions of the same model with fewer and fewer polygons, swapped in as the object gets smaller on screen.

This is something we can automate in Houdini. The `PolyReduce` SOP reduces a model to a percentage of its polygons (or a target count) while keeping its shape. Run it two or three times at different percentages and put each result in its own group. The Houdini Engine plug-in reads groups that start with `lod_` as LOD levels — so `lod_0` for the full model, `lod_1`, `lod_2` and so on. If you want control over when each level switches, add a detail attribute like `lod1_screensize`; otherwise Unreal works the screen sizes out for you.

One rule: keep the geometry inside the LOD groups unpacked. Packed geometry becomes a separate instancer, not an LOD level.

### What about Nanite?

Since UE5, Nanite has changed this picture for a lot of geometry. Nanite static meshes don't use LODs at all — Unreal handles the detail automatically. For a dense, opaque prop on PC or console, turning on Nanite is often the better answer than authoring LODs.

But Nanite has limits. It doesn't support stereo rendering for VR, the forward renderer, or translucent materials. So if your project is VR, uses forward shading, or has glass and other translucent surfaces, you still need real LODs — and having them built into the tool means you never have to think about it.

## Lightmaps

Unreal has real-time global illumination with Lumen. But Lumen might not fit every application — VR and mobile in particular [check] — and in those cases you may need to bake the lighting instead.

Light baking is the process of rendering the lighting onto the geometry, using special texture maps called lightmaps. A lightmap needs its own UV layout, where no two islands overlap and there is padding around every island. In Unreal that layout normally lives on the second UV channel, **UV1** (Unreal counts from 0).

Unreal can generate lightmap UVs when you import a mesh. But you can also provide your own, which usually packs better. In Houdini, that means writing a second UV attribute named `uv2` — Houdini Engine maps `uv` to Unreal's UV0 and `uv2` to UV1. The `UV Layout` SOP is built for this: it packs islands as tightly as it can, and you control the padding. You can also set `unreal_lightmap_resolution` on the geometry to choose the lightmap resolution per mesh.

And if your project doesn't bake lighting, Epic's own advice is to turn off **Generate Lightmap UVs** — on dense meshes the extra UV channel adds import time and data for nothing.

## Packed primitives

Packed primitives are a way of wrapping geometry up so Houdini can treat a whole piece as a single primitive. Copies of the same packed piece share one copy of the geometry, which is far more efficient.

This does take a little technical care. Make sure each piece has a correct `name` attribute, then use either an `Assemble` SOP or a `Pack` SOP.

In Unreal, packed primitives are how you get instancing. Houdini Engine turns repeated packed pieces into instanced meshes instead of thousands of separate copies. One detail that catches people out: attributes you create *before* packing go onto the generated mesh, and attributes you create *after* packing go onto the generated component or actor. Put material and mesh settings inside the pack, and per-instance settings outside it.

You can read more about packed primitives on the SideFX website: https://www.sidefx.com/docs/houdini/model/packed.html

## Collision

Collision is part of optimizing too. The plug-in reads collision from group names, so the tool can build it:

- `collision_geo_simple_box`, `collision_geo_simple_sphere`, `collision_geo_simple_capsule` — simple shapes fitted to the group
- `collision_geo_ucx` — convex hulls you model yourself
- `collision_geo` — complex (per-polygon) collision

Add the prefix `rendered_` to any of them if you want that geometry visible as well as used for collision.

## Terrains in Unreal Engine

Terrain in Unreal is built from a heightfield — a special kind of volume that is only two-dimensional. You can sculpt terrain inside Unreal, and it has several brushes for it. Houdini has a large set of heightfield tools, though, and if you build the terrain as a Houdini Digital Asset and bring it into Unreal, the plug-in turns the heightfield into a Landscape. This workflow has several advantages:

- **We can define our own terrain layers** for the Landscape Material. Each heightfield mask layer becomes a landscape paint layer, and attributes such as `unreal_landscape_layer_min` / `unreal_landscape_layer_max` keep the values consistent from tile to tile.
- **We can create layers that drive procedural foliage** — grass and scatter maps placed by the same masks.
- **We can run erosion in Houdini.** `HeightField Erode` simulates hydraulic and thermal erosion over the whole terrain, and it also outputs layers such as `flow`, `sediment` and `debris` that make excellent masks.
- **We can make custom masks from the shape of the land** — slope, height, direction (which way a slope faces) and others.

One practical tip: build the heightfield at one of Unreal's recommended landscape sizes, such as 505, 1009, 2017, 4033 or 8129 samples on a side [check], so the landscape components line up without resampling.

## Build it into the tool

Every one of these — LODs, lightmap UVs, packing, collision, terrain layers — is a few nodes at the end of a network. Build them once into an HDA and every model that tool makes is ready for Unreal. That's the whole idea of a versatile tool, and it is how the AssetBash tools are put together.

## Sources checked (Nov 2026)

- SideFX, Houdini Engine for Unreal — attributes and groups: https://www.sidefx.com/docs/houdini/unreal/attributes.html — `lod_*` group prefix, `lodX_screensize`, "make sure the geometry inside of each LOD group is not packed"; `uv` / `uv2..8`; `unreal_lightmap_resolution`; packed-primitive attribute rule; collision group names; landscape layer attributes.
- SideFX, PolyReduce SOP (22.0): https://www.sidefx.com/docs/houdini/nodes/sop/polyreduce.html — "Percent to keep" / target count.
- SideFX, Packed primitives: https://www.sidefx.com/docs/houdini/model/packed.html
- SideFX, HeightField Erode: https://www.sidefx.com/docs/houdini/nodes/sop/heightfield_erode.html · Pack / Assemble SOPs present in the 22.0 docs.
- Epic, Nanite Virtualized Geometry: https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine — no LODs for Nanite static meshes; unsupported: forward rendering, VR stereo rendering, translucent materials; disable Generate Lightmap UVs when not using baked lighting; Nanite supports Lumen.
- Epic, Generating Lightmap UVs: https://dev.epicgames.com/documentation/en-us/unreal-engine/generating-lightmap-uvs-in-unreal-engine
- Not verified live: Lumen's support status on VR / mobile; Unreal's recommended landscape sizes — both marked [check].
