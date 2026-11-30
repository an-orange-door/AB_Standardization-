<!-- draft: drafted 2026-11-25 — refresh of the 2023 Google Doc "What Is Important to Understand When First Learning 3D in Houdini"
- Kept the order (points → attributes → floats and vectors → point vs vertex normals) and the classroom observations.
- Corrected "primitives, which are single polygons with at least three points": polygons are one kind of primitive; curves, volumes and packed primitives are others (SideFX Geometry docs).
- Used Houdini's real attribute names alongside the plain-English ones: `P` (position), `N`, `Cd`, `uv`.
- Corrected "to be renderable we need at least Position, Normals and UVs": only position is strictly required; normals and UVs are what you need for good shading and textures, especially in a game engine.
- Added vertices properly (the original promised "we will get more into that later" and never did) and attribute precedence (vertex overrides point).
- Finished the empty last section ("Let's Talk About 3D Vectors").
- The "266 points" figure refers to the screenshot in the original; kept as "in my example".
-->

# What Is Important to Understand When First Learning 3D in Houdini?

When students start Houdini, they usually want to jump straight to the impressive stuff. What actually makes them fast later is understanding what geometry *is* in Houdini: points, primitives, vertices and the attributes that live on them. Every node you will ever use reads and writes these. This article walks through the ideas I make sure every new student has before anything else.

## Points, primitives and vertices

Houdini geometry is built from three things.

- **Points** are positions in space. On their own they are just a cloud.
- **Primitives** are the things built from points. A polygon is the most common primitive, but curves, volumes and packed primitives are primitives too.
- **Vertices** are the link between the two. A vertex is one corner of one primitive, and it refers to a point.

Polygons can't exist without points. But here is the part students miss: two polygons that share a corner share the *point*, while each has its own *vertex* at that corner. A cube has 8 points but 24 vertices — 6 faces with 4 corners each.

Turn on point numbers on a polygon sphere and look at the top. That is point `0`, and it is a single point. Every polygon around the pole connects to that one point, each through its own vertex. Why is that so important? Because some information belongs to the shared point, and some belongs to each polygon's corner. Keep that in mind — it comes back with normals and UVs.

## Attributes define everything

Attributes are named values stored on geometry. They can live on points, vertices, primitives, or on the whole geometry (Houdini calls that "detail"). We can make our own attributes and call them almost anything we want.

In my example sphere there are 266 points, and every one of them has a position. In Houdini, position is the attribute `P`. It is a vector that says where each point is in space, and it holds three values: X, Y and Z.

Houdini has several reserved attribute names that define geometry. The ones you'll use every day:

- `P` — position
- `N` — normal
- `Cd` — colour
- `uv` — texture coordinates

Strictly speaking, only position is needed for something to show up in a render. In practice, if you want correct shading and textures — and especially if the model is going to a game engine — you want at least position, normals and UVs.

When the same attribute exists at more than one level, the more specific one wins: a vertex attribute overrides a point attribute, which overrides a primitive attribute, which overrides a detail attribute.

## Floats, integers and vectors

In Houdini it is important to know what a float is and what a vector is. I am always surprised how many new students don't.

- A **float** is a number with a decimal place. `1.0` is a float, and so is `2.089`.
- An **integer** is a whole number. `1` is an integer. We treat `1.0` and `1` differently.
- A **vector** is a group of floats that belong together. Position is a vector of three floats. Houdini also has two- and four-value vectors — `uv` is stored as a vector, and rotations are often stored as a four-value `orient`.

Getting this wrong is one of the most common beginner errors in a wrangle: create a new attribute without telling Houdini its type, and it will be a single float, not the vector you expected.

## Why do we have point normals and vertex normals?

This is the concept that confuses most of my students. The idea is easy; remembering to set the right one is the problem I see the most.

**Point normals** give each point one direction. We mostly use them to *do* something. The most common example is Copy to Points: the copies line up with the normal of the point they land on.

**Vertex normals** are for rendering. Because each polygon has its own vertex at a shared point, vertex normals can point in different directions on either side of an edge. That is how you get a sharp edge on a model that also has smooth areas.

We talk about **hard** normals and **soft** normals. Hard normals give a faceted, flat-shaded surface. Soft normals give a smooth one. Put two copies of the same sphere side by side — one with hard normals, one with soft — and the difference is obvious, even though the geometry is identical.

The tool for this is the `Normal` SOP. Its cusp angle decides which edges stay sharp: edges where the faces meet at a steeper angle than the cusp angle get hard normals, flatter ones get soft. And it is the same story as UVs: a sharp edge needs a point to carry two different values, which only vertex attributes can do.

## Let's talk about 3D vectors

A vector is more than three numbers. It is a direction and a length. Once you see it that way, half of procedural modeling becomes vector work.

- `P` is a vector from the origin to the point.
- `N` is a direction, usually with a length of 1 — a *normalized* vector.
- Subtract one position from another and you get the vector between them: its direction is where B is from A, and its length is the distance.
- Multiply a normal by a number and add it to `P`, and you have moved the point along its normal. That one line — `@P += @N * 0.1;` in a Point Wrangle — is a "push" deformer.

The `@` in that line is how VEX reads and writes attributes. `@P` is the point's position and `@N` is its normal. You don't need to be a programmer to use it. One line like this, understood properly, teaches you more about 3D than any menu.

## Where to go next

Once points, primitives, vertices and attributes make sense, the rest of Houdini follows the same pattern: every node is reading some attributes and writing others. Turn on the Geometry Spreadsheet, click through a network, and watch the attributes change. That habit, more than anything else, is what turns a beginner into a Houdini artist.

---

The AssetBash tools are built on these same basics — named attributes on points and primitives — which is what lets them carry materials and instancing data cleanly into Unreal.

## Sources checked (Nov 2026)

- SideFX, Geometry attributes (Houdini 22.0): https://www.sidefx.com/docs/houdini/model/attributes.html — `P`, `N`, `Cd`, `uv`, `orient`; attribute precedence (vertex → point → primitive → detail).
- SideFX, Geometry types / primitives: https://www.sidefx.com/docs/houdini/model/primitives.html — polygons, packed primitives, volumes and others are all primitive types.
- SideFX, Normal SOP: https://www.sidefx.com/docs/houdini/nodes/sop/normal.html (cusp angle).
- The cube point/vertex count and the vector arithmetic are standard geometry, not version-dependent.
