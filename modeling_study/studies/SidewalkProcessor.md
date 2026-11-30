# Study: AB::SidewalkProcessor::1.0 (the "decorating" pattern)

Source `Sops/CityHelpers/AB.SidewalkProcessor.1.0.hda`, 72 nodes, flat at root. Description
`networks/SidewalkProcessor.md`; check `networks/SidewalkProcessor.check.md`: FAIL 0, REVIEW 4 (**all dead**),
INFO 3 (all dead). Pass 2, group C.

## 1. What it makes
No geometry. It takes a city's sidewalk curves/surfaces and emits three **instance point clouds** — street
lights, fire hydrants, street weeds — each point carrying an Unreal static-mesh path, written to disk by
three `rop_alembic` nodes (`TB_PBC_StreetLights`, `TB_FireHydrants_02`, `TB_PBC_StreetWeeds`,
`filename $JOB/abc/PCB/$OS.pbc`). **`output0` has no input**: the SOP output is empty and every chain is
"dead" to the checker, which is why all findings are tagged dead. The `TB_` prefix ties it to the T-Bone
city (inference from naming).

## 2. Interface
One parm: `objpath1` "Object 1", default `../../SidewalksOut1`, read by `object_merge1` via
`chsop("../objpath1")`. Everything else is typed: spacings 10 m / 20 m, keep 1-in-20, length thresholds 12 and
200, coverage 0.03, seeds 0 (`sort1`) and 5343 (`scatteralign2`), asset lists in VEX.

## 3. How it finds where to place things (three decorating recipes)
**Common front end (edges of blocks):** `object_merge1` → `null2` → `delete1` keeps group **`OutsideCurve`**
→ `facet2` → per piece `fuse1` (tol 6) → `ends1` (open) → `facet1` → `convert1` → `carve1`
(`allubreakpoints on`: **every block edge becomes its own 2-point segment**) → per piece
`primitivewrangle1` writes `f@length` (distance of the 2 points, fallback `measuredperimeter`) →
`GroupSmallPrims` (`@length < 12`) deleted with `group1` → `GroupMediumrims` (`@length < 200`) deleted
(`delete7`, and again `delete5` via `__dot1`) → **only edges ≥ 200 m survive** (inference: avenue frontages).
**Street lights (regular spacing, facing the street):** `facet5` → `primitive1` scale 0.9 about centroid
(**pull 5% back from each corner**) → `resample2` (`length 20`) → `grouprange1` → `attribdelete3` →
`polyextrude2` (translate `0 10 0`: curve → vertical ribbon) → `facet4` → `normal2` (point normals =
**the ribbon's side normal, i.e. perpendicular to the kerb**) → `add3` (keep points only) →
`groupexpression1` `@P.y > 3` deleted (keep the ground row) → `attribwrangle8` (asset) →
`attribwrangle9` `@orient = quaternion(lookat(@N, {0,0,0}, {0,1,0}))` → `transform2 scale 100` → ROP.
**Fire hydrants (sparse random along the kerb):** `delete5` → `resample1` (`length 10`) →
`orientalongcurve1` (Z axis out) → `sort1` (`ptsort seed`, `pointseed 0`: shuffle) → `KeepPts1` (grouprange
`selecttotal 20`: **1 of every 20 shuffled points**) → `add1` → `attribdelete4` → `delete2` (`KeepPts*`) →
`groupdelete1` → `attribwrangle3` (asset) → `attribdelete5` → `transform54 scale 100` → ROP.
**Weeds (area scatter on the paving, minus hero areas):** `grid2` (4096 x 4096 m, 200 x 200) → `color2` →
`polyextrude3` (front group) → `boolean1` subtract `object_merge2` (`../../SidewalksOut`, `transform4 sy 10`,
`mirror1` in Y, `fuse2`, `transform5 ty -$CEY` = a thick slab of the sidewalks) → `delete3` keep
`extrudeFront` → `DeleteStreets` = points inside the bounding object `HeroAreasIn3` (`../../HeroAreas`,
`boundtype usebobject`) → `color1/3` → `delete14` keep `DeleteCurves DeleteStreets` → `scatteralign2`
(`coverage 0.03`, radius 2–3, seed 5343, `radiusattrib scale`) → `attribwrangle4 v@scale = @pscale` →
`attribwrangle11 @N = {0,1,0}` → `attribwrangle10` (asset) → `transform6 scale 100` → ROP.

## 4. How it emits instances
Each chain ends in points with `s@unreal_instance` (a `StaticMesh'/Game/...'` path picked by
`i@index = floor(@rand * len(assets))`) and `s@sub_type` (`"StreetLights"`, `"fire_hydrant"`,
`"StreetWeeds"`), plus `p@orient` (lights) or `v@scale` + `@N` (weeds); positions ×100 (metres → Unreal
centimetres). This is the Houdini-Engine instancer attribute convention (inference) delivered as point caches.

## 5. How it stays procedural / findings
No hand edits: placement is entirely derived from the input (edge length tests, resample spacing, shuffled
pick, boolean area, bounding object). Checker R1 `scale 100` (x3) — **acceptable**, a unit conversion,
though it should be a parm/`MaterialStyle`-like engine switch; R1 `transform4 sy 10` — acceptable (slab
thickening for a boolean). Real problems the checker cannot see:
- **`@rand` is never authored in this tool** (no randomize node upstream of the three asset wrangles). If the
  input lacks `rand`, `@rand` reads 0 and every point gets `assets[0]` (the VEX `@rand` trap).
- Inputs are reached by **object-merging sibling nodes by name** (`../../SidewalksOut`, `../../HeroAreas`,
  default `../../SidewalksOut1`) — the HDA only works inside one specific scene layout.
- `DeleteCurves` is consumed by `delete14` but created nowhere in the asset.
- `$JOB/abc/PCB` output path: not an AB variable (H6 lists `$ASSETBASH`/`$HIP`).

## 6. Output contract
SOP output: empty. Files: three Alembic point caches with `unreal_instance`, `sub_type`, `index`,
`orient`/`scale`/`N`. **Asset paths are Megascans** (`/Game/Megascans/3D_Assets/Fire_Hydrant_00..02`,
`3D_Plants/Basket_Grass`, `Deadshrub_02`, `Toad_Rush`, `Dry_Grass`) and one kit lamp
(`/Game/Prop/Kit_StreetLamp_A/...`): Megascans is not redistributable — cannot ship as is.

## 7. Idioms (candidate decorating patterns)
**Explode edges to segments + length attribute + threshold groups** · **shrink-about-centroid to keep
clear of corners** · **resample by length = spacing** · **extrude a curve upward and read the side normal as
the facing direction** · **shuffle (`sort` by seed) + grouprange 1-of-N = sparse random pick** · **area =
big grid minus boolean of the inputs, minus a bounding object** · **asset choice as a string array indexed
by `@rand`**.

## 8. Weak spots
SOP output empty (cannot be nested or chained); scene-name coupling; unwired `delete12`
(`@name=SidewalkGrids`) shows an abandoned zone-based input; 4096 m grid regardless of city size.

## 9. Cross-tool contract
(a) No nested HDAs. (b) Consumes: group **`OutsideCurve`**, `@name=SidewalkGrids` (unwired), group
`DeleteCurves`, point `rand` (implicit), and deletes upstream attribs it knows about — point
`BlockNumber bld_id colorid id`, vertex `uv`, prim `Cd length name SidewalkWidth`. **Producer identified:
AB::CityGridGenerator 1.4** — its `GenerateCurves/OutsideCurve` group (output 3 `OutputCurves`),
`DivideSidewalks/SidewalkGrids` name, root `attribcreate6` `SidewalkWidth` (class left at the node default — inference: point, while
SidewalkProcessor deletes it from prims) and `attribwrangle1`
`i@BlockNumber` are exactly these strings (`bld_id`/`colorid`/`id` are not on CityGrid's curve output —
inference: copied delete lists). Scene nodes `SidewalksOut`, `SidewalksOut1`,
`HeroAreas`. (c) Emits `s@unreal_instance`, `s@sub_type`, `i@index`, `p@orient`, `v@scale`, `@N` on points;
no `s@name`.

## 10. Lessons for a new decorating tool in Jordan's style
- Generalise as: **input run/surface → candidate points (resample spacing / scatter coverage) → filters
  (length, height, bounding mask) → orientation (side normal / orientalongcurve) → asset pick → points out**.
- Take the run/surface and exclusion masks as SOP inputs, not sibling object merges; output the points on
  `output0` (and optionally write caches).
- Author `rand` (seeded `attribrandomize`) in the tool; expose spacing, keep-ratio, coverage and seeds.
- Make the asset list data (CSV/parm multiparm) and emit both `unreal_instance` and a Houdini instance path.
