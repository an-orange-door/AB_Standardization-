# WaterTankGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.WaterTankGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/WaterTankGenerator_2.0/AB_8_8Sop_1WaterTankGenerator_8_82.0`
- operator: `AB::WaterTankGenerator::2.0` label "AB Water Tanks"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 379
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` None, 1 `1` Principled, 2 `2` Unreal
- `UV_LayoutOn` "UV Layout On" toggle · default `0`
- `WaterTankStyle` "Water Tank Style" ordinal · default `0` · menu: 0 `0` Style One, 1 `1` Style Two
- `WaterTankOptions` "Water Tank Options" label · default `Water Tank Options`
- `MainTankRadius` "Main Tank Radius" float · default `2` · range `0 10`
- `MainTankHeight` "Main Tank Height" float · default `7` · range `0.1! 20`
- `RoofPeakHeight` "Roof Peak Height" float · default `2` · range `0.1! 6`
- `TowerOptions` "Tower Options" label · default `Tower Options`
- `TowerBaseHeight` "Tower Base Height" float · default `4` · range `0 10`
- `TowerTopScale` "Tower Top Scale" float · default `0.8` · range `0! 1`
- `AddLadder` "Add Ladder" toggle · default `1`
- `AddeSecondaryTower` "Secondary Tower On" toggle · default `off`
- `TowerSecondaryHeight` "Tower Secondary Height" float · default `3.57` · range `0 10` · hidewhen `{ AddeSecondaryTower != 1 }`
- `TowerStructureDivisions` "Structure Divisions" integer · default `5` · range `0! 5`
- `VerticalSupportWidth` "Vertical Support Width" float · default `0.189` · range `0.001! 1`
- `GussetPlateWidth` "Gusset Width" float · default `0.24` · range `0.001 1`
- `GussetPlateHeight` "Gusset Height" float · default `0.24` · range `0.001 1`
- `GussetPlateDepth` "Gusset Depth" float · default `0.01` · range `0.0001! 1`
- `GussetPlateCornerBevel` "Gusset Corner Bevel" float · default `0.068` · range `0! 1`
- `GussetBevels` "Gusset Bevels" float · default `0.001` · range `0! 1`
- `GussetBevelsShape` "Bevel Shape" ordinal · default `round` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `GussetBevelsDivisions` "Divisions" integer · default `1` · range `1! 20`
- `sepparm` "Separator" separator · default ``
- `MidTankHeight` "Mid Tank Height" float · default `1` · range `0.1 10` · hidewhen `{ WaterTankStyle != 1 }`
- `scale` "Uniform Scale" float · default `1.5` · range `0 10` · hidewhen `{ WaterTankStyle != 1 }`
- `AddMainBandBolts` "Main Band Bolts" toggle · default `0` · hidewhen `{ WaterTankStyle != 1 }`
- `add_band_bev` "Add Band Bevel" toggle · default `1` · hidewhen `{ WaterTankStyle != 1 }`
- `MainSupportAngle` "Main Support Angle" float · default `60` · range `22! 90!` · hidewhen `{ WaterTankStyle != 1 }`
- `LowerPipeRadius` "Lower Pipe Radius" float · default `0.5` · range `0.001 4` · hidewhen `{ WaterTankStyle != 1 }`
- `lower_pipe_height` "Lower Pipe Height" float · default `2` · range `-1 1` · hidewhen `{ WaterTankStyle != 1 }`

## Node type census

`xform` 38, `merge` 28, `null` 24, `object_merge` 21, `convert` 19, `attribcreate::2.0` 19, `normal` 15, `color` 14, `fuse::2.0` 13, `carve` 11, `polyextrude::2.0` 11, `skin` 9, `reverse` 9, `output` 7, `polybevel::3.0` 7, `groupdelete` 7, `switch` 7, `principledshader::2.0` 6, `delete` 6, `groupcreate` 6, `circle` 5, `attribwrangle` 5, `uvflatten::3.0` 5, `uvunwrap` 5, `texture` 5, `aanoise` 4, `attribdelete` 4, `knife` 4, `copytopoints::2.0` 3, `block_begin` 3, `line` 3, `subnet` 2, `matnet` 2, `materialbuilder` 2, `global` 2, `collect` 2, `surfaceexports` 2, `displaceexports` 2, `properties` 2, `layermix` 2, `colormix` 2, `edgefalloff` 2, `luminance` 2, `pow` 2, `subtract` 2, `curvature` 2, `block_end` 2, `uvlayout::3.0` 2, `material` 2, `polywire` 2, `add` 2, `grouprange` 1, `attribpromote` 1, `boolean::2.0` 1, `AB::MetalExtrusionMaker::2.0` 1, `copyxform` 1, `labs::measure_curvature::3.0` 1, `polyfill` 1, `grid` 1, `AB::HardwareMaker::2.0` 1, `AB::TowerGenerator::1.0` 1, `divide` 1, `ray` 1, `join` 1, `resample` 1, `mirror` 1

## Nested HDA types used

- `AB::TowerGenerator::1.0` ×1
- `AB::HardwareMaker::2.0` ×1
- `labs::measure_curvature::3.0` ×1
- `AB::MetalExtrusionMaker::2.0` ×1

## Networks

### Network `/ (asset root)` (4 nodes, context Sop)


#### `/WaterTank_01` — `subnet`

#### `/WaterTank_02` — `subnet`

#### `/switch1` — `switch`
- inputs: 0 ← `WaterTank_01`; 1 ← `WaterTank_02`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../WaterTankStyle")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/WaterTank_01` (112 nodes, context Sop)

- dots: __dot1 ← copytopoints2 0 1; __dot2 ← copytopoints1 0 1; __dot3 ← transform33 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`

#### `/WaterTank_01/TowerGenerator1` — `AB::TowerGenerator::1.0`
- nested HDA instance, locked (matches definition)
- parms: `TowerBaseSize` = ƒ`ch("../circle4/scale")*1.5` · `TowerBaseHeight` = ƒ`ch("../../TowerBaseHeight")` · `TowerBaseScale` = ƒ`ch("../../TowerTopScale")` · `AddeSecondaryTower` = ƒ`ch("../../AddeSecondaryTower")` · `TowerSecondaryHeight` = ƒ`ch("../../TowerSecondaryHeight")` · `TowerStructureDivisions` = ƒ`ch("../../TowerStructureDivisions")` · `VerticalSupportWidth` = ƒ`ch("../../VerticalSupportWidth")` · `GussetPlateWidth` = ƒ`ch("../../GussetPlateWidth")` · `GussetPlateHeight` = ƒ`ch("../../GussetPlateHeight")` · `GussetPlateDepth` = ƒ`ch("../../GussetPlateDepth")` · `GussetPlateCornerBevel` = ƒ`ch("../../GussetPlateCornerBevel")` · `GussetBevels` = ƒ`ch("../../GussetBevels")` · `GussetBevelsShape` = ƒ`ch("../../GussetBevelsShape")` · `GussetBevelsDivisions` = ƒ`ch("../../GussetBevelsDivisions")`

#### `/WaterTank_01/circle4` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../MainTankRadius")` · `order` = 2 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/WaterTank_01/WaterTowerBaseOut` — `null`
- inputs: 0 ← `TowerGenerator1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_01/transform33` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../WaterTowerBaseOut", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_01/transform34` — `xform`
- inputs: 0 ← `transform33`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../MainTankHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_01/merge19` — `merge`
- inputs: 0 ← `transform33`; 1 ← `transform34`

#### `/WaterTank_01/transform35` — `xform`
- inputs: 0 ← `transform34`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_01/transform36` — `xform`
- inputs: 0 ← `transform35`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../RoofPeakHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_01/merge20` — `merge`
- inputs: 0 ← `transform34`; 1 ← `transform35`; 2 ← `transform36`

#### `/WaterTank_01/reverse7` — `reverse`
- inputs: 0 ← `merge20`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WaterTank_01/skin7` — `skin`
- inputs: 0 ← `reverse7`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/WaterTank_01/reverse8` — `reverse`
- inputs: 0 ← `merge19`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WaterTank_01/skin8` — `skin`
- inputs: 0 ← `reverse8`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/WaterTank_01/uvtexture2` — `texture`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/WaterTank_01/uvtexture1` — `texture`
- inputs: 0 ← `skin8`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = -1 1 1

#### `/WaterTank_01/merge21` — `merge`
- inputs: 0 ← `uvtexture2`; 1 ← `uvtexture1`

#### `/WaterTank_01/WaterTankBodyIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WaterTankBodyOut

#### `/WaterTank_01/RoofIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoofOut

#### `/WaterTank_01/merge22` — `merge`
- inputs: 0 ← `WaterTankBodyIn1`; 1 ← `RoofIn1`

#### `/WaterTank_01/carve10` — `carve`
- inputs: 0 ← `skin8`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0.1 · `secondv` = "on" · `domainv2` = 0.9 · `onlybreakpoints` = "off" "off" · `divsv` = 6 · `allubreakpoints` = "off"

#### `/WaterTank_01/convert12` — `convert`
- inputs: 0 ← `carve10`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/WaterTank_01/polywire1` — `polywire`
- inputs: 0 ← `convert12`
- parms [defaults: consensus(n=68)]: `radius` = 0.02 · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 4 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/WaterTank_01/uvtexture3` — `texture`
- inputs: 0 ← `skin7`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/WaterTank_01/convert14` — `convert`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/WaterTank_01/fuse12` — `fuse::2.0`
- inputs: 0 ← `convert14`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WaterTank_01/WatertankRoof` — `attribcreate::2.0`
- inputs: 0 ← `fuse12`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/WaterTank_01/color3` — `color`
- inputs: 0 ← `WatertankRoof`
- parms: `class` = 3 · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_01/normal3` — `normal`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "on"

#### `/WaterTank_01/RoofOut` — `null`
- inputs: 0 ← `normal3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_01/convert13` — `convert`
- inputs: 0 ← `merge21`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/WaterTank_01/fuse11` — `fuse::2.0`
- inputs: 0 ← `convert13`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WaterTank_01/EdgeBev5` — `groupcreate`
- inputs: 0 ← `fuse11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/WaterTank_01/polybevel6` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev5`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 4

#### `/WaterTank_01/divide1` — `divide`
- inputs: 0 ← `polybevel6`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/WaterTank_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WaterTank_01/WatertankBody` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/WaterTank_01/WatertankBodySeams` — `attribcreate::2.0`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/WaterTank_01/merge23` — `merge`
- inputs: 0 ← `WatertankBody`; 1 ← `WatertankBodySeams`

#### `/WaterTank_01/color2` — `color`
- inputs: 0 ← `merge23`
- parms: `class` = 3 · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_01/normal4` — `normal`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_01/WaterTankBodyOut` — `null`
- inputs: 0 ← `normal4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_01/RoofIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WaterTowerBaseOut

#### `/WaterTank_01/merge24` — `merge`
- inputs: 0 ← `merge22`; 1 ← `RoofIn2`

#### `/WaterTank_01/LadderIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LadderOut

#### `/WaterTank_01/transform3` — `xform`
- inputs: 0 ← `LadderIn1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0.064 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_01/merge4` — `merge`
- inputs: 0 ← `merge24`; 1 ← `transform3`

#### `/WaterTank_01/switch1` — `switch` [display, render]
- inputs: 0 ← `merge24`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddLadder")`

#### `/WaterTank_01/MainWaterPipeIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainWaterPipeOut

#### `/WaterTank_01/merge6` — `merge`
- inputs: 0 ← `switch1`; 1 ← `MainWaterPipeIn1`

#### `/WaterTank_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WaterTank_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = *

#### `/WaterTank_01/switch2` — `switch`
- inputs: 0 ← `merge6`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UV_LayoutOn")`

#### `/WaterTank_01/null2` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_01/material1` — `material`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../mats/Metal_GalvanizedRusty_01

#### `/WaterTank_01/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/RooftopProps/WaterTanks.WaterTanks'

#### `/WaterTank_01/switch3` — `switch`
- inputs: 0 ← `null2`; 1 ← `material1`; 2 ← `unreal_material`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MaterialStyle")`

#### `/WaterTank_01/outpupt0` — `output`
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

#### `/WaterTank_01/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = ƒ`-ch("dist")*0.5` 0 0 · `dir` = 1 0 0 · `dist` = 1 · `points` = 2 · `order` = 4

#### `/WaterTank_01/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../RoofOut", D_YMAX)` ƒ`bbox("../RoofOut", D_ZMAX)-.5` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_01/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transform1`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/WaterTank_01/RoofIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoofOut

#### `/WaterTank_01/ray1` — `ray`
- inputs: 0 ← `attribwrangle1`; 1 ← `RoofIn3`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/WaterTank_01/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `ray1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/WaterTank_01/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0 0.5 · `pt2` = 0 -0.5 ƒ`ch("pt1z")`

#### `/WaterTank_01/group1` — `groupcreate`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 2 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/WaterTank_01/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `group1`; 1 ← `attribwrangle2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/WaterTank_01/delete1` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/WaterTank_01/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/WaterTank_01/null1` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_01/transform2` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_01/merge1` — `merge`
- inputs: 0 ← `null1`; 1 ← `transform2`

#### `/WaterTank_01/add2` — `add`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=450)]: `points` = 0 · `add` = "group" · `closedall` = "off"

#### `/WaterTank_01/foreach_end1` — `block_end`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/WaterTank_01/convert1` — `convert`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/WaterTank_01/convert2` — `convert`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/WaterTank_01/merge2` — `merge`
- inputs: 0 ← `convert1`; 1 ← `convert2`

#### `/WaterTank_01/knife1` — `knife`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/WaterTank_01/join1` — `join`
- inputs: 0 ← `knife1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/WaterTank_01/convert3` — `convert`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/WaterTank_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.2 · `filletshape` = "round" · `divisions` = 12

#### `/WaterTank_01/knife2` — `knife`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/WaterTank_01/carve1` — `carve`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.04 · `secondu` = "on" · `domainu2` = 0.96 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/WaterTank_01/convert4` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/WaterTank_01/resample1` — `resample`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.5 · `dosegs` = "off" · `segs` = 10

#### `/WaterTank_01/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = ƒ`ch("../line1/dist")` · `points` = 2 · `order` = 4

#### `/WaterTank_01/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `resample1`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/WaterTank_01/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `line2`; 1 ← `attribwrangle3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/WaterTank_01/mirror1` — `mirror`
- inputs: 0 ← `polybevel1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/WaterTank_01/merge3` — `merge`
- inputs: 0 ← `mirror1`; 1 ← `(__dot1)`

#### `/WaterTank_01/polywire2` — `polywire`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=68)]: `radius` = 0.04 · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 12 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/WaterTank_01/groupdelete2` — `groupdelete`
- inputs: 0 ← `polywire2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WaterTank_01/Ladder` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/WaterTank_01/normal1` — `normal`
- inputs: 0 ← `Ladder`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_01/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_01/LadderOut` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_01/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 0.5 · `order` = 4 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/WaterTank_01/transform4` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.04 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_01/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.6 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_01/transform37` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../WaterTowerBaseOut", D_YMAX)-(ch("../transform4/ty")*2)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_01/transform7` — `xform`
- inputs: 0 ← `transform37`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.4 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_01/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../transform4/ty")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_01/merge5` — `merge`
- inputs: 0 ← `circle1`; 1 ← `transform4`; 2 ← `transform5`; 3 ← `transform37`; 4 ← `transform7`; 5 ← `transform8`

#### `/WaterTank_01/skin1` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/WaterTank_01/reverse1` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WaterTank_01/uvtexture4` — `texture`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "sarclen" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/WaterTank_01/convert15` — `convert`
- inputs: 0 ← `uvtexture4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/WaterTank_01/fuse13` — `fuse::2.0`
- inputs: 0 ← `convert15`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WaterTank_01/MainWaterPipe` — `attribcreate::2.0`
- inputs: 0 ← `fuse13`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/WaterTank_01/color4` — `color`
- inputs: 0 ← `MainWaterPipe`
- parms: `class` = 3 · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_01/normal2` — `normal`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_01/MainWaterPipeOut` — `null`
- inputs: 0 ← `normal2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_01/mats` — `matnet`

### Network `/WaterTank_01/mats` (2 nodes, context Vop)


#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01` — `materialbuilder` [display, render]
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`

#### `/WaterTank_01/mats/principledshader1` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/WaterTank_01/mats/Metal_GalvanizedRusty_01` (18 nodes, context Vop)


#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/MechanicalsMetal` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `rough` = 0.4 · `metallic` = 1 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 0.5 0.5 0.5 · `amp` = 2 · `rough` = 0.5

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/aanoise4` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 100 100 100 · `amp` = 0.01 · `rough` = 0.5

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/colormix2` — `colormix`
- inputs: 2 ← `aanoise4`
- parms [defaults: consensus(n=42)]: `primary` = 0.13300000131130219 0.09063949435949326 0.04827899858355522 · `secondary` = 0.0820000022649765 0.05461199954152107 0.02722400240600109

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/principledshader1` — `principledshader::2.0`
- inputs: 1 ← `colormix2`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.65 · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_type` = bump · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/curvature1` — `curvature`
- inputs: 0 ← `global1` (out 3); 1 ← `global1` (out 8)
- parms: `mode` = 0 · `space` = 1 · `smooth` = "on" · `tolerance` = 1e-5 · `convexscale` = 0 · `convexbias` = 0 · `concavescale` = 1 · `concavebias` = 0.1 · `biasmap` = 0.5

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/pow2` — `pow`
- inputs: 0 ← `curvature1`
- parms [defaults: consensus(n=46)]: `exp` = 1.25

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/subtract1` — `subtract`
- inputs: 0 ← `pow2`; 1 ← `aanoise1`

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/layermix1` — `layermix`
- inputs: 0 ← `principledshader1` (out 2); 1 ← `MechanicalsMetal` (out 2); 2 ← `subtract1`
- parms [defaults: consensus(n=13)]: `alpha` = 0.5 · `surfacemode` = "mix" · `dispmode` = "mix"

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `layermix1`

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/displaceexports1` — `displaceexports`
- inputs: 0 ← `MechanicalsMetal` (out 2)

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/edgefalloff1` — `edgefalloff`
- inputs: 0 ← `global1` (out 5); 1 ← `global1` (out 8)
- parms [defaults: consensus(n=4)]: `basecolor` = 1 1 1 · `falloff` = 2

#### `/WaterTank_01/mats/Metal_GalvanizedRusty_01/luminance3` — `luminance`
- inputs: 0 ← `edgefalloff1`

### Network `/WaterTank_02` (222 nodes, context Sop)

- dots: __dot1 ← reverse4 0 1; __dot2 ← polyextrude4 0 1; __dot3 ← transform14 0 1; __dot4 ← circle2 0 1; __dot5 ← knife1 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`, `__netbox6`

#### `/WaterTank_02/matnet1` — `matnet`

#### `/WaterTank_02/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../LowerPipeRadius")` · `order` = 2 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/WaterTank_02/transform4` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../lower_pipe_height")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/merge3` — `merge`
- inputs: 0 ← `(__dot4)`; 1 ← `transform4`

#### `/WaterTank_02/skin1` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/WaterTank_02/transform12` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../MidTankHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../scale")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_02/OUT1` — `null`
- inputs: 0 ← `transform12`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 ƒ`centroid("../OUT1", D_Y)` 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../../MainTankRadius")` · `order` = 2 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/WaterTank_02/merge4` — `merge`
- inputs: 0 ← `transform4`; 1 ← `OUT1`; 2 ← `circle3`

#### `/WaterTank_02/skin2` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/WaterTank_02/transform8` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_02/transform6` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../MidTankHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../MainTankRadius")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_02/merge5` — `merge`
- inputs: 0 ← `circle3`; 1 ← `transform8`; 2 ← `transform6`

#### `/WaterTank_02/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../MainTankHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_02/skin3` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/WaterTank_02/reverse1` — `reverse`
- inputs: 0 ← `skin3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WaterTank_02/LowerMainTankNurbsOut` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/convert2` — `convert`
- inputs: 0 ← `LowerMainTankNurbsOut`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert4/divu")` · `divv` = 0 · `orderu` = 4

#### `/WaterTank_02/transform11` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_02/transform9` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.75 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_02/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_02/merge7` — `merge`
- inputs: 0 ← `transform7`; 1 ← `transform11`; 2 ← `transform9`; 3 ← `transform10`

#### `/WaterTank_02/skin4` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "on"

#### `/WaterTank_02/reverse2` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WaterTank_02/MainTankTopNurbsOut` — `null`
- inputs: 0 ← `reverse2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/convert3` — `convert`
- inputs: 0 ← `MainTankTopNurbsOut`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert4/divu")` · `divv` = 20 · `orderu` = 4

#### `/WaterTank_02/carve1` — `carve`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.9 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/WaterTank_02/reverse5` — `reverse`
- inputs: 0 ← `carve1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WaterTank_02/carve9` — `carve`
- inputs: 0 ← `reverse5`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/WaterTank_02/transform1` — `xform`
- inputs: 0 ← `carve9`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_02/merge18` — `merge`
- inputs: 0 ← `carve9`; 1 ← `transform1`

#### `/WaterTank_02/skin6` — `skin`
- inputs: 0 ← `merge18`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/WaterTank_02/uvtexture1` — `texture`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/WaterTank_02/reverse3` — `reverse`
- inputs: 0 ← `uvtexture1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WaterTank_02/convert4` — `convert`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 1 · `divv` = 0 · `orderu` = 4

#### `/WaterTank_02/reverse4` — `reverse`
- inputs: 0 ← `skin2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WaterTank_02/convert5` — `convert`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert4/divu")` · `divv` = 0 · `orderu` = 4

#### `/WaterTank_02/carve2` — `carve`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 0.15 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/WaterTank_02/merge8` — `merge`
- inputs: 0 ← `reverse5`; 1 ← `carve2`

#### `/WaterTank_02/convert6` — `convert`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/WaterTank_02/fuse5` — `fuse::2.0`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WaterTank_02/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WaterTank_02/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerStrapOut

#### `/WaterTank_02/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerPipeOut

#### `/WaterTank_02/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainReducerOut

#### `/WaterTank_02/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainTankOut

#### `/WaterTank_02/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainTankTopOut

#### `/WaterTank_02/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MidStrapOut

#### `/WaterTank_02/object_merge11` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainTankBandOut

#### `/WaterTank_02/object_merge13` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TopStrapOut

#### `/WaterTank_02/object_merge14` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerStrapOut1

#### `/WaterTank_02/WaterTankLegsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../WaterTankLegsOut

#### `/WaterTank_02/merge9` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`; 3 ← `object_merge4`; 4 ← `object_merge9`; 5 ← `object_merge10`; 6 ← `object_merge11`; 7 ← `object_merge13`; 8 ← `object_merge14`; 9 ← `WaterTankLegsIn`

#### `/WaterTank_02/merge10` — `merge`
- inputs: 0 ← `transform6`; 1 ← `transform7`

#### `/WaterTank_02/skin5` — `skin`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/WaterTank_02/reverse6` — `reverse`
- inputs: 0 ← `skin5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/WaterTank_02/MainTankNurbsOut` — `null`
- inputs: 0 ← `reverse6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/convert7` — `convert`
- inputs: 0 ← `MainTankNurbsOut`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert4/divu")` · `divv` = 0 · `orderu` = 4

#### `/WaterTank_02/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainTankNurbsOut

#### `/WaterTank_02/carve3` — `carve`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.4 · `secondv` = "on" · `domainv2` = 0.6 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/WaterTank_02/convert8` — `convert`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert4/divu")` · `divv` = 0 · `orderu` = 4

#### `/WaterTank_02/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `convert8`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WaterTank_02/delete5` — `delete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WaterTank_02/normal2` — `normal`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_02/transform13` — `xform`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/WaterTank_02/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/WaterTank_02/CopyPoints1` — `grouprange`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/WaterTank_02/EdgeBev1` — `groupcreate`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/WaterTank_02/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.05 · `filletshape` = "round" · `divisions` = 4

#### `/WaterTank_02/color1` — `color`
- inputs: 0 ← `polybevel1`
- parms: `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_02/groupdelete3` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WaterTank_02/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MainTankBand

#### `/WaterTank_02/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/WaterTank_02/normal3` — `normal`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_02/MainTankBandNoBoltsOut` — `null`
- inputs: 0 ← `normal3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = 0.571 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/WaterTank_02/delete2` — `delete`
- inputs: 0 ← `CopyPoints1`
- parms [defaults: consensus(n=3347)]: `group` = CopyPoints1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/WaterTank_02/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/WaterTank_02/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker2`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/WaterTank_02/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/WaterTank_02/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/WaterTank_02/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/WaterTank_02/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 1 · `Ramp_Color` = 5 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.20000000298023224 · `Ramp_Color2c` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.4000000059604645 · `Ramp_Color3c` = 0.5 0.5 0.5 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 0.6000000238418579 · `Ramp_Color4c` = 0.666700005531311 0.666700005531311 0.666700005531311 · `Ramp_Color4interp` = "constant" · `Ramp_Color5pos` = 0.800000011920929 · `Ramp_Color5c` = 0.75 0.75 0.75 · `Ramp_Color5interp` = "constant"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/WaterTank_02/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/WaterTank_02/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribpromote1`
- parms: `ptdel` = id

#### `/WaterTank_02/groupdelete4` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = CopyPoints1

#### `/WaterTank_02/merge11` — `merge`
- inputs: 0 ← `MainTankBandNoBoltsOut`; 1 ← `groupdelete4`

#### `/WaterTank_02/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LowerMainTankNurbsOut

#### `/WaterTank_02/carve4` — `carve`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0.9 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/WaterTank_02/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainTankNurbsOut

#### `/WaterTank_02/carve5` — `carve`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 0.05 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/WaterTank_02/merge12` — `merge`
- inputs: 0 ← `carve4`; 1 ← `carve5`

#### `/WaterTank_02/EdgeBev4` — `groupcreate`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/WaterTank_02/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev4`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 4

#### `/WaterTank_02/switch3` — `switch`
- inputs: 0 ← `polyextrude3`; 1 ← `polybevel5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../add_band_bev")`

#### `/WaterTank_02/groupdelete5` — `groupdelete`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WaterTank_02/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LowerStrap

#### `/WaterTank_02/color5` — `color`
- inputs: 0 ← `attribcreate2`
- parms: `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_02/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/WaterTank_02/normal4` — `normal`
- inputs: 0 ← `uvflatten3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_02/LowerStrapOut` — `null`
- inputs: 0 ← `normal4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/fuse9` — `fuse::2.0`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WaterTank_02/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `fuse9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LowerPipe

#### `/WaterTank_02/color6` — `color`
- inputs: 0 ← `attribcreate3`
- parms: `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_02/normal5` — `normal`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_02/LowerPipeOut` — `null`
- inputs: 0 ← `normal5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/fuse8` — `fuse::2.0`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WaterTank_02/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `fuse8`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MainReducer

#### `/WaterTank_02/color7` — `color`
- inputs: 0 ← `attribcreate4`
- parms: `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_02/uvflatten4` — `uvflatten::3.0`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/WaterTank_02/normal6` — `normal`
- inputs: 0 ← `uvflatten4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_02/MainReducerOut` — `null`
- inputs: 0 ← `normal6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/merge13` — `merge`
- inputs: 0 ← `convert2`; 1 ← `convert7`

#### `/WaterTank_02/fuse7` — `fuse::2.0`
- inputs: 0 ← `merge13`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WaterTank_02/color2` — `color`
- inputs: 0 ← `fuse7`
- parms: `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_02/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WaterTank_02/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MainTank

#### `/WaterTank_02/normal7` — `normal`
- inputs: 0 ← `attribcreate5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_02/MainTankOut` — `null`
- inputs: 0 ← `normal7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/fuse6` — `fuse::2.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WaterTank_02/color3` — `color`
- inputs: 0 ← `fuse6`
- comment: Referenced from color2
- parms: `group` = ƒ`chs("../color2/group")` · `grouptype` = ƒ`ch("../color2/grouptype")` · `deleteallcolorattribs` = ƒ`ch("../color2/deleteallcolorattribs")` · `enable` = ƒ`ch("../color2/enable")` · `class` = ƒ`ch("../color2/class")` · `colortype` = ƒ`ch("../color2/colortype")` · `color` = ƒ`ch("../color2/colorr")` ƒ`ch("../color2/colorg")` ƒ`ch("../color2/colorb")` · `seed` = ƒ`ch("../color2/seed")` · `rampattribute` = ƒ`chs("../color2/rampattribute")` · `ramprange` = ƒ`ch("../color2/ramprange1")` ƒ`ch("../color2/ramprange2")` · `ramp1pos` = ƒ`ch("../color2/ramp1pos")` · `ramp1c` = ƒ`ch("../color2/ramp1cr")` ƒ`ch("../color2/ramp1cg")` ƒ`ch("../color2/ramp1cb")` · `ramp1interp` = ƒ`ch("../color2/ramp1interp")` · `ramp2pos` = ƒ`ch("../color2/ramp2pos")` · `ramp2c` = ƒ`ch("../color2/ramp2cr")` ƒ`ch("../color2/ramp2cg")` ƒ`ch("../color2/ramp2cb")` · `ramp2interp` = ƒ`ch("../color2/ramp2interp")`

#### `/WaterTank_02/uvflatten6` — `uvflatten::3.0`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/WaterTank_02/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `uvflatten6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MainTankTop

#### `/WaterTank_02/normal8` — `normal`
- inputs: 0 ← `attribcreate6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/WaterTank_02/MainTankTopOut` — `null`
- inputs: 0 ← `normal8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/switch2` — `switch`
- inputs: 0 ← `MainTankBandNoBoltsOut`; 1 ← `merge11`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../AddMainBandBolts")`

#### `/WaterTank_02/MainTankBandOut` — `null`
- inputs: 0 ← `switch2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/convert1` — `convert`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert4/divu")` · `divv` = 0 · `orderu` = 4

#### `/WaterTank_02/fuse2` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WaterTank_02/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.15 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WaterTank_02/EdgeBev2` — `groupcreate`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/WaterTank_02/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.05 · `filletshape` = "round" · `divisions` = 3

#### `/WaterTank_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WaterTank_02/color4` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_02/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WaterTank_02/attribcreate7` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MidStrap

#### `/WaterTank_02/normal9` — `normal`
- inputs: 0 ← `attribcreate7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_02/MidStrapOut` — `null`
- inputs: 0 ← `normal9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainTankNurbsOut

#### `/WaterTank_02/object_merge12` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainTankTopNurbsOut

#### `/WaterTank_02/carve6` — `carve`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.94 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/WaterTank_02/carve7` — `carve`
- inputs: 0 ← `object_merge12`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 0.2 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/WaterTank_02/convert9` — `convert`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert4/divu")` · `divv` = 2 · `orderu` = 4

#### `/WaterTank_02/convert10` — `convert`
- inputs: 0 ← `carve6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert4/divu")` · `divv` = 0 · `orderu` = 4

#### `/WaterTank_02/merge1` — `merge`
- inputs: 0 ← `convert10`; 1 ← `convert9`

#### `/WaterTank_02/fuse3` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WaterTank_02/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.15 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WaterTank_02/color8` — `color`
- inputs: 0 ← `polyextrude1`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_02/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WaterTank_02/attribcreate8` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = TopStrap

#### `/WaterTank_02/normal10` — `normal`
- inputs: 0 ← `attribcreate8`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_02/TopStrapOut` — `null`
- inputs: 0 ← `normal10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/carve8` — `carve`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.3 · `secondv` = "on" · `domainv2` = 0.7 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/WaterTank_02/convert11` — `convert`
- inputs: 0 ← `carve8`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert4/divu")` · `divv` = 0 · `orderu` = 4

#### `/WaterTank_02/fuse4` — `fuse::2.0`
- inputs: 0 ← `convert11`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WaterTank_02/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WaterTank_02/attribcreate9` — `attribcreate::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MainReducer

#### `/WaterTank_02/color9` — `color`
- inputs: 0 ← `attribcreate9`
- parms: `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_02/uvflatten5` — `uvflatten::3.0`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/WaterTank_02/normal11` — `normal`
- inputs: 0 ← `uvflatten5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_02/LowerStrapOut1` — `null`
- inputs: 0 ← `normal11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/WaterTank_02/attribdelete2` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = *

#### `/WaterTank_02/switch1` — `switch`
- inputs: 0 ← `merge9`; 1 ← `attribdelete2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/WaterTank_02/fuse10` — `fuse::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/WaterTank_02/measure_curvature1` — `labs::measure_curvature::3.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `fuse10`
- parms: `fd_curvaturevalues` = 0 · `viscolor` = "off" · `fd_convexadjustment` = 0 · `convexintensity` = 9.14 · `fd_concaveadjustment` = 0 · `convexramp1pos` = 0 · `convexramp1value` = 0 · `convexramp1interp` = "linear" · `convexramp2pos` = 1 · `convexramp2value` = 1 · `convexramp2interp` = "linear" · `concaveramp1pos` = 0 · `concaveramp1value` = 0 · `concaveramp1interp` = "linear" · `concaveramp2pos` = 1 · `concaveramp2value` = 1 · `concaveramp2interp` = "linear"

#### `/WaterTank_02/material1` — `material`
- inputs: 0 ← `measure_curvature1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../matnet1/Metal_GalvanizedRusty_01

#### `/WaterTank_02/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 1 0 · `dist` = ƒ`(bbox("../MainTankBandOut", D_YSIZE)-(ch("../polybevel1/offset")*2)*.9)` · `points` = 2 · `order` = 4

#### `/WaterTank_02/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 1 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WaterTank_02/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=385)]: `group` = "2 3" · `grouptype` = "points" · `offset` = 0.4 · `filletshape` = "round" · `divisions` = 12

#### `/WaterTank_02/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 0.1 · `order` = 4 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/WaterTank_02/transform14` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../polyextrude6/translatex")*0.5` ƒ`ch("../line1/dist")*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/WaterTank_02/transform18` — `xform`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/WaterTank_02/transform17` — `xform`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/boolean1` — `boolean::2.0`
- inputs: 0 ← `transform18`; 1 ← `transform17`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/WaterTank_02/EdgeBev3` — `groupcreate`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/WaterTank_02/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev3`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 4

#### `/WaterTank_02/transform16` — `xform`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/MetalExtrusionMaker1` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `axis` = "2" · `width` = 0.2 · `height` = 0.5 · `thick` = 0.04

#### `/WaterTank_02/transform20` — `xform`
- inputs: 0 ← `MetalExtrusionMaker1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/transform19` — `xform`
- inputs: 0 ← `transform20`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../polyextrude6/translatex")*0.5` ƒ`ch("../line1/dist")*0.5` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/transform22` — `xform`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/transform21` — `xform`
- inputs: 0 ← `transform22`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../MetalExtrusionMaker1/width")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/merge14` — `merge`
- inputs: 0 ← `transform16`; 1 ← `transform21`

#### `/WaterTank_02/transform23` — `xform`
- inputs: 0 ← `transform19`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../circle1/scale")-.1` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `transform23`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 100 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/WaterTank_02/transform29` — `xform`
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/attribcreate11` — `attribcreate::2.0`
- inputs: 0 ← `transform29`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Hinge

#### `/WaterTank_02/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`(ch("../polyextrude8/dist")*2)+ch("../MetalExtrusionMaker1/width")+.1` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/WaterTank_02/transform27` — `xform`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/transform30` — `xform`
- inputs: 0 ← `transform27`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/attribcreate10` — `attribcreate::2.0`
- inputs: 0 ← `transform30`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Pin

#### `/WaterTank_02/merge16` — `merge`
- inputs: 0 ← `attribcreate11`; 1 ← `attribcreate10`

#### `/WaterTank_02/transform32` — `xform`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/attribcreate12` — `attribcreate::2.0`
- inputs: 0 ← `transform32`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Leg

#### `/WaterTank_02/merge15` — `merge`
- inputs: 0 ← `merge16`; 1 ← `attribcreate12`

#### `/WaterTank_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge15`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WaterTank_02/transform25` — `xform`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/transform26` — `xform`
- inputs: 0 ← `transform25`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../MainTankBandNoBoltsOut", D_XMAX)` ƒ`centroid("../MainTankBandOut", D_Y)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/WaterTank_02/delete1` — `delete`
- inputs: 0 ← `transform26`
- parms [defaults: consensus(n=3347)]: `group` = @name=Pin · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WaterTank_02/transform31` — `xform`
- inputs: 0 ← `transform26`
- parms [defaults: consensus(n=3618)]: `group` = @name=Leg · `t` = 0 0 0 · `r` = 0 0 ƒ`-ch("../../MainSupportAngle")` · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`centroid("../PinForCenter", D_X)` ƒ`centroid("../PinForCenter", D_Y)` ƒ`centroid("../PinForCenter", D_Z)`

#### `/WaterTank_02/PinForCenter` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/knife1` — `knife`
- inputs: 0 ← `transform31`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/WaterTank_02/knife2` — `knife`
- inputs: 0 ← `(__dot5)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 ƒ`ch("../polyextrude12/dist")` 0 · `dir` = 0 1 0

#### `/WaterTank_02/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`bbox("../LegsBottom", D_XSIZE)+0.2` ƒ`ch("sizex")` · `t` = ƒ`centroid("../LegsBottom", D_X)` 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/WaterTank_02/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/WaterTank_02/uvunwrap6` — `uvunwrap`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/WaterTank_02/AttatchPlate` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Leg

#### `/WaterTank_02/merge17` — `merge`
- inputs: 0 ← `knife2`; 1 ← `AttatchPlate`

#### `/WaterTank_02/copy1` — `copyxform`
- inputs: 0 ← `merge17`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 4 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/WaterTank_02/color10` — `color`
- inputs: 0 ← `copy1`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/WaterTank_02/groupdelete6` — `groupdelete`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/WaterTank_02/WaterTankLegsOut` — `null`
- inputs: 0 ← `groupdelete6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/attribdelete3` — `attribdelete`
- inputs: 0 ← `material1`
- parms: `ptdel` = "concavity convexity"

#### `/WaterTank_02/normal1` — `normal`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/WaterTank_02/delete3` — `delete`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3347)]: `group` = @name=Leg · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WaterTank_02/polyfill1` — `polyfill`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/WaterTank_02/delete4` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/WaterTank_02/LegsBottom` — `null`
- inputs: 0 ← `delete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/WaterTank_02/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/WaterTank_02/matnet1` (2 nodes, context Vop)


#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01` — `materialbuilder` [display, render]
- parms [defaults: consensus(n=28)]: `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0
- spare parms: `vop_compiler`, `vop_forcecompile`, `Oc`, `Cv`, `Th`, `Ab`, `Cu`, `Vd`, `Nt`, `Ds`, `pre_disp_P`, `pre_disp_utan`, `pre_disp_vtan`, `pre_disp_N`, `Vdt`, `direct`, `indirect`, `Ce`, `direct_emission`, `all_emission`, `all`, `indirect_emission`, `direct_comp`, `indirect_comp`, `all_comp`, `direct_noshadow`, `direct_shadow`, `indirect_noshadow`, `indirect_shadow`, `level`, `diffuselevel`, `specularlevel`, `volumelevel`, `direct_samples`, `indirect_samples`, `nlights`, `direct_noshadow_comp`, `indirect_noshadow_comp`, `nddispersion`, `ndpriority`, `ndior`, `absorption`

#### `/WaterTank_02/matnet1/principledshader1` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01` (18 nodes, context Vop)


#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/MechanicalsMetal` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `rough` = 0.4 · `metallic` = 1 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/global1` — `global`
- parms [defaults: consensus(n=48)]: `contexttype` = surface

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/aanoise1` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 0.5 0.5 0.5 · `amp` = 2 · `rough` = 0.5

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/aanoise4` — `aanoise`
- inputs: 0 ← `global1` (out 3)
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 100 100 100 · `amp` = 0.01 · `rough` = 0.5

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/colormix2` — `colormix`
- inputs: 2 ← `aanoise4`
- parms [defaults: consensus(n=42)]: `primary` = 0.13300000131130219 0.09063949435949326 0.04827899858355522 · `secondary` = 0.0820000022649765 0.05461199954152107 0.02722400240600109

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/principledshader1` — `principledshader::2.0`
- inputs: 1 ← `colormix2`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.65 · `basecolor_texture` = $AB_TEX/Metal_Rusty_02_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_type` = bump · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/curvature1` — `curvature`
- inputs: 0 ← `global1` (out 3); 1 ← `global1` (out 8)
- parms: `mode` = 0 · `space` = 1 · `smooth` = "on" · `tolerance` = 1e-5 · `convexscale` = 0 · `convexbias` = 0 · `concavescale` = 1 · `concavebias` = 0.1 · `biasmap` = 0.5

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/pow2` — `pow`
- inputs: 0 ← `curvature1`
- parms [defaults: consensus(n=46)]: `exp` = 1.25

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/subtract1` — `subtract`
- inputs: 0 ← `pow2`; 1 ← `aanoise1`

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/layermix1` — `layermix`
- inputs: 0 ← `principledshader1` (out 2); 1 ← `MechanicalsMetal` (out 2); 2 ← `subtract1`
- parms [defaults: consensus(n=13)]: `alpha` = 0.5 · `surfacemode` = "mix" · `dispmode` = "mix"

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/surfaceexports1` — `surfaceexports`
- inputs: 0 ← `layermix1`

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/output1` — `output`
- inputs: 0 ← `surfaceexports1`; 1 ← `surfaceexports1` (out 1); 4 ← `surfaceexports1` (out 2)
- parms: `contexttype` = surface · `outputcodelast` = "on" · `parmorder` = ""

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/displaceexports1` — `displaceexports`
- inputs: 0 ← `MechanicalsMetal` (out 2)

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/output2` — `output`
- inputs: 0 ← `displaceexports1`; 1 ← `displaceexports1` (out 1)
- parms: `contexttype` = displace · `outputcodelast` = "on" · `parmorder` = ""

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/properties1` — `properties`
- parms [defaults: consensus(n=23)]: `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))`
- spare parms: `vm_displacebound`

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/collect1` — `collect`
- inputs: 0 ← `output1`; 1 ← `output2`; 2 ← `properties1`
- parms [defaults: consensus(n=28)]: `inputnum` = 3

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/edgefalloff1` — `edgefalloff`
- inputs: 0 ← `global1` (out 5); 1 ← `global1` (out 8)
- parms [defaults: consensus(n=4)]: `basecolor` = 1 1 1 · `falloff` = 2

#### `/WaterTank_02/matnet1/Metal_GalvanizedRusty_01/luminance3` — `luminance`
- inputs: 0 ← `edgefalloff1`

## Code (wrangles, Python, multi-line strings) in full

### `/WaterTank_02/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/WaterTank_02/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```
