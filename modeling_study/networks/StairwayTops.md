# StairwayTops 3.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.StairwayTops.3.0.hda`
- extracted: `C:/abtmp/mx/StairwayTops_3.0/AB_8_8Sop_1StairwayTops_8_83.0`
- operator: `AB::StairwayTops::3.0` label "Stairway Tops"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 378
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `PropTypeToolMode` "Prop Type" integer · default `0` · range `0! 10` · hidewhen `{ ToolModeOn != 1 }`
- `ToolModeOn` "Tool Mode On" toggle · default `0`
- `uv_layout_on` "UV Layout" toggle · default `0`
- `light_map_uvs` "Light Maps On" toggle · default `0`
- `vis_uvs` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `sepparm3` "Separator" separator · default ``
- `labelparm3` "Building Options" label · default ``
- `WallBevelsOn` "Wall Bevels On" toggle · default `1`
- `RoofBevelsOn` "Roof Bevels On" toggle · default `1`
- `stairweel_top_width` "Stairwell Top Width" float · default `4` · range `0.1 10`
- `stairweel_top_depth` "Stairwell Top Depth" float · default `4` · range `0.1 10`
- `stairweel_top_height` "Stairwell Top Height" float · default `3` · range `0.1 10`
- `roof_overhang` "Roof Overhang" float · default `0.1` · range `0 1`
- `roof_overhang_height` "Roof Overhang Height" float · default `0.3` · range `1e-05! 1`
- `RoofSlopeAmount` "Roof Slope" float · default `1` · range `-2 2`
- `sepparm2` "Separator" separator · default ``
- `DoorOptionsLabel` "Door Options" label · default `Door Options`
- `handle_side` "Handle Position" ordinal · default `0` · menu: 0 `0` Left, 1 `1` Right
- `DoorPlaneOn` "Door Plane On" toggle · default `0`
- `CM_DoorDepth` "Door Depth" float · default `0.1` · range `0.001 0.5`
- `CM_doorStileWidth` "Stile Width" float · default `0.15` · range `0.001 0.2`
- `CM_DoorBottomRail` "Bottom Rail" float · default `0.4` · range `0.001 1`
- `CM_DoorTopRail` "Top Rail" float · default `0.15` · range `0.001 1`
- `door_height` "Door Height" float · default `2` · range `0 10`
- `door_width` "Door Width" float · default `1` · range `0 10`
- `sepparm5` "Separator" separator · default ``
- `labelparm2` "Window Options" label · default ``
- `win_wall_choice` "Window Wall" ordinal · default `0` · menu: 0 `0` Left, 1 `1` Back, 2 `2` Right
- `window_width` "Window Width" float · default `2` · range `0.001! 4`
- `window_height` "Window Height" float · default `1` · range `0.001! 4`
- `window_depth` "Window Depth" float · default `0.1` · range `0.001! 0.5`
- `inset` "Window Frame Thickness" float · default `0.05` · range `1e-05 0.1`
- `num_of_rows` "Slat Amount" integer · default `20` · range `1! 50`
- `sepparm` "Separator" separator · default ``
- `labelparm` "Colors" label · default ``
- `CM_DoorFrameColor` "Door Frame" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `CM_DoorGlassColor` "Glass" color size 3 · default `0.66 0.78 0.96` · range `0 1`
- `ConcreteStepColor` "Concrete Step" color size 3 · default `0.333 0.333 0.333` · range `0 1`
- `DoorColor` "Door" color size 3 · default `0.8 0.8 0.8` · range `0 1`
- `GlowPlaneColor` "Glow Plane" color size 3 · default `1 0.88968 0.409` · range `0 1`
- `RoofTopColor` "Roof Top" color size 3 · default `0.1 0.1 0.1` · range `0 1`
- `RoofSidesColor` "Roof Sides" color size 3 · default `0.33 0.33 0.33` · range `0 1`
- `walls_color` "Walls" color size 3 · default `0.75 0.75 0.75` · range `0 1`
- `WallsInteriorColor` "Walls Interior" color size 3 · default `1 1 1` · range `0 1`
- `WallLowerBand` "Wall Lower Band" color size 3 · default `0.33 0.33 0.33` · range `0 1`
- `WindowColor` "Window" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `sepparm4` "Separator" separator · default `` · hidewhen `{ MaterialStyle != 1 }`
- `ConcreteStepUEMat` "Concrete Step UE Mat" string · default `MaterialInstanceConstant'/Game/Materials/Concretes/Concrete_ORM-001.Concrete_ORM-001'` · hidewhen `{ MaterialStyle != 1 }`
- `RoofUE_Mat` "Roof UE Mat" string · default `MaterialInstanceConstant'/Game/Materials/WallsInterior/Walls_InteriorPlaster-001.Walls_InteriorPlaster-001'` · hidewhen `{ MaterialStyle != 1 }`
- `DoorPlaneUEMat` "Door Plane UE Mat" string · default `MaterialInstanceConstant'/Game/Materials/Concretes/Concrete_ORM-001.Concrete_ORM-001'` · hidewhen `{ MaterialStyle != 1 }`

## Node type census

`delete` 46, `groupcreate` 21, `output` 19, `merge` 15, `groupdelete` 15, `switch` 15, `knife` 14, `null` 13, `fit` 13, `polyextrude::2.0` 12, `fuse::2.0` 12, `subnet` 11, `parameter` 10, `xform` 9, `uvunwrap` 9, `attribcreate::2.0` 9, `color` 9, `aanoise` 9, `normal` 7, `uvlayout::3.0` 6, `attribdelete` 5, `global` 5, `principledshader::2.0` 5, `uvcoords::2.0` 5, `multiply` 5, `colormix` 5, `reverse` 4, `uvtransform::2.0` 4, `materialbuilder` 4, `collect` 4, `luminance` 4, `polybevel::3.0` 3, `rampparm` 3, `surfacecolor::3.0` 3, `surfaceexports` 3, `displaceexports` 3, `properties` 3, `pow` 3, `copytopoints::2.0` 2, `grid` 2, `bind` 2, `layermix` 2, `subnetconnector` 2, `box` 1, `name` 1, `polyfill` 1, `AB::GroupWalls::2.0` 1, `bound` 1, `attribwrangle` 1, `block_end` 1, `block_begin` 1, `AB::DoorGenerator::4.0` 1, `attribcopy` 1, `grouprange` 1, `mirror` 1, `matnet` 1, `tangentnormals` 1, `normalize` 1, `veins` 1, `subinput` 1, `mtlxdisplacement` 1, `mtlxstandard_surface` 1, `material` 1, `texture` 1, `AB::ElectricalPropGenerator::2.0` 1

## Nested HDA types used

- `AB::ElectricalPropGenerator::2.0` ×1
- `AB::GroupWalls::2.0` ×1
- `AB::DoorGenerator::4.0` ×1

## Networks

### Network `/ (asset root)` (57 nodes, context Sop)

- dots: __dot1 ← merge2 0 1; __dot2 ← delete4 0 1; __dot3 ← BaseOut 0 1

#### `/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`ch("../stairweel_top_width")` ƒ`ch("../stairweel_top_height")` ƒ`ch("../stairweel_top_depth")` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/door_wall` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/left_wall` — `groupcreate`
- inputs: 0 ← `door_wall`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/right_wall` — `groupcreate`
- inputs: 0 ← `left_wall`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/back_wall` — `groupcreate`
- inputs: 0 ← `right_wall`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/floor` — `groupcreate`
- inputs: 0 ← `back_wall`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/roof` — `groupcreate`
- inputs: 0 ← `floor`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `roof`
- parms [defaults: consensus(n=2149)]: `group` = roof · `dist` = 0 · `inset` = ƒ`-ch("../roof_overhang")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = roof_overhang_underside

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../roof_overhang_height")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = roof_top · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = roof_overhang_sides

#### `/polyextrudeLowerBand` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = floor · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = lower_band

#### `/delete3` — `delete`
- inputs: 0 ← `polyextrudeLowerBand`
- parms [defaults: consensus(n=3347)]: `group` = lower_band · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/door_wall1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/merge2` — `merge`
- inputs: 0 ← `(__dot2)`; 1 ← `door_wall1`

#### `/delete1` — `delete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3347)]: `group` = door_wall* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/knife1` — `knife`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../door_height")-ch("../polyextrudeLowerBand/dist")` 0 · `dir` = 0 1 0

#### `/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = door_wall* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`ch("../door_width")*0.5` 0 0 · `dir` = 1 0 0

#### `/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`-ch("../door_width")*0.5` 0 0 · `dir` = 1 0 0

#### `/door_plane` — `groupcreate`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../door_width")+.1` ƒ`ch("../door_height")+.1` 10000 · `t` = 0 ƒ`ch("sizey")*0.5` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `door_plane`

#### `/delete4` — `delete`
- inputs: 0 ← `polyextrudeLowerBand`
- parms [defaults: consensus(n=3347)]: `group` = lower_band · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ToRoofAngle` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MoveRoofPts` — `groupcreate`
- inputs: 0 ← `ToRoofAngle`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../ToRoofAngle", D_XSIZE)+1` 2 1 · `t` = 0 ƒ`bbox("../ToRoofAngle", D_YSIZE)` ƒ`bbox("../ToRoofAngle", D_ZSIZE)*0.5` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/transform2` — `xform`
- inputs: 0 ← `MoveRoofPts`
- parms [defaults: consensus(n=3618)]: `group` = MoveRoofPts · `t` = 0 ƒ`ch("../RoofSlopeAmount")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/delete5` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = floor · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateWindowWall` — `subnet`
- inputs: 0 ← `transform2`

#### `/WallCleanUp1` — `subnet`
- inputs: 0 ← `delete5`

#### `/WallCleanUp2` — `subnet`
- inputs: 0 ← `delete5`

#### `/merge3` — `merge`
- inputs: 0 ← `CreateWindowWall`; 1 ← `WallCleanUp1`; 2 ← `WallCleanUp2`

#### `/BaseOut` — `null`
- inputs: 0 ← `merge3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete21` — `delete`
- inputs: 0 ← `BaseOut`
- parms [defaults: consensus(n=3347)]: `group` = "window_slated roof* door_plane" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallFinalCleanUp` — `subnet`
- inputs: 0 ← `(__dot3)`

#### `/WallsFinalOut` — `null`
- inputs: 0 ← `WallFinalCleanUp`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofFinalCleanUp` — `subnet`
- inputs: 0 ← `delete21`

#### `/RoofFinalOut` — `null`
- inputs: 0 ← `RoofFinalCleanUp`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WindowsAndDoorCleanUp` — `subnet`
- inputs: 0 ← `delete21`

#### `/WindowsDoorsFinalOut` — `null`
- inputs: 0 ← `WindowsAndDoorCleanUp`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge6` — `merge`
- inputs: 0 ← `WallsFinalOut`; 1 ← `RoofFinalOut`; 2 ← `WindowsDoorsFinalOut`

#### `/create_final_colors` — `subnet`
- inputs: 0 ← `merge6`

#### `/ElectricalPropGenerator1` — `AB::ElectricalPropGenerator::2.0`
- nested HDA instance, locked (matches definition)
- parms: `pipe_lngth_1` = ƒ`ch("../stairweel_top_depth")*.6` · `sepparm` = 

#### `/transform3` — `xform`
- inputs: 0 ← `ElectricalPropGenerator1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../WallsFinalOut", D_XMAX)` 0.10000000000000001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/mirror1` — `mirror`
- inputs: 0 ← `transform4`
- parms: `group` = "" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 1 0 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.9999997473787516e-05 · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/switch5` — `switch`
- inputs: 0 ← `transform4`; 1 ← `mirror1`; 2 ← `mirror1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../win_wall_choice")`

#### `/merge4` — `merge`
- inputs: 0 ← `create_final_colors`; 1 ← `switch5`

#### `/switch1` — `switch`
- inputs: 0 ← `create_final_colors`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/null1` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateLightMaps` — `subnet`
- inputs: 0 ← `null1`

#### `/switch4` — `switch`
- inputs: 0 ← `null1`; 1 ← `CreateLightMaps`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../light_map_uvs")`

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/transform5` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/uvtexture1` — `texture`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv1 · `type` = "texture" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/normal1` — `normal`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/material1` — `material`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = "@name=MeterMetal @name=PipeConnectorMetal @name=Pipes @name=WindowSlats" · `shop_materialpath1` = ../mats/StairtopWalls · `group2` = "@name=OutsideWalls @name=WallLowerBand @name=RoofTop @name=ConcreteStep @name=RoofSides" · `shop_materialpath2` = ../mats/Concrete_01

#### `/output1` — `output` [display, render]
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/mats` — `matnet`

### Network `/CreateWindowWall` (23 nodes, context Sop)


#### `/CreateWindowWall/delete12` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "back_wall left_wall right_wall" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWindowWall/knife4` — `knife`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../door_height")-ch("../../polyextrudeLowerBand/dist")` 0 · `dir` = 0 1 0

#### `/CreateWindowWall/delete6` — `delete`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=3347)]: `group` = "left_wall right_wall" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWindowWall/delete7` — `delete`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=3347)]: `group` = " back_wall" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWindowWall/knife6` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `group` = "left_wall right_wall" · `knifeop` = "both" · `origin` = 0 0 ƒ`ch("../../window_width")*0.5` · `dir` = 0 0 1

#### `/CreateWindowWall/knife7` — `knife`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 ƒ`-ch("../../window_width")*0.5` · `dir` = 0 0 1

#### `/CreateWindowWall/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../door_height")-ch("../../polyextrudeLowerBand/dist")-ch("../../window_height")` 0 · `dir` = 0 1 0

#### `/CreateWindowWall/winwall1` — `groupcreate`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 10000 ƒ`ch("../../window_height")+.1` ƒ`ch("../../window_width")+.1` · `t` = 0 ƒ`ch("../knife8/originy")+(ch("../../window_height")*0.5)` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWindowWall/null1` — `null`
- inputs: 0 ← `winwall1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWindowWall/delete8` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = right_wall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWindowWall/delete15` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = right_wall · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateWindowWall/knife10` — `knife`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`ch("../../window_width")*0.5` 0 0 · `dir` = 1 0 0

#### `/CreateWindowWall/knife11` — `knife`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`-ch("../../window_width")*0.5` 0 0 · `dir` = 1 0 0

#### `/CreateWindowWall/knife9` — `knife`
- inputs: 0 ← `knife11`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../door_height")-ch("../../polyextrudeLowerBand/dist")-ch("../../window_height")` 0 · `dir` = 0 1 0

#### `/CreateWindowWall/winwall2` — `groupcreate`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`ch("../../window_width")+.1` ƒ`ch("../../window_height")+.1` 10000 · `t` = 0 ƒ`ch("../knife8/originy")+(ch("../../window_height")*0.5)` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWindowWall/switch1` — `switch`
- inputs: 0 ← `delete15`; 1 ← `winwall2`; 2 ← `delete8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../win_wall_choice")`

#### `/CreateWindowWall/knife12` — `knife`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../door_height")-ch("../../polyextrudeLowerBand/dist")-ch("../../window_height")` 0 · `dir` = 0 1 0

#### `/CreateWindowWall/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `knife12`
- parms [defaults: consensus(n=2149)]: `group` = winwall* · `dist` = ƒ`-ch("../../window_depth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = winOpening · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = WindowWallSides

#### `/CreateWindowWall/delete16` — `delete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3347)]: `group` = winOpening · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateWindowWall/CreateVentedWindows` — `subnet`
- inputs: 0 ← `polyextrude4`

#### `/CreateWindowWall/win_wall` — `groupcreate`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWindowWall/merge4` — `merge`
- inputs: 0 ← `CreateVentedWindows`; 1 ← `win_wall`

#### `/CreateWindowWall/output0` — `output` [display, render]
- inputs: 0 ← `merge4`
- parms: `outputidx` = 0

### Network `/CreateWindowWall/CreateVentedWindows` (22 nodes, context Sop)


#### `/CreateWindowWall/CreateVentedWindows/delete17` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = winOpening · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWindowWall/CreateVentedWindows/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../../../window_width")` ƒ`ch("../../../window_height")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`ch("../../../num_of_rows")` · `cols` = 2

#### `/CreateWindowWall/CreateVentedWindows/normal1` — `normal`
- inputs: 0 ← `delete17`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateWindowWall/CreateVentedWindows/transform4` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateWindowWall/CreateVentedWindows/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateWindowWall/CreateVentedWindows/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWindowWall/CreateVentedWindows/delete21` — `delete`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWindowWall/CreateVentedWindows/grouprange1` — `grouprange`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateWindowWall/CreateVentedWindows/delete20` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateWindowWall/CreateVentedWindows/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../../../window_width")` ƒ`ch("../../../window_height")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreateWindowWall/CreateVentedWindows/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `grid2`
- comment: Referenced from polyextrude5
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude5/group")` · `splittype` = ƒ`ch("../polyextrude5/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude5/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude5/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude5/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude5/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude5/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude5/dist")` · `inset` = ƒ`ch("../polyextrude5/inset")` · `twist` = ƒ`ch("../polyextrude5/twist")` · `divs` = ƒ`ch("../polyextrude5/divs")` · `spinetype` = ƒ`ch("../polyextrude5/spinetype")` · `xformfront` = ƒ`ch("../polyextrude5/xformfront")` · `xformspace` = ƒ`ch("../polyextrude5/xformspace")` · `rst` = ƒ`ch("../polyextrude5/rst")` · `xyz` = ƒ`ch("../polyextrude5/xyz")` · `translate` = ƒ`ch("../polyextrude5/translatex")` ƒ`ch("../polyextrude5/translatey")` ƒ`ch("../polyextrude5/translatez")` · `rotate` = ƒ`ch("../polyextrude5/rotatex")` ƒ`ch("../polyextrude5/rotatey")` ƒ`ch("../polyextrude5/rotatez")` · `scale` = ƒ`ch("../polyextrude5/scalex")` ƒ`ch("../polyextrude5/scaley")` ƒ`ch("../polyextrude5/scalez")` · `shear` = ƒ`ch("../polyextrude5/shear1")` ƒ`ch("../polyextrude5/shear2")` ƒ`ch("../polyextrude5/shear3")` · `pivot` = ƒ`ch("../polyextrude5/pivotx")` ƒ`ch("../polyextrude5/pivoty")` ƒ`ch("../polyextrude5/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude5/pivotrotatex")` ƒ`ch("../polyextrude5/pivotrotatey")` ƒ`ch("../polyextrude5/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude5/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude5/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude5/prexform_translatex")` ƒ`ch("../polyextrude5/prexform_translatey")` ƒ`ch("../polyextrude5/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude5/prexform_rotatex")` ƒ`ch("../polyextrude5/prexform_rotatey")` ƒ`ch("../polyextrude5/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude5/prexform_scalex")` ƒ`ch("../polyextrude5/prexform_scaley")` ƒ`ch("../polyextrude5/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude5/prexform_shear1")` ƒ`ch("../polyextrude5/prexform_shear2")` ƒ`ch("../polyextrude5/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude5/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude5/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude5/frontgrp")` · `outputback` = ƒ`ch("../polyextrude5/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude5/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude5/backgrp")` · `outputside` = ƒ`ch("../polyextrude5/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude5/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude5/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude5/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude5/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude5/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude5/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude5/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude5/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude5/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude5/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude5/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude5/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude5/cuspback")` · `genuvs` = ƒ`ch("../polyextrude5/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude5/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude5/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude5/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude5/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude5/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude5/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude5/interpolation")` · `spacing` = ƒ`ch("../polyextrude5/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude5/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude5/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude5/frontblend")` · `backblend` = ƒ`ch("../polyextrude5/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude5/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude5/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude5/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude5/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude5/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude5/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude5/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude5/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude5/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude5/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude5/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude5/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude5/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude5/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude5/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude5/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude5/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude5/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude5/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude5/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude5/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude5/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude5/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude5/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude5/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude5/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude5/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude5/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude5/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude5/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude5/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude5/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude5/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude5/twistramp2interp")`

#### `/CreateWindowWall/CreateVentedWindows/delete22` — `delete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateWindowWall/CreateVentedWindows/merge5` — `merge`
- inputs: 0 ← `delete20`; 1 ← `delete22`

#### `/CreateWindowWall/CreateVentedWindows/reverse1` — `reverse`
- inputs: 0 ← `merge5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateWindowWall/CreateVentedWindows/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `reverse1`; 1 ← `fuse1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateWindowWall/CreateVentedWindows/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.10000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateWindowWall/CreateVentedWindows/reverse2` — `reverse`
- inputs: 0 ← `polyextrude7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateWindowWall/CreateVentedWindows/groupdelete1` — `groupdelete`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateWindowWall/CreateVentedWindows/window_slated` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWindowWall/CreateVentedWindows/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `window_slated`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateWindowWall/CreateVentedWindows/normal2` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/CreateWindowWall/CreateVentedWindows/output0` — `output` [display, render]
- inputs: 0 ← `normal2`
- parms: `outputidx` = 0

### Network `/WallCleanUp1` (8 nodes, context Sop)


#### `/WallCleanUp1/delete13` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "back_wall left_wall right_wall" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallCleanUp1/knife5` — `knife`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../door_height")-ch("../../polyextrudeLowerBand/dist")` 0 · `dir` = 0 1 0

#### `/WallCleanUp1/delete9` — `delete`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=3347)]: `group` = left_wall · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallCleanUp1/delete10` — `delete`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=3347)]: `group` = " back_wall" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallCleanUp1/delete11` — `delete`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=3347)]: `group` = right_wall · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallCleanUp1/switch2` — `switch`
- inputs: 0 ← `delete9`; 1 ← `delete10`; 2 ← `delete11`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../CreateWindowWall/switch1/input")`

#### `/WallCleanUp1/walls1` — `groupcreate` [display, render]
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallCleanUp1/output0` — `output`
- inputs: 0 ← `walls1`
- parms: `outputidx` = 0

### Network `/WallCleanUp2` (6 nodes, context Sop)


#### `/WallCleanUp2/delete14` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "back_wall left_wall right_wall" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallCleanUp2/delete17` — `delete`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=3347)]: `group` = door_plane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallCleanUp2/delete18` — `delete`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=3347)]: `group` = "roof roof_overhang_sides roof_overhang_underside roof_top" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallCleanUp2/delete19` — `delete`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=3347)]: `group` = "roof roof_overhang_sides roof_overhang_underside roof_top door_plane" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallCleanUp2/merge5` — `merge`
- inputs: 0 ← `delete17`; 1 ← `delete18`; 2 ← `delete19`

#### `/WallCleanUp2/output0` — `output` [display, render]
- inputs: 0 ← `merge5`
- parms: `outputidx` = 0

### Network `/WallFinalCleanUp` (39 nodes, context Sop)


#### `/WallFinalCleanUp/delete20` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "window_slated roof* door_plane" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallFinalCleanUp/fuse1` — `fuse::2.0`
- inputs: 0 ← `delete20`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallFinalCleanUp/delete1` — `delete`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3347)]: `group` = WindowWallSides · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallFinalCleanUp/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallFinalCleanUp/delete2` — `delete`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=3347)]: `group` = win_wall · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallFinalCleanUp/knife1` — `knife`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 ƒ`ch("../../CreateWindowWall/knife8/originy")` 0 · `dir` = 0 1 0

#### `/WallFinalCleanUp/delete3` — `delete`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=3347)]: `group` = win_wall · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallFinalCleanUp/merge1` — `merge`
- inputs: 0 ← `knife1`; 1 ← `delete3`

#### `/WallFinalCleanUp/delete4` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = lower_band · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WallFinalCleanUp/ExtrudeEdges1` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../delete4", D_XSIZE)+1` 0.20000000000000001 ƒ`bbox("../delete4", D_ZSIZE)+1` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WallFinalCleanUp/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `ExtrudeEdges1`
- parms [defaults: consensus(n=2149)]: `group` = ExtrudeEdges1 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 ƒ`-ch("../../polyextrudeLowerBand/dist")` 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = WallLowerBand

#### `/WallFinalCleanUp/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallFinalCleanUp/reverse1` — `reverse`
- inputs: 0 ← `fuse3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WallFinalCleanUp/groupdelete2` — `groupdelete`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=1061)]: `group1` = "* ^WallLowerBand"

#### `/WallFinalCleanUp/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = InsideWalls · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = OutsideWalls · `outputsidegrp` = "on" · `sidegrp` = WallsSides

#### `/WallFinalCleanUp/delete5` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = InsideWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallFinalCleanUp/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = WallLowerBand

#### `/WallFinalCleanUp/fuse4` — `fuse::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallFinalCleanUp/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=702)]: `layout` = "strip" · `spacing` = 0

#### `/WallFinalCleanUp/delete6` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = OutsideWalls · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallFinalCleanUp/fuse5` — `fuse::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallFinalCleanUp/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=702)]: `layout` = "strip" · `spacing` = 0

#### `/WallFinalCleanUp/delete7` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = WallsSides · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WallFinalCleanUp/fuse6` — `fuse::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallFinalCleanUp/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/WallFinalCleanUp/merge2` — `merge`
- inputs: 0 ← `uvunwrap2`; 1 ← `uvunwrap3`; 2 ← `uvunwrap4`

#### `/WallFinalCleanUp/fuse7` — `fuse::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WallFinalCleanUp/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/WallFinalCleanUp/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 2

#### `/WallFinalCleanUp/groupdelete3` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = EdgeBev1

#### `/WallFinalCleanUp/switch2` — `switch`
- inputs: 0 ← `fuse7`; 1 ← `groupdelete3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../WallBevelsOn")`

#### `/WallFinalCleanUp/null1` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WallFinalCleanUp/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WallFinalCleanUp/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = *

#### `/WallFinalCleanUp/switch1` — `switch`
- inputs: 0 ← `null1`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/WallFinalCleanUp/name1` — `name`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = InsideWalls · `name1` = InsideWalls

#### `/WallFinalCleanUp/groupdelete4` — `groupdelete`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WallFinalCleanUp/normal1` — `normal` [display, render]
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WallFinalCleanUp/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/RoofFinalCleanUp` (29 nodes, context Sop)


#### `/RoofFinalCleanUp/delete22` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "window_slated door_plane" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/RoofFinalCleanUp/polyfill1` — `polyfill`
- inputs: 0 ← `delete22`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on" · `patchgroup` = RoofInside

#### `/RoofFinalCleanUp/delete20` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = roof_top · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/RoofFinalCleanUp/delete24` — `delete`
- inputs: 0 ← `delete22`
- parms [defaults: consensus(n=3347)]: `group` = roof_top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoofFinalCleanUp/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete24`
- parms [defaults: consensus(n=1061)]: `group1` = "extrudeFront roof"

#### `/RoofFinalCleanUp/merge7` — `merge`
- inputs: 0 ← `delete20`; 1 ← `groupdelete3`

#### `/RoofFinalCleanUp/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/RoofFinalCleanUp/fuse7` — `fuse::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/RoofFinalCleanUp/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/RoofFinalCleanUp/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 2

#### `/RoofFinalCleanUp/groupdelete4` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = EdgeBev1

#### `/RoofFinalCleanUp/switch2` — `switch`
- inputs: 0 ← `fuse7`; 1 ← `groupdelete4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../RoofBevelsOn")`

#### `/RoofFinalCleanUp/null1` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoofFinalCleanUp/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/RoofFinalCleanUp/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = *

#### `/RoofFinalCleanUp/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/RoofFinalCleanUp/switch1` — `switch`
- inputs: 0 ← `null1`; 1 ← `uvtransform1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/RoofFinalCleanUp/delete1` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = roof_top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoofFinalCleanUp/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/RoofFinalCleanUp/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = RoofTop

#### `/RoofFinalCleanUp/delete2` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = "roof_overhang_sides roof_overhang_underside" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoofFinalCleanUp/groupdelete5` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/RoofFinalCleanUp/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = RoofSides

#### `/RoofFinalCleanUp/delete3` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = RoofInside · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoofFinalCleanUp/groupdelete6` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/RoofFinalCleanUp/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = RoofInside

#### `/RoofFinalCleanUp/merge1` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`; 2 ← `attribcreate3`

#### `/RoofFinalCleanUp/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/RoofFinalCleanUp/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/WindowsAndDoorCleanUp` (54 nodes, context Sop)

- dots: __dot1 ← attribcreate1 0 1; __dot2 ← (__dot1) 0 1; __dot3 ← delete23 0 1

#### `/WindowsAndDoorCleanUp/delete23` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "window_slated door_plane" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WindowsAndDoorCleanUp/delete6` — `delete`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=3347)]: `group` = door_plane · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WindowsAndDoorCleanUp/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WindowsAndDoorCleanUp/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowSlats

#### `/WindowsAndDoorCleanUp/bound1` — `bound`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/WindowsAndDoorCleanUp/group2` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/WindowsAndDoorCleanUp/group1` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/WindowsAndDoorCleanUp/group3` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/WindowsAndDoorCleanUp/switch1` — `switch`
- inputs: 0 ← `group2`; 1 ← `group1`; 2 ← `group3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../win_wall_choice")`

#### `/WindowsAndDoorCleanUp/delete7` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = group* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WindowsAndDoorCleanUp/reverse1` — `reverse`
- inputs: 0 ← `delete7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WindowsAndDoorCleanUp/groupdelete2` — `groupdelete`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WindowsAndDoorCleanUp/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WindowGlowPlane

#### `/WindowsAndDoorCleanUp/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/WindowsAndDoorCleanUp/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/WindowsAndDoorCleanUp/merge3` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `normal1`

#### `/WindowsAndDoorCleanUp/switch2` — `switch`
- inputs: 0 ← `(__dot2)`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/WindowsAndDoorCleanUp/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WindowsAndDoorCleanUp/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout2`
- parms: `dtldel` = *

#### `/WindowsAndDoorCleanUp/switch4` — `switch`
- inputs: 0 ← `switch2`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/WindowsAndDoorCleanUp/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/WindowsAndDoorCleanUp/WindowOut` — `null`
- inputs: 0 ← `uvtransform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WindowsAndDoorCleanUp/delete1` — `delete`
- inputs: 0 ← `delete23`
- parms [defaults: consensus(n=3347)]: `group` = door_plane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WindowsAndDoorCleanUp/CreateDoor` — `subnet`
- inputs: 0 ← `delete1`

#### `/WindowsAndDoorCleanUp/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `CreateDoor`
- parms [defaults: consensus(n=301)]: `t` = 3 0 0 · `s` = 1 1 1

#### `/WindowsAndDoorCleanUp/attribdelete3` — `attribdelete`
- inputs: 0 ← `uvtransform2`
- parms: `ptdel` = "Height Width" · `dtldel` = "coverage numnonpacked"

#### `/WindowsAndDoorCleanUp/DoorOut` — `null`
- inputs: 0 ← `attribdelete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WindowsAndDoorCleanUp/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN-ch("../../polyextrudeLowerBand/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WindowsAndDoorCleanUp/knife1` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/WindowsAndDoorCleanUp/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off"

#### `/WindowsAndDoorCleanUp/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeBack · `dist` = ƒ`ch("../../WallFinalCleanUp/polyextrude1/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = extrudeSide1

#### `/WindowsAndDoorCleanUp/delete5` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeSide1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WindowsAndDoorCleanUp/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `polyextrude1`

#### `/WindowsAndDoorCleanUp/delete3` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = x* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WindowsAndDoorCleanUp/delete4` — `delete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/WindowsAndDoorCleanUp/delete2` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = x* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WindowsAndDoorCleanUp/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WindowsAndDoorCleanUp/merge1` — `merge`
- inputs: 0 ← `delete5`; 1 ← `delete4`; 2 ← `polyextrude3`

#### `/WindowsAndDoorCleanUp/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/WindowsAndDoorCleanUp/fuse1` — `fuse::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WindowsAndDoorCleanUp/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/WindowsAndDoorCleanUp/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 2

#### `/WindowsAndDoorCleanUp/groupdelete4` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = EdgeBev1

#### `/WindowsAndDoorCleanUp/switch3` — `switch`
- inputs: 0 ← `fuse1`; 1 ← `groupdelete4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../WallBevelsOn")`

#### `/WindowsAndDoorCleanUp/groupdelete5` — `groupdelete`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WindowsAndDoorCleanUp/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = ConcreteStep

#### `/WindowsAndDoorCleanUp/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WindowsAndDoorCleanUp/attribdelete2` — `attribdelete`
- inputs: 0 ← `uvlayout3`
- parms: `dtldel` = *

#### `/WindowsAndDoorCleanUp/switch5` — `switch`
- inputs: 0 ← `attribcreate4`; 1 ← `attribdelete2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/WindowsAndDoorCleanUp/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `switch5`
- parms [defaults: consensus(n=301)]: `t` = 4 0 0 · `s` = 1 1 1

#### `/WindowsAndDoorCleanUp/StepOut` — `null`
- inputs: 0 ← `uvtransform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WindowsAndDoorCleanUp/merge2` — `merge`
- inputs: 0 ← `WindowOut`; 1 ← `DoorOut`; 2 ← `StepOut`

#### `/WindowsAndDoorCleanUp/normal2` — `normal`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WindowsAndDoorCleanUp/output0` — `output` [display, render]
- inputs: 0 ← `normal2`
- parms: `outputidx` = 0

### Network `/WindowsAndDoorCleanUp/CreateDoor` (17 nodes, context Sop)


#### `/WindowsAndDoorCleanUp/CreateDoor/transform2` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../../WallFinalCleanUp/polyextrude1/dist")*0.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WindowsAndDoorCleanUp/CreateDoor/groupdelete3` — `groupdelete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WindowsAndDoorCleanUp/CreateDoor/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorPlane

#### `/WindowsAndDoorCleanUp/CreateDoor/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/WindowsAndDoorCleanUp/CreateDoor/DoorGenerator1` — `AB::DoorGenerator::4.0`
- nested HDA instance, locked (matches definition)
- parms: `MasterDoorStyle` = "1" · `handle_side` = ƒ`ch("../../../handle_side")` · `sepparm2` =  · `CM_DoorWidth` = ƒ`point("../foreach_Doors", 0, "Width", 0)` · `CM_DoorHeight` = ƒ`point("../foreach_Doors", 0, "Height", 0)` · `CM_DoorDepth` = ƒ`ch("../../../CM_DoorDepth")` · `CM_doorStileWidth` = ƒ`ch("../../../CM_doorStileWidth")` · `CM_DoorBottomRail` = ƒ`ch("../../../CM_DoorBottomRail")` · `CM_DoorTopRail` = ƒ`ch("../../../CM_DoorTopRail")` · `sepparm3` =  · `sepparm4` =  · `sepparm5` =  · `sepparm` = 

#### `/WindowsAndDoorCleanUp/CreateDoor/DoorPlaneOut` — `null`
- inputs: 0 ← `uvunwrap2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WindowsAndDoorCleanUp/CreateDoor/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `DoorPlaneOut`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = Width · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../DoorPlaneOut", D_XSIZE)` 0 0 0 · `string1` = ""

#### `/WindowsAndDoorCleanUp/CreateDoor/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = Height · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../DoorPlaneOut", D_YSIZE)` 0 0 0 · `string1` = ""

#### `/WindowsAndDoorCleanUp/CreateDoor/transform1` — `xform`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0 0 0 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WindowsAndDoorCleanUp/CreateDoor/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/WindowsAndDoorCleanUp/CreateDoor/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/WindowsAndDoorCleanUp/CreateDoor/foreach_Doors` — `block_begin`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/WindowsAndDoorCleanUp/CreateDoor/CopyDoors` — `copytopoints::2.0`
- inputs: 0 ← `DoorGenerator1`; 1 ← `foreach_Doors`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/WindowsAndDoorCleanUp/CreateDoor/foreach_end1` — `block_end`
- inputs: 0 ← `CopyDoors`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_Doors · `templatepath` = ../foreach_Doors

#### `/WindowsAndDoorCleanUp/CreateDoor/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WindowsAndDoorCleanUp/CreateDoor/switch1` — `switch`
- inputs: 0 ← `uvlayout1`; 1 ← `DoorPlaneOut`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../DoorPlaneOn")`

#### `/WindowsAndDoorCleanUp/CreateDoor/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/create_final_colors` (10 nodes, context Sop)


#### `/create_final_colors/color1` — `color`
- inputs: 0 ← `(0)`
- parms: `group` = "@name=OutsideWalls @name=WallsSides" · `class` = 3 · `color` = ƒ`ch("../../walls_colorr")` ƒ`ch("../../walls_colorg")` ƒ`ch("../../walls_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_final_colors/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = @name=RoofSides · `class` = 3 · `color` = ƒ`ch("../../RoofSidesColorr")` ƒ`ch("../../RoofSidesColorg")` ƒ`ch("../../RoofSidesColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_final_colors/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = @name=WindowSlats · `class` = 3 · `color` = ƒ`ch("../../WindowColorr")` ƒ`ch("../../WindowColorg")` ƒ`ch("../../WindowColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_final_colors/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = @name=WallLowerBand · `class` = 3 · `color` = ƒ`ch("../../WallLowerBandr")` ƒ`ch("../../WallLowerBandg")` ƒ`ch("../../WallLowerBandb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_final_colors/color5` — `color`
- inputs: 0 ← `color4`
- parms: `group` = @name=RoofTop · `class` = 3 · `color` = ƒ`ch("../../RoofTopColorr")` ƒ`ch("../../RoofTopColorg")` ƒ`ch("../../RoofTopColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_final_colors/color6` — `color`
- inputs: 0 ← `color5`
- parms: `group` = @name=DoorPlane · `class` = 3 · `color` = ƒ`ch("../../DoorColorr")` ƒ`ch("../../DoorColorg")` ƒ`ch("../../DoorColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_final_colors/color7` — `color`
- inputs: 0 ← `color6`
- parms: `group` = @name=ConcreteStep · `class` = 3 · `color` = ƒ`ch("../../ConcreteStepColorr")` ƒ`ch("../../ConcreteStepColorg")` ƒ`ch("../../ConcreteStepColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_final_colors/color9` — `color`
- inputs: 0 ← `color7`
- parms: `group` = @name=InsideWalls · `class` = 3 · `color` = ƒ`ch("../../WallsInteriorColorr")` ƒ`ch("../../WallsInteriorColorg")` ƒ`ch("../../WallsInteriorColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_final_colors/color8` — `color`
- inputs: 0 ← `color9`
- parms: `group` = @name=WindowGlowPlane · `class` = 3 · `color` = ƒ`ch("../../GlowPlaneColorr")` ƒ`ch("../../GlowPlaneColorg")` ƒ`ch("../../GlowPlaneColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_final_colors/output0` — `output` [display, render]
- inputs: 0 ← `color8`
- parms: `outputidx` = 0

### Network `/CreateLightMaps` (4 nodes, context Sop)


#### `/CreateLightMaps/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/CreateLightMaps/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CreateLightMaps/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/CreateLightMaps/output0` — `output` [display, render]
- inputs: 0 ← `attribcopy1`
- parms: `outputidx` = 0

### Network `/mats` (5 nodes, context Vop)


#### `/mats/materialbuilder1` — `materialbuilder`

#### `/mats/StairtopWalls` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 1 1 1 · `ramp2c` = 0 0 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Cd`, `Alpha`, `uv`, `displayColor`, `displayOpacity`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `baseN`, `coatN`, `disp`, `vdisp`

#### `/mats/Metal_GalvanizedRusty_01` — `materialbuilder`
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 1 1 1 · `ramp2c` = 0 0 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Cd`, `Alpha`, `uv`, `displayColor`, `displayOpacity`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`, `baseN`, `coatN`, `disp`, `vdisp`

#### `/mats/Concrete_01` — `materialbuilder` [display, render]
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `ramp1c` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp2c` = 1 1 1
- spare parms: `vop_compiler`, `vop_forcecompile`, `uv1`, `st`, `ramp`, `Cd`, `Alpha`, `uv`, `displayColor`, `displayOpacity`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`

#### `/mats/mtlxsubnet` — `subnet`
- spare parms: `tabmenumask`

### Network `/mats/materialbuilder1` (5 nodes, context Vop)


#### `/mats/materialbuilder1/surface_globals` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/materialbuilder1/displacement_globals` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = displace

#### `/mats/materialbuilder1/surface_output` — `output`
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/materialbuilder1/displacement_output` — `output`
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/materialbuilder1/output_collect` — `collect`
- inputs: 0 ← `surface_output`; 1 ← `displacement_output`
- parms [defaults: consensus(n=28)]: `inputnum` = 2

### Network `/mats/StairtopWalls` (32 nodes, context Vop)

- dots: __dot1 ← global1 3 1

#### `/mats/StairtopWalls/uv` — `uvcoords::2.0`

#### `/mats/StairtopWalls/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/StairtopWalls/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/mats/StairtopWalls/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/mats/StairtopWalls/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/mats/StairtopWalls/fit1` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = -0.5 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/mats/StairtopWalls/surfacecolor1` — `surfacecolor::3.0`
- parms: `usePointColor` = "on"

#### `/mats/StairtopWalls/multiply1` — `multiply`
- inputs: 0 ← `fit1`; 1 ← `surfacecolor1`

#### `/mats/StairtopWalls/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = concavity · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = surface

#### `/mats/StairtopWalls/fit3` — `fit`
- inputs: 0 ← `bind1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.20000000000000001 · `destmin` = 0 · `destmax` = 1

#### `/mats/StairtopWalls/colormix1` — `colormix`
- inputs: 0 ← `multiply1`; 2 ← `fit3`
- parms [defaults: consensus(n=42)]: `primary` = 1 0 0 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/mats/StairtopWalls/fit2` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0.29999999999999999 · `destmax` = 0.59999999999999998

#### `/mats/StairtopWalls/baseN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = baseN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/mats/StairtopWalls/coatN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = coatN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/mats/StairtopWalls/disp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = disp · `parmlabel` = "Normal Displacement" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/mats/StairtopWalls/vdisp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = vdisp · `parmlabel` = "Vector Displacement" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/mats/StairtopWalls/st` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = st · `parmlabel` = "" · `parmtype` = "float2" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = "key_value_dict:{"shaderparmcontexts":"surface displace","parmvop":"1"}"

#### `/mats/StairtopWalls/MechanicalsMetal` — `principledshader::2.0` [display, render]
- inputs: 0 ← `uv`; 1 ← `colormix1`; 7 ← `fit2`; 219 ← `baseN`; 220 ← `coatN`; 221 ← `disp`; 222 ← `vdisp`; 228 ← `st`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_texture` = $AB_TEX/Concrete_Plain_Basecolor.tga · `rough_useTexture` = "on" · `rough_texture` = $AB_TEX/Concrete_Plain_Roughness.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Concrete_Plain_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/StairtopWalls/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/mats/StairtopWalls/fit5` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0.40000000000000002 · `destmax` = 0.65000000000000002

#### `/mats/StairtopWalls/principledshader1` — `principledshader::2.0`
- inputs: 7 ← `fit5`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.65000000000000002 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Metal_Rusty_02_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/StairtopWalls/aanoise2` — `aanoise`
- inputs: 0 ← `(__dot1)` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.70799999999999996

#### `/mats/StairtopWalls/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/mats/StairtopWalls/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.10000000000000001 · `destmin` = 0.20000000000000001 · `destmax` = 1

#### `/mats/StairtopWalls/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.35399999999999998

#### `/mats/StairtopWalls/layermix1` — `layermix`
- inputs: 0 ← `principledshader1` (out 2); 1 ← `MechanicalsMetal` (out 2); 2 ← `pow1`
- parms [defaults: consensus(n=13)]: `alpha` = 0.5 · `surfacemode` = "mix" · `dispmode` = "mix"

#### `/mats/StairtopWalls/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `layermix1`

#### `/mats/StairtopWalls/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/StairtopWalls/displaceexports1` — `displaceexports`
- inputs: 0 ← `MechanicalsMetal` (out 2)

#### `/mats/StairtopWalls/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/StairtopWalls/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/mats/StairtopWalls/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

### Network `/mats/Metal_GalvanizedRusty_01` (32 nodes, context Vop)

- dots: __dot1 ← global1 3 1

#### `/mats/Metal_GalvanizedRusty_01/uv` — `uvcoords::2.0`

#### `/mats/Metal_GalvanizedRusty_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/Metal_GalvanizedRusty_01/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/mats/Metal_GalvanizedRusty_01/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/mats/Metal_GalvanizedRusty_01/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/mats/Metal_GalvanizedRusty_01/fit1` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = -0.5 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/mats/Metal_GalvanizedRusty_01/surfacecolor1` — `surfacecolor::3.0`
- parms: `usePointColor` = "on"

#### `/mats/Metal_GalvanizedRusty_01/multiply1` — `multiply`
- inputs: 0 ← `fit1`; 1 ← `surfacecolor1`

#### `/mats/Metal_GalvanizedRusty_01/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = concavity · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = surface

#### `/mats/Metal_GalvanizedRusty_01/fit3` — `fit`
- inputs: 0 ← `bind1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.20000000000000001 · `destmin` = 0 · `destmax` = 1

#### `/mats/Metal_GalvanizedRusty_01/colormix1` — `colormix`
- inputs: 0 ← `multiply1`; 2 ← `fit3`
- parms [defaults: consensus(n=42)]: `primary` = 1 0 0 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/mats/Metal_GalvanizedRusty_01/fit2` — `fit`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0.29999999999999999 · `destmax` = 0.59999999999999998

#### `/mats/Metal_GalvanizedRusty_01/baseN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = baseN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/mats/Metal_GalvanizedRusty_01/coatN` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = coatN · `parmlabel` = "" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"surface","parmvop":"1"}

#### `/mats/Metal_GalvanizedRusty_01/disp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = disp · `parmlabel` = "Normal Displacement" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/mats/Metal_GalvanizedRusty_01/vdisp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = vdisp · `parmlabel` = "Vector Displacement" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = key_value_dict:{"shaderparmcontexts":"displace","parmvop":"1"}

#### `/mats/Metal_GalvanizedRusty_01/st` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = st · `parmlabel` = "" · `parmtype` = "float2" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = surface · `invisible` = "on" · `tags` = "key_value_dict:{"shaderparmcontexts":"surface displace","parmvop":"1"}"

#### `/mats/Metal_GalvanizedRusty_01/MechanicalsMetal` — `principledshader::2.0` [display, render]
- inputs: 0 ← `uv`; 1 ← `colormix1`; 7 ← `fit2`; 219 ← `baseN`; 220 ← `coatN`; 221 ← `disp`; 222 ← `vdisp`; 228 ← `st`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Aluminum_Brushed_baseColor.png · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Aluminum_Brushed_normal.png · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Metal_GalvanizedRusty_01/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 3); 3 ← `ramp1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/mats/Metal_GalvanizedRusty_01/fit5` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0.40000000000000002 · `destmax` = 0.65000000000000002

#### `/mats/Metal_GalvanizedRusty_01/principledshader1` — `principledshader::2.0`
- inputs: 7 ← `fit5`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.65000000000000002 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Metal_Rusty_02_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Metal_GalvanizedRusty_01/aanoise2` — `aanoise`
- inputs: 0 ← `(__dot1)` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.70799999999999996

#### `/mats/Metal_GalvanizedRusty_01/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/mats/Metal_GalvanizedRusty_01/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.10000000000000001 · `destmin` = 0.20000000000000001 · `destmax` = 1

#### `/mats/Metal_GalvanizedRusty_01/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.35399999999999998

#### `/mats/Metal_GalvanizedRusty_01/layermix1` — `layermix`
- inputs: 0 ← `principledshader1` (out 2); 1 ← `MechanicalsMetal` (out 2); 2 ← `pow1`
- parms [defaults: consensus(n=13)]: `alpha` = 0.5 · `surfacemode` = "mix" · `dispmode` = "mix"

#### `/mats/Metal_GalvanizedRusty_01/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `layermix1`

#### `/mats/Metal_GalvanizedRusty_01/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Metal_GalvanizedRusty_01/displaceexports1` — `displaceexports`
- inputs: 0 ← `MechanicalsMetal` (out 2)

#### `/mats/Metal_GalvanizedRusty_01/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Metal_GalvanizedRusty_01/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/mats/Metal_GalvanizedRusty_01/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

### Network `/mats/Concrete_01` (29 nodes, context Vop)

- dots: __dot1 ← global1 3 1

#### `/mats/Concrete_01/uvcoords1` — `uvcoords::2.0`
- parms: `uvattrib` = uv1

#### `/mats/Concrete_01/ramp1` — `rampparm` [display, render]
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "rgb" · `rampcolordefault1c` = 1 1 1 · `rampcolordefault2c` = 0 0 0

#### `/mats/Concrete_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/mats/Concrete_01/surfacecolor1` — `surfacecolor::3.0`
- parms: `usePointColor` = "on"

#### `/mats/Concrete_01/aanoise3` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 0.29999999999999999 0.29999999999999999 0.29999999999999999 · `amp` = 1 · `rough` = 0.5

#### `/mats/Concrete_01/fit5` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.5 · `destmin` = 0 · `destmax` = 1

#### `/mats/Concrete_01/luminance1` — `luminance`
- inputs: 0 ← `fit5`

#### `/mats/Concrete_01/colormix2` — `colormix`
- inputs: 2 ← `luminance1`
- parms [defaults: consensus(n=42)]: `primary` = 0.33300000429153442 0.33300000429153442 0.33300000429153442 · `secondary` = 0.05000000074505806 0.05000000074505806 0.05000000074505806

#### `/mats/Concrete_01/multiply3` — `multiply`
- inputs: 0 ← `ramp1`; 1 ← `colormix2`

#### `/mats/Concrete_01/veins1` — `veins`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=5)]: `pos` = 0 0 0 · `vproj` = 0 · `voffset` = 0 0 0 · `vdir` = 1 0 0 · `vspacing` = 2 · `vatten` = 2 · `vfreq` = 0.20000000000000001 · `nfreq` = 1 1 1 · `namp` = 2 · `evensoft` = "on"

#### `/mats/Concrete_01/colormix1` — `colormix`
- inputs: 2 ← `veins1`
- parms [defaults: consensus(n=42)]: `primary` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `secondary` = 0.33300000429153442 0.33300000429153442 0.33300000429153442

#### `/mats/Concrete_01/multiply1` — `multiply`
- inputs: 0 ← `multiply3`; 1 ← `colormix1`

#### `/mats/Concrete_01/aanoise4` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 10 10 10 · `amp` = 10 · `rough` = 0.5

#### `/mats/Concrete_01/multiply2` — `multiply`
- inputs: 0 ← `global1` (out 8); 1 ← `aanoise4`

#### `/mats/Concrete_01/normalize1` — `normalize`
- inputs: 0 ← `multiply2`

#### `/mats/Concrete_01/tangentnormals1` — `tangentnormals`
- inputs: 0 ← `global1` (out 3); 1 ← `normalize1`
- parms: `Compiler` = 0

#### `/mats/Concrete_01/fit6` — `fit`
- inputs: 0 ← `aanoise3`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/mats/Concrete_01/colormix3` — `colormix`
- inputs: 0 ← `global1` (out 8); 1 ← `tangentnormals1`; 2 ← `fit6`
- parms [defaults: consensus(n=42)]: `primary` = 1 0.69999999999999996 1 · `secondary` = 0.29999999999999999 0.29999999999999999 1

#### `/mats/Concrete_01/principledshader1` — `principledshader::2.0`
- inputs: 1 ← `multiply1`; 219 ← `colormix3`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `rough` = 0.34999999999999998 · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseNormal_texture` = $AB_TEX/Metal_Rusty_02_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Concrete_01/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `principledshader1` (out 2)

#### `/mats/Concrete_01/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Concrete_01/displaceexports1` — `displaceexports`
- inputs: 0 ← `principledshader1` (out 2)

#### `/mats/Concrete_01/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/mats/Concrete_01/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/mats/Concrete_01/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/mats/Concrete_01/aanoise2` — `aanoise`
- inputs: 0 ← `(__dot1)` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.70799999999999996

#### `/mats/Concrete_01/luminance2` — `luminance`
- inputs: 0 ← `aanoise2`

#### `/mats/Concrete_01/fit4` — `fit`
- inputs: 0 ← `luminance2`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.10000000000000001 · `destmin` = 0.20000000000000001 · `destmax` = 1

#### `/mats/Concrete_01/pow1` — `pow`
- inputs: 0 ← `fit4`
- parms [defaults: consensus(n=46)]: `exp` = 0.35399999999999998

### Network `/mats/mtlxsubnet` (5 nodes, context Vop)


#### `/mats/mtlxsubnet/inputs` — `subinput` [display, render]

#### `/mats/mtlxsubnet/mtlxdisplacement` — `mtlxdisplacement`
- parms [defaults: consensus(n=3)]: `signature` = default · `displacement` = 0 · `scale` = 1 · `displacement_vector3` = 0 0 0

#### `/mats/mtlxsubnet/mtlxstandard_surface1` — `mtlxstandard_surface`
- parms: `signature` = default

#### `/mats/mtlxsubnet/surface_output` — `subnetconnector`
- inputs: 0 ← `mtlxstandard_surface1`
- parms [defaults: consensus(n=6)]: `connectorkind` = "output" · `parmaccess` = "" · `parmname` = surface · `parmlabel` = Surface · `parmtype` = "surface" · `parmtypename` = "" · `floatdef` = 0 · `intdef` = 0 · `toggledef` = "off" · `angledef` = 0 · `logfloatdef` = 0 · `float2def` = 0 0 · `float3def` = 0 0 0 · `vectordef` = 0 0 0 · `normaldef` = 0 0 0 · `pointdef` = 0 0 0 · `directiondef` = 1 0 0 · `float4def` = 0 0 0 0 · `floatm2def` = 1 0 0 1 · `float9def` = 1 0 0 0 1 0 0 0 1 · `float16def` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `stringdef` = "" · `filedef` = "" · `imagedef` = "" · `geometrydef` = "" · `colordef` = 0 0 0 · `color4def` = 0 0 0 0 · `bsdfdef` = "" · `dictdef` = "" · `coshaderdef` = "" · `surfacedef` = "" · `displacementdef` = "" · `atmospheredef` = "" · `lightdef` = "" · `lightfilterdef` = "" · `floatadef` =  · `intadef` =  · `vector2adef` =  · `vectoradef` =  · `pointadef` =  · `normaladef` =  · `coloradef` =  · `floatm2adef` =  · `float4adef` =  · `float9adef` =  · `float16adef` =  · `stringadef` =  · `dictadef` =  · `coshaderadef` = "" · `structdef` = "" · `useasparmdefiner` = "off" · `parmuniform` = "on"

#### `/mats/mtlxsubnet/displacement_output` — `subnetconnector`
- inputs: 0 ← `mtlxdisplacement`
- parms [defaults: consensus(n=6)]: `connectorkind` = "output" · `parmaccess` = "" · `parmname` = displacement · `parmlabel` = Displacement · `parmtype` = "displacement" · `parmtypename` = "" · `floatdef` = 0 · `intdef` = 0 · `toggledef` = "off" · `angledef` = 0 · `logfloatdef` = 0 · `float2def` = 0 0 · `float3def` = 0 0 0 · `vectordef` = 0 0 0 · `normaldef` = 0 0 0 · `pointdef` = 0 0 0 · `directiondef` = 1 0 0 · `float4def` = 0 0 0 0 · `floatm2def` = 1 0 0 1 · `float9def` = 1 0 0 0 1 0 0 0 1 · `float16def` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `stringdef` = "" · `filedef` = "" · `imagedef` = "" · `geometrydef` = "" · `colordef` = 0 0 0 · `color4def` = 0 0 0 0 · `bsdfdef` = "" · `dictdef` = "" · `coshaderdef` = "" · `surfacedef` = "" · `displacementdef` = "" · `atmospheredef` = "" · `lightdef` = "" · `lightfilterdef` = "" · `floatadef` =  · `intadef` =  · `vector2adef` =  · `vectoradef` =  · `pointadef` =  · `normaladef` =  · `coloradef` =  · `floatm2adef` =  · `float4adef` =  · `float9adef` =  · `float16adef` =  · `stringadef` =  · `dictadef` =  · `coshaderadef` = "" · `structdef` = "" · `useasparmdefiner` = "off" · `parmuniform` = "on"

## Code (wrangles, Python, multi-line strings) in full
