<!-- draft: drafted 2026-11-25 — refresh of the 2023 Google Doc "All About UVs - How to master UV Mapping in Houdini"
- FIXED the UV-channel numbering slip. 2023 said "The first UV Channel will be uv2, and the next one will be uv1, then uv2". Houdini names the first UV attribute `uv`, the second `uv2`, then `uv3`, and so on. Houdini Engine for Unreal reads `uv` plus `uv2`..`uv8`; Unreal counts its channels from 0, so `uv` lands in UV0 and `uv2` in UV1, the usual lightmap channel.
- UV Unwrap description corrected to what the H22 docs say (least-distortion plane per primitive, then islands laid out without overlap), instead of "an imaginary box".
- UV Flatten section: UV Pelt is NOT deprecated in Houdini 22 (it is still documented); reworded. Added UV Auto Seam for procedural seams (named in the UV Flatten docs).
- UDIM section rewritten: tiles are numbered from 1001, ten across in U, then the next row up in V (1011). Removed the "tile 0 / 100 textures" description.
- Finished the two sections that stopped mid-sentence (UV Transform; point vs vertex UVs).
- Removed the SEO header block (title/keywords/meta/excerpt; its meta text was about road generators), the "watch the video below" line (no video attached) and the unlinked Normals-tutorial reference (now points to the companion article).
-->

# All About UVs: How to Master UV Mapping in Houdini

As a university professor, I notice two things when it comes to teaching UV mapping. The first is that no one likes making UV maps. The second is that most students have never heard of UDIMs. This article covers the UV strategies I actually use in Houdini — and why, in Houdini, you can mostly stop worrying about UVs once the network is set up.

## What are UVs and why do I need them?

The easiest way to think about UVs is that they are a flattened 2D version of your geometry. If you want to apply a texture map that follows the surface of a model, you need UVs.

The quickest way to get them is the UV Unwrap SOP in Houdini, or Automatic Mapping in Maya. They work in a similar way: the model is cut into pieces by projecting each part onto a set of planes, and the pieces are laid out flat. In Houdini's case, UV Unwrap projects each primitive onto the plane that distorts it least, joins neighbours that use the same plane into islands, and then arranges the islands so they don't overlap.

That works perfectly on a box and less well on a curved shape. Put UV Unwrap on a box and on the Utah Teapot and you'll see it: the box gets clean UVs, the teapot gets stretching and a lot of small islands.

## Why is Houdini better than Maya for UVs?

There are two questions I always ask a new Houdini student with a Maya background. "What if you never had to worry about making UV maps?" And: "How often do you have to redo your Automatic Mapping?"

In Houdini, the UV nodes sit at the end of the network. If the geometry upstream changes, the UVs update with it. In Maya, every geometry change means redoing the mapping. It only takes a few seconds, but those seconds add up. I call this a quality-of-life issue.

A typical end of a Houdini modeling network looks like this:

1. `UV Unwrap` (or `UV Flatten`) — create the UVs
2. `UV Layout` — pack the islands into the 0–1 square (or into UDIM tiles)
3. `Normal` — set the shading normals, so the renderer knows how smooth or faceted the surface is

If you aren't sure what normals are yet, read the companion article, *What Is Important to Understand When First Learning 3D in Houdini*.

## Nodes for creating UVs in Houdini

UV Unwrap plus UV Layout covers most of what I do. Sometimes you need something more specialised.

### UV Texture SOP

UV Texture and UV Project are very similar, with one major difference. Both can project UVs orthographically — usually straight down the X, Y or Z axis. UV Texture does it automatically. UV Project has to be "initialized", which means pressing a button every time the geometry changes. Forget it. Use UV Texture.

UV Texture has several other projection types. The Utah Teapot is a good test because it has an organic shape and because it is a Bezier (NURBS) surface. NURBS and Bezier surfaces are mathematically defined, so their UVs are always square and always sit in 0–1 space. That is what the **Rows and Columns** method is for: NURBS surfaces and curves.

The other methods:

- **Polar** — for wrapping spheres
- **Cylindrical** — for cylindrical shapes
- **Face** — UVs matched per polygon
- **Uniform Spline** — for curves with even-length segments
- **Average Spline** — distributes UVs along the curve as an average
- **Arc Length Spline** — measures the real distance between the uneven points of a curve
- **Perspective From Camera** — projects UVs from a camera you choose. This is camera mapping, the classic matte-painting technique.

### UV Project SOP

See above. It works, but the Initialize button breaks the procedural chain.

### UV Flatten SOP

UV Flatten unfolds your geometry with as little distortion as it can. You give it seams — edges, usually in an edge group — and it flattens each piece. This is the node for faces, clothing and anything organic. (UV Pelt, the older node, is still in Houdini, but UV Flatten is what I use.)

UV Flatten does not add seams on its own. You can cut them by hand, which isn't procedural, or put a `UV Auto Seam` SOP in front of it to generate a seam edge group. Auto seams are a good start, but they aren't 100% reliable on every shape, so check the result.

### UV Transform SOP

UV Transform moves, rotates and scales UVs, just like a Transform SOP does for points. I use it to nudge an island, to fix the direction of a texture, or to shift a piece of a model over into another UDIM tile.

## Multiple UV channels

Geometry can carry more than one set of UVs. Maya calls these UV Sets. In Houdini, every UV SOP has a parameter for the name of the attribute it writes, and that name is the channel.

**The first UV channel is `uv`, the next is `uv2`, then `uv3`, and so on.**

This matters when you go to a game engine. Houdini Engine for Unreal reads `uv` and the extra channels `uv2` up to `uv8`. Unreal counts its UV channels from 0, so `uv` becomes UV channel 0 (your textures) and `uv2` becomes UV channel 1 — which is where Unreal usually expects the lightmap. Don't call the second set `uv1`: the Unreal plug-in documents `uv2` to `uv8` for the extra channels. A common setup is a UV Unwrap + UV Layout writing `uv` for texturing, then a second UV Layout writing `uv2` with generous padding for the lightmap.

## When do I use point UVs and when do I use vertex UVs?

This is one of the more confusing choices. For final geometry output, you almost always want **vertex** UVs. When you want to work on the UVs as point data, you want **point** UVs.

Take a polygon sphere. To lay it out flat, it has to be cut along a seam. The points along that seam are shared by polygons on both sides — but on the flat UV map, the two sides sit at opposite edges. One point needs two different UV values. A point attribute can only hold one value per point; a vertex attribute holds one value per polygon corner. That is why UV Unwrap writes vertex UVs.

Point UVs are fine when the surface has no seams, or when you are deliberately treating UVs as point data — for example in a wrangle that runs over points. You can convert between the two with `Attribute Promote`. Just remember that promoting seamed vertex UVs to points will average across the seam and break it.

## How do I use UDIM texture mapping?

A single UV map is the 0–1 square. With UDIMs, that square is the first tile of a grid, and each tile can carry its own texture.

The tiles are numbered from **1001**. The first tile, 0–1 in U and V, is 1001. Move one square to the right and you're in 1002. A row is ten tiles wide (1001–1010). The eleventh tile, 1011, wraps back to the first column, one row up in V. So the tile number is `1001 + u + 10 × v`, where u and v are the tile's column and row.

In a file name, Houdini uses the `<UDIM>` token — `wall_basecolor.<UDIM>.exr` — and swaps in the tile number when it loads.

Why bother? If you are texturing an object in Substance Painter and one 4K map isn't enough detail, UDIMs let you spread the object across several 4K tiles instead of one ever-bigger texture. UV Layout can pack islands into UDIM tiles directly.

One caution for real-time work: check that your engine and material setup support UDIMs before you commit to them. For many game assets, a single 0–1 layout plus a lightmap channel is still the right call.

---

Most of the AssetBash tools set up UVs this way at the end of the network — 0–1 or UDIM for texturing, plus a lightmap channel — so they stay correct when you change the parameters.

## Sources checked (Nov 2026)

- SideFX, UV Unwrap SOP (Houdini 22.0): https://www.sidefx.com/docs/houdini/nodes/sop/uvunwrap.html — least-distortion plane per primitive; generates vertex UVs; writes `uv`.
- SideFX, Geometry attributes: https://www.sidefx.com/docs/houdini/model/attributes.html — `uv` is the conventional texture-coordinate name, on points or vertices; extra UV slots are used for lightmaps.
- SideFX, UV Texture SOP (projection methods listed above) https://www.sidefx.com/docs/houdini/nodes/sop/texture.html · UV Project SOP (Initialize) https://www.sidefx.com/docs/houdini/nodes/sop/uvproject.html · UV Transform, UV Layout, UV Auto Seam, Attribute Promote pages all present in the 22.0 docs.
- SideFX, UV Flatten SOP: https://www.sidefx.com/docs/houdini/nodes/sop/uvflatten.html — "will not automatically add seams"; UV Auto Seam.
- SideFX, UV Pelt SOP: https://www.sidefx.com/docs/houdini/nodes/sop/uvpelt.html — still documented, no deprecation notice.
- SideFX, Houdini Engine for Unreal — attributes: https://www.sidefx.com/docs/houdini/unreal/attributes.html — `uv`, "additional uv channels X from (2..8)", limited by Unreal's MAX_STATIC_TEXCOORDS (8).
- Epic, Generating Lightmap UVs: https://dev.epicgames.com/documentation/en-us/unreal-engine/generating-lightmap-uvs-in-unreal-engine — Source/Destination Lightmap Index, Lightmap Coordinate Index.
- SideFX, UDIM (Solaris docs): https://www.sidefx.com/docs/houdini/solaris/udim.html — first tile 1001, max 10 tiles across in U, 1011 wraps one row up.
- Foundry Mari, Using UDIM values: https://learn.foundry.com/mari/Content/user_guide/working_with_patches/using_udim_values.html — `1001 + u + (10 * v)`.
