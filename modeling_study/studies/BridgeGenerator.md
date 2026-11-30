# Study: AB::BridgeGenerator::2.0

Source `Sops/CityProps/AB.BridgeGenerator.2.0.hda` (label "AB Generate Bridges"), 1078 nodes, nests
`labs::measure_curvature::3.0` x1 (dead). Not nested by other tools (SmallBridgeGenerator is a separate
HDA). Description `networks/BridgeGenerator.md`; check `.check.md`: FAIL 7 (live 6), REVIEW 83, INFO 44.

## 1. What it makes
Large road bridges, default 200 m long (`BR_BridgeLenght`) x 20 m wide (`BR_BridgeWidth`) with 3 m
sidewalks (`BR_RoadSideCurbSize`), in four styles (`BR_BridgeStyle`): 0 Arched Truss (`CreateArched`,
`BR_UpperArchHeight` 27 m, `BR_LowerArchHeight` 10 m, Large/Small arch under-support by
`BR_UnderSupportSTyle`), 1 Straight Truss (`CreateStraightTruss`), 2 Cabled (`CreateCableArch` with
`CreateMainSupport` towers and `CreateInnerCables`), 3 Tied Arched (`create_tied_arch_bridge`, 244 nodes).
`create_stayed_cable_bridge` (132 nodes) is unwired - a parked earlier cable-stayed version (C5).
Driver: `MasterGrid/grid1` (zx, `BR_BridgeWidth` x `BR_BridgeLenght`) → `ROAD_IN`; each style →
`ARCHED_OUT`/`ST_TRUSS_OUT`/`CABLED_OUT`/`TIED_ARCH_OUT` → `switch1` → `BRIDGE_SUPPORT_OUT`; deck
`CreateBridgeRoad` → `ROAD_OUT`; root `object_merge1/2` → `merge1` → `name1` → `output0`. No real-world
standard cited (AASHTO lane/sidewalk widths not used; 3 m sidewalk and 20 m deck are plausible
defaults - observation).

## 2. Interface
`BR_`-prefixed PascalCase (F) with typos kept in names (`BR_BridgeLenght`, `BR_UnderSupportSTyle`,
`BR_UVLayouOn`). `BR_MaterialStyle` menu Principled/Unreal/**Unity**, but every material switch has two
inputs (`CreateBridgeRoad/switch1`, `CreateArched/switch1`) - Unity selects the Unreal branch (switch
clamps; inferred), and the "Principled" branch assigns **no material** at all (input 0 is the bare
geometry). **Dead:** `BR_LightmapsOn`. `BR_UpperArchHeight2` is labelled "Arch Scalar" (range 1-45!).
Only the Arched style has style-specific parms; the other three are driven by width/length alone.

## 3. Order of construction
Deck (`CreateBridgeRoad`): `ROAD_IN` grid → four knives at `bbox("../ROAD_IN", D_XMAX) -
BR_RoadSideCurbSize` and `D_XMIN + BR_RoadSideCurbSize` (B1, measured) → sidewalks extruded 1 m, road
extruded half that (`ch("../polyextrude1/dist")*0.5`), road strips UV'd per connected piece in a for-each
(`uvtransform s = 1/$SIZEX`) → groups `BR_Sidewalk`, `BR_Road` → `normal2` → optional `unreal_material`.
Arched truss: the arch is a curve published as `ARCH_CURVE_IN` (`subnet2/CreateVerticalSupportLines`),
pulled down by `BR_LowerArchHeight` for the lower chord → `skin11` between chords → `carve` with
`divsu` from the vertical-support count → **truss members by point-index arithmetic in VEX**:
`addprim(geoself(), "polyline", @ptnum, @ptnum + `chs("../braced_ribbed_arch_bridge_vertical_lines1/
divsu")`*2)` on groups made by **expression index ranges** (`bottom_points2.basegroup =
0-`chs(".../divsu")-1``) - deterministic because the counts are parm-driven. Vertical posts snap to the
arch by `match_XZ_coords1` (`@P.x/.z = point(1,"P",@ptnum)`), mid points found by `neighbourcount == 2`.
Members become solids by sweep/extrude, coloured, `BR_SupportsMetal`. Straight truss and tied arch use
the same index-offset wrangles (`addprim(..., @ptnum, @ptnum + 3)`), cable arch adds towers with literal
groups.

## 4. Hard-surface technique
Line-work first (curves and polylines connected by index arithmetic), then members swept/extruded - a
**wireframe-then-thicken** approach (candidate new A-pattern "build the truss as a graph of polylines,
then sweep a section"). D1 bevels on tower bases (cable arch). Deck = knifed grid + extrude.

## 5. How it stays procedural
Arched, straight and tied styles are procedural; the cable towers have a few hand picks.
- **H3 live (6), all in `CreateCableArch`**: `CreateMainSupport/delete1`, `delete4` (`0-3`),
  `deatil_base/extGrp1` (`24-203`), `polybevel1`, `dissolve1` (edge loops), `CreateInnerCables/movPts`
  (`1 3 5 7`) - real but bounded (fixed tower primitive).
- **H5 dead `CreateArched/measure_curvature1`** (Labs) - behind nothing: `divide1 → measure_curvature1`
  is an unwired side branch carrying the display flag; remove before release (Labs dependency).
- **R7 (51)** `delete group 0/1` to split left/right chords - acceptable: copy/mirror output order is
  fixed; the wrangles' index arithmetic is the same assumption made explicit.
- **R1 (31)**: absolute support drops (`xform_SUPPORT_HEIGHT_BOTTOM ty -5`, `_TOP ty -1`), `transform3
  sx/sy 10`, tied-arch `ty 90`, `ty -20` - real: they do not follow `BR_UpperArchHeight`/length; ratio
  tweaks (0.99, 0.95, 1.1, `sz 0.9998`) acceptable.
- Fused literal (not flagged): `CreateArched/subnet2/CreateCrossSupports/xform_end_primitive` =
  `-ch("../../ProcessVerticalPosts/polyextrude14/translatez")1`.
- **Probable defect (inferred, verify):** `create_tied_arch_bridge`'s only Output SOP is `output1` with
  `outputidx 1`, while `TIED_ARCH_OUT` reads output 0 of the subnet.

## 6. Output contract
Root `name1` names **from all groups** (mask `*`, raw `donamefromgroup "on"`; explicit `BR_Road →
BR_Road`): `s@name` = `BR_Road`, `BR_Sidewalk`, `BR_SupportsMetal` (arched/straight/tied), and for the
cable style whatever groups survive (`BR_main_support`, `BR_main_support_base`, `br_supp_cable*` -
inferred; names depend on which build groups are left, which is fragile). `unreal_material` strings only
in the Unreal branch; `Cd` per class; `uv`; vertex N on the deck. Root `merge1` has the template flag.

## 7. Idioms
**Measured knife lines** (`bbox(D_XMAX) - curb`) · **index-offset polylines in VEX with backtick-linked
counts** - candidate pattern "connectivity by arithmetic on parm-driven point counts" (deterministic, but
couples VEX to node parm names; backticks force recompiles) · **expression index ranges in group
parms** (`0-`chs(...)-1``; acceptable variant of R7) · **snap to guide by `point(1,"P",@ptnum)`** ·
**name from all groups** at the root · style subnets → `*_OUT` → switch (C1/C2).

## 8. Weak spots
- MaterialStyle menu (3) vs switches (2); Principled branch assigns nothing; dead lightmap toggle.
- Absolute support offsets; parked 132-node cable-stayed subnet; Labs node in the file.
- Zones derived from leftover groups; tied-arch output index.

## 9. Cross-tool contract
(a) Nested `labs::measure_curvature::3.0` (dead, H5). (b) Consumes internally: node paths `../ROAD_IN`,
`../ROAD_OUT`, `../BRIDGE_SUPPORT_OUT`, `../LARGE_ARCH_OUT`, `../SMALL_ARCH_OUT`,
`../subnet2/ARCH_VERTICAL_SUPPORT_OUT`, `../subnet3/ARCH_BOOLEAN_REFERENCE`, `.../ARCH_CURVE_IN`; groups
`bottom_points`, `top_points2`, `bottom_points2`, `RoadSide`, `RoadT*`, `left_towers`, `right_towers`,
`Tower_Top_Points`, `top_arch`, `bottom_arch`; prim attrib `class` (connectivity) for the for-each.
(c) Emits `s@name` above, `unreal_material` = `Material'/Game/Materials/Road/M_Freeway_Asphalt...'`,
`.../ConcreteTriplanar_01`, `.../Metal_Bridge_001`, `.../MetalOld_001`. No consumer in the library.

## 10. Lessons for a new tool in Jordan's style
- Build structures as line graphs whose connectivity is computed from parm-driven counts, then thicken.
- Keep every offset that sets a structural height a fraction of span or arch height.
- Name zones explicitly (a fixed list), not "every group that survived".
- One MaterialStyle contract for every branch - including a real Principled assignment.
