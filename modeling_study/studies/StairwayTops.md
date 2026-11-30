# Study: AB::StairwayTops::3.0

Source `Sops/BuildingProps/AB.StairwayTops.3.0.hda`, label "Stairway Tops". 378 nodes (incl. 4 material
builders). Nested: `AB::DoorGenerator::4.0`, `AB::ElectricalPropGenerator::2.0`, `AB::GroupWalls::2.0`.
Description `networks/StairwayTops.md`; check `networks/StairwayTops.check.md`: FAIL 0, REVIEW 4, INFO 1.

## 1. What it makes
A rooftop stair bulkhead ("stairway top"): a box room `stairweel_top_width` 4 × `_depth` 4 × `_height` 3 m with
an overhanging sloped roof (`roof_overhang` 0.1, `roof_overhang_height` 0.3, `RoofSlopeAmount` 1), a door
opening (`door_width` 1 × `door_height` 2) filled by a nested `DoorGenerator`, a louvred vent window
(`window_width` 2 × `window_height` 1, `num_of_rows` 20 slats) on the wall chosen by `win_wall_choice`, a
concrete step, a lower wall band, and a nested `ElectricalPropGenerator` conduit run on the side wall. Root
chain with part subnets `CreateWindowWall`, `WallCleanUp1/2`, `WallFinalCleanUp` → `WallsFinalOut`,
`RoofFinalCleanUp` → `RoofFinalOut`, `WindowsAndDoorCleanUp` → `WindowsDoorsFinalOut`, `create_final_colors`.

## 2. Interface
Boilerplate block, building options (`WallBevelsOn`, `RoofBevelsOn`, sizes — `stairweel_*` misspelt), door
block (`handle_side`, `DoorPlaneOn`, `CM_Door*` — **the same `CM_` names DoorGenerator uses**, relayed 1:1),
window block, 11 colours, and three Unreal material **string** parms (`ConcreteStepUEMat`, `RoofUE_Mat`,
`DoorPlaneUEMat`, hidewhen MaterialStyle != 1). Dead: `MaterialStyle`, `PropTypeToolMode`, `ToolModeOn`,
`vis_uvs`, `use_color`, and the three UE string parms (no reader). `uv_layout_on`, `light_map_uvs`,
`WallBevelsOn`, `RoofBevelsOn`, `win_wall_choice`, `DoorPlaneOn` are wired.

## 3. Order of construction
1. `box1` (three parms) → ground → **face groups by normal named after their role**: `door_wall` (−Z),
   `left_wall` (+X), `right_wall` (−X), `back_wall` (+Z), `floor`, `roof` (C4 — the face name *is* the semantic).
2. Roof: `polyextrude1 group roof` inset `-roof_overhang` (side group `roof_overhang_underside`) → extrude
   `roof_overhang_height` (front `roof_top`, side `roof_overhang_sides`); lower band `polyextrudeLowerBand
   group floor` 0.2 (side `lower_band`).
3. Openings by **knives at parm-derived heights/widths**: door — `knife1 y = door_height −
   polyextrudeLowerBand/dist`, `knife2/3 x = ±door_width*0.5` → `door_plane` bounding group sized
   `door_width+.1 × door_height+.1`; window (`CreateWindowWall`) — knives at `±window_width*0.5` and heights from
   `door_height`, bounding groups `winwall*` per wall, `switch1` by `win_wall_choice` → extrude `-window_depth`
   (front `winOpening`, side `WindowWallSides`) → `CreateVentedWindows` slats (`num_of_rows`).
4. Roof slope: `MoveRoofPts` bounding point group at the top-back (`bbox("../ToRoofAngle")`) → `ty =
   RoofSlopeAmount` (B1 + "stretch by bbox point group", cf. RoofVent/Balcony).
5. Clean-ups name the zones: `WallFinalCleanUp` (`name1` Name SOP from groups → `InsideWalls`, and
   inferred `OutsideWalls`/`WallsSides`/`WallLowerBand`), `RoofFinalCleanUp` → `RoofTop`, `RoofSides`,
   `RoofInside`; `WindowsAndDoorCleanUp` → `WindowSlats`, `WindowGlowPlane`, `ConcreteStep` (via
   `GroupWalls1`), and `CreateDoor`.
6. **Door from its opening plane:** `CreateDoor` takes the `door_plane` faces → `DoorPlane` →
   `DoorPlaneOut`; **point attributes `Width = bbox(DoorPlaneOut).x`, `Height = bbox(...).y`** on the
   collapsed centre point (`s 0`, `@N {0,0,-1}`) → for each point: `DoorGenerator1 CM_DoorWidth = point(
   "../foreach_Doors", 0, "Width", 0)`, `CM_DoorHeight = …"Height"…` → `CopyDoors` → `switch1` by
   `DoorPlaneOn` chooses **plane or real door**. (**Candidate pattern "opening placeholder → measured size
   attributes → nested generator per point"** — the same mechanism the building tools use for windows/doors;
   inferred link.)
7. Electrical: `ElectricalPropGenerator1 pipe_lngth_1 = stairweel_top_depth*.6` → `-$XMIN`, placed at
   `bbox("../WallsFinalOut", D_XMAX)` and `ty 0.1`, mirrored for the other wall by `switch5` (`win_wall_choice`).
8. Root: colours by `@name=` (`create_final_colors`), lightmaps, ground + `ry 180`, `uv1`, `material1`.

## 4. Hard-surface technique
Box room with role-named faces, openings by parm-driven knives + bounding groups, inset/extrude roof,
optional bevels on walls and roof (C3), louvre slats, nested door and conduit.

## 5. How it stays procedural
Very well — openings, slope and nested sizes all derive from parms or bbox. REVIEW, judged:
- R7 `RoofFinalCleanUp/polyfill1 groups 0` — acceptable.
- R1 `CreateDoor/transform1 s 0 0 0`, `CreateVentedWindows/transform4 scale 0` — **false positive** (collapse
  idiom producing attach points).
- R1 `/transform4 ty 0.1` — real, minor: conduit lift typed. Also unflagged: lower band `0.2`, `+.1` bounding
  margins (clearances), `.6` depth ratio (B7).

## 6. Output contract
`s@name` stamped here: **`RoofTop`, `RoofSides`, `RoofInside`, `WindowSlats`, `WindowGlowPlane`, `ConcreteStep`,
`DoorPlane`, `InsideWalls`** (+ group-derived `OutsideWalls`, `WallsSides`, `WallLowerBand` — inferred from
`create_final_colors` groups) plus nested **ElectricalProp zones** `MeterMetal`, `PipeConnectorMetal`, `Pipes`,
`MeterGlass`, `MetalRing` and DoorGenerator's zones. `material1` binds only `"@name=MeterMetal
@name=PipeConnectorMetal @name=Pipes @name=WindowSlats"` → `../mats/StairtopWalls` and `"@name=OutsideWalls
@name=WallLowerBand @name=RoofTop @name=ConcreteStep @name=RoofSides"` → `../mats/Concrete_01` — `MeterGlass`,
`MetalRing`, `InsideWalls`, `RoofInside`, `DoorPlane`, `WindowGlowPlane`, `WallsSides` and all door zones are left
unbound. `uv1`; `Cd`.

## 7. Idioms
**Faces named by role from normals** · **openings cut by parm-driven knives** · **placeholder plane → Width/Height
attributes → nested generator** · **plane-or-real toggle** · **nested tool placed by bbox of the host wall** ·
**`win_wall_choice` drives both the window switch and the conduit mirror**.

## 8. Weak spots
Dead MaterialStyle and UE string parms; partial material binding; electrical zones bound to a wall material;
misspelt parm names; typed band/lift.

## 9. Cross-tool contract
(a) Nested: `DoorGenerator1` (`AB::DoorGenerator::4.0`) — drives `MasterDoorStyle "1"`, `handle_side`,
`CM_DoorWidth`/`CM_DoorHeight` (from point attribs `Width`/`Height`), `CM_DoorDepth`, `CM_doorStileWidth`,
`CM_DoorBottomRail`, `CM_DoorTopRail`; `ElectricalPropGenerator1` — `pipe_lngth_1 = depth*.6`;
`GroupWalls1` — defaults. (b) **Consumes by name:** ElectricalProp zones `@name=MeterMetal`,
`@name=PipeConnectorMetal`, `@name=Pipes`; own `@name=OutsideWalls|WallsSides|RoofSides|WindowSlats|
WallLowerBand|RoofTop|DoorPlane|ConcreteStep|InsideWalls|WindowGlowPlane`; groups `door_wall*`, `roof*`,
`window_slated`, `door_plane`, `winwall*`, `lower_band`, `floor`, `extrudeBack`; point attribs `Width`, `Height`.
(c) Emits the zones above, `uv1`, `Cd`; no attach points.

## 10. Lessons for a new tool in Jordan's style
- Name faces for their role at creation (`door_wall`, `roof`) and cut openings with knives driven by parms.
- Size nested generators from the opening they fill: measure the placeholder, write `Width`/`Height` on its
  centre point, read them with `point()` inside a for-each.
- Bind every zone a nested tool emits (ElectricalProp's `MeterGlass`, `MetalRing` are dropped here).
