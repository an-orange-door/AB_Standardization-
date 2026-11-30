# Study: AB::RoadTerrainGenerator::2.9 — a road draped on a heightfield, with automatic bridges

Source `Sops/WorldBuilding/AB.RoadTerrainGenerator.2.9.hda`, 589 nodes. Description
`networks/RoadTerrainGenerator.md`; check `networks/RoadTerrainGenerator.check.md`: FAIL 7 (live 6),
REVIEW 24, INFO 61. Pass 2, group C. It is the older, terrain-aware sibling of RoadSimpleGenerator (same
`StreetCurves`, `SideRailsCurves`, guard-rail profile and post) and still nests the pre-AB pole tool.

## 1. What it makes
From a road curve (input 0 → `RoadCurveIn`) and a terrain heightfield (input 1 → `TerrainIn`, a volume
named `height`): a road surface following the smoothed terrain, **suspension bridges where the road leaves
the ground** (`CreateRoad/create_bridge1`: towers, drooping main cables, vertical hangers, truss railings),
four guard rails with wooden posts, and optional utility poles with wires (`RD_add_ut_poles`). A
`rop_fbx1` inside `CreateRoad` writes `$JOB/fbx/desert/FAB_desert_road_temp_v003.fbx` (inference: built for
a desert road scene).

## 2. Interface
`RD_add_ut_poles`; folders "Road Options" (`iterations` "Slope Blur" 53, `iterations2` "Position Blur" 72,
`segs` 600, `Slope_Scalar` −10), "Utility Pole Options" (`UP_length`, noise `freq/offset/amp/rough`, wire
`UP_segs2/radius/div`), "Color Options" (`Wood`, `Wires` ramps), and an **empty "Texture Option" folder**.
All listed parms have readers. Hidden controls: `Remove_small_slope*` wrangles' `Min_Slope_Value` spare
parms (0.3 / 0.25) are typed on the nodes. No `MaterialStyle`, no road width parm (width comes from
`CreateRoad/line1`).

## 3. Order of construction
`curveAnalysis` (38): `object_merge4` (`../../RoadCurveIn`) → `resample1` → `attr_terrainProjection`
(`P.y = volumesample(height)`) → `polyframe1` → `attr_computeSlope` (`f@slope` from N vs flattened N) →
`attribremap1` → `Remove_small_slope` → `slope_blur` (`iterations`) → `position_blur` (`iterations2`,
excluding `curveEnds`) → `bridgeFinder`: `f@dist = -(P.y - terrain height)`; where `@dist < Slope_Scalar`
(road more than 10 m above ground) **`Cd = red` (bridge), else blue** → `split1` (`@Cd.r>0`) → `polypath`
→ `id_bridge` / `id_road` → merged `TOTAL_ROAD_OUT` → `MASTER_CURVE`.
`CreateRoad` (65): master curve → `resample3` → split by colour groups `color_255_0_0` / `color_0_255_0`;
road pieces → `polyextrude2` → face groups by extrude side (`road_top`, `road_sides`, `road_fromt` sic,
`RD_road`); `sweep1` of `line1` → `OUT_NURBS_ROAD`; `sweep2` of `line2` → `carve1` → `OUT_EDGE_CURVES`;
bridge pieces → `create_bridge1` (24 + `subnet1` 59 railings + `create_vert_supports` 38 towers/cables:
carve the bridge curve for cable length, lift by `wire_to_height`, drop `midPoint` by `wire_droop_height`
= sag, `match_XZ_coords`, hangers by `skin` between deck and cable rows, towers at deck ends).
`StreetCurves` → `SideRailsCurves` (`AOD::connect_and_partition`) → `CreateGuardRails` (four
`siderailN` subnets: `delete4 group = opdigits("../.")` picks the Nth curve by the subnet's own name digit;
profile from `CreateGuardRailCurve` copied along the curve → `skin`) → `CreateSidePosts` (posts from
`CreatePostPart` copied on resampled rail points; `subnet17` rays posts onto `RoadOut` `road_top`).
`CreateUtilityPoles`: `OUT_EDGE_CURVES` → `resample1` → `delete1 group 0` → noise VOP → for-each
`copytopoints1` of `AOD::MOD::UtilityPoleKaker::2.5` → `create_wires` (the same `Inst_`/`A`/`B`
conditional-wire VEX as RoadSimple, `curvePoint_*` groups) → `final_geo` (materials, `name1`
`RD_utilityPole_0`, `name2` `RD_utilityWire_0`, pack).
Root: merge road + guard rails + posts → `switchAddUtilityPoles` → `output0`.

## 4. Technique
**Analyse the curve against the terrain, classify segments by an attribute, then branch construction per
class** — candidate LAYOUT pattern "classify-then-build" (here: road vs bridge by height above ground).
Slope/position blurs give a driveable vertical profile. Bridge cables use the **midpoint-drop sag** also
seen in the pole wires. Guard rail = hand profile swept/skinned (A1).

## 5. How it stays procedural / findings
Layout is fully derived from the two inputs. Live FAILs: **H5 `AOD::MOD::UtilityPoleKaker::2.5`** and
**H5 `AOD::connect_and_partition::1.0`** (pre-AB types: release blockers; the pole tool was replaced by
`AB::UtilityPoleGenerator::3.0` in RoadSimple); **H1 `CreatePostPart/subnet1/edit1`** and
**`CreateGuardRailCurve/edit1`** (+ R2 `curve1` typed coords) — the hand-modelled post and W-beam profile,
the same kit part copied into RoadSimpleGenerator (content-like, but duplicated). Dead H3
`CreatePostPart/polybevel1` edge list. R7 (16): side/curve picks by `0`/`1` on geometry made in place —
acceptable; `opdigits("../.")` index-by-node-name is clever but brittle (renaming a subnet changes which
curve it reads). R1: typed offsets on rails and posts. Not flagged: `Min_Slope_Value` and `Slope_Scalar`
are absolute metres/degrees — fine as real-world thresholds.

## 6. Output contract
Unpacked road/rails/posts + packed poles/wires. **Zones are groups, not `s@name`:** `road_top`,
`road_sides`, `road_fromt`, `RD_road`, `side_rail_metal`, `side_rail_wood`, `side_rail_support_01..04`,
`BR_HorizSupports_L/R`, `BR_AngledSupport_L/R`, `BR_VertSupport_L/R`, `Br_VertLines`; poles/wires get
`name` `RD_utilityPole_0` / `RD_utilityWire_0` via name-from-group; Principled `material` SOPs only
(`../mats/RoadSides`, `util_pole_wood`, `RD_utilityWire`). No Unreal path.

## 7. Idioms
**Project curve to heightfield by `volumesample`** · **slope from N vs flattened N** · **blur attributes along
a curve to smooth a profile** · **classify by colour, `split`, branch** · **`opdigits("../.")` per-copy
index** · **midpoint-drop sag** · **ray posts onto a named face group**.

## 8. Weak spots
Two AOD dependencies; group-based zones with typos; no MaterialStyle; scene-specific FBX ROP inside; the
terrain analysis is not shared with RoadSimpleGenerator although RoadSimple's split would benefit from it.

## 9. Cross-tool contract
(a) Nests `AOD::MOD::UtilityPoleKaker::2.5` x1 (`UtilityPoleKaker1`, parms driven per point in a for-each)
and `AOD::connect_and_partition::1.0` x1; no AB types. (b) Consumes: input 1 volume named **`height`**
(`nametoprim(1, "height")`), groups from the pole tool `curvePoint_*`, `A`, `B`, `wire_pt`, and pole groups
`util_pole_wood`, `util_pole_horiz_wood` (in `final_geo/attribwrangle4`), `metal`, `porclain_ins`,
`UT_topLine`, `h_line_top` (deleted in `groupdelete2`). (c) Emits the groups above and two `name` values.

## 10. Lessons for building in Jordan's style
- Terrain-aware layout = project → measure → smooth → classify → branch; keep it as a nested
  "curve conditioning" step that RoadSimple's split tools can share.
- Thresholds that are real-world quantities (metres above ground) may stay absolute; expose them.
- Replace `opdigits` copy-indexing with one for-each over curves.
- Migrate group zones to `s@name` from the vocabulary and add the `MaterialStyle` switch.
