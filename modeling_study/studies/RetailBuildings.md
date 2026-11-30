# Study: AB::RetailBuildings::3.2

Source `Sops/Buildings/AB.RetailBuildings.3.2.hda`, label "AB Retail Buildings". 482 nodes. Nested:
`AB::DoorGenerator::4.0` x1. Description `networks/RetailBuildings.md`; check `networks/RetailBuildings.check.md`:
FAIL 1, REVIEW 20, INFO 10. Pass 3, 2026-11-30; offline read, not cooked.

## 1. What it builds; architecture
A one-storey big-box / strip retail building (default 100 x 50 x 10 m) with a projecting, taller entrance block
(front facade 20 m deep inset `front_side_input` 20 from the sides, raised `front_extrusion2` 4 m), a central
entrance bay `front_extrusion3` (4) wide holding a bank of commercial double doors, wood or steel slat cladding,
storefront glazing on the entrance returns, a lower band, a flat roof with a coping, optional above-door overhang and
an optional concrete apron (`add_building_base`). One style; no variants beyond decoration menus.
Root chain: `add3` (footprint) → `BLD_FOOTPRINT`; `CreateBuildingBase` → `BuildingBaseOut`; `group_walls`
(`bld_front_facade_walls` = faces with normal +Z) → `CreateBackWalls` + `CreateFacade`; `CeateBuildingFacadeTop` →
`BuildingFacadeTopOut` → `CreateUpperDetail`; `CreateRoof`; `merge3` → `BUILDING_OUT` → `clean_up` (UDIM tiling)
→ `switch1` (`add_building_base`: + `create_base`) → `transform1` (ground + centre, B6) → `switchTurnColorOff`
(`use_color`) → output.
| stage | path |
|---|---|
| footprint (generated, U-shaped front) | `/add3` (9-point Add SOP, A4) |
| massing | `/CreateBuildingBase` (front outline extruded `building_height`; back rectangle `add2` W x D) |
| facade top (raised parapet over entrance block) | `/CeateBuildingFacadeTop` |
| wall division | `/CreateFacade/subnet2` (door wall split by knives at `W/2 ± front_extrusion3`) |
| entrance (LR scaffold → HR detail) | `/CreateFacade/create_entrance` → `CreateEntrance_HR/{door_spacers,doors,windows_above_door,entrance_sides,entrance_above_door}` |
| side/return walls, cladding | `/CreateFacade/subnet2/{create_side_walls,subnet1,subnet2}` |
| back walls | `/CreateBackWalls` (band at `lower_band_height`, knife at `core_win_height`) |
| roof | `/CreateRoof` |
| clean-up / UV tiles | `/clean_up` (`Out_1001..1005`) |
| apron | `/create_base` |

## 2. How each stage is constructed
**Footprint.** `add3`: `pt1 (0,0,10)` (**typed 10**, R2), `pt2 (front_side_input, 0, 10)`, `pt3 (…, 10 +
front_extrusion)`, `pt5 x = CreateBuildingBase/add2/pt2x − pt3x` (mirrors across the building width by reading another
node's parm, E5-like), `pt7`, `pt8 (…,0,0)` → an open U outline: the entrance block in front of a back rectangle
(`CreateBuildingBase/add2`: W x D). Shapes: this one plan only. The 10 m front setback is typed.
**Massing.** Both outlines `polyextrude` up `building_height` (integer, max 10); `CeateBuildingFacadeTop` drops points
`"0 1 7 8"` of the footprint (**H3 FAIL**, literal list), lifts the rest to `building_height`, extrudes
`front_extrusion2` up and `−1` in (parapet), colour copied from `CreateBuildingBase/color2` by reference.
**Division into bays.** `subnet2`: of the front faces it keeps prim `1` (`delete6 group 1`) = the entrance wall,
knives at `building_weidth/2 ± front_extrusion3` → `door_wall_left`, `door_wall`, `door_wall_right` (named after
nodes, C4). `create_entrance`: `grid1` sized and centred by `bbox/centroid("../DOOR_WALL_IN")` with `cols =
door_num + 1` → door bays; `grouprange1` (`door_group`) reads the root's `start1/end1/invert1/selectamount1/
selecttotal1` (a promoted Group Range, so door/non-door bay patterns are user-set — candidate J "promoted range
selection as a bay pattern"), knife at `door_height` → door (red), above-door (blue), spacer (green) colours →
offset `dorr_wall_offset` → `bound` box → HR stage reads the colours back with `partition color_r_g_b` (G).
**Doors (E2-like, measured not attributed).** `CreateEntrance_HR/doors`: green planes (`color_0_255_0`) → `delete1
group 0` = the first plane, centred → `DOOR_PLANE`; `DoorGenerator1` (4.0, locked) **`MasterDoorStyle "1"`
(Commercial), `handle_side "1"`, `door_bank_sytle "1"` (Double), `RS_/CM_DoorWidth = bbox("../DOOR_PLANE",
D_XSIZE)*.5`, `CM_DoorHeight = bbox(…, D_YSIZE)`** → centred → coloured by groups `door_handle`, `door_glass`,
`door_style_bottom/left/right/top` → copied to every plane centre (`facet` → `primitive s 0` → `copytopoints1`), the
plane extruded `−1` as a reveal (`walls`). All doors take the first plane's size.
**Cladding and glazing.** Slats (`grid_slats rows = num_of_slats + 1`, sized from point attribs `sizeZ/sizeY` written
by `create_side_walls/attribcreate1`) scaled `1 0.9 1` and extruded `0.077`/`0.05` → `wood_slats`; `decorative_style`
switches wood/steel; `return_wall_options` switches the return walls between slats and a storefront window built
inline (`grid3 rows 5 cols 5` typed → `polyextrude4 inset 0.1` → frame `polyextrude5 0.1` → `window_frame`,
`window_glass`). No WindowGenerator.
**Overhang/decor.** `entrance_above_door`: face `2` of a bound (literal), `transform1 s 0.9 0.2 1` (typed), extruded
`10` (typed) → `overhang` behind `switch3 = add_overhang`. The decoration branch (box/sphere on `above_door_pts`,
`switch2 input 4` with four inputs, `subnet1/switch1` with **no inputs** reading `above_door_decor`, `copytopoints1`
with no inputs) is an unwired prototype (C5).
**Roof.** Base outline → `polyfill` → `roof_plane` (normal +Y) → inset `−CeateBuildingFacadeTop/polyextrude4/dist`
(reads the parapet depth) → `polyextrude6 −0.5` (coping) → `roofTop`, `roof_sides`.
**Clean-up (UDIM by zone group).** `clean_up` splits by groups — `walls lower_band` → tile 1001, `wood_slats` →
1002, `overhang` → 1003, rest → 1004, `roofTop roof_sides` → 1005 (`uvtransform t = 1..4`, D4) — `groupdelete1
"color* extrudeFront extrudeFront1 back_walls"`, `attribdelete Cd/N/sizeY/sizeZ`. Remaining groups are the zone
carriers.
**Apron (`create_base`).** `bound pad 2` → bottom face (`delete1 group 4`, literal) → strip `grid1` 4 m deep (typed),
knives at `W/2 ± front_side_input`, end points dropped `ty −2` (`transform4/5 group "0 1"`, typed) → `polyextrude1 2`,
`polyextrude2 −2.6` → `concrete_base`.

## 3. Placement and proportions
Measured: door plane size (bbox), entrance grid (bbox/centroid), roof inset (reads parapet depth), slat grids (point
attribs from bbox). Typed: front setback 10, slat scale 0.9 and depth 0.077/0.05, storefront grid 5x5 and 0.1 frames,
overhang 0.9 x 0.2 x 10, coping 0.5, apron 4/2/2.6, reveal 1, door width = half the bay (Double). Integer parms for
all building dimensions (whole metres). No randomness.

## 4. Hand-edit / fragility findings
- **H3 FAIL** `CeateBuildingFacadeTop/delete1 group "0 1 7 8"` — **real but structural**: a literal point list tied
  to the 9-point `add3`; acceptable only while the footprint is that Add SOP.
- R2 `/add3 pt1[2]=10` — real (typed setback). R3 `create_base/grid1 size[1]=4` — real, minor. R1 `transform4/5 ty
  −2`, `entrance_above_door/transform1`, `entrance_sides/transform2 tz 0.07` — real, minor typed values.
- R7 literal indices (`subnet2/delete6 1`, `entrance_above_door/delete1 2`, `subnet1/delete13 "0 2"`, `create_base/
  delete1 4`, `polyfill1 0`, `doors/delete1 0` …) — acceptable while upstream topology is fixed, but `doors/delete1 0`
  is a design limit (one door size).
Traps by reading: **T1** `CreateEntrance_HR/windows_above_door/polyextrude2 inset = ch("../polyextrude1/inset")
0000000000000001`; **T2** `entrance_above_door/subnet1` has no Output node; **T5-like** `entrance_above_door/
switch2 input 4` (inputs 0–3) and `create_side_walls/switch1` (one input); **constant switches** `CreateFacade/
switch1 = 1` (HR entrance only; `create_entrance` LR is its scaffold), `create_base/switch1 0`; **names/groups read but
never written**: the door colour nodes use groups `door_handle`, `door_glass`, `door_style_*` — none appear in
`networks/DoorGenerator.md` (4.0 emits `s@name` zones and keeps `door_left/right`), so door colours are not applied
(inferred, needs a cook).

## 5. Interface
Boilerplate (`work_mode`, `use_color2` "Use Materials", `uv_layout_on`, `lightmaps_on`, `vis_uv_`, `use_color`),
building dimensions (integer, `building_weidth` [sic]), entrance options, door options, a promoted Group Range block
(`use_groups`, `start1`, `end1`, `invert1`, `selectamount1`, `selecttotal1`, `selectoffset1`), return-wall options,
nine colours named `color`…`color9` (labels carry the meaning).
- **Dead (0 readers):** `work_mode`, `use_color2`, `lightmaps_on`, `vis_uv_`, `door_style` (menu Retail/Commercial/
  Residential — the nested door is typed Commercial), `handle_side` (typed `"1"` on the nested door), `door_stile_width`,
  `door_base_width`, `use_groups` (the range parms it should gate are always live), `up_win_div1`.
- `above_door_decor` is read only by a switch with no inputs. `door_height` and `num_of_slats` are live.
- Missing: storefront window count/mullions, signage band (a natural host for CommercialSignGenerator), awnings,
  side-wall openings, rooftop units, loading area at the back, parapet height.

## 6. Limits of the design as built
- One plan (U front on a rectangle, typed 10 m setback); no input footprint, no corner sites, no attached units in a
  strip — the "strip mall" case needs repeated units sharing party walls.
- One storey; height ≤ 10 m (integer range `1! 10`).
- Doors only in the central entrance bay; all doors the same size; door type fixed Commercial double.
- Back and side walls are blank bands; no service doors, no windows outside the entrance block.
- No `s@name` emitted by the tool itself: zones are groups and UDIM tiles (`walls`, `lower_band`, `wood_slats`,
  `overhang`, `roofTop`, `roof_sides`, `window_frame`, `window_glass`, `door_wall*`, `concrete_base`, …); only the
  door carries names.

## 7. Cross-tool contract
**(a) Nested:** `AB::DoorGenerator::4.0` x1, locked, `CreateFacade/CreateEntrance_HR/doors/DoorGenerator1`; driven
`MasterDoorStyle "1"`, `handle_side "1"`, `door_bank_sytle "1"` (DoorGenerator's misspelt parm name is part of the API,
E4), `RS_DoorWidth` and `CM_DoorWidth = bbox(DOOR_PLANE).x*.5`, `CM_DoorHeight = bbox(DOOR_PLANE).y`. Current version.
**(b) Consumed by name:** no `@name=`. Groups from the nested door: `door_handle`, `door_glass`,
`door_style_bottom/left/right/top` (not produced by 4.0 — stale contract, inferred). Own groups: `bld_front_facade_walls`,
`back_walls`, `door_wall*`, `door_group`, `color_*` partitions, `wood_slats`, `walls`, `lower_band`, `overhang`,
`roofTop`, `roof_sides`, `above_door_pts`, `aboveDoorCtrPTS`, `aboveDoorLeftRightPTS`; point attribs `sizeY`, `sizeZ`.
**(c) Emitted:** groups above (minus `color*`, `extrudeFront*`, `back_walls`); DoorGenerator Commercial zones
**`DoorFrameMetal`** (changed from `DoorFrame` on 2026-11-30) and `DoorGlass`, plus DoorHardware pull-bar names
(not studied); `uv` in five UDIM tiles; `Cd` optional. No `unreal_*`, one output. Unnamed sources: everything except
the door (inferred).
**(d) Rename impact:** Retail reads no door zone by name, so today's `DoorFrame` → `DoorFrameMetal` change does not
break it; any downstream binding of `DoorFrame` for retail doors must move to `DoorFrameMetal`. Renaming DoorGenerator
parms `MasterDoorStyle`, `door_bank_sytle`, `CM_Door*` would break the door.

## 8. Lessons
1. Keep: measure the opening plane, size the nested door from it, copy to every bay centre (same as StairwayTops);
   the promoted Group Range is a compact way to author bay patterns.
2. Stamp `s@name` zones at the point groups are made (walls → `Walls`, wood_slats → `Cladding`…), keep UDIM as a
   second channel; drop the stale door groups and colour by the door's zones.
3. Make the plan an input (or a parm-driven polyline) and remove the `"0 1 7 8"` literal; add a strip-of-units mode.
4. Wire or delete the dead door parms (`door_style`, `handle_side`, `door_stile_width`, `door_base_width`).
5. Add a sign band and awning hooks (CommercialSign/Awning generators already exist in the library).
