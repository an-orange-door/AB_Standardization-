# Study: AB::BlocksRGB::1.0 ("AB Blocks From Map") — a city laid out from a colour-coded image

Source `Sops/CityGen/AB.BlocksRGB.1.0.hda`, 499 nodes. Description `networks/BlocksRGB.md`; check
`networks/BlocksRGB.check.md`: FAIL 1 (live 1), REVIEW 21, INFO 17; 8 findings dead. Pass 2, group C.

## 1. What it makes
A city ground plan read from a painted map (`rgb_map_in`): every flat colour in the image is a land-use
class; connected regions become rectangles; black regions become **city blocks dressed by the nested
`AOD::BlockSingle::1.3`**; red/green regions become vertical/horizontal road strips with lane lines and
crosswalks; yellow regions become intersections with manholes. Parks, concrete pads, empty blocks, wharf
and "manicured" areas are processed but **not merged into the output** (root `merge1` takes only
`BLD_PTS_OUT` and `ASSEMBLY_OUT`).

## 2. Interface
`work_mode` (Set-Up / Color Groups / Process / Output), `MaterialStyle` (Principled/Unreal/Unity),
`BL_input_res` (512–4096), `AB_gridRes` (Full…Eighth), `rgb_map_in`, `NB_map` "Neighborhood Map",
`use_color` ("Uce Color"), `main_xform`; folders "Park Options" (corner radius, noise, ramp) and "Color
Options" (ten preview colours). **No reader (13 of 26):** `work_mode` (a four-state workflow menu that
switches nothing), `NB_map`, `use_color`, all ten colour parms. "Unity" clamps to Unreal
(`final_assembly/switch1` has two inputs).

## 3. Order of construction — how the layout is derived
`intake`: `MAP_GRID_MASTER*` grids sized **4096/2048/1024/512 m for the matching map resolution (1 px =
1 m, inference)** with rows/cols scaled by `resScale` (`AB_gridRes`) → `INPUT_GRID` → `process_grps`
(`uvtexture1` → `attribvop4` samples the image `map` into `Cd` → `attribpromote1` → **`partition2` rule
`color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)``** = one primitive group per exact colour)
→ `GROUP_BY_COLOR_OUT`.
Per class, a small subnet keeps one colour group, splits by `connectivity`, and per piece takes the
`bound` box and keeps face `5` (one rectangle per region, B1-measured): `subnet1` `color_0_0_0` →
`BLOCK_PLANES_OUT`; `subnet2` `color_255_0_0` → `ROADS_VERT`; `subnet3` `color_0_255_0` →
`ROADS_HORIZ`; `subnet4` `color_255_255_0` → `ROADS_INTERSECTIONS`; `border_parks` `color_0_0_255`;
`concrete_borders` `color_0_255_255`, `color_255_53_255`, `color_255_0_255`; `process_empty_blocks`
`color_255_52_0`; `subnet6` `color_32_32_0` (wharf); `subnet7` `color_52_0_52` (2 nodes, unfinished).
`process_blocks`: per block rectangle `attribcreate1/2` write point `Width = bbox(D_XSIZE)`, `Depth =
bbox(D_ZSIZE)` → `transform1 scale 0` about centroid + `fuse` (collapse to one point, B4) → `@N` up →
for-each per point: `copytopoints1` of `BlockSingle1` whose parms read the point (`BlockLength =
point("../foreach_begin2", 0, "Depth", 0)`, `BlockWidth = ... "Width"`, `MaterialStyle` passed through,
`AddStreetProps on`), `transform2 rx 90`.
`process_roads`: vertical/horizontal strips are knifed into lane bands (`hRoadBlk`, `hRoadWhite`,
`hRoadMain`), lane lines skinned from carved edges (`leftLine`, `cemterLine` sic, `right`) and extruded
(`ST_centerline`, `ST_lines`); intersections get manholes (`tube1` copied on collapsed points, `y1`/`y2`
groups); `inputBlocks` re-cuts the block planes for crosswalks. `final_assembly`: `process_roads_fn`
names `RoadAsphalt`, `RoadCrosswalks`, `RoadLines`; `process_manholes` names `ManholeSides`;
Unreal `unreal_material` by `@name` → `switch1` → `groupdelete *`.
Root: merge → `attribdelete2` → `transform1` (`main_xform`) → **`pack1`** → `output0`.

## 4. Technique
**Image as layout data** — candidate LAYOUT pattern "colour map → partition by exact colour → connectivity
→ bound rectangle per region". It is fully procedural from the image, but the rectangle step means only
axis-aligned rectangular regions survive (any painted diagonal becomes its bounding box).
**Attribute-driven nested cook** (measure the slot, write `Width`/`Depth`, collapse to a point, copy the
block HDA with parms read from the point) — the same assembly idiom as the utility poles.

## 5. How it stays procedural / findings
No hand edits: the painted map is the human input by design (it is an input, not a baked edit). Findings:
**H5 live `AOD::BlockSingle::1.3`** — the block dresser is a pre-AB type; release blocker (inference:
`AB::SingleBlockGenerator::2.0` is its successor — compare that study). R7 `delete group 5` after `bound`
(x4) — the Bound SOP's six faces are fixed, so face 5 is deterministic: acceptable. R7 `delete group 0/1/2`
on three carved lines built in place — acceptable. R1 `ty 0.01` z-fight lifts — acceptable, absolute.
R1 `transform1 scale 0` — false positive (collapse-to-point idiom). R3 `MAP_GRID_MASTER* size[0] =
4096/2048/1024/512` — deliberate 1 px = 1 m constants, acceptable. Exact-colour partition is fragile: an
anti-aliased or compressed map produces stray groups (inference).

## 6. Output contract
One packed primitive (`pack1`) containing BlockSingle output and roads. Zones from roads: `RoadAsphalt`,
`RoadCrosswalks`, `RoadLines`, `ManholeSides` (and `ManholeTop` in the Unreal list, renamed from
`ST_manholeInside`); whatever `AOD::BlockSingle` stamps for blocks and street props. `unreal_material`:
`M_Freeway_Asphalt` for `RoadAsphalt RoadCrosswalks RoadLines`, `Metal_Galvanized_02` for manholes. Groups
deleted. Block attributes `Width`/`Depth` deleted.

## 7. Idioms
**Partition by `rint(Cd*255)` colour** · **connectivity → bound → keep face 5** · **measure slot → collapse
to point → nested HDA reads point attribs** · **knife-band lanes** · **stage nulls per land-use class
(`ROADS_HORIZ`, `PARKS`, ...)**.

## 8. Weak spots
Half the interface dead (including a workflow menu that does nothing); parks/concrete/wharf computed and
dropped; AOD dependency; output packed as one primitive (no per-block packing, so no instancing).

## 9. Cross-tool contract
(a) Nests `AOD::BlockSingle::1.3` x1 (`MaterialStyle`, `BlockLength`, `BlockWidth`, `AddStreetProps on`).
(b) Consumes the image map (colour legend above is the input contract) and BlockSingle's output as-is.
(c) Emits the road zones above + BlockSingle's zones, `unreal_material`, packed. Not nested by other
group-C tools.

## 10. Lessons for a layout tool in Jordan's style
- A painted map is an acceptable "human input" if the legend is documented and exposed (a colour→class
  table parm), and the tool tolerates near-colours (nearest-legend match, not exact `rint`).
- Measure each slot and hand its size to the nested generator through point attributes — keep.
- Output every class you compute (or don't compute it); pack per block/part, not the whole city.
