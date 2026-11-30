# CityGridGenerator 1.4 — network description

- source: `U:/Git/AssetBashTools/Sops/CityGen/AB.CityGridGenerator.1.4.hda`
- extracted: `C:/abtmp/mx/CityGridGenerator_1.4/AB_8_8Sop_1CityGridGenerator_8_81.4`
- operator: `AB::CityGridGenerator::1.4` label "AB City Grids"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `IconSVG`, `Version`, `VHDA`, `ExtraFileOptions`
- node count (incl. root, excl. locked nested HDA contents): 979
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `VisMode` "Vis Mode" ordinal · default `0` · menu: 0 `0` Pattern Base, 1 `1` Lot Base, 2 `2` Final Output
- `CityPattern` "City Pattern" ordinal · default `0` · menu: 0 `0` Pattern 01, 1 `1` Pattern 02, 2 `2` Pattern 03
- `GridSize` "Grid Size" ordinal · default `1` · menu: 0 `0` 512, 1 `1` 1024, 2 `2` 2048, 3 `3` 4096
- `UE_Attributes` "UE Attributes" toggle · default `0`
- `sepparm4` "Separator" separator · default ``
- `labelparm6` "General Options" label · default ``
- `sepparm8` "Separator" separator · default `` · hidewhen `{ VisMode != 1 }`
- `labelparm4` "Lot Division Options" label · default `` · hidewhen `{ VisMode != 1 }`
- `alignment` "Alignment" ordinal · default `0` · hidewhen `{ VisMode != 1 }` · menu: 0 `0` Longest Edge, 1 `1` Bounding Box XZ · help: Method of orientating the cuts. Bounding box is for worldspace cutting, longest edge is relative to the shape. 
- `min_lot_size` "Minimum Lot Size" float · default `5` · range `0 1` · hidewhen `{ VisMode != 1 }` · help: Primitives smaller than this size will no longer be considered for cutting
- `iterations` "Iterations" integer · default `2` · range `1! 10` · hidewhen `{ VisMode != 1 }` · help: Number of Subdivisions of cutting. 1 will give you 2 primitives, 2 will give you 4, etc etc 
- `shape_seed` "Random Seed" float · default `0` · range `0 10` · hidewhen `{ VisMode != 1 }` · help: Randomization control
- `irregularity` "Irregularity" float · default `0.16` · range `0 1` · hidewhen `{ VisMode != 1 }` · help: Smaller values mean the cuts will be halfway along a primitive, higher values will yield primitives of different sizes. 
- `vertical_bias` "Vertical Bias" float · default `0` · range `-10 10` · hidewhen `{ VisMode != 1 }` · help: Negative numbers will generate horizontal slivers, Positive numbers will generate vertical slivers
- `vertical_packing` "Vertical Packing" float · default `1` · range `1! 10` · hidewhen `{ VisMode != 1 }` · help: Strength on a Gradient that clumps lots together towards the top (or bottom)
- `AreaDelete` "Small Area Size" float · default `100` · range `1! 1000` · hidewhen `{ VisMode != 1 }`
- `sepparm5` "Separator" separator · default ``
- `npts1` "Diagnol Street Count" integer · default `200` · range `1 100000` · hidewhen `{ CityPattern != 0 }`
- `npts5` "Force Total Count" integer · default `200` · range `1 100000` · hidewhen `{ CityPattern != 1 }`
- `npts2` "Pattern Count" integer · default `200` · range `1 100000` · hidewhen `{ CityPattern != 1 }`
- `npts4` "Pattern Count" integer · default `200` · range `1 100000` · hidewhen `{ CityPattern != 2 }`
- `npts3` "Diagnol Street Count" integer · default `200` · range `1 100000` · hidewhen `{ CityPattern != 2 }`
- `seed` "Global Seed" float · default `0` · range `0 10`
- `MaxSmallArea` "Max Small Area" float · default `900` · range `0 1000` · joinnext
- `DeleteSmallAreas` "Delete Small Areas" toggle · default `0`
- `MaxLargeArea` "Max Large Area" float · default `10500` · range `1! 20000` · joinnext
- `DeleteLargeAreas` "Delete Large Areas" toggle · default `0`
- `sepparm3` "Separator" separator · default ``
- `labelparm` "Street Options" label · default ``
- `StreetBaseWidth` "Street Base Width" float · default `10` · range `1 20`
- `sepparm6` "Separator" separator · default ``
- `labelparm5` "Sidewalk Options" label · default ``
- `sepparm7` "Separator" separator · default ``
- `SidewalkMinWidth` "Min Width" float · default `2` · range `0.001 6` · joinnext
- `SidewalkMaxWidth` "Max Width" float · default `4` · range `0.001 6`
- `corner_rad` "Corner Radius" float · default `3` · range `0! 1`
- `curb_height` "Curb Height" float · default `0.1` · range `-1 1`
- `offset` "Curb Bevel" float · default `0.025` · range `0! 1`
- `divisions` "Divisions" integer · default `5` · range `1! 20`
- `cuspangle` "Cusp Angle" float · default `22` · range `0! 180!`
- `sepparm` "Separator" separator · default ``
- `labelparm3` "Color Options" label · default ``
- `building_plane_color` "Building Plane" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `sidewalk_color` "Sidewalk" color size 3 · default `0.05 0.05 0.05` · range `0 1`
- `curbs_color` "Curbs" color size 3 · default `0.0125 0.0125 0.0125` · range `0 1`
- `asphalt_color` "Asphalt" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `crosswalk_clr` "Crosswalks" color size 3 · default `1 1 1` · range `0 1`
- `streetlinmes_clr` "Street Lines" color size 3 · default `0.75 0.75 0.75` · range `0 1`
- `streets_ctr_line_clr` "Streets Center Line" color size 3 · default `1 1 0` · range `0 1`
- `con_pad_clr` "Concrete Pads" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `PK_cornerRad` "Corner Radius" float · default `10` · range `0! 1`
- `divisions2` "Divisions" integer · default `12` · range `1! 20`

## Node type census

`blast` 99, `polysplit::2.0` 84, `edit` 68, `delete` 51, `merge` 47, `attribwrangle` 43, `clip::2.0` 38, `output` 37, `block_begin` 36, `xform` 29, `groupcreate` 28, `null` 27, `attribdelete` 26, `subnet` 23, `polyextrude::2.0` 23, `block_end` 22, `convert` 19, `groupdelete` 17, `fuse::2.0` 17, `switch` 17, `attribcreate::2.0` 16, `object_merge` 15, `carve` 14, `divide` 11, `color` 9, `grid` 8, `facet` 8, `groupexpression` 8, `polybevel::3.0` 8, `texture` 7, `connectivity` 7, `normal` 7, `attribpromote` 7, `scatter::2.0` 6, `ends` 6, `boolean::2.0` 5, `refine` 4, `measure::2.0` 4, `attribvop` 3, `geometryvopglobal::2.0` 3, `geometryvopoutput` 3, `vectofloat` 3, `colormix` 3, `pow` 3, `bind` 3, `voronoifracture::2.0` 3, `AB::RadialFalloff::1.0` 3, `AB::ManhattenDistance::2.0` 3, `timeshift` 3, `grouprange` 3, `name` 3, `bound` 3, `AB::GroupWalls::2.0` 3, `reverse` 3, `intersectionanalysis` 2, `file` 2, `xformbyattrib` 2, `clip` 2, `measure` 2, `clean` 1, `attribcopy` 1, `polyframe` 1, `uvunwrap` 1, `uvtransform::2.0` 1, `polydoctor` 1, `uvlayout::3.0` 1, `partition` 1, `AB::SubdivideLots::2.0` 1, `add` 1, `polyfill` 1, `labs::delete_small_parts` 1, `fuse` 1, `cluster` 1, `labs::color_gradient` 1, `labs::color_adjustment` 1, `compile_end` 1, `compile_begin` 1, `attribrandomize` 1

## Nested HDA types used

- `AB::ManhattenDistance::2.0` ×3
- `AB::RadialFalloff::1.0` ×3
- `AB::GroupWalls::2.0` ×3
- `AB::SubdivideLots::2.0` ×1
- `labs::color_gradient` ×1
- `labs::color_adjustment` ×1
- `labs::delete_small_parts` ×1

## Networks

### Network `/ (asset root)` (80 nodes, context Sop)

- dots: __dot1 ← polybevel1 0 1; __dot2 ← (__dot1) 0 1; __dot3 ← transform2 0 1
- network boxes: `__netbox1`

#### `/CreatePattern_001` — `subnet`

#### `/CreatePattern_002` — `subnet`

#### `/CreatePattern_003` — `subnet`

#### `/Vis` — `subnet`

#### `/output_VisMode` — `output` [display, render]
- inputs: 0 ← `Vis`
- parms: `outputidx` = 0

#### `/CreateBaseGrid` — `subnet`

#### `/BaseGridOut` — `null`
- inputs: 0 ← `CreateBaseGrid`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BuildingPlane` — `groupcreate`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/transform3` — `xform`
- inputs: 0 ← `BuildingPlane`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude_CurbHeight/translatey")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/SidewalkCurbIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SidewalkCurbOut

#### `/carve1` — `carve`
- inputs: 0 ← `SidewalkCurbIn1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/ends1` — `ends`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/delete11` — `delete`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/convert5` — `convert`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/polyextrude_CurbHeight` — `polyextrude::2.0`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.2 0 · `outputfront` = "off" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/reverse3` — `reverse`
- inputs: 0 ← `polyextrude_CurbHeight`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/InPreProcessedBlocks` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutPreProcessedBlocks

#### `/foreach_CreateSidewalks` — `block_begin`
- inputs: 0 ← `InPreProcessedBlocks`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/fuse8` — `fuse::2.0`
- inputs: 0 ← `foreach_CreateSidewalks`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse8`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`prim("../foreach_CreateSidewalks", 0, "SidewalkWidth", 0)` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = ƒ`ch("../corner_rad")` · `filletshape` = "round" · `divisions` = 18

#### `/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`-prim("../foreach_CreateSidewalks", 0, "SidewalkWidth", 0)` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/reverse2` — `reverse`
- inputs: 0 ← `polyextrude5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/convert1` — `convert`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 2 · `divv` = 2 · `orderu` = 2 · `orderv` = 2

#### `/carve2` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.9 · `firstv` = "on" · `domainv1` = 0.1 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SidewalkTop` — `groupcreate`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/carve3` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = ƒ`ch("../carve2/domainu2")` · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 0.1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SidewalkCurb` — `groupcreate`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/SidewalkCurbOut` — `null`
- inputs: 0 ← `SidewalkCurb`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge7` — `merge`
- inputs: 0 ← `SidewalkTop`; 1 ← `SidewalkCurbOut`

#### `/convert4` — `convert`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/fuse7` — `fuse::2.0`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/transform2` — `xform`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude_CurbHeight/translatey")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/merge6` — `merge`
- inputs: 0 ← `reverse3`; 1 ← `transform2`

#### `/fuse9` — `fuse::2.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 3

#### `/Sidewalk` — `groupcreate`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/merge4` — `merge`
- inputs: 0 ← `transform3`; 1 ← `Sidewalk`

#### `/fuse10` — `fuse::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `fuse10`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/delete8` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = SidewalkTop · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/measure2` — `measure::2.0`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/groupexpression1` — `groupexpression`
- inputs: 0 ← `measure2`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@area > 40" · `mergeop1` = "replace"

#### `/delete9` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/DivideSidewalks` — `subnet`
- inputs: 0 ← `delete9`

#### `/GenerateCurves` — `subnet`
- inputs: 0 ← `(__dot3)`

#### `/merge1` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `DivideSidewalks`; 2 ← `GenerateCurves`

#### `/foreach_CreateSidewalks_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `merge1`; 1 ← `foreach_CreateSidewalks_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_CreateSidewalks · `templatepath` = ../foreach_CreateSidewalks

#### `/BasePatternIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BasePatternOut

#### `/attribdelete5` — `attribdelete`
- inputs: 0 ← `BasePatternIn1`
- parms: `ptdel` = Cd

#### `/measure1` — `measure::2.0`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/LargeAreas` — `groupexpression`
- inputs: 0 ← `measure1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = "@area > ch("../MaxLargeArea")" · `mergeop1` = "replace"

#### `/DeleteLargeAreas` — `delete`
- inputs: 0 ← `LargeAreas`
- parms [defaults: consensus(n=3347)]: `group` = LargeAreas · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/switch_DeleteLargeAreas` — `switch`
- inputs: 0 ← `LargeAreas`; 1 ← `DeleteLargeAreas`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../DeleteLargeAreas")`

#### `/SmallArea` — `groupexpression`
- inputs: 0 ← `switch_DeleteLargeAreas`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = "@area < ch("../MaxSmallArea")" · `mergeop1` = "replace"

#### `/deleteSmallAreas` — `delete`
- inputs: 0 ← `SmallArea`
- parms [defaults: consensus(n=3347)]: `group` = SmallArea · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/switch2` — `switch`
- inputs: 0 ← `SmallArea`; 1 ← `deleteSmallAreas`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch2`
- parms: `ptdel` = "density Cd" · `vtxdel` = "N uv" · `primdel` = "area name"

#### `/BasePattern_001` — `null`
- inputs: 0 ← `CreatePattern_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BasePattern_001

#### `/BasePattern_002` — `null`
- inputs: 0 ← `CreatePattern_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BasePattern_002

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BasePattern_003

#### `/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../CityPattern")`

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=879)]: `tol3d` = 1 · `deldegenpoints` = "on"

#### `/subnet2` — `subnet`
- inputs: 0 ← `foreach_end2`

#### `/OutputCurves` — `output`
- inputs: 0 ← `subnet2`
- parms: `outputidx` = 3

#### `/BasePattern_003` — `null`
- inputs: 0 ← `CreatePattern_003`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SidewalkPrep` — `subnet`
- inputs: 0 ← `foreach_end2`

#### `/OutputBlocks` — `output`
- inputs: 0 ← `SidewalkPrep`
- parms: `outputidx` = 2

#### `/ProcessPlanes` — `subnet`
- inputs: 0 ← `foreach_end2`

#### `/output_BuildingPlanes` — `output`
- inputs: 0 ← `ProcessPlanes`
- parms: `outputidx` = 1

#### `/facet2` — `facet`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = SidewalkWidth · `type1` = "int" · `value1v` = ƒ`int(rand($PT)*5)+1` 0 0 0 · `string1` = ""

#### `/OutPreProcessedBlocks` — `null`
- inputs: 0 ← `attribcreate6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BasePatternOut` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_002_Copy` — `subnet`
- comment: SANDBOX - cleanup work. CreatePattern_003 is untouched.

### Network `/CreatePattern_001` (13 nodes, context Sop)

- dots: __dot1 ← object_merge1 0 1; __dot4 ← (__dot1) 0 1

#### `/CreatePattern_001/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BaseGridOut

#### `/CreatePattern_001/CreateDensity` — `attribvop`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vex_strictvariables`

#### `/CreatePattern_001/scatter1` — `scatter::2.0`
- inputs: 0 ← `CreateDensity`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../../npts1")` · `usedensityattrib` = "on" · `emergencylimit` = 53306 · `seed` = ƒ`ch("../../seed")` · `relaxiterations` = 0 · `scaleradiiby` = 0 · `maxradius` = 0 · `vertattribs` = "N uv*"

#### `/CreatePattern_001/voronoifracture1` — `voronoifracture::2.0`
- inputs: 0 ← `(__dot4)`; 1 ← `scatter1`
- parms: `folder_pieces` = 0 · `namemethod` = "overwrite" · `sepparm3` =  · `computeexteriornormals` = "preserve" · `folder_attribs` = 0 · `sepparm` =  · `sepparm2` =  · `folder_cut` = 0 · `triangulation` = "autodetect"

#### `/CreatePattern_001/delete1` — `delete`
- inputs: 0 ← `voronoifracture1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePattern_001/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreatePattern_001/divide1` — `divide`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "on"

#### `/CreatePattern_001/convert1` — `convert`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=785)]: `fromtype` = "poly" · `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreatePattern_001/uvtexture1` — `texture`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "saverage" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreatePattern_001/refine1` — `refine`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 2 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/CreatePattern_001/convert2` — `convert`
- inputs: 0 ← `refine1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/CreatePattern_001/foreach_end1` — `block_end`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = name · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreatePattern_001/output0` — `output` [display, render]
- inputs: 0 ← `foreach_end1`
- parms: `outputidx` = 0

### Network `/CreatePattern_001/CreateDensity` (6 nodes, context Vop)


#### `/CreatePattern_001/CreateDensity/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreatePattern_001/CreateDensity/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 6)

#### `/CreatePattern_001/CreateDensity/pow1` — `pow`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=46)]: `exp` = 0.534

#### `/CreatePattern_001/CreateDensity/colormix1` — `colormix`
- inputs: 2 ← `pow1`
- parms [defaults: consensus(n=42)]: `primary` = 1 1 1 · `secondary` = 0 0 0

#### `/CreatePattern_001/CreateDensity/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `colormix1`

#### `/CreatePattern_001/CreateDensity/bind1` — `bind`
- inputs: 0 ← `colormix1`
- parms [defaults: consensus(n=51)]: `parmname` = density · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/CreatePattern_002` (27 nodes, context Sop)

- dots: __dot1 ← ManhattenDistance3 0 1

#### `/CreatePattern_002/ManhattenDistance3` — `AB::ManhattenDistance::2.0`
- nested HDA instance, **UNLOCKED / edited (matchesdef=0)**
- parms: `ScatterPoints` = ƒ`ch("../../npts1")` · `divsu` = 2 · `FinalSize` = 4096 · `GF_signGraphic1pos` = 0 · `GF_signGraphic1c` = 1 0 0 · `GF_signGraphic1interp` = "constant" · `GF_signGraphic2pos` = 0.20000000298023224 · `GF_signGraphic2c` = 0 1 0 · `GF_signGraphic2interp` = "constant" · `GF_signGraphic3pos` = 0.4000000059604645 · `GF_signGraphic3c` = 0 0 1 · `GF_signGraphic3interp` = "constant" · `GF_signGraphic4pos` = 0.6000000238418579 · `GF_signGraphic4c` = 1 1 0 · `GF_signGraphic4interp` = "constant" · `GF_signGraphic5pos` = 0.800000011920929 · `GF_signGraphic5c` = 0 1 1 · `GF_signGraphic5interp` = "constant"

#### `/CreatePattern_002/attribdelete1` — `attribdelete`
- inputs: 0 ← `ManhattenDistance3`
- parms: `primdel` = Cd

#### `/CreatePattern_002/divide1` — `divide`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 10 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreatePattern_002/RadialFalloff2` — `AB::RadialFalloff::1.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `divide1`
- parms: `min_dist` = 100 · `max_dist` = 4096

#### `/CreatePattern_002/CreateDensity` — `attribvop`
- inputs: 0 ← `RadialFalloff2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vex_strictvariables`

#### `/CreatePattern_002/scatter1` — `scatter::2.0`
- inputs: 0 ← `CreateDensity`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../../npts2")` · `usedensityattrib` = "on" · `emergencylimit` = 53306 · `seed` = ƒ`ch("../../seed")` · `relaxiterations` = 0 · `scaleradiiby` = 0 · `maxradius` = 0 · `vertattribs` = "N uv*"

#### `/CreatePattern_002/bound1` — `bound`
- inputs: 0 ← `ManhattenDistance3`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreatePattern_002/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `bound1`

#### `/CreatePattern_002/delete4` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = y1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePattern_002/voronoifracture1` — `voronoifracture::2.0`
- inputs: 0 ← `delete4`; 1 ← `scatter1`
- parms: `folder_pieces` = 0 · `namemethod` = "overwrite" · `sepparm3` =  · `computeexteriornormals` = "preserve" · `folder_attribs` = 0 · `sepparm` =  · `sepparm2` =  · `folder_cut` = 0 · `triangulation` = "autodetect"

#### `/CreatePattern_002/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BaseGridOut

#### `/CreatePattern_002/null2` — `null`
- inputs: 0 ← `(__dot1)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_002/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 10 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreatePattern_002/transform1` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePattern_002/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `voronoifracture1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 6 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePattern_002/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePattern_002/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 100 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreatePattern_002/transform2` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePattern_002/boolean1` — `boolean::2.0`
- inputs: 0 ← `transform1`; 1 ← `transform2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreatePattern_002/group2` — `groupcreate`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreatePattern_002/delete5` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePattern_002/transform4` — `xform`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePattern_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePattern_002/attribdelete2` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = "dist val" · `primdel` = * · `dtldel` = *

#### `/CreatePattern_002/output0` — `output`
- inputs: 0 ← `attribdelete2`
- parms: `outputidx` = 0

#### `/CreatePattern_002/null1` — `null` [display, render]
- inputs: 0 ← `ManhattenDistance3` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_002/intersectionanalysis2` — `intersectionanalysis`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3)]: `agroup` = "" · `bgroup` = "" · `useproxtol` = "on" · `proxtol` = 0.01 · `detectverts` = "off" · `outputsegs` = "off" · `useinputnumattrib` = "off" · `inputnumattrib` = sourceinput · `useprimnumattrib` = "off" · `primnumattrib` = sourceprim · `useprimuvwattrib` = "off" · `primuvwattrib` = sourceprimuv · `useptnumattrib` = "off" · `ptnumattrib` = sourceptnum

### Network `/CreatePattern_002/ManhattenDistance3` (60 nodes, context Sop)

- dots: __dot1 ← attribwrangle13 0 1

#### `/CreatePattern_002/ManhattenDistance3/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 10 10 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 20 · `cols` = 20

#### `/CreatePattern_002/ManhattenDistance3/scatter1` — `scatter::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../ScatterPoints")` · `usedensityattrib` = "off" · `seed` = 1 · `relaxiterations` = 0 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/CreatePattern_002/ManhattenDistance3/Manhattan_Dist` — `attribwrangle`
- inputs: 0 ← `grid1`; 1 ← `scatter1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002/ManhattenDistance3/Point_rand_Cd_on_val` — `attribwrangle`
- inputs: 0 ← `Manhattan_Dist`
- parms: `snippet` = "@Cd = rand(@val);" · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002/ManhattenDistance3/create_egdes` — `attribwrangle`
- inputs: 0 ← `Point_rand_Cd_on_val`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002/ManhattenDistance3/fill_triangle` — `attribwrangle`
- inputs: 0 ← `create_egdes`
- parms: `group` = triangle · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002/ManhattenDistance3/fuse1` — `fuse::2.0`
- inputs: 0 ← `fill_triangle`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePattern_002/ManhattenDistance3/attribdelete1` — `attribdelete`
- inputs: 0 ← `fuse1`
- parms: `ptdel` = Cd

#### `/CreatePattern_002/ManhattenDistance3/Prim_rand_Cd_on_val` — `attribwrangle`
- inputs: 0 ← `attribdelete1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002/ManhattenDistance3/foreach_begin1` — `block_begin`
- inputs: 0 ← `Prim_rand_Cd_on_val`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreatePattern_002/ManhattenDistance3/divide1` — `divide`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/CreatePattern_002/ManhattenDistance3/convert1` — `convert`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreatePattern_002/ManhattenDistance3/refine1` — `refine`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.09 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/CreatePattern_002/ManhattenDistance3/null1` — `null`
- inputs: 0 ← `refine1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_002/ManhattenDistance3/convert4` — `convert`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreatePattern_002/ManhattenDistance3/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreatePattern_002/ManhattenDistance3/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `convert4`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002/ManhattenDistance3/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = val · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreatePattern_002/ManhattenDistance3/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = Block · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "on" · `sidegrp` = Road

#### `/CreatePattern_002/ManhattenDistance3/attribdelete2` — `attribdelete`
- inputs: 0 ← `polyextrude1`
- parms: `ptdel` = "dist val" · `primdel` = "nvals val vts Cd"

#### `/CreatePattern_002/ManhattenDistance3/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = triangle

#### `/CreatePattern_002/ManhattenDistance3/attribwrangle13` — `attribwrangle`
- inputs: 0 ← `groupdelete1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `seed_GF_signGraphic` = 1 · `GF_signGraphic` = ƒ`ch("../GF_signGraphic")` · `GF_signGraphic1pos` = ƒ`ch("../GF_signGraphic1pos")` · `GF_signGraphic1c` = ƒ`ch("../GF_signGraphic1cr")` ƒ`ch("../GF_signGraphic1cg")` ƒ`ch("../GF_signGraphic1cb")` · `GF_signGraphic1interp` = ƒ`ch("../GF_signGraphic1interp")` · `GF_signGraphic2pos` = ƒ`ch("../GF_signGraphic2pos")` · `GF_signGraphic2c` = ƒ`ch("../GF_signGraphic2cr")` ƒ`ch("../GF_signGraphic2cg")` ƒ`ch("../GF_signGraphic2cb")` · `GF_signGraphic2interp` = ƒ`ch("../GF_signGraphic2interp")` · `GF_signGraphic3pos` = ƒ`ch("../GF_signGraphic3pos")` · `GF_signGraphic3c` = ƒ`ch("../GF_signGraphic3cr")` ƒ`ch("../GF_signGraphic3cg")` ƒ`ch("../GF_signGraphic3cb")` · `GF_signGraphic3interp` = ƒ`ch("../GF_signGraphic3interp")` · `GF_signGraphic4pos` = ƒ`ch("../GF_signGraphic4pos")` · `GF_signGraphic4c` = ƒ`ch("../GF_signGraphic4cr")` ƒ`ch("../GF_signGraphic4cg")` ƒ`ch("../GF_signGraphic4cb")` · `GF_signGraphic4interp` = ƒ`ch("../GF_signGraphic4interp")` · `GF_signGraphic5pos` = ƒ`ch("../GF_signGraphic5pos")` · `GF_signGraphic5c` = ƒ`ch("../GF_signGraphic5cr")` ƒ`ch("../GF_signGraphic5cg")` ƒ`ch("../GF_signGraphic5cb")` · `GF_signGraphic5interp` = ƒ`ch("../GF_signGraphic5interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `seed_GF_signGraphic`, `GF_signGraphic`, `vex_strictvariables`

#### `/CreatePattern_002/ManhattenDistance3/delete2` — `delete`
- inputs: 0 ← `attribwrangle13`
- parms [defaults: consensus(n=3347)]: `group` = Road · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePattern_002/ManhattenDistance3/groupdelete2` — `groupdelete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePattern_002/ManhattenDistance3/connectivity2` — `connectivity`
- inputs: 0 ← `groupdelete2`

#### `/CreatePattern_002/ManhattenDistance3/foreach_begin5` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/CreatePattern_002/ManhattenDistance3/convert5` — `convert`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreatePattern_002/ManhattenDistance3/carve3` — `carve` [bypass]
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../divsu")` · `allubreakpoints` = "off" · `extractop` = "xpoint"

#### `/CreatePattern_002/ManhattenDistance3/ends2` — `ends`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/CreatePattern_002/ManhattenDistance3/delete7` — `delete`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=3347)]: `group` = `(chs("../carve3/divsu")-1)` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePattern_002/ManhattenDistance3/uvtexture3` — `texture`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "saverage" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreatePattern_002/ManhattenDistance3/foreach_end5` — `block_end`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity2/attribname")` · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/CreatePattern_002/ManhattenDistance3/connectivity1` — `connectivity`
- inputs: 0 ← `foreach_end5`

#### `/CreatePattern_002/ManhattenDistance3/RoadLines1` — `groupcreate`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreatePattern_002/ManhattenDistance3/merge2` — `merge`
- inputs: 0 ← `delete2`; 1 ← `RoadLines1`

#### `/CreatePattern_002/ManhattenDistance3/foreach_begin4` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/CreatePattern_002/ManhattenDistance3/carve2` — `carve`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = KEYFRAMED(2 seg) bezier(); bezier() · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreatePattern_002/ManhattenDistance3/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = Timeshift · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(fit01(rand(detail("../foreach_begin4_metadata1", "iteration", 0)) ,1.0, 100))` 0 0 0 · `string1` = ""

#### `/CreatePattern_002/ManhattenDistance3/foreach_begin4_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end4

#### `/CreatePattern_002/ManhattenDistance3/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribcreate1`; 1 ← `foreach_begin4_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002/ManhattenDistance3/LinesOut` — `null`
- inputs: 0 ← `attribwrangle2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_002/ManhattenDistance3/timeshift1` — `timeshift`
- inputs: 0 ← `LinesOut`
- parms [defaults: consensus(n=9)]: `method` = "byframe" · `frame` = ƒ`$F-ch("Shift")` · `integerframe` = "on" · `time` = ƒ`$T` · `rangeclamp` = "none" · `frange` = ƒ`$FSTART` ƒ`$FEND` · `trange` = ƒ`$TSTART` ƒ`$TEND` · `Shift` = ƒ`point("../LinesOut", 0, "Timeshift", 0)`
- spare parms: `method`, `frame`, `integerframe`, `time`, `rangeclamp`, `frange`, `trange`, `Shift`

#### `/CreatePattern_002/ManhattenDistance3/grouprange1` — `grouprange`
- inputs: 0 ← `timeshift1`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPoints · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreatePattern_002/ManhattenDistance3/foreach_end4` — `block_end`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/CreatePattern_002/ManhattenDistance3/RoadLines` — `groupcreate`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreatePattern_002/ManhattenDistance3/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `RoadLines`

#### `/CreatePattern_002/ManhattenDistance3/switch1` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `merge2`; 2 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 2

#### `/CreatePattern_002/ManhattenDistance3/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/CreatePattern_002/ManhattenDistance3/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../FinalSize")`

#### `/CreatePattern_002/ManhattenDistance3/attribdelete5` — `attribdelete`
- inputs: 0 ← `transform2`
- parms: `ptdel` = "Timeshift bld_id colorid Cd id" · `vtxdel` = uv · `primdel` = "class name" · `dtldel` = xform

#### `/CreatePattern_002/ManhattenDistance3/name2` — `name`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = Block · `name1` = Block

#### `/CreatePattern_002/ManhattenDistance3/groupdelete3` — `groupdelete`
- inputs: 0 ← `name2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePattern_002/ManhattenDistance3/delete5` — `delete`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=3347)]: `group` = @name=RoadLines · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePattern_002/ManhattenDistance3/uvtexture2` — `texture`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreatePattern_002/ManhattenDistance3/normal1` — `normal`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/CreatePattern_002/ManhattenDistance3/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/CreatePattern_002/ManhattenDistance3/delete6` — `delete`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=3347)]: `group` = @name=RoadLines · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePattern_002/ManhattenDistance3/output1` — `output`
- inputs: 0 ← `delete6`
- parms: `outputidx` = 1

#### `/CreatePattern_002/ManhattenDistance3/polyextrude2` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "on" · `frontgrp` = Block · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = Road

#### `/CreatePattern_002/ManhattenDistance3/output2` — `output`
- inputs: 0 ← `polyextrude2`
- parms: `outputidx` = 2

### Network `/CreatePattern_002/CreateDensity` (6 nodes, context Vop)


#### `/CreatePattern_002/CreateDensity/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreatePattern_002/CreateDensity/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 6)

#### `/CreatePattern_002/CreateDensity/pow1` — `pow`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=46)]: `exp` = 0.534

#### `/CreatePattern_002/CreateDensity/colormix1` — `colormix`
- inputs: 2 ← `pow1`
- parms [defaults: consensus(n=42)]: `primary` = 1 1 1 · `secondary` = 0 0 0

#### `/CreatePattern_002/CreateDensity/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `colormix1`

#### `/CreatePattern_002/CreateDensity/bind1` — `bind`
- inputs: 0 ← `colormix1`
- parms [defaults: consensus(n=51)]: `parmname` = density · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/CreatePattern_003` (112 nodes, context Sop)


#### `/CreatePattern_003/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BaseGridOut

#### `/CreatePattern_003/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 4096 4096 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreatePattern_003/transform4` — `xform`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePattern_003/knife1` — `clip::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 10.961505889892578 0 0 · `dir` = 1 0 0

#### `/CreatePattern_003/knife2` — `clip::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = -7.471843719482422 0 0 · `dir` = 1 0 0

#### `/CreatePattern_003/merge1` — `merge`
- inputs: 0 ← `knife1`; 1 ← `knife2`

#### `/CreatePattern_003/knife3` — `clip::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0.4443359524011612 0.0001220703125 -722.5195922851563 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/knife4` — `clip::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 -9.84344928938103e-22 -689.6012573242188 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/merge2` — `merge`
- inputs: 0 ← `knife3`; 1 ← `knife4`

#### `/CreatePattern_003/knife5` — `clip::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0.4443359375 0 1066.0467529296875 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/knife6` — `clip::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 1.4740358515694953e-21 1109.93798828125 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/merge3` — `merge`
- inputs: 0 ← `knife5`; 1 ← `knife6`

#### `/CreatePattern_003/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePattern_003/switch1` — `switch`
- inputs: 0 ← `fuse1`; 1 ← `grid1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreatePattern_003/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 10 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreatePattern_003/group1` — `groupcreate`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreatePattern_003/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePattern_003/transform8` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePattern_003/knife7` — `clip::2.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 137.5106964111328 0 0 · `dir` = 1 0 0

#### `/CreatePattern_003/knife8` — `clip::2.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 121.1451416015625 0 0 · `dir` = 1 0 0

#### `/CreatePattern_003/merge4` — `merge`
- inputs: 0 ← `knife7`; 1 ← `knife8`

#### `/CreatePattern_003/knife9` — `clip::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 263.7915344238281 0 0 · `dir` = 1 0 0

#### `/CreatePattern_003/knife10` — `clip::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 249.6900177001953 0 0 · `dir` = 1 0 0

#### `/CreatePattern_003/merge5` — `merge`
- inputs: 0 ← `knife9`; 1 ← `knife10`

#### `/CreatePattern_003/knife11` — `clip::2.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = -120.2564697265625 0 0 · `dir` = 1 0 0

#### `/CreatePattern_003/knife12` — `clip::2.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = -136.53489685058594 0 0 · `dir` = 1 0 0

#### `/CreatePattern_003/merge6` — `merge`
- inputs: 0 ← `knife11`; 1 ← `knife12`

#### `/CreatePattern_003/fuse2` — `fuse::2.0`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePattern_003/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 100 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreatePattern_003/transform2` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePattern_003/ManhattenDistance3` — `AB::ManhattenDistance::2.0`
- nested HDA instance, **UNLOCKED / edited (matchesdef=0)**
- parms: `ScatterPoints` = 200 · `FinalSize` = 4096 · `GF_signGraphic1pos` = 0 · `GF_signGraphic1c` = 1 0 0 · `GF_signGraphic1interp` = "constant" · `GF_signGraphic2pos` = 0.20000000298023224 · `GF_signGraphic2c` = 0 1 0 · `GF_signGraphic2interp` = "constant" · `GF_signGraphic3pos` = 0.4000000059604645 · `GF_signGraphic3c` = 0 0 1 · `GF_signGraphic3interp` = "constant" · `GF_signGraphic4pos` = 0.6000000238418579 · `GF_signGraphic4c` = 1 1 0 · `GF_signGraphic4interp` = "constant" · `GF_signGraphic5pos` = 0.800000011920929 · `GF_signGraphic5c` = 0 1 1 · `GF_signGraphic5interp` = "constant"

#### `/CreatePattern_003/null3` — `null`
- inputs: 0 ← `ManhattenDistance3` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_003/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `null3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 500 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreatePattern_003/transform11` — `xform`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePattern_003/boolean4` — `boolean::2.0`
- inputs: 0 ← `transform2`; 1 ← `transform11`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreatePattern_003/subnet2` — `subnet`
- inputs: 0 ← `boolean4`

#### `/CreatePattern_003/subnet1` — `subnet`

#### `/CreatePattern_003/blast6` — `blast`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1024)]: `group` = 16 · `negate` = "off"

#### `/CreatePattern_003/blast7` — `blast`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=1024)]: `group` = "2 7 30 121 140 179 182 187" · `negate` = "off"

#### `/CreatePattern_003/blast8` — `blast`
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=1024)]: `group` = "14 74 77 119 139 141-143 171 173" · `negate` = "off"

#### `/CreatePattern_003/merge7` — `merge`
- inputs: 0 ← `subnet2`; 1 ← `blast8`

#### `/CreatePattern_003/subnet4` — `subnet`
- inputs: 0 ← `merge7`

#### `/CreatePattern_003/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=744)]: `splitloc` = "0e0:0.177360 0e5:0.885145" · `pathtype` = "shortest"

#### `/CreatePattern_003/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "257e0:0.305754 257e5:0.814262" · `pathtype` = "shortest"

#### `/CreatePattern_003/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "258e0:0.259528 258e5:0.543789" · `pathtype` = "shortest"

#### `/CreatePattern_003/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "260e2:0.068031 260e0:0.330544" · `pathtype` = "shortest"

#### `/CreatePattern_003/blast1` — `blast`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=1024)]: `group` = 261 · `negate` = "off"

#### `/CreatePattern_003/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 258 · `negate` = "off"

#### `/CreatePattern_003/edit1` — `edit`
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 818 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 542.199462890625 0 577.6029052734375 · `leadislandhint` = 818 · `distmetric` = "surface"

#### `/CreatePattern_003/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 126e2:0.611205 · `pathtype` = "quadcut"

#### `/CreatePattern_003/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = 260e0:0.022653 · `pathtype` = "quadcut"

#### `/CreatePattern_003/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = 261e0:0.539892 · `pathtype` = "quadcut"

#### `/CreatePattern_003/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = 262e0:0.041484 · `pathtype` = "quadcut"

#### `/CreatePattern_003/blast3` — `blast`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=1024)]: `group` = "260 262" · `negate` = "off"

#### `/CreatePattern_003/edit2` — `edit`
- inputs: 0 ← `blast3`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "584-585 1168-1169" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 0 1 1 · `p` = 415.79803466796875 0 -849.2887573242188 · `leadislandhint` = 1169 · `distmetric` = "surface"

#### `/CreatePattern_003/blast4` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = "29 100 163" · `negate` = "on"

#### `/CreatePattern_003/edit3` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1 3-4 7-9" · `grouptype` = "points" · `t` = 0 0 325.48779296875 · `s` = 1 1 1 · `p` = -727.2877807617188 0 -1164.712646484375 · `leadislandhint` = 9 · `distmetric` = "surface"

#### `/CreatePattern_003/merge8` — `merge`
- inputs: 0 ← `edit2`; 1 ← `edit3`

#### `/CreatePattern_003/blast10` — `blast`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=1024)]: `group` = "13 17 116 120 168" · `negate` = "on"

#### `/CreatePattern_003/edit4` — `edit`
- inputs: 0 ← `blast10`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 3-5 9-10 12 15-16 19" · `grouptype` = "points" · `t` = 29.49224853515625 0 0 · `s` = 1 1 1 · `p` = -1020.8087158203125 0 -3.559906005859375 · `leadislandhint` = 19 · `distmetric` = "surface"

#### `/CreatePattern_003/merge9` — `merge`
- inputs: 0 ← `merge8`; 1 ← `edit4`

#### `/CreatePattern_003/edit5` — `edit`
- inputs: 0 ← `merge9`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 37-38 · `grouptype` = "points" · `t` = 9.110015869140625 0 0 · `s` = 1 1 1 · `p` = -148.66835021972656 -3.814697265625e-6 383.1844482421875 · `leadislandhint` = 38 · `distmetric` = "surface"

#### `/CreatePattern_003/blast11` — `blast`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=1024)]: `group` = "239 247" · `negate` = "on"

#### `/CreatePattern_003/edit6` — `edit`
- inputs: 0 ← `blast11`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1-2 5 7" · `grouptype` = "points" · `t` = 0 0 49.4122200012207 · `s` = 1 1 1 · `p` = -246.0518798828125 3.814697265625e-6 62.375274658203125 · `leadislandhint` = 7 · `distmetric` = "surface"

#### `/CreatePattern_003/merge10` — `merge`
- inputs: 0 ← `edit5`; 1 ← `edit6`

#### `/CreatePattern_003/edit7` — `edit`
- inputs: 0 ← `merge10`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "821-822 874-875" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 686.897705078125 0 820.1185302734375 · `leadislandhint` = 875 · `distmetric` = "surface"

#### `/CreatePattern_003/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "174e3:0.264250 174e1:0.827270" · `pathtype` = "shortest"

#### `/CreatePattern_003/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = "272e0:0.525176 272e3:0.673179" · `pathtype` = "shortest"

#### `/CreatePattern_003/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = "173e3:0.366785 173e1:0.724396" · `pathtype` = "shortest"

#### `/CreatePattern_003/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = "274e0:0.846159 274e2:0.422284" · `pathtype` = "shortest"

#### `/CreatePattern_003/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = "189e2:0.527395 189e3:0.603669" · `pathtype` = "shortest"

#### `/CreatePattern_003/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = "190e0:0.539741 190e1:0.283271" · `pathtype` = "shortest"

#### `/CreatePattern_003/blast12` — `blast`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=1024)]: `group` = "270 273-274 277" · `negate` = "off"

#### `/CreatePattern_003/blast13` — `blast`
- inputs: 0 ← `blast12`
- parms [defaults: consensus(n=1024)]: `group` = "189 193 200 224 227" · `negate` = "off" · `removegrp` = "off"

#### `/CreatePattern_003/blast14` — `blast`
- inputs: 0 ← `blast12`
- parms [defaults: consensus(n=1024)]: `group` = "189 193 200 224 227" · `negate` = "on" · `removegrp` = "off"

#### `/CreatePattern_003/knife14` — `clip::2.0`
- inputs: 0 ← `blast14`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = -627.5832214355469 0 1552.2052001953125 · `dir` = 1 0 0

#### `/CreatePattern_003/knife13` — `clip::2.0`
- inputs: 0 ← `blast14`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = -548.0087890625 0 1552.2052001953125 · `dir` = 1 0 0

#### `/CreatePattern_003/merge11` — `merge`
- inputs: 0 ← `knife14`; 1 ← `knife13`

#### `/CreatePattern_003/merge12` — `merge`
- inputs: 0 ← `blast13`; 1 ← `merge11`

#### `/CreatePattern_003/subnet6` — `subnet`
- inputs: 0 ← `merge12`

#### `/CreatePattern_003/blast15` — `blast`
- inputs: 0 ← `subnet6`
- parms [defaults: consensus(n=1024)]: `group` = "39-40 69-70" · `negate` = "on"

#### `/CreatePattern_003/edit8` — `edit`
- inputs: 0 ← `blast15`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0-3 8 11 13-14" · `grouptype` = "points" · `t` = 0 0 -453.140625 · `s` = 1 1 1 · `p` = 1645.419921875 0 555.91796875 · `leadislandhint` = 14 · `distmetric` = "surface"

#### `/CreatePattern_003/merge14` — `merge`
- inputs: 0 ← `subnet6`; 1 ← `edit8`

#### `/CreatePattern_003/blast16` — `blast`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=1024)]: `group` = 0-1 · `negate` = "on"

#### `/CreatePattern_003/edit9` — `edit`
- inputs: 0 ← `blast16`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1 5" · `grouptype` = "points" · `t` = 24.703857421875 0 0 · `s` = 1 1 1 · `p` = 1712.1490478515625 0 -314.3179931640625 · `leadislandhint` = 5 · `distmetric` = "surface"

#### `/CreatePattern_003/merge15` — `merge`
- inputs: 0 ← `merge14`; 1 ← `edit9`

#### `/CreatePattern_003/edit10` — `edit`
- inputs: 0 ← `merge15`
- extra files (locked/stashed data?): edit10.gdelta
- parms [defaults: consensus(n=786)]: `group` = 613-614 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 5.480663299560547 7.62939453125e-6 -1188.6865234375 · `leadislandhint` = 614 · `distmetric` = "surface"

#### `/CreatePattern_003/blast17` — `blast`
- inputs: 0 ← `edit10`
- parms [defaults: consensus(n=1024)]: `group` = 613-614 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/edit11` — `edit`
- inputs: 0 ← `blast17`
- extra files (locked/stashed data?): edit11.gdelta
- parms [defaults: consensus(n=786)]: `group` = 669-670 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -24.216007232666016 0 1617.7452392578125 · `leadislandhint` = 670 · `distmetric` = "surface"

#### `/CreatePattern_003/blast18` — `blast`
- inputs: 0 ← `edit11`
- parms [defaults: consensus(n=1024)]: `group` = 669-670 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/edit12` — `edit`
- inputs: 0 ← `blast18`
- extra files (locked/stashed data?): edit12.gdelta
- parms [defaults: consensus(n=786)]: `group` = 35 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -23.7069091796875 -3.814697265625e-6 196.698486328125 · `leadislandhint` = 35 · `distmetric` = "surface"

#### `/CreatePattern_003/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `edit12`
- parms [defaults: consensus(n=385)]: `group` = 35 · `grouptype` = "points" · `offset` = 111 · `filletshape` = "round" · `divisions` = 15

#### `/CreatePattern_003/edit13` — `edit`
- inputs: 0 ← `polybevel1`
- extra files (locked/stashed data?): edit13.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1137 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -548.0087890625 0 893.0360717773438 · `leadislandhint` = 1137 · `distmetric` = "surface"

#### `/CreatePattern_003/blast19` — `blast`
- inputs: 0 ← `edit13`
- parms [defaults: consensus(n=1024)]: `group` = "21 248-251" · `negate` = "on"

#### `/CreatePattern_003/edit15` — `edit`
- inputs: 0 ← `blast19`
- extra files (locked/stashed data?): edit15.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 3-11" · `grouptype` = "points" · `t` = 81.99981689453125 0 0 · `s` = 0 1 1 · `p` = -696.5449829101563 0 1567.611083984375 · `leadislandhint` = 4 · `distmetric` = "surface"

#### `/CreatePattern_003/blast20` — `blast`
- inputs: 0 ← `edit15`
- parms [defaults: consensus(n=1024)]: `group` = 1 · `negate` = "on"

#### `/CreatePattern_003/edit16` — `edit`
- inputs: 0 ← `blast20`
- extra files (locked/stashed data?): edit16.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 2" · `grouptype` = "points" · `t` = 0 0 -88.61273193359375 · `s` = 1 1 1 · `p` = -585.6365356445313 0 981.80517578125 · `leadislandhint` = 2 · `distmetric` = "surface"

#### `/CreatePattern_003/merge16` — `merge` [display, render]
- inputs: 0 ← `edit13`; 1 ← `edit15`; 2 ← `edit16`

#### `/CreatePattern_003/output0` — `output`
- inputs: 0 ← `merge16`
- parms: `outputidx` = 0

#### `/CreatePattern_003/file1` — `file`
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/Honda_Accord_2002_v001.bgeo.sc · `index` = ƒ`$FF-ch("f1")`

#### `/CreatePattern_003/file2` — `file`
- parms [defaults: consensus(n=86)]: `file` = $JOB/bgeo/Jaguar_XJ6_1978_v001.bgeo.sc · `index` = ƒ`$FF-ch("f1")`

#### `/CreatePattern_003/transform1` — `xform`
- inputs: 0 ← `file1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.01

#### `/CreatePattern_003/transform18` — `xform`
- inputs: 0 ← `file2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.01

#### `/CreatePattern_003/transform19` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = -1.4533942341804504 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePattern_003/transform20` — `xform`
- inputs: 0 ← `transform18`
- parms [defaults: consensus(n=3618)]: `t` = 1.3518129587173462 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePattern_003/merge13` — `merge`
- inputs: 0 ← `transform19`; 1 ← `transform20`

#### `/CreatePattern_003/CarsOut` — `null`
- inputs: 0 ← `merge13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_003/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CarsOut

#### `/CreatePattern_003/transform21` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 1497.5270385742188 0 869.0588684082031 · `r` = 0 -360.772639425706 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePattern_003/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../../Road/color5

#### `/CreatePattern_003/polybevel2` — `polybevel::3.0`
- parms [defaults: consensus(n=385)]: `group` = 1137 · `grouptype` = "points" · `offset` = 49 · `filletshape` = "round" · `divisions` = 1

#### `/CreatePattern_003/edit14` — `edit`
- extra files (locked/stashed data?): edit14.gdelta
- parms [defaults: consensus(n=786)]: `group` = 14 · `grouptype` = "points" · `t` = 59.94073486328125 0 0 · `s` = 1 1 1 · `p` = 393.754638671875 -3.814697265625e-6 531.7396240234375 · `leadislandhint` = 14 · `distmetric` = "surface"

### Network `/CreatePattern_003/ManhattenDistance3` (64 nodes, context Sop)

- dots: __dot1 ← attribwrangle13 0 1

#### `/CreatePattern_003/ManhattenDistance3/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 10 10 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 20 · `cols` = 20

#### `/CreatePattern_003/ManhattenDistance3/scatter1` — `scatter::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../ScatterPoints")` · `usedensityattrib` = "off" · `seed` = 1 · `relaxiterations` = 0 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/CreatePattern_003/ManhattenDistance3/Manhattan_Dist` — `attribwrangle`
- inputs: 0 ← `grid1`; 1 ← `scatter1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_003/ManhattenDistance3/Point_rand_Cd_on_val` — `attribwrangle`
- inputs: 0 ← `Manhattan_Dist`
- parms: `snippet` = "@Cd = rand(@val);" · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_003/ManhattenDistance3/create_egdes` — `attribwrangle`
- inputs: 0 ← `Point_rand_Cd_on_val`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_003/ManhattenDistance3/fill_triangle` — `attribwrangle`
- inputs: 0 ← `create_egdes`
- parms: `group` = triangle · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_003/ManhattenDistance3/fuse1` — `fuse::2.0`
- inputs: 0 ← `fill_triangle`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePattern_003/ManhattenDistance3/attribdelete1` — `attribdelete`
- inputs: 0 ← `fuse1`
- parms: `ptdel` = Cd

#### `/CreatePattern_003/ManhattenDistance3/Prim_rand_Cd_on_val` — `attribwrangle`
- inputs: 0 ← `attribdelete1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_003/ManhattenDistance3/foreach_begin1` — `block_begin`
- inputs: 0 ← `Prim_rand_Cd_on_val`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreatePattern_003/ManhattenDistance3/divide1` — `divide`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/CreatePattern_003/ManhattenDistance3/convert1` — `convert`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreatePattern_003/ManhattenDistance3/refine1` — `refine`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.09 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/CreatePattern_003/ManhattenDistance3/null1` — `null`
- inputs: 0 ← `refine1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_003/ManhattenDistance3/convert4` — `convert`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreatePattern_003/ManhattenDistance3/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreatePattern_003/ManhattenDistance3/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `convert4`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_003/ManhattenDistance3/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = val · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreatePattern_003/ManhattenDistance3/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = Block · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "on" · `sidegrp` = Road

#### `/CreatePattern_003/ManhattenDistance3/attribdelete2` — `attribdelete`
- inputs: 0 ← `polyextrude1`
- parms: `ptdel` = "dist val" · `primdel` = "nvals val vts Cd"

#### `/CreatePattern_003/ManhattenDistance3/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = triangle

#### `/CreatePattern_003/ManhattenDistance3/attribwrangle13` — `attribwrangle`
- inputs: 0 ← `groupdelete1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `seed_GF_signGraphic` = 1 · `GF_signGraphic` = ƒ`ch("../GF_signGraphic")` · `GF_signGraphic1pos` = ƒ`ch("../GF_signGraphic1pos")` · `GF_signGraphic1c` = ƒ`ch("../GF_signGraphic1cr")` ƒ`ch("../GF_signGraphic1cg")` ƒ`ch("../GF_signGraphic1cb")` · `GF_signGraphic1interp` = ƒ`ch("../GF_signGraphic1interp")` · `GF_signGraphic2pos` = ƒ`ch("../GF_signGraphic2pos")` · `GF_signGraphic2c` = ƒ`ch("../GF_signGraphic2cr")` ƒ`ch("../GF_signGraphic2cg")` ƒ`ch("../GF_signGraphic2cb")` · `GF_signGraphic2interp` = ƒ`ch("../GF_signGraphic2interp")` · `GF_signGraphic3pos` = ƒ`ch("../GF_signGraphic3pos")` · `GF_signGraphic3c` = ƒ`ch("../GF_signGraphic3cr")` ƒ`ch("../GF_signGraphic3cg")` ƒ`ch("../GF_signGraphic3cb")` · `GF_signGraphic3interp` = ƒ`ch("../GF_signGraphic3interp")` · `GF_signGraphic4pos` = ƒ`ch("../GF_signGraphic4pos")` · `GF_signGraphic4c` = ƒ`ch("../GF_signGraphic4cr")` ƒ`ch("../GF_signGraphic4cg")` ƒ`ch("../GF_signGraphic4cb")` · `GF_signGraphic4interp` = ƒ`ch("../GF_signGraphic4interp")` · `GF_signGraphic5pos` = ƒ`ch("../GF_signGraphic5pos")` · `GF_signGraphic5c` = ƒ`ch("../GF_signGraphic5cr")` ƒ`ch("../GF_signGraphic5cg")` ƒ`ch("../GF_signGraphic5cb")` · `GF_signGraphic5interp` = ƒ`ch("../GF_signGraphic5interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `seed_GF_signGraphic`, `GF_signGraphic`, `vex_strictvariables`

#### `/CreatePattern_003/ManhattenDistance3/delete2` — `delete`
- inputs: 0 ← `attribwrangle13`
- parms [defaults: consensus(n=3347)]: `group` = Road · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePattern_003/ManhattenDistance3/groupdelete2` — `groupdelete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePattern_003/ManhattenDistance3/connectivity2` — `connectivity`
- inputs: 0 ← `groupdelete2`

#### `/CreatePattern_003/ManhattenDistance3/foreach_begin5` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/CreatePattern_003/ManhattenDistance3/convert5` — `convert`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreatePattern_003/ManhattenDistance3/carve3` — `carve` [bypass]
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../divsu")` · `allubreakpoints` = "off" · `extractop` = "xpoint"

#### `/CreatePattern_003/ManhattenDistance3/ends2` — `ends`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/CreatePattern_003/ManhattenDistance3/delete7` — `delete`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=3347)]: `group` = `(chs("../carve3/divsu")-1)` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePattern_003/ManhattenDistance3/uvtexture3` — `texture`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "saverage" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreatePattern_003/ManhattenDistance3/foreach_end5` — `block_end`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity2/attribname")` · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/CreatePattern_003/ManhattenDistance3/connectivity1` — `connectivity`
- inputs: 0 ← `foreach_end5`

#### `/CreatePattern_003/ManhattenDistance3/RoadLines1` — `groupcreate`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreatePattern_003/ManhattenDistance3/merge2` — `merge`
- inputs: 0 ← `delete2`; 1 ← `RoadLines1`

#### `/CreatePattern_003/ManhattenDistance3/foreach_begin4` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/CreatePattern_003/ManhattenDistance3/carve2` — `carve`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = KEYFRAMED(2 seg) bezier(); bezier() · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreatePattern_003/ManhattenDistance3/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = Timeshift · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(fit01(rand(detail("../foreach_begin4_metadata1", "iteration", 0)) ,1.0, 100))` 0 0 0 · `string1` = ""

#### `/CreatePattern_003/ManhattenDistance3/foreach_begin4_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end4

#### `/CreatePattern_003/ManhattenDistance3/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribcreate1`; 1 ← `foreach_begin4_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_003/ManhattenDistance3/LinesOut` — `null`
- inputs: 0 ← `attribwrangle2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_003/ManhattenDistance3/timeshift1` — `timeshift`
- inputs: 0 ← `LinesOut`
- parms [defaults: consensus(n=9)]: `method` = "byframe" · `frame` = ƒ`$F-ch("Shift")` · `integerframe` = "on" · `time` = ƒ`$T` · `rangeclamp` = "none" · `frange` = ƒ`$FSTART` ƒ`$FEND` · `trange` = ƒ`$TSTART` ƒ`$TEND` · `Shift` = ƒ`point("../LinesOut", 0, "Timeshift", 0)`
- spare parms: `method`, `frame`, `integerframe`, `time`, `rangeclamp`, `frange`, `trange`, `Shift`

#### `/CreatePattern_003/ManhattenDistance3/grouprange1` — `grouprange`
- inputs: 0 ← `timeshift1`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPoints · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreatePattern_003/ManhattenDistance3/foreach_end4` — `block_end`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/CreatePattern_003/ManhattenDistance3/RoadLines` — `groupcreate`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreatePattern_003/ManhattenDistance3/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `RoadLines`

#### `/CreatePattern_003/ManhattenDistance3/switch1` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `merge2`; 2 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 2

#### `/CreatePattern_003/ManhattenDistance3/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/CreatePattern_003/ManhattenDistance3/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../FinalSize")`

#### `/CreatePattern_003/ManhattenDistance3/attribdelete5` — `attribdelete`
- inputs: 0 ← `transform2`
- parms: `ptdel` = "Timeshift bld_id colorid Cd id" · `vtxdel` = uv · `primdel` = "class name" · `dtldel` = xform

#### `/CreatePattern_003/ManhattenDistance3/name2` — `name`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = Block · `name1` = Block

#### `/CreatePattern_003/ManhattenDistance3/groupdelete3` — `groupdelete`
- inputs: 0 ← `name2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePattern_003/ManhattenDistance3/delete5` — `delete`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=3347)]: `group` = @name=RoadLines · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePattern_003/ManhattenDistance3/uvtexture2` — `texture`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreatePattern_003/ManhattenDistance3/normal1` — `normal`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/CreatePattern_003/ManhattenDistance3/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

#### `/CreatePattern_003/ManhattenDistance3/delete6` — `delete`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=3347)]: `group` = @name=RoadLines · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePattern_003/ManhattenDistance3/output1` — `output`
- inputs: 0 ← `delete6`
- parms: `outputidx` = 1

#### `/CreatePattern_003/ManhattenDistance3/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "on" · `frontgrp` = Block · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = Road

#### `/CreatePattern_003/ManhattenDistance3/transform3` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/CreatePattern_003/ManhattenDistance3/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../FinalSize")`

#### `/CreatePattern_003/ManhattenDistance3/output2` — `output`
- inputs: 0 ← `transform4`
- parms: `outputidx` = 2

#### `/CreatePattern_003/ManhattenDistance3/convert6` — `convert`
- inputs: 0 ← `foreach_end5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 2 · `orderu` = 4

#### `/CreatePattern_003/ManhattenDistance3/facet1` — `facet` [display, render]
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

### Network `/CreatePattern_003/subnet2` (24 nodes, context Sop)


#### `/CreatePattern_003/subnet2/GroupWalls2` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `(0)`

#### `/CreatePattern_003/subnet2/delete6` — `delete`
- inputs: 0 ← `GroupWalls2`
- parms [defaults: consensus(n=3347)]: `group` = y1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePattern_003/subnet2/group3` — `groupcreate`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1321 1321 1321 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreatePattern_003/subnet2/delete7` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePattern_003/subnet2/blast3` — `blast`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=1024)]: `group` = "1-2 4-8 15 17 19-23 25 28-33 35 38-39 41-42 44 46 48" · `negate` = "on"

#### `/CreatePattern_003/subnet2/facet1` — `facet`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/CreatePattern_003/subnet2/blast4` — `blast`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "off"

#### `/CreatePattern_003/subnet2/blast5` — `blast`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=1024)]: `group` = 11 · `negate` = "off"

#### `/CreatePattern_003/subnet2/edit1` — `edit`
- inputs: 0 ← `blast5`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "24-25 87 90" · `grouptype` = "points" · `t` = 0 0 -214.2303466796875 · `s` = 1 1 1 · `p` = 117.07281494140625 50 841.8360595703125 · `leadislandhint` = 90 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet2/blast9` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = "7 21" · `negate` = "off"

#### `/CreatePattern_003/subnet2/edit2` — `edit`
- inputs: 0 ← `blast9`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 48-49 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -215.09371948242188 49.999996185302734 431.157958984375 · `leadislandhint` = 49 · `distmetric` = "surface" · `rad` = 0.6623095521562635

#### `/CreatePattern_003/subnet2/blast10` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = "6 10 14 20 22" · `negate` = "off"

#### `/CreatePattern_003/subnet2/edit3` — `edit`
- inputs: 0 ← `blast10`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 81 · `grouptype` = "points" · `t` = -9.515830993652344 0 0 · `s` = 1 1 1 · `p` = -119.30118560791016 49.999996185302734 -418.8610534667969 · `leadislandhint` = 81 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 12e2:0.232942 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 20e0:0.018321 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet2/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 21e3:0.208095 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet2/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 23e2:0.847445 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet2/blast11` — `blast`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=1024)]: `group` = "19 22-23 25 27" · `negate` = "off"

#### `/CreatePattern_003/subnet2/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `blast11`
- parms [defaults: consensus(n=744)]: `splitloc` = 0e1:0.336475 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet2/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = 23e0:0.053742 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet2/blast12` — `blast`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=1024)]: `group` = 23 · `negate` = "off"

#### `/CreatePattern_003/subnet2/edit4` — `edit`
- inputs: 0 ← `blast12`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 89-90 · `grouptype` = "points" · `t` = 26.148040771484375 0 0 · `s` = 1 1 1 · `p` = -256.0537414550781 49.999996185302734 533.135986328125 · `leadislandhint` = 90 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet2/transform18` — `xform` [display, render]
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePattern_003/subnet2/output0` — `output`
- inputs: 0 ← `transform18`
- parms: `outputidx` = 0

### Network `/CreatePattern_003/subnet1` (13 nodes, context Sop)


#### `/CreatePattern_003/subnet1/subnet2` — `subnet` [display, render]

#### `/CreatePattern_003/subnet1/edit1` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 819 · `grouptype` = "points" · `t` = 3 0 0 · `s` = 1 1 1 · `p` = 560.5751342773438 0 557.670654296875 · `leadislandhint` = 819 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/blast3` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = 819 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/edit2` — `edit`
- inputs: 0 ← `blast3`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "411 414 443-444 526-527 533 538 758-759" · `grouptype` = "points" · `t` = -22.984619140625 0 0 · `s` = 1 1 1 · `p` = -1714.3916015625 0 -946.9295043945313 · `leadislandhint` = 759 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/blast4` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = 125 · `negate` = "off"

#### `/CreatePattern_003/subnet1/edit3` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 895 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 933.1732177734375 7.62939453125e-6 1952.7215576171875 · `leadislandhint` = 895 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/blast5` — `blast`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=1024)]: `group` = 895 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/edit4` — `edit`
- inputs: 0 ← `blast5`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 551 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -560.9418334960938 0 -483.6795349121094 · `leadislandhint` = 551 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/blast6` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = 551 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/edit5` — `edit`
- inputs: 0 ← `blast6`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "812-813 817-818" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 875.201416015625 0 -959.8652954101563 · `leadislandhint` = 818 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/blast7` — `blast`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=1024)]: `group` = "812-813 817-818" · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/edit6` — `edit`
- inputs: 0 ← `blast7`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 248-249 · `grouptype` = "points" · `t` = 0 0 -18.92333984375 · `s` = 1 1 1 · `p` = 1970.3851318359375 7.62939453125e-6 1539.772705078125 · `leadislandhint` = 249 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/output0` — `output`
- inputs: 0 ← `edit6`
- parms: `outputidx` = 0

### Network `/CreatePattern_003/subnet1/subnet2` (8 nodes, context Sop)


#### `/CreatePattern_003/subnet1/subnet2/subnet1` — `subnet` [display, render]

#### `/CreatePattern_003/subnet1/subnet2/blast3` — `blast`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1024)]: `group` = "218 221-222" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/blast4` — `blast`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1024)]: `group` = "218 221-222" · `negate` = "on"

#### `/CreatePattern_003/subnet1/subnet2/knife13` — `clip::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 0 1607.4700927734375 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/subnet1/subnet2/knife14` — `clip::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 0 1625.7772216796875 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/subnet1/subnet2/blast5` — `blast`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=1024)]: `group` = "218 221-222" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/merge7` — `merge`
- inputs: 0 ← `blast5`; 1 ← `knife14`; 2 ← `knife13`

#### `/CreatePattern_003/subnet1/subnet2/output0` — `output`
- inputs: 0 ← `merge7`
- parms: `outputidx` = 0

### Network `/CreatePattern_003/subnet1/subnet2/subnet1` (23 nodes, context Sop)


#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2` — `subnet` [display, render]
- extra files (locked/stashed data?): subnet2.data

#### `/CreatePattern_003/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `subnet2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 637-638 · `grouptype` = "points" · `t` = 0 0 32.5330810546875 · `s` = 1 1 1 · `p` = -1108.955078125 0 221.4156036376953 · `leadislandhint` = 638 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/blast3` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = "0-8 11 15 18-19 22 24 27-30 33-34 36-37 39-43" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = "0-8 11 15 18-19 22 24 27-30 33-34 36-37 39-43" · `negate` = "on"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/knife13` — `clip::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = -1071.6767578125 0 1196.03515625 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/subnet1/subnet2/subnet1/knife14` — `clip::2.0`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = -1071.6767578125 0 1196.03515625 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/subnet1/subnet2/subnet1/knife15` — `clip::2.0`
- inputs: 0 ← `knife14`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = -1071.6767578125 0 1203.350341796875 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/subnet1/subnet2/subnet1/merge7` — `merge`
- inputs: 0 ← `knife13`; 1 ← `knife15`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=1024)]: `group` = "0-4 14-15 20-21 28-29" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/blast6` — `blast`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=1024)]: `group` = "0-4 14-15 20-21 28-29" · `negate` = "on"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/knife16` — `clip::2.0`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = -1638.8778076171875 0 1203.350341796875 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/knife17` — `clip::2.0`
- inputs: 0 ← `blast6`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = -1645.919921875 0 1203.350341796875 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/merge8` — `merge`
- inputs: 0 ← `knife17`; 1 ← `knife16`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/knife18` — `clip::2.0`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = -1181.40478515625 0 1203.350341796875 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/knife19` — `clip::2.0`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = -1174.089599609375 0 1203.350341796875 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/merge9` — `merge`
- inputs: 0 ← `knife18`; 1 ← `knife19`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/merge10` — `merge`
- inputs: 0 ← `blast5`; 1 ← `merge9`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/blast7` — `blast`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=1024)]: `group` = "115-116 177-178" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `blast7`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 685-686 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 20.713285446166992 7.62939453125e-6 1209.166748046875 · `leadislandhint` = 686 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/blast8` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = 685-686 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `blast8`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 284-285 · `grouptype` = "points" · `t` = 24.250274658203125 0 0 · `s` = 1 1 1 · `p` = 400.43798828125 0 877.884765625 · `leadislandhint` = 285 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/merge11` — `merge`
- inputs: 0 ← `edit3`; 1 ← `merge10`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/output0` — `output`
- inputs: 0 ← `merge11`
- parms: `outputidx` = 0

### Network `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2` (2 nodes, context Sop)


#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1` — `subnet` [display, render, template]
- extra files (locked/stashed data?): subnet1.data

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/output0` — `output`
- inputs: 0 ← `subnet1`
- parms: `outputidx` = 0

### Network `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1` (80 nodes, context Sop)

- dots: __dot2 ← merge12 0 1

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/boolean4` — `boolean::2.0` [display, render]
- inputs: 0 ← `(0)`; 1 ← `(1)`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/group3` — `groupcreate`
- inputs: 0 ← `boolean4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/delete6` — `delete`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=3347)]: `group` = group3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast4` — `blast`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1024)]: `group` = 480-483 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/transform12` — `xform`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast5` — `blast`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=1024)]: `group` = "61 63 71 74 78 135 170 197 211 226 280 283" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `blast5`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1251 1256-1259" · `grouptype` = "points" · `t` = 16.3792724609375 0 0 · `s` = 1 1 1 · `p` = 700.631591796875 0 333.60858154296875 · `leadislandhint` = 1259 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast6` — `blast`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=1024)]: `group` = 1248-1249 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/clean1` — `clean`
- inputs: 0 ← `blast6`
- parms: `make_manifold` = "on" · `delete_small` = "off" · `prim_count` = 4

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/measure1` — `measure::2.0`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/groupexpression1` — `groupexpression`
- inputs: 0 ← `measure1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = Small · `snippet1` = "@area < 600" · `mergeop1` = "replace"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/delete7` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = Small · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/facet1` — `facet`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit2` — `edit`
- inputs: 0 ← `facet1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 739 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 691.6019897460938 0 412.9968566894531 · `leadislandhint` = 739 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast7` — `blast`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1024)]: `group` = 739 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast8` — `blast`
- inputs: 0 ← `blast7`
- parms [defaults: consensus(n=1024)]: `group` = 138 · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit3` — `edit`
- inputs: 0 ← `blast8`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 15 · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 1876.07568359375 0 -771.9376220703125 · `leadislandhint` = 15 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast9` — `blast`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=1024)]: `group` = 15 · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit4` — `edit`
- inputs: 0 ← `blast9`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 241 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 795.4357299804688 0 205.33905029296875 · `leadislandhint` = 241 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast10` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = "15 20 28-30 44 54 106 125-126 128 139 149 153 159 196" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast11` — `blast`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1024)]: `group` = "15 20 28-30 44 54 106 125-126 128 139 149 153 159 196" · `negate` = "on"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife13` — `clip::2.0`
- inputs: 0 ← `blast11`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 877.8468322753906 0 0 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife14` — `clip::2.0`
- inputs: 0 ← `blast11`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 933.1732482910156 0 0 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/merge7` — `merge`
- inputs: 0 ← `knife13`; 1 ← `knife14`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife15` — `clip::2.0`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 490.5613708496094 0 0 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife16` — `clip::2.0`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 542.1994934082031 0 0 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/merge8` — `merge`
- inputs: 0 ← `knife15`; 1 ← `knife16`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife17` — `clip::2.0`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 490.5613708496094 -1.057236828978827e-17 780.1030883789061 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife18` — `clip::2.0`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 490.5613708496094 -1.1274157420464997e-17 831.8859863281249 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/merge9` — `merge`
- inputs: 0 ← `knife17`; 1 ← `knife18`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/merge10` — `merge`
- inputs: 0 ← `blast10`; 1 ← `merge9`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast12` — `blast`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=1024)]: `group` = "68 84 87 166-167 169" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast15` — `blast`
- inputs: 0 ← `blast12`
- parms [defaults: consensus(n=1024)]: `group` = "85-95 97-101 103-105 107-109 111 113 172-175 178-183 204 207-208 218" · `negate` = "on"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife20` — `clip::2.0`
- inputs: 0 ← `blast15`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = -769.5953063964844 0.00012207031249998688 956.4645385742185 · `dir` = 0.8730695003536206 0 0.48759578295169786

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit5` — `edit`
- inputs: 0 ← `knife20`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 115-116 · `grouptype` = "points" · `t` = 0 0 -130.14129638671875 · `s` = 1 1 1 · `p` = -1896.555908203125 0 831.885986328125 · `leadislandhint` = 116 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife19` — `clip::2.0`
- inputs: 0 ← `blast15`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = -676.1597900390625 0.00012207031249998626 1008.6469116210935 · `dir` = 0.8730694873946403 0 0.48759580615552883

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/merge11` — `merge`
- inputs: 0 ← `edit5`; 1 ← `knife19`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast14` — `blast`
- inputs: 0 ← `blast12`
- parms [defaults: consensus(n=1024)]: `group` = "85-95 97-101 103-105 107-109 111 113 172-175 178-183 204 207-208 218" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast17` — `blast`
- inputs: 0 ← `blast14`
- parms [defaults: consensus(n=1024)]: `group` = "32 34-35 40-41 43-44 46 116 161-162 166 168" · `negate` = "on"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife24` — `clip::2.0`
- inputs: 0 ← `blast17`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 6.799288150384816e-19 -50.16989135742188 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast18` — `blast`
- inputs: 0 ← `knife24`
- parms [defaults: consensus(n=1024)]: `group` = 7 · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife23` — `clip::2.0`
- inputs: 0 ← `blast17`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 -6.537777067677708e-19 48.24028015136718 · `dir` = 6.123233995736766e-17 0 1

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/merge14` — `merge`
- inputs: 0 ← `blast18`; 1 ← `knife23`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast16` — `blast`
- inputs: 0 ← `blast14`
- parms [defaults: consensus(n=1024)]: `group` = "32 34-35 40-41 43-44 46 116 161-162 166 168" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/merge13` — `merge`
- inputs: 0 ← `merge11`; 1 ← `(__dot2)`; 2 ← `merge14`; 3 ← `blast16`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast19` — `blast`
- inputs: 0 ← `merge13`
- parms [defaults: consensus(n=1024)]: `group` = "26 29" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit6` — `edit`
- inputs: 0 ← `blast19`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "111 115 186-187 190 212" · `grouptype` = "prims" · `t` = 15.232574462890625 0 0 · `s` = 1 1 1 · `p` = 92.79020690917969 3.814697265625e-6 1151.0374755859375 · `leadislandhint` = 212 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/null4` — `null`
- inputs: 0 ← `edit6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `null4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/attribdelete2` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = "dist val" · `primdel` = * · `dtldel` = *

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast13` — `blast`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=1024)]: `group` = "68 84 87 166-167 169" · `negate` = "on"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife21` — `clip::2.0`
- inputs: 0 ← `blast13`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = -312.22987365722656 -0.00012207031249998225 -1316.1330566406248 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife22` — `clip::2.0`
- inputs: 0 ← `blast13`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = -386.92079162597656 -0.00012207031249998225 -1316.1330566406248 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/merge12` — `merge`
- inputs: 0 ← `knife22`; 1 ← `knife21`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit7` — `edit`
- inputs: 0 ← `attribdelete2`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "58 60-61" · `grouptype` = "prims" · `t` = 0 0 44.65840148925781 · `s` = 1 1 1 · `p` = 1421.331787109375 0 -117.51437377929688 · `leadislandhint` = 61 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast20` — `blast`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=1024)]: `group` = 59 · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast21` — `blast`
- inputs: 0 ← `blast20`
- parms [defaults: consensus(n=1024)]: `group` = "61 63-64" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit8` — `edit`
- inputs: 0 ← `blast21`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = "270-273 434-435 437 440 447-448 754 757" · `grouptype` = "points" · `t` = 0 0 -40.6202392578125 · `s` = 1 1 1 · `p` = 1396.1153564453125 0 245.773681640625 · `leadislandhint` = 757 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/fuse3` — `fuse::2.0`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=879)]: `tol3d` = 1 · `deldegenpoints` = "on" · `delunusedpoints` = "on"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit9` — `edit`
- inputs: 0 ← `fuse3`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1010 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 872.5559692382813 7.62939453125e-6 1714.3916015625 · `leadislandhint` = 1010 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast22` — `blast`
- inputs: 0 ← `edit9`
- parms [defaults: consensus(n=1024)]: `group` = 1010 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit10` — `edit`
- inputs: 0 ← `blast22`
- extra files (locked/stashed data?): edit10.gdelta
- parms [defaults: consensus(n=786)]: `group` = 397 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 290.4303894042969 0 705.6974487304688 · `leadislandhint` = 397 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast23` — `blast`
- inputs: 0 ← `edit10`
- parms [defaults: consensus(n=1024)]: `group` = 397 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast24` — `blast`
- inputs: 0 ← `blast23`
- parms [defaults: consensus(n=1024)]: `group` = 507 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit12` — `edit`
- inputs: 0 ← `blast24`
- extra files (locked/stashed data?): edit12.gdelta
- parms [defaults: consensus(n=786)]: `group` = 55-56 · `grouptype` = "points" · `t` = -8.3475341796875 0 0 · `s` = 1 1 1 · `p` = -1522.341064453125 0 987.8341064453125 · `leadislandhint` = 56 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast25` — `blast`
- inputs: 0 ← `edit12`
- parms [defaults: consensus(n=1024)]: `group` = "1 7 9-10 17 20" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast26` — `blast`
- inputs: 0 ← `edit12`
- parms [defaults: consensus(n=1024)]: `group` = "1 7 9-10 17 20" · `negate` = "on"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast27` — `blast`
- inputs: 0 ← `blast26`
- parms [defaults: consensus(n=1024)]: `group` = "0 2 5" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast28` — `blast`
- inputs: 0 ← `blast26`
- parms [defaults: consensus(n=1024)]: `group` = "0 2 5" · `negate` = "on"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife25` — `clip::2.0`
- inputs: 0 ← `blast28`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = -1395.4542236328125 0 1289.3336181640625 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife27` — `clip::2.0`
- inputs: 0 ← `blast28`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = -1395.4542236328125 0 1289.3336181640625 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/knife26` — `clip::2.0`
- inputs: 0 ← `knife27`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = -1389 0 1289.3336181640625 · `dir` = 1 0 0

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/null5` — `null`
- inputs: 0 ← `knife26`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/merge16` — `merge`
- inputs: 0 ← `blast27`; 1 ← `knife25`; 2 ← `knife26`; 3 ← `blast25`

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit13` — `edit`
- inputs: 0 ← `merge16`
- extra files (locked/stashed data?): edit13.gdelta
- parms [defaults: consensus(n=786)]: `group` = 186 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -1067.65478515625 0 1709.6422119140625 · `leadislandhint` = 186 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast29` — `blast`
- inputs: 0 ← `edit13`
- parms [defaults: consensus(n=1024)]: `group` = 186 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit14` — `edit`
- inputs: 0 ← `blast29`
- extra files (locked/stashed data?): edit14.gdelta
- parms [defaults: consensus(n=786)]: `group` = "637-638 643" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -932.2437133789063 0 154.13836669921875 · `leadislandhint` = 643 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/blast30` — `blast`
- inputs: 0 ← `edit14`
- parms [defaults: consensus(n=1024)]: `group` = "637-638 643" · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/edit15` — `edit`
- inputs: 0 ← `blast30`
- extra files (locked/stashed data?): edit15.gdelta
- parms [defaults: consensus(n=786)]: `group` = "5-6 10-11 80-83 124-125" · `grouptype` = "points" · `t` = 0 0 -7.09881591796875 · `s` = 1 1 1 · `p` = -1338.103271484375 0 686.1890258789063 · `leadislandhint` = 125 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet1/subnet2/subnet1/subnet2/subnet1/output0` — `output`
- inputs: 0 ← `edit15`
- parms: `outputidx` = 0

### Network `/CreatePattern_003/subnet4` (38 nodes, context Sop)


#### `/CreatePattern_003/subnet4/subnet3` — `subnet`
- inputs: 0 ← `(0)`

#### `/CreatePattern_003/subnet4/edit1` — `edit`
- inputs: 0 ← `subnet3`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 47-48 · `grouptype` = "points" · `t` = 0 0 -3.214630126953125 · `s` = 1 1 1 · `p` = 750.4284057617188 -3.814697265625e-6 109.13150024414063 · `leadislandhint` = 48 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 19e2:0.778784 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 251e0:0.405539 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/blast1` — `blast`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=1024)]: `group` = "8 16-18 252-253" · `negate` = "off"

#### `/CreatePattern_003/subnet4/edit2` — `edit`
- inputs: 0 ← `blast1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 30 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -924.1732177734375 -3.814697265625e-6 -571.75146484375 · `leadislandhint` = 30 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=385)]: `group` = 30 · `grouptype` = "points" · `offset` = 154.6212158203125 · `filletshape` = "round" · `divisions` = 20

#### `/CreatePattern_003/subnet4/edit3` — `edit`
- inputs: 0 ← `polybevel1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "37-38 76-77" · `grouptype` = "points" · `t` = 66.42536926269531 0 0 · `s` = 1 1 1 · `p` = -222.49972534179688 -3.814697265625e-6 391.97369384765625 · `leadislandhint` = 77 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "14e1:0.368953 14e2:0.513665" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "249e2:0.883463 249e0:0.862574" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/blast2` — `blast`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=1024)]: `group` = 250 · `negate` = "off"

#### `/CreatePattern_003/subnet4/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=744)]: `splitloc` = 246e0:0.192452 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = 0e0:0.180932 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = 250e0:0.462335 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/blast3` — `blast`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=1024)]: `group` = 250 · `negate` = "off"

#### `/CreatePattern_003/subnet4/edit4` — `edit`
- inputs: 0 ← `blast3`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "31 34" · `grouptype` = "points" · `t` = -31.6561279296875 0 0 · `s` = 1 1 1 · `p` = -451.6378173828125 -3.814697265625e-6 -9.587669372558594 · `leadislandhint` = 31 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=744)]: `splitloc` = 5e3:0.725121 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = 250e2:0.954500 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/blast4` — `blast`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=1024)]: `group` = 252 · `negate` = "off"

#### `/CreatePattern_003/subnet4/edit5` — `edit`
- inputs: 0 ← `blast4`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = p34-1132 · `grouptype` = "edges" · `t` = -171.31549072265625 0 -1.52587890625e-5 · `s` = 1 1 1 · `p` = -483.2939453125 -3.814697265625e-6 -74.74867248535156 · `leadislandhint` = p34-1132 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "247e2:0.378542 247e3:0.672228" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = "251e1:0.278837 252e2:0.812591" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = "251e0:0.032697 254e3:0.979353" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = "252e1:0.935441 256e1:0.927787 256e3:0.076003 255e1:0.084068" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = "252e0:0.338772 259e1:0.335744 259e3:0.679580 258e2:0.799724" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=744)]: `splitloc` = "257e0:0.059503 259e0:0.053915 262e0:0.042317 262e3:0.973639" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/blast9` — `blast`
- inputs: 0 ← `polysplit15`
- parms [defaults: consensus(n=1024)]: `group` = "252-253 255-256 258 261-263 265" · `negate` = "off"

#### `/CreatePattern_003/subnet4/blast10` — `blast`
- inputs: 0 ← `blast9`
- parms [defaults: consensus(n=1024)]: `group` = 252 · `negate` = "off"

#### `/CreatePattern_003/subnet4/edit6` — `edit`
- inputs: 0 ← `blast10`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = "35 38-39 42 44-45 57-58 215-218 378-379 381 384 391-392" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 0 · `p` = 934.3057250976563 0 209.4525146484375 · `leadislandhint` = 392 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/polysplit16` — `polysplit::2.0`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=744)]: `splitloc` = 6e3:0.599903 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/polysplit17` — `polysplit::2.0`
- inputs: 0 ← `polysplit16`
- parms [defaults: consensus(n=744)]: `splitloc` = 255e2:0.604102 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/blast11` — `blast`
- inputs: 0 ← `polysplit17`
- parms [defaults: consensus(n=1024)]: `group` = 257 · `negate` = "off"

#### `/CreatePattern_003/subnet4/polysplit18` — `polysplit::2.0`
- inputs: 0 ← `blast11`
- parms [defaults: consensus(n=744)]: `splitloc` = 254e1:0.464599 · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/edit7` — `edit`
- inputs: 0 ← `polysplit18`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1122 1153" · `grouptype` = "points" · `t` = 0 0 -20.610321044921882 · `s` = 1 1 0 · `p` = 193.1521453857422 3.814697265625e-6 67.71290588378906 · `leadislandhint` = 1122 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/polysplit19` — `polysplit::2.0`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=744)]: `splitloc` = 124e0:0.529954 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/polysplit20` — `polysplit::2.0`
- inputs: 0 ← `polysplit19`
- parms [defaults: consensus(n=744)]: `splitloc` = 256e2:0.907471 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/blast12` — `blast` [display, render]
- inputs: 0 ← `polysplit20`
- parms [defaults: consensus(n=1024)]: `group` = 258 · `negate` = "off"

#### `/CreatePattern_003/subnet4/output0` — `output`
- inputs: 0 ← `blast12`
- parms: `outputidx` = 0

### Network `/CreatePattern_003/subnet4/subnet3` (33 nodes, context Sop)


#### `/CreatePattern_003/subnet4/subnet3/blast13` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 43 · `negate` = "off"

#### `/CreatePattern_003/subnet4/subnet3/edit5` — `edit`
- inputs: 0 ← `blast13`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "201 210" · `grouptype` = "points" · `t` = 0 0 156.4176025390625 · `s` = 1 1 1 · `p` = -268.06201171875 0 -872.5557861328125 · `leadislandhint` = 210 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/subnet3/blast14` — `blast`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=1024)]: `group` = "115 138" · `negate` = "off"

#### `/CreatePattern_003/subnet4/subnet3/edit6` — `edit`
- inputs: 0 ← `blast14`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 36-37 · `grouptype` = "points" · `t` = -200.45677185058594 0 0 · `s` = 1 1 1 · `p` = -478.9554138183594 -3.814697265625e-6 -553.6890258789063 · `leadislandhint` = 37 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/subnet3/blast15` — `blast`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=1024)]: `group` = "113 137" · `negate` = "off"

#### `/CreatePattern_003/subnet4/subnet3/edit7` — `edit`
- inputs: 0 ← `blast15`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 822 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -972.5957641601563 0 -209.45005798339844 · `leadislandhint` = 822 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/subnet3/blast16` — `blast`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=1024)]: `group` = 822 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet4/subnet3/blast17` — `blast`
- inputs: 0 ← `blast16`
- parms [defaults: consensus(n=1024)]: `group` = 179 · `negate` = "off"

#### `/CreatePattern_003/subnet4/subnet3/blast18` — `blast`
- inputs: 0 ← `blast17`
- parms [defaults: consensus(n=1024)]: `group` = 815-816 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet4/subnet3/edit8` — `edit`
- inputs: 0 ← `blast18`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = 29-30 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -4.274084568023682 -3.814697265625e-6 -304.89129638671875 · `leadislandhint` = 30 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/subnet3/blast19` — `blast`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=1024)]: `group` = 29-30 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet4/subnet3/edit9` — `edit`
- inputs: 0 ← `blast19`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = 13-14 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 430.306884765625 -3.814697265625e-6 -466.56903076171875 · `leadislandhint` = 14 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/subnet3/blast20` — `blast`
- inputs: 0 ← `edit9`
- parms [defaults: consensus(n=1024)]: `group` = 13-14 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet4/subnet3/edit10` — `edit`
- inputs: 0 ← `blast20`
- extra files (locked/stashed data?): edit10.gdelta
- parms [defaults: consensus(n=786)]: `group` = 13 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 546.65087890625 -3.814697265625e-6 -402.67388916015625 · `leadislandhint` = 13 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/subnet3/blast21` — `blast`
- inputs: 0 ← `edit10`
- parms [defaults: consensus(n=1024)]: `group` = 13 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet4/subnet3/edit12` — `edit`
- inputs: 0 ← `blast21`
- extra files (locked/stashed data?): edit12.gdelta
- parms [defaults: consensus(n=786)]: `group` = 86 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -923.2592163085938 -3.814697265625e-6 569.67041015625 · `leadislandhint` = 86 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/subnet3/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `edit12`
- parms [defaults: consensus(n=385)]: `group` = 86 · `grouptype` = "points" · `offset` = 0 · `filletshape` = "round" · `divisions` = 1

#### `/CreatePattern_003/subnet4/subnet3/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17e7:0.382393 17e2:0.404032" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/subnet3/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "248e0:0.507578 248e3:0.786253" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/subnet3/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "247e3:0.917047 247e0:0.449464" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/subnet3/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = "250e1:0.627228 250e4:0.573771" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet4/subnet3/blast22` — `blast`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=1024)]: `group` = "248 251" · `negate` = "off"

#### `/CreatePattern_003/subnet4/subnet3/blast23` — `blast`
- inputs: 0 ← `blast22`
- parms [defaults: consensus(n=1024)]: `group` = 87 · `grouptype` = "points" · `negate` = "off"

#### `/CreatePattern_003/subnet4/subnet3/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `blast23`
- parms [defaults: consensus(n=744)]: `splitloc` = 5e3:0.560350 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/subnet3/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = 250e0:0.302332 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/subnet3/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = 15e1:0.791754 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/subnet3/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = 15e1:0.766434 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/subnet3/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=744)]: `splitloc` = 252e2:0.439495 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/subnet3/polysplit16` — `polysplit::2.0`
- inputs: 0 ← `polysplit15`
- parms [defaults: consensus(n=744)]: `splitloc` = 250e2:0.886316 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/subnet3/polysplit17` — `polysplit::2.0`
- inputs: 0 ← `polysplit16`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet4/subnet3/blast24` — `blast`
- inputs: 0 ← `polysplit17`
- parms [defaults: consensus(n=1024)]: `group` = "248 253 255" · `negate` = "off"

#### `/CreatePattern_003/subnet4/subnet3/edit13` — `edit` [display, render]
- inputs: 0 ← `blast24`
- extra files (locked/stashed data?): edit13.gdelta
- parms [defaults: consensus(n=786)]: `group` = 19-20 · `grouptype` = "points" · `t` = 22.59661865234375 0 0 · `s` = 1 1 1 · `p` = 489.5472412109375 -3.814697265625e-6 468.56939697265625 · `leadislandhint` = 20 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet4/subnet3/output0` — `output`
- inputs: 0 ← `edit13`
- parms: `outputidx` = 0

### Network `/CreatePattern_003/subnet6` (26 nodes, context Sop)


#### `/CreatePattern_003/subnet6/blast15` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 40 · `negate` = "off"

#### `/CreatePattern_003/subnet6/edit8` — `edit`
- inputs: 0 ← `blast15`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1190 · `grouptype` = "points" · `t` = -101.71759033203125 0 0 · `s` = 1 1 1 · `p` = -310.66717529296875 0 786.9848022460938 · `leadislandhint` = 1190 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet6/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=744)]: `splitloc` = 205e1:0.251225 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/polysplit16` — `polysplit::2.0`
- inputs: 0 ← `polysplit15`
- parms [defaults: consensus(n=744)]: `splitloc` = 277e2:0.891539 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/blast16` — `blast`
- inputs: 0 ← `polysplit16`
- parms [defaults: consensus(n=1024)]: `group` = 279 · `negate` = "off"

#### `/CreatePattern_003/subnet6/polysplit17` — `polysplit::2.0`
- inputs: 0 ← `blast16`
- parms [defaults: consensus(n=744)]: `splitloc` = 14e2:0.395628 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/polysplit18` — `polysplit::2.0`
- inputs: 0 ← `polysplit17`
- parms [defaults: consensus(n=744)]: `splitloc` = 278e2:0.864738 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/blast17` — `blast`
- inputs: 0 ← `polysplit18`
- parms [defaults: consensus(n=1024)]: `group` = 280 · `negate` = "off"

#### `/CreatePattern_003/subnet6/edit9` — `edit`
- inputs: 0 ← `blast17`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = "186-189 204" · `grouptype` = "points" · `t` = -30.4490966796875 0 0 · `s` = 1 1 1 · `p` = 1547.2239990234375 0 -225.99038696289063 · `leadislandhint` = 189 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet6/blast18` — `blast`
- inputs: 0 ← `edit9`
- parms [defaults: consensus(n=1024)]: `group` = "61 67-71 79 130 132-133 135 172 174-175 178 180-181 260 262" · `negate` = "off"

#### `/CreatePattern_003/subnet6/subnet5` — `subnet`
- inputs: 0 ← `edit9`

#### `/CreatePattern_003/subnet6/edit10` — `edit`
- inputs: 0 ← `subnet5`
- extra files (locked/stashed data?): edit10.gdelta
- parms [defaults: consensus(n=786)]: `group` = 109-110 · `grouptype` = "points" · `t` = -3.63427734375 0 0 · `s` = 1 1 1 · `p` = 1604.902099609375 0 803.8369140625 · `leadislandhint` = 110 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet6/polysplit19` — `polysplit::2.0`
- inputs: 0 ← `edit10`
- parms [defaults: consensus(n=744)]: `splitloc` = "3e4:0.300596 3e1:0.534756" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet6/polysplit20` — `polysplit::2.0`
- inputs: 0 ← `polysplit19`
- parms [defaults: consensus(n=744)]: `splitloc` = "32e2:0.934578 32e0:0.053613" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet6/polysplit21` — `polysplit::2.0`
- inputs: 0 ← `polysplit20`
- parms [defaults: consensus(n=744)]: `splitloc` = "32e1:0.416875 33e3:0.392771" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet6/polysplit22` — `polysplit::2.0`
- inputs: 0 ← `polysplit21`
- parms [defaults: consensus(n=744)]: `splitloc` = "33e0:0.111708 33e2:0.912609" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet6/blast19` — `blast`
- inputs: 0 ← `polysplit22`
- parms [defaults: consensus(n=1024)]: `group` = "32 35" · `negate` = "off"

#### `/CreatePattern_003/subnet6/edit11` — `edit`
- inputs: 0 ← `blast19`
- extra files (locked/stashed data?): edit11.gdelta
- parms [defaults: consensus(n=786)]: `group` = "87-95 102 104 106" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 0.9223934339431175 1 1 · `p` = 1384.385498046875 0 912.400390625 · `leadislandhint` = 106 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet6/merge14` — `merge`
- inputs: 0 ← `blast18`; 1 ← `edit11`

#### `/CreatePattern_003/subnet6/edit12` — `edit`
- inputs: 0 ← `merge14`
- extra files (locked/stashed data?): edit12.gdelta
- parms [defaults: consensus(n=786)]: `group` = 756 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 1277.4183349609375 0 -712.2794799804688 · `leadislandhint` = 756 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet6/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `edit12`
- parms [defaults: consensus(n=385)]: `group` = 756 · `grouptype` = "points" · `offset` = 39 · `filletshape` = "round" · `divisions` = 1

#### `/CreatePattern_003/subnet6/edit13` — `edit`
- inputs: 0 ← `polybevel1`
- extra files (locked/stashed data?): edit13.gdelta
- parms [defaults: consensus(n=786)]: `group` = 64 · `grouptype` = "points" · `t` = 0 0 -3.232666015625 · `s` = 1 1 1 · `p` = -23.939224243164063 -3.814697265625e-6 -314.8852844238281 · `leadislandhint` = 64 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet6/polysplit23` — `polysplit::2.0`
- inputs: 0 ← `edit13`
- parms [defaults: consensus(n=744)]: `splitloc` = 205e0:0.440261 · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet6/edit14` — `edit`
- inputs: 0 ← `polysplit23`
- extra files (locked/stashed data?): edit14.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1305 · `grouptype` = "points" · `t` = -15.100341796875 0 5.307891845703125 · `s` = 1 1 1 · `p` = -693.6649780273438 -3.814697265625e-6 442.7856750488281 · `leadislandhint` = 1305 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet6/polybevel2` — `polybevel::3.0` [display, render]
- inputs: 0 ← `edit14`
- parms [defaults: consensus(n=385)]: `group` = 1305 · `grouptype` = "points" · `offset` = 72.3 · `filletshape` = "round" · `divisions` = 20

#### `/CreatePattern_003/subnet6/output0` — `output`
- inputs: 0 ← `polybevel2`
- parms: `outputidx` = 0

### Network `/CreatePattern_003/subnet6/subnet5` (35 nodes, context Sop)


#### `/CreatePattern_003/subnet6/subnet5/blast19` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = "61 67-71 79 130 132-133 135 172 174-175 178 180-181 260 262" · `negate` = "on"

#### `/CreatePattern_003/subnet6/subnet5/polysplit19` — `polysplit::2.0`
- inputs: 0 ← `blast19`
- parms [defaults: consensus(n=744)]: `splitloc` = 9e3:0.620706 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit20` — `polysplit::2.0`
- inputs: 0 ← `polysplit19`
- parms [defaults: consensus(n=744)]: `splitloc` = 19e0:0.078248 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit21` — `polysplit::2.0`
- inputs: 0 ← `polysplit20`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet6/subnet5/polysplit22` — `polysplit::2.0`
- inputs: 0 ← `polysplit21`
- parms [defaults: consensus(n=744)]: `splitloc` = 20e3:0.519754 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit23` — `polysplit::2.0`
- inputs: 0 ← `polysplit22`
- parms [defaults: consensus(n=744)]: `splitloc` = 20e0:0.098172 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/blast20` — `blast`
- inputs: 0 ← `polysplit23`
- parms [defaults: consensus(n=1024)]: `group` = "18 21-23 25" · `negate` = "off"

#### `/CreatePattern_003/subnet6/subnet5/polysplit24` — `polysplit::2.0`
- inputs: 0 ← `blast20`
- parms [defaults: consensus(n=744)]: `splitloc` = 18e1:0.423562 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit25` — `polysplit::2.0`
- inputs: 0 ← `polysplit24`
- parms [defaults: consensus(n=744)]: `splitloc` = 2e0:0.572601 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit26` — `polysplit::2.0`
- inputs: 0 ← `polysplit25`
- parms [defaults: consensus(n=744)]: `splitloc` = 22e2:0.878552 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit27` — `polysplit::2.0`
- inputs: 0 ← `polysplit26`
- parms [defaults: consensus(n=744)]: `splitloc` = 21e2:0.901863 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit28` — `polysplit::2.0`
- inputs: 0 ← `polysplit27`
- parms [defaults: consensus(n=744)]: `splitloc` = 19e3:0.414858 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit29` — `polysplit::2.0`
- inputs: 0 ← `polysplit28`
- parms [defaults: consensus(n=744)]: `splitloc` = 26e0:0.104115 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit30` — `polysplit::2.0`
- inputs: 0 ← `polysplit29`
- parms [defaults: consensus(n=744)]: `splitloc` = 4e3:0.559107 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit31` — `polysplit::2.0`
- inputs: 0 ← `polysplit30`
- parms [defaults: consensus(n=744)]: `splitloc` = 27e2:0.887150 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit32` — `polysplit::2.0`
- inputs: 0 ← `polysplit31`
- parms [defaults: consensus(n=744)]: `splitloc` = 7e0:0.358973 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit33` — `polysplit::2.0`
- inputs: 0 ← `polysplit32`
- parms [defaults: consensus(n=744)]: `splitloc` = 29e2:0.891412 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit34` — `polysplit::2.0`
- inputs: 0 ← `polysplit33`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/blast21` — `blast`
- inputs: 0 ← `polysplit34`
- parms [defaults: consensus(n=1024)]: `group` = "20 22 24 31" · `negate` = "off"

#### `/CreatePattern_003/subnet6/subnet5/edit10` — `edit`
- inputs: 0 ← `blast21`
- extra files (locked/stashed data?): edit10.gdelta
- parms [defaults: consensus(n=786)]: `group` = "99-102 105-106" · `grouptype` = "points" · `t` = 0 0 3.42498779296875 · `s` = 1 1 0.04642991217857374 · `p` = 1169.9666748046875 0 979.445556640625 · `leadislandhint` = 106 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet6/subnet5/polysplit35` — `polysplit::2.0`
- inputs: 0 ← `edit10`
- parms [defaults: consensus(n=744)]: `splitloc` = 19e3:0.468796 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit36` — `polysplit::2.0`
- inputs: 0 ← `polysplit35`
- parms [defaults: consensus(n=744)]: `splitloc` = 27e2:0.919818 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit37` — `polysplit::2.0`
- inputs: 0 ← `polysplit36`
- parms [defaults: consensus(n=744)]: `splitloc` = 12e2:0.429686 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/polysplit38` — `polysplit::2.0`
- inputs: 0 ← `polysplit37`
- parms [defaults: consensus(n=744)]: `splitloc` = 30e0:0.065097 · `pathtype` = "quadcut"

#### `/CreatePattern_003/subnet6/subnet5/blast22` — `blast`
- inputs: 0 ← `polysplit38`
- parms [defaults: consensus(n=1024)]: `group` = 28 · `negate` = "off"

#### `/CreatePattern_003/subnet6/subnet5/edit11` — `edit`
- inputs: 0 ← `blast22`
- extra files (locked/stashed data?): edit11.gdelta
- parms [defaults: consensus(n=786)]: `group` = 115-116 · `grouptype` = "points" · `t` = 8.84130859375 0 0 · `s` = 1 1 1 · `p` = 1068.839599609375 0 927.01220703125 · `leadislandhint` = 116 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet6/subnet5/polysplit39` — `polysplit::2.0`
- inputs: 0 ← `edit11`
- parms [defaults: consensus(n=744)]: `splitloc` = "9e5:0.587797 9e2:0.625497" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet6/subnet5/polysplit40` — `polysplit::2.0`
- inputs: 0 ← `polysplit39`
- parms [defaults: consensus(n=744)]: `splitloc` = "31e3:0.908464 31e0:0.068085" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet6/subnet5/polysplit41` — `polysplit::2.0`
- inputs: 0 ← `polysplit40`
- parms [defaults: consensus(n=744)]: `splitloc` = "31e1:0.533922 32e3:0.305747 32e1:0.703111 30e2:0.763107" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet6/subnet5/polysplit42` — `polysplit::2.0`
- inputs: 0 ← `polysplit41`
- parms [defaults: consensus(n=744)]: `splitloc` = "34e0:0.168794 34e2:0.746810 32e2:0.754071 31e2:0.819233" · `pathtype` = "shortest"

#### `/CreatePattern_003/subnet6/subnet5/blast23` — `blast`
- inputs: 0 ← `polysplit42`
- parms [defaults: consensus(n=1024)]: `group` = "31 34-36 38" · `negate` = "off"

#### `/CreatePattern_003/subnet6/subnet5/edit12` — `edit`
- inputs: 0 ← `blast23`
- extra files (locked/stashed data?): edit12.gdelta
- parms [defaults: consensus(n=786)]: `group` = "61-62 119-120" · `grouptype` = "points" · `t` = 18.12384033203125 0 0 · `s` = 0.041196526356092784 1 1 · `p` = 651.193115234375 3.814697265625e-6 1163.52734375 · `leadislandhint` = 120 · `distmetric` = "surface"

#### `/CreatePattern_003/subnet6/subnet5/blast24` — `blast`
- inputs: 0 ← `edit12`
- parms [defaults: consensus(n=1024)]: `group` = 28 · `negate` = "off"

#### `/CreatePattern_003/subnet6/subnet5/blast25` — `blast` [display, render]
- inputs: 0 ← `blast24`
- parms [defaults: consensus(n=1024)]: `group` = 22 · `negate` = "off"

#### `/CreatePattern_003/subnet6/subnet5/output0` — `output`
- inputs: 0 ← `blast25`
- parms: `outputidx` = 0

### Network `/Vis` (5 nodes, context Sop)


#### `/Vis/BasePatternIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BasePatternOut

#### `/Vis/BuildingPlanesIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../OutBuildingPlanes

#### `/Vis/BuildingPlanesIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../FinalOutput

#### `/Vis/switch3` — `switch` [display, render]
- inputs: 0 ← `BasePatternIn2`; 1 ← `BuildingPlanesIn1`; 2 ← `BuildingPlanesIn2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../VisMode")`

#### `/Vis/output0` — `output`
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

### Network `/CreateBaseGrid` (8 nodes, context Sop)


#### `/CreateBaseGrid/MAP_GRID_MASTER` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 4096 ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 100 · `cols` = 100

#### `/CreateBaseGrid/MAP_GRID_MASTER1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 2048 ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 100 · `cols` = 100

#### `/CreateBaseGrid/MAP_GRID_MASTER3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 512 ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 100 · `cols` = 100

#### `/CreateBaseGrid/MAP_GRID_MASTER2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 1024 ƒ`ch("sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 100 · `cols` = 100

#### `/CreateBaseGrid/switch1` — `switch`
- inputs: 0 ← `MAP_GRID_MASTER3`; 1 ← `MAP_GRID_MASTER2`; 2 ← `MAP_GRID_MASTER1`; 3 ← `MAP_GRID_MASTER`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../GridSize")`

#### `/CreateBaseGrid/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateBaseGrid/RadialFalloff2` — `AB::RadialFalloff::1.0` [display, render]
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `polyextrude1`
- parms: `min_dist` = 100 · `max_dist` = 600

#### `/CreateBaseGrid/output0` — `output`
- inputs: 0 ← `RadialFalloff2`
- parms: `outputidx` = 0

### Network `/DivideSidewalks` (28 nodes, context Sop)


#### `/DivideSidewalks/foreach_begin3` — `block_begin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/DivideSidewalks/bound1` — `bound`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=101)]: `orientedbbox` = "on" · `minpad` = 0 0 0 · `maxpad` = 0 0 0 · `addxformattrib` = "on"

#### `/DivideSidewalks/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=38)]: `deletexform` = "off"

#### `/DivideSidewalks/detailwrangle1` — `attribwrangle`
- inputs: 0 ← `transformbyattrib1`; 1 ← `bound1`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/DivideSidewalks/group1` — `groupcreate`
- inputs: 0 ← `detailwrangle1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/DivideSidewalks/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/DivideSidewalks/divide1` — `divide`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/DivideSidewalks/group2` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/DivideSidewalks/merge1` — `merge`
- inputs: 0 ← `divide1`; 1 ← `group2`

#### `/DivideSidewalks/transformbyattrib2` — `xformbyattrib`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=38)]: `invertxform` = "off" · `deletexform` = "off"

#### `/DivideSidewalks/foreach_end4` — `block_end`
- inputs: 0 ← `transformbyattrib2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/DivideSidewalks/delete3` — `delete`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/DivideSidewalks/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/DivideSidewalks/SidewalkGrids` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/DivideSidewalks/attribdelete1` — `attribdelete` [display, render]
- inputs: 0 ← `SidewalkGrids`
- parms: `dtldel` = xform

#### `/DivideSidewalks/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/DivideSidewalks/convert1` — `convert`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=785)]: `fromtype` = "poly" · `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/DivideSidewalks/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsv` = 3 · `allubreakpoints` = "off"

#### `/DivideSidewalks/delete2` — `delete`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/DivideSidewalks/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/DivideSidewalks/attribdelete2` — `attribdelete`
- inputs: 0 ← `groupdelete2`
- parms: `dtldel` = xform

#### `/DivideSidewalks/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/DivideSidewalks/convert2` — `convert`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/DivideSidewalks/carve2` — `carve`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/DivideSidewalks/color1` — `color`
- inputs: 0 ← `carve2`
- parms: `group` = 0 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/DivideSidewalks/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/DivideSidewalks/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = 2 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/DivideSidewalks/foreach_end1` — `block_end`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

### Network `/GenerateCurves` (21 nodes, context Sop)

- dots: __dot1 ← attribwrangle2 0 1

#### `/GenerateCurves/delete6` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = SidewalkTop · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/GenerateCurves/fuse3` — `fuse::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/GenerateCurves/convert3` — `convert`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/GenerateCurves/carve1` — `carve`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.1 · `secondv` = "off" · `domainv2` = 0.9 · `onlybreakpoints` = "off" "off" · `divsu` = 3 · `divsv` = 3 · `allubreakpoints` = "off"

#### `/GenerateCurves/ends1` — `ends`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/GenerateCurves/color1` — `color`
- inputs: 0 ← `ends1`
- parms: `group` = 0 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/GenerateCurves/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/GenerateCurves/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = 2 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/GenerateCurves/polyframe1` — `polyframe`
- inputs: 0 ← `(__dot1)`

#### `/GenerateCurves/convert1` — `convert`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/GenerateCurves/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `convert1`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/GenerateCurves/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 10 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/GenerateCurves/facet1` — `facet`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off" · `inlinedist` = 0

#### `/GenerateCurves/normal1` — `normal`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/GenerateCurves/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `normal1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/GenerateCurves/attribcopy1` — `attribcopy` [display, render]
- inputs: 0 ← `polyframe1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = orient · `usenewname` = "off" · `newname` = ""

#### `/GenerateCurves/OutsideCurve` — `groupcreate`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/GenerateCurves/CenterCurve` — `groupcreate`
- inputs: 0 ← `OutsideCurve`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = 1 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/GenerateCurves/InsideCurve` — `groupcreate`
- inputs: 0 ← `CenterCurve`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = 2 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/GenerateCurves/SidewalkCurves` — `groupcreate`
- inputs: 0 ← `InsideCurve`
- parms [defaults: consensus(n=2338)]: `groupname` = SidewalkCurves · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/GenerateCurves/output0` — `output`
- inputs: 0 ← `SidewalkCurves`
- parms: `outputidx` = 0

### Network `/subnet2` (4 nodes, context Sop)


#### `/subnet2/delete5` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "SidewalkCurves @name=SidewalkGrids" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet2/attribdelete7` — `attribdelete`
- inputs: 0 ← `delete5`
- parms: `primdel` = "area Cd"

#### `/subnet2/attribpromote1` — `attribpromote` [display, render]
- inputs: 0 ← `attribdelete7`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/subnet2/output0` — `output`
- inputs: 0 ← `attribpromote1`
- parms: `outputidx` = 0

### Network `/SidewalkPrep` (36 nodes, context Sop)


#### `/SidewalkPrep/delete1` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = "SidewalkCurves @name=SidewalkGrids" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/SidewalkPrep/fuse6` — `fuse::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/SidewalkPrep/connectivity1` — `connectivity`
- inputs: 0 ← `fuse6`

#### `/SidewalkPrep/foreach_begin2` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/SidewalkPrep/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end3

#### `/SidewalkPrep/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `foreach_begin2`; 1 ← `foreach_begin2_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/SidewalkPrep/divide1` — `divide`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `usemaxsides` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 20 20 20 · `removesh` = "off"

#### `/SidewalkPrep/divide2` — `divide`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/SidewalkPrep/foreach_end3` — `block_end`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity1/attribname")` · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/SidewalkPrep/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `foreach_end3`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color` = 6 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.20000000298023224 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.4000000059604645 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 0.6000000238418579 · `Ramp_Color4c` = 1 1 0 · `Ramp_Color4interp` = "constant" · `Ramp_Color5pos` = 0.800000011920929 · `Ramp_Color5c` = 0 1 1 · `Ramp_Color5interp` = "constant" · `Ramp_Color6pos` = 1 · `Ramp_Color6c` = 1 1 1 · `Ramp_Color6interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/SidewalkPrep/attribpromote5` — `attribpromote`
- inputs: 0 ← `attribwrangle4`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/SidewalkPrep/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `attribpromote5`
- parms: `grouptype` = "prims" · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/SidewalkPrep/delete2` — `delete`
- inputs: 0 ← `attribwrangle6`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_0_000_1_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SidewalkPrep/BlockGroup_01` — `attribcreate::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/SidewalkPrep/delete3` — `delete`
- inputs: 0 ← `attribwrangle6`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_1_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SidewalkPrep/BlockGroup_02` — `attribcreate::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/SidewalkPrep/delete4` — `delete`
- inputs: 0 ← `attribwrangle6`
- parms [defaults: consensus(n=3347)]: `group` = Cd_0_000_1_000_1_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SidewalkPrep/BlockGroup_03` — `attribcreate::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/SidewalkPrep/delete5` — `delete`
- inputs: 0 ← `attribwrangle6`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_0_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SidewalkPrep/BlockGroup_04` — `attribcreate::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/SidewalkPrep/delete6` — `delete`
- inputs: 0 ← `attribwrangle6`
- parms [defaults: consensus(n=3347)]: `group` = Cd_1_000_1_000_0_000 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SidewalkPrep/BlockGroup_05` — `attribcreate::2.0`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/SidewalkPrep/merge1` — `merge`
- inputs: 0 ← `BlockGroup_01`; 1 ← `BlockGroup_02`; 2 ← `BlockGroup_03`; 3 ← `BlockGroup_04`; 4 ← `BlockGroup_05`

#### `/SidewalkPrep/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/SidewalkPrep/attribdelete8` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = "BlockNumber id orient tangentu up" · `primdel` = "area  class SidewalkWidth"

#### `/SidewalkPrep/attribpromote4` — `attribpromote`
- inputs: 0 ← `attribdelete8`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/SidewalkPrep/polydoctor1` — `polydoctor`
- inputs: 0 ← `attribpromote4`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "off" · `deletesmallmanifolds` = "off"

#### `/SidewalkPrep/attribdelete1` — `attribdelete`
- inputs: 0 ← `polydoctor1`
- parms: `ptdel` = "BlockNumber orient tangentu up bld_id colorid modified_pt valid_pt" · `primdel` = SidewalkWidth

#### `/SidewalkPrep/uvlayout_Sidewalk` — `uvlayout::3.0`
- inputs: 0 ← `attribdelete1`
- comment: correctareas=1 keeps island scale proportional -> uniform texel density; uvtransform1 then sets world scale
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "range"

#### `/SidewalkPrep/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout_Sidewalk`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 100 ƒ`ch("sx")` ƒ`ch("sx")`

#### `/SidewalkPrep/normal1` — `normal`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/SidewalkPrep/IN1` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SidewalkPrep/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/SidewalkPrep/UE_MAT_Sidewalk` — `attribcreate::2.0`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=1005)]: `group` = "@name=BlockGroup_01 @name=BlockGroup_02 @name=BlockGroup_03 @name=BlockGroup_04 @name=BlockGroup_05" · `name1` = unreal_material · `type1` = "index" · `string1` = Material'/Game/Material/Buildings/M_Sidewalk_JRH.M_Sidewalk_JRH'

#### `/SidewalkPrep/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN1`; 1 ← `UE_MAT_Sidewalk`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/SidewalkPrep/output0` — `output` [display, render]
- inputs: 0 ← `switch_UE_Attributes`
- parms: `outputidx` = 0

### Network `/ProcessPlanes` (19 nodes, context Sop)


#### `/ProcessPlanes/delete7` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = BuildingPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessPlanes/fuse4` — `fuse::2.0`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=879)]: `tol3d` = 6 · `deldegenpoints` = "on"

#### `/ProcessPlanes/delete2` — `delete`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=3347)]: `group` = SmallArea · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessPlanes/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = Cd

#### `/ProcessPlanes/SubdivideLots1` — `AB::SubdivideLots::2.0`
- nested HDA instance, **UNLOCKED / edited (matchesdef=0)**
- inputs: 0 ← `attribdelete2`
- parms: `alignment` = ƒ`ch("../../alignment")` · `min_lot_size` = ƒ`ch("../../min_lot_size")` · `iterations` = ƒ`ch("../../iterations")` · `shape_seed` = ƒ`ch("../../shape_seed")` · `irregularity` = ƒ`ch("../../irregularity")` · `vertical_bias` = ƒ`ch("../../vertical_bias")` · `vertical_packing` = ƒ`ch("../../vertical_packing")` · `AreaDelete` = ƒ`ch("../../AreaDelete")` · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 1 0 0 · `Ramp_Color1interp` = "constant" · `Ramp_Color2pos` = 0.20000000298023224 · `Ramp_Color2c` = 0 1 0 · `Ramp_Color2interp` = "constant" · `Ramp_Color3pos` = 0.4000000059604645 · `Ramp_Color3c` = 0 0 1 · `Ramp_Color3interp` = "constant" · `Ramp_Color4pos` = 0.6000000238418579 · `Ramp_Color4c` = 1 1 0 · `Ramp_Color4interp` = "constant" · `Ramp_Color5pos` = 0.800000011920929 · `Ramp_Color5c` = 0 1 1 · `Ramp_Color5interp` = "constant"

#### `/ProcessPlanes/groupdelete1` — `groupdelete`
- inputs: 0 ← `SubdivideLots1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessPlanes/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `groupdelete1`
- parms: `class` = "primitive" · `name` = scale · `dimensions` = 1 · `min` = 0.7 0 0 0 · `max` = 0.95 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 9971 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/ProcessPlanes/partition2` — `partition`
- inputs: 0 ← `attribrandomize1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/ProcessPlanes/foreach_begin1` — `block_begin`
- inputs: 0 ← `partition2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessPlanes/transform1` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`prim("../foreach_begin1", 0, "scale",0)` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/ProcessPlanes/facet1` — `facet`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on" · `inlinedist` = 1

#### `/ProcessPlanes/foreach_end1` — `block_end`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessPlanes/fuse5` — `fuse::2.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.1 · `deldegenpoints` = "on"

#### `/ProcessPlanes/attribdelete4` — `attribdelete`
- inputs: 0 ← `fuse5`
- parms: `ptdel` = Cd

#### `/ProcessPlanes/attribdelete6` — `attribdelete`
- inputs: 0 ← `attribdelete4`
- parms: `primdel` = "cluster rand_color"

#### `/ProcessPlanes/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = BuildingLots

#### `/ProcessPlanes/subnet1` — `subnet`
- inputs: 0 ← `attribdelete6`

#### `/ProcessPlanes/switch4` — `switch` [display, render]
- inputs: 0 ← `attribcreate1`; 1 ← `subnet1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ProcessPlanes/output0` — `output`
- inputs: 0 ← `switch4`
- parms: `outputidx` = 0

### Network `/ProcessPlanes/SubdivideLots1` (68 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`

#### `/ProcessPlanes/SubdivideLots1/IN` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessPlanes/SubdivideLots1/null1` — `null`
- inputs: 0 ← `IN`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessPlanes/SubdivideLots1/foreach_begin2` — `block_begin`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=646)]: `method` = "feedback" · `blockpath` = ../foreach_end2

#### `/ProcessPlanes/SubdivideLots1/foreach_begin1` — `block_begin`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/ProcessPlanes/SubdivideLots1/IN_PIECE` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessPlanes/SubdivideLots1/remove_inline` — `facet`
- inputs: 0 ← `IN_PIECE`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/ProcessPlanes/SubdivideLots1/unroll` — `ends`
- inputs: 0 ← `remove_inline`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/ProcessPlanes/SubdivideLots1/edge_to_primitives` — `carve`
- inputs: 0 ← `unroll`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/ProcessPlanes/SubdivideLots1/perimeter_measure` — `measure`
- inputs: 0 ← `edge_to_primitives`
- parms [defaults: consensus(n=4)]: `group` = "" · `type` = "perimeter" · `override` = "off" · `attribname` = area · `curvetype` = "all" · `curve` = 0 1000 · `t` = 0 0 0

#### `/ProcessPlanes/SubdivideLots1/get_max_perimeter` — `attribpromote`
- inputs: 0 ← `perimeter_measure`
- parms [defaults: consensus(n=179)]: `inname` = perimeter · `inclass` = "primitive" · `outclass` = "detail" · `method` = "max" · `useoutname` = "on" · `outname` = max_perimeter · `deletein` = "off"

#### `/ProcessPlanes/SubdivideLots1/remove_non_max_perimeter` — `blast`
- inputs: 0 ← `get_max_perimeter`
- parms [defaults: consensus(n=1024)]: `group` = "@perimeter==`detail(0, "max_perimeter", 0)`" · `negate` = "on" · `removegrp` = "off"

#### `/ProcessPlanes/SubdivideLots1/aim_normal_to_other_point` — `attribwrangle`
- inputs: 0 ← `remove_non_max_perimeter`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessPlanes/SubdivideLots1/clip1` — `clip`
- inputs: 0 ← `IN_PIECE`
- parms [defaults: consensus(n=6)]: `group` = "" · `clipop` = "both" · `origin` = ƒ`point("../CUT_POINT", 0, "P", 0)` ƒ`point("../CUT_POINT", 0, "P", 1)` ƒ`point("../CUT_POINT", 0, "P", 2)` · `dist` = 0 · `dir` = ƒ`point("../CUT_POINT", 0, "N", 0)` ƒ`point("../CUT_POINT", 0, "N", 1)` ƒ`point("../CUT_POINT", 0, "N", 2)` · `newg` = "off" · `above` = above_plane · `below` = below_plane · `clippts` = "on"

#### `/ProcessPlanes/SubdivideLots1/extra_middle_point` — `carve`
- inputs: 0 ← `aim_normal_to_other_point`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`.5 + fit01(rand(ch("../shape_seed") + detail("../outer_meta","iteration", 0) + detail("../inner_meta","iteration", 0)), -ch("../irregularity"), ch("../irregularity"))` · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off" · `extractop` = "xpoint"

#### `/ProcessPlanes/SubdivideLots1/switch1` — `switch`
- inputs: 0 ← `clip1`; 1 ← `IN_PIECE`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`prim("../measure2", 0, "area", 0)<ch("../min_lot_size") * max(1, detail("../promote_cd_to_detail","Cd", 0))` · `pow` = ƒ`max(1, detail("../promote_cd_to_detail","Cd", 0))`
- spare parms: `input`, `mult`, `pow`

#### `/ProcessPlanes/SubdivideLots1/foreach_end1` — `block_end`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/ProcessPlanes/SubdivideLots1/foreach_end2` — `block_end`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=527)]: `itermethod` = "count" · `method` = "feedback" · `iterations` = ƒ`ch("../iterations")` · `class` = "point" · `useattrib` = "on" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/ProcessPlanes/SubdivideLots1/inner_meta` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/ProcessPlanes/SubdivideLots1/outer_meta` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/ProcessPlanes/SubdivideLots1/measure2` — `measure`
- inputs: 0 ← `IN_PIECE`
- parms [defaults: consensus(n=4)]: `group` = "" · `type` = "area" · `override` = "off" · `attribname` = area · `curvetype` = "all" · `curve` = 0 1000 · `t` = 0 0 0

#### `/ProcessPlanes/SubdivideLots1/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`centroid("../IN_PIECE/",0) + fit01(rand(detail("../outer_meta","iteration", 0) + ch("../seed") + detail("../inner_meta","iteration", 0)), -fit01(ch("../irregularity"), 0, bbox("../IN_PIECE", D_XSIZE)/2) , fit01(ch("../irregularity"), 0, bbox("../IN_PIECE", D_XSIZE)/2))` ƒ`centroid("../IN_PIECE/",1)` ƒ`centroid("../IN_PIECE/",2) + fit01(rand(detail("../outer_meta","iteration", 0) + ch("../seed")+ detail("../inner_meta","iteration", 0)), -fit01(ch("../irregularity"), 0, bbox("../IN_PIECE", D_ZSIZE)/2) , fit01(ch("../irregularity"), 0, bbox("../IN_PIECE", D_ZSIZE)/2))`

#### `/ProcessPlanes/SubdivideLots1/pointwrangle1` — `attribwrangle`
- inputs: 0 ← `add1`
- parms: `snippet` = "v@N = {1,0,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessPlanes/SubdivideLots1/pointwrangle4` — `attribwrangle`
- inputs: 0 ← `add1`
- parms: `snippet` = "v@N = {0,0,1};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessPlanes/SubdivideLots1/switch2` — `switch`
- inputs: 0 ← `pointwrangle1`; 1 ← `pointwrangle4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`bbox("../IN_PIECE/", D_XSIZE)*max(-ch("../vertical_bias"),1) < bbox("../IN_PIECE/", D_ZSIZE)*max(ch("../vertical_bias"),1)` · `parm` = ƒ`min(ch("../vertical_bias"),1)`
- spare parms: `input`, `parm`

#### `/ProcessPlanes/SubdivideLots1/switch3` — `switch`
- inputs: 0 ← `extra_middle_point`; 1 ← `switch2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../alignment")`

#### `/ProcessPlanes/SubdivideLots1/CUT_POINT` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessPlanes/SubdivideLots1/cluster_points` — `cluster`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=2)]: `num_clusters` = ƒ`ch("../number_of_clusters")` · `cluster_attrib` = cluster · `output_center` = "off" · `num_controls` = 1 · `sepparm` =  · `iterations` = 50 · `random_seed` = ƒ`ch("../seed")` · `threshold_attrib` = "" · `threshold_weight` = 10 · `initial_threshold` = 0 · `final_threshold` = 0.37 · `use_linf` = "off" · `kmeanpp` = "on" · `control_attrib1` = P · `control_weight1` = 1

#### `/ProcessPlanes/SubdivideLots1/promote_to_primitive` — `attribpromote`
- inputs: 0 ← `cluster_points`
- parms [defaults: consensus(n=179)]: `inname` = cluster · `inclass` = "point" · `outclass` = "primitive" · `method` = "mode"

#### `/ProcessPlanes/SubdivideLots1/foreach_begin3` — `block_begin`
- inputs: 0 ← `promote_to_primitive`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES` — `subnet`
- inputs: 0 ← `foreach_begin3`

#### `/ProcessPlanes/SubdivideLots1/set_cluster_attribute` — `attribwrangle`
- inputs: 0 ← `foreach_end2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessPlanes/SubdivideLots1/foreach_end3` — `block_end`
- inputs: 0 ← `BRUTE_FORCE_REMOVE_SHARED_EDGES`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = cluster · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3 · `singlepass` = 5

#### `/ProcessPlanes/SubdivideLots1/on_cluster_lots` — `switch`
- inputs: 0 ← `set_cluster_attribute`; 1 ← `foreach_end3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../cluster_lots")`

#### `/ProcessPlanes/SubdivideLots1/add_random_color` — `attribwrangle`
- inputs: 0 ← `on_cluster_lots`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessPlanes/SubdivideLots1/color2` — `color`
- inputs: 0 ← `add_random_color`
- parms: `class` = 1 · `colortype` = 3 · `rampattribute` = rand_color · `ramp` = 6 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "constant" · `ramp2pos` = 0.12421874701976776 · `ramp2c` = 1 0 0 · `ramp2interp` = "constant" · `ramp3pos` = 0.33203125 · `ramp3c` = 0 1 0 · `ramp3interp` = "constant" · `ramp4pos` = 0.5562499761581421 · `ramp4c` = 0 0 1 · `ramp4interp` = "constant" · `ramp5pos` = 0.7281249761581421 · `ramp5c` = 1 1 0 · `ramp5interp` = "constant" · `ramp6pos` = 0.8687499761581421 · `ramp6c` = 0 1 1 · `ramp6interp` = "constant"

#### `/ProcessPlanes/SubdivideLots1/compile_begin1` — `compile_begin`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=3)]: `blockpath` = ../compile_end1 · `name` = "" · `optional` = "off" · `createbeginblock` = 0

#### `/ProcessPlanes/SubdivideLots1/foreach_begin5` — `block_begin`
- inputs: 0 ← `compile_begin1`
- parms [defaults: consensus(n=646)]: `method` = "feedback" · `blockpath` = ../foreach_end5

#### `/ProcessPlanes/SubdivideLots1/primitivewrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_begin5`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `time` = 0.463 · `seed` = 0.355
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `time`, `seed`, `vex_strictvariables`

#### `/ProcessPlanes/SubdivideLots1/foreach_end5` — `block_end`
- inputs: 0 ← `primitivewrangle1`
- parms [defaults: consensus(n=527)]: `itermethod` = "count" · `method` = "feedback" · `iterations` = ƒ`ch("../iterations2")` · `class` = "point" · `useattrib` = "on" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/ProcessPlanes/SubdivideLots1/foreach_begin6` — `block_begin`
- inputs: 0 ← `foreach_end5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/ProcessPlanes/SubdivideLots1/foreach_begin7` — `block_begin`
- inputs: 0 ← `foreach_begin6`
- parms [defaults: consensus(n=646)]: `method` = "feedback" · `blockpath` = ../foreach_end7

#### `/ProcessPlanes/SubdivideLots1/primitivewrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_begin7`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `time` = 0.463 · `seed` = 0.488
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `time`, `seed`, `vex_strictvariables`

#### `/ProcessPlanes/SubdivideLots1/foreach_end7` — `block_end`
- inputs: 0 ← `primitivewrangle2`
- parms [defaults: consensus(n=527)]: `itermethod` = "count" · `method` = "feedback" · `iterations` = ƒ`ch("../iterations3")` · `class` = "point" · `useattrib` = "on" · `attrib` = "" · `blockpath` = ../foreach_begin7 · `templatepath` = ../foreach_begin7

#### `/ProcessPlanes/SubdivideLots1/foreach_end6` — `block_end`
- inputs: 0 ← `foreach_end7`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/ProcessPlanes/SubdivideLots1/foreach_begin4` — `block_begin`
- inputs: 0 ← `foreach_end6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/ProcessPlanes/SubdivideLots1/foreach_begin4_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end4

#### `/ProcessPlanes/SubdivideLots1/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_begin4`; 1 ← `foreach_begin4_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessPlanes/SubdivideLots1/foreach_end4` — `block_end`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/ProcessPlanes/SubdivideLots1/compile_end1` — `compile_end`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=3)]: `docompile` = "on" · `unload` = "always" · `primarypath` = "" · `forcerecompile` = 0 · `delayillegal` = "off" · `fallback` = "off"

#### `/ProcessPlanes/SubdivideLots1/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `compile_end1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 4 · `Ramp_Color` = ƒ`ch("../Ramp_Color")` · `Ramp_Color1pos` = ƒ`ch("../Ramp_Color1pos")` · `Ramp_Color1c` = ƒ`ch("../Ramp_Color1cr")` ƒ`ch("../Ramp_Color1cg")` ƒ`ch("../Ramp_Color1cb")` · `Ramp_Color1interp` = ƒ`ch("../Ramp_Color1interp")` · `Ramp_Color2pos` = ƒ`ch("../Ramp_Color2pos")` · `Ramp_Color2c` = ƒ`ch("../Ramp_Color2cr")` ƒ`ch("../Ramp_Color2cg")` ƒ`ch("../Ramp_Color2cb")` · `Ramp_Color2interp` = ƒ`ch("../Ramp_Color2interp")` · `Ramp_Color3pos` = ƒ`ch("../Ramp_Color3pos")` · `Ramp_Color3c` = ƒ`ch("../Ramp_Color3cr")` ƒ`ch("../Ramp_Color3cg")` ƒ`ch("../Ramp_Color3cb")` · `Ramp_Color3interp` = ƒ`ch("../Ramp_Color3interp")` · `Ramp_Color4pos` = ƒ`ch("../Ramp_Color4pos")` · `Ramp_Color4c` = ƒ`ch("../Ramp_Color4cr")` ƒ`ch("../Ramp_Color4cg")` ƒ`ch("../Ramp_Color4cb")` · `Ramp_Color4interp` = ƒ`ch("../Ramp_Color4interp")` · `Ramp_Color5pos` = ƒ`ch("../Ramp_Color5pos")` · `Ramp_Color5c` = ƒ`ch("../Ramp_Color5cr")` ƒ`ch("../Ramp_Color5cg")` ƒ`ch("../Ramp_Color5cb")` · `Ramp_Color5interp` = ƒ`ch("../Ramp_Color5interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`, `vex_strictvariables`

#### `/ProcessPlanes/SubdivideLots1/switch5` — `switch`
- inputs: 0 ← `color2`; 1 ← `attribwrangle3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MethodChoice")`

#### `/ProcessPlanes/SubdivideLots1/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch5`
- parms: `ptdel` = id

#### `/ProcessPlanes/SubdivideLots1/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "max"

#### `/ProcessPlanes/SubdivideLots1/measure1` — `measure::2.0`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/ProcessPlanes/SubdivideLots1/groupexpression1` — `groupexpression`
- inputs: 0 ← `measure1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = AreaGroup · `snippet1` = "@area < ch("../AreaDelete")" · `mergeop1` = "replace"

#### `/ProcessPlanes/SubdivideLots1/color3` — `color`
- inputs: 0 ← `groupexpression1`
- parms: `group` = AreaGroup · `class` = 1 · `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessPlanes/SubdivideLots1/output1` — `output` [display, render]
- inputs: 0 ← `color3`
- parms: `outputidx` = 0

#### `/ProcessPlanes/SubdivideLots1/divide1` — `divide`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 0.01 0.01 0.01 · `removesh` = "off"

#### `/ProcessPlanes/SubdivideLots1/sop_color_gradient1` — `labs::color_gradient`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=2)]: `group` = "" · `grouptype` = "guess" · `axis` = "2" · `fRotationAngle` = 0 · `custom_attribute` = "off" · `custom_attribute_name` = distrib · `ramp` = 2 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessPlanes/SubdivideLots1/sop_color_adjustment1` — `labs::color_adjustment`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `sop_color_gradient1`
- parms [defaults: consensus(n=2)]: `group` = "" · `grouptype` = "guess" · `custom_attribute` = "off" · `custom_attribute_name` = distrib · `invert` = "off" · `brightness` = 1 · `contrast` = 1 · `saturation` = 1 · `gamma` = ƒ`ch("../vertical_packing")` · `do_clamp` = "off" · `clamp` = 0 0

#### `/ProcessPlanes/SubdivideLots1/color1` — `color`
- inputs: 0 ← `measure2`
- parms: `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/ProcessPlanes/SubdivideLots1/BETTER_ATTR_TRANSFER` — `attribwrangle`
- inputs: 0 ← `measure2`; 1 ← `sop_color_adjustment1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessPlanes/SubdivideLots1/switch4` — `switch`
- inputs: 0 ← `color1`; 1 ← `BETTER_ATTR_TRANSFER`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vertical_packing") != 1`

#### `/ProcessPlanes/SubdivideLots1/promote_cd_to_detail` — `attribpromote`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "detail" · `method` = "mean"

#### `/ProcessPlanes/SubdivideLots1/DO_NOT_DELETE` — `null`
- inputs: 0 ← `promote_cd_to_detail`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/ProcessPlanes/SubdivideLots1/foreach_count1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end5

#### `/ProcessPlanes/SubdivideLots1/foreach_count2` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end7

#### `/ProcessPlanes/SubdivideLots1/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end6

### Network `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES` (17 nodes, context Sop)

- sticky note `__stickynote1`: type = postitnote
matchesdef = 0


#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/sop_delete_small_parts2` — `labs::delete_small_parts`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `(0)`
- parms: `fd_general` = 0 · `mode` = "perimeter" · `threshold` = 0.001 · `negate` = "off" · `fd_advanced` = 0

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/pointwrangle1` — `attribwrangle`
- inputs: 0 ← `sop_delete_small_parts2`
- parms: `snippet` = "v@N = {0,1,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/expand_for_boolean` — `polyextrude::2.0`
- inputs: 0 ← `pointwrangle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `ptnormalsrc` = "existing" · `dist` = 0 · `inset` = -0.0001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/add_thickness_for_boolean1` — `polyextrude::2.0`
- inputs: 0 ← `expand_for_boolean`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.1 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/move_back_down` — `xform`
- inputs: 0 ← `add_thickness_for_boolean1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../add_thickness_for_boolean1/translatey")/-2` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/harden_normals` — `normal`
- inputs: 0 ← `move_back_down`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "off"

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/unite` — `boolean::2.0`
- inputs: 0 ← `harden_normals`; 1 ← `harden_normals`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/clip_at_0` — `clip`
- inputs: 0 ← `unite`
- parms [defaults: consensus(n=6)]: `group` = "" · `clipop` = "above" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 0 1 0 · `newg` = "off" · `above` = above_plane · `below` = below_plane · `clippts` = "on"

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/cap_it` — `polyfill`
- inputs: 0 ← `clip_at_0`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/delete_no_cap` — `delete`
- inputs: 0 ← `cap_it`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `affectnumber` = "off" · `range` = 0 ƒ`$N` · `affectvolume` = "on" · `size` = ƒ`bbox(0, D_XSIZE)+0.01` 0.01 ƒ`bbox(0, D_ZSIZE)+0.01` · `t` = ƒ`centroid(0, 0)` ƒ`bbox(0, D_YMIN)` ƒ`centroid(0, 2)` · `dir` = 0 -1 0 · `angle` = 68.4

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/ensure_no_primitives_exist` — `divide`
- inputs: 0 ← `delete_no_cap`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/cleanup_fuse` — `fuse`
- inputs: 0 ← `ensure_no_primitives_exist`
- parms [defaults: consensus(n=215)]: `updatenml` = "off"

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/remove_inline` — `facet`
- inputs: 0 ← `cleanup_fuse`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/reverse_prim` — `reverse`
- inputs: 0 ← `remove_inline`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/contract_back_to_original` — `polyextrude::2.0`
- inputs: 0 ← `reverse_prim`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`-ch("../expand_for_boolean/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/restore_normals` — `normal`
- inputs: 0 ← `contract_back_to_original`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/ProcessPlanes/SubdivideLots1/BRUTE_FORCE_REMOVE_SHARED_EDGES/output1` — `output` [display, render]
- inputs: 0 ← `restore_normals`
- parms: `outputidx` = 0

### Network `/ProcessPlanes/subnet1` (28 nodes, context Sop)


#### `/ProcessPlanes/subnet1/HighRes1` — `groupcreate`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 200 1 4096 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessPlanes/subnet1/HighRes2` — `groupcreate`
- inputs: 0 ← `HighRes1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 4096 1 372.5317077636719 · `t` = 0 0 -511.58595275878906 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessPlanes/subnet1/HighRes3` — `groupcreate`
- inputs: 0 ← `HighRes2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 4096 1 283.8335876464844 · `t` = 0 0 1099.7612915039063 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessPlanes/subnet1/delete6` — `delete`
- inputs: 0 ← `HighRes3`
- parms [defaults: consensus(n=3347)]: `group` = HighRes* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessPlanes/subnet1/delete8` — `delete`
- inputs: 0 ← `HighRes3`
- parms [defaults: consensus(n=3347)]: `group` = HighRes* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessPlanes/subnet1/MedRes1` — `groupcreate`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1028.8969116210938 1 4334.376220703125 · `t` = 379.2431335449219 0 26.5152587890625 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessPlanes/subnet1/MedRes2` — `groupcreate`
- inputs: 0 ← `MedRes1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 4096 1 1017.0704498291016 · `t` = 0 0 -579.5876998901367 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessPlanes/subnet1/MedRes3` — `groupcreate`
- inputs: 0 ← `MedRes2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 4096 1 733.2369384765625 · `t` = 0 0 1099.7612915039063 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/ProcessPlanes/subnet1/delete9` — `delete`
- inputs: 0 ← `MedRes3`
- parms [defaults: consensus(n=3347)]: `group` = MedRes* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessPlanes/subnet1/Tris1` — `groupexpression`
- inputs: 0 ← `delete6`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = @numvtx==3 · `mergeop1` = "replace"

#### `/ProcessPlanes/subnet1/Tris2` — `groupexpression`
- inputs: 0 ← `delete9`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = @numvtx==3 · `mergeop1` = "replace"

#### `/ProcessPlanes/subnet1/delete2` — `delete`
- inputs: 0 ← `Tris1`
- parms [defaults: consensus(n=3347)]: `group` = Tris* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessPlanes/subnet1/delete4` — `delete`
- inputs: 0 ← `Tris2`
- parms [defaults: consensus(n=3347)]: `group` = Tris* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessPlanes/subnet1/delete10` — `delete`
- inputs: 0 ← `MedRes3`
- parms [defaults: consensus(n=3347)]: `group` = MedRes* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessPlanes/subnet1/Tris3` — `groupexpression`
- inputs: 0 ← `delete10`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = `opname(".") · `snippet1` = @numvtx==3 · `mergeop1` = "replace"

#### `/ProcessPlanes/subnet1/delete7` — `delete`
- inputs: 0 ← `Tris3`
- parms [defaults: consensus(n=3347)]: `group` = Tris* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ProcessPlanes/subnet1/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `delete4`; 2 ← `delete7`

#### `/ProcessPlanes/subnet1/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = TriangleLots

#### `/ProcessPlanes/subnet1/delete1` — `delete`
- inputs: 0 ← `Tris1`
- parms [defaults: consensus(n=3347)]: `group` = Tris* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessPlanes/subnet1/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = HighResLots

#### `/ProcessPlanes/subnet1/delete3` — `delete`
- inputs: 0 ← `Tris2`
- parms [defaults: consensus(n=3347)]: `group` = Tris* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessPlanes/subnet1/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = MedResLots

#### `/ProcessPlanes/subnet1/delete11` — `delete`
- inputs: 0 ← `Tris3`
- parms [defaults: consensus(n=3347)]: `group` = Tris* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/ProcessPlanes/subnet1/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LowResLots

#### `/ProcessPlanes/subnet1/merge3` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`; 2 ← `attribcreate3`

#### `/ProcessPlanes/subnet1/merge2` — `merge`
- inputs: 0 ← `attribcreate4`; 1 ← `merge3`

#### `/ProcessPlanes/subnet1/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/ProcessPlanes/subnet1/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/CreatePattern_002_Copy` (27 nodes, context Sop)

- dots: __dot1 ← ManhattenDistance3 0 1

#### `/CreatePattern_002_Copy/ManhattenDistance3` — `AB::ManhattenDistance::2.0`
- nested HDA instance, **UNLOCKED / edited (matchesdef=0)**
- parms: `ScatterPoints` = ƒ`ch("../../npts1")` · `divsu` = 2 · `FinalSize` = 4096 · `GF_signGraphic1pos` = 0 · `GF_signGraphic1c` = 1 0 0 · `GF_signGraphic1interp` = "constant" · `GF_signGraphic2pos` = 0.20000000298023224 · `GF_signGraphic2c` = 0 1 0 · `GF_signGraphic2interp` = "constant" · `GF_signGraphic3pos` = 0.4000000059604645 · `GF_signGraphic3c` = 0 0 1 · `GF_signGraphic3interp` = "constant" · `GF_signGraphic4pos` = 0.6000000238418579 · `GF_signGraphic4c` = 1 1 0 · `GF_signGraphic4interp` = "constant" · `GF_signGraphic5pos` = 0.800000011920929 · `GF_signGraphic5c` = 0 1 1 · `GF_signGraphic5interp` = "constant"

#### `/CreatePattern_002_Copy/attribdelete1` — `attribdelete`
- inputs: 0 ← `ManhattenDistance3`
- parms: `primdel` = Cd

#### `/CreatePattern_002_Copy/divide1` — `divide`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 10 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreatePattern_002_Copy/RadialFalloff2` — `AB::RadialFalloff::1.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `divide1`
- parms: `min_dist` = 100 · `max_dist` = 4096

#### `/CreatePattern_002_Copy/CreateDensity` — `attribvop`
- inputs: 0 ← `RadialFalloff2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vex_strictvariables`

#### `/CreatePattern_002_Copy/scatter1` — `scatter::2.0`
- inputs: 0 ← `CreateDensity`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../../npts2")` · `usedensityattrib` = "on" · `emergencylimit` = 53306 · `seed` = ƒ`ch("../../seed")` · `relaxiterations` = 0 · `scaleradiiby` = 0 · `maxradius` = 0 · `vertattribs` = "N uv*"

#### `/CreatePattern_002_Copy/bound1` — `bound`
- inputs: 0 ← `ManhattenDistance3`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreatePattern_002_Copy/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `bound1`

#### `/CreatePattern_002_Copy/delete4` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = y1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePattern_002_Copy/voronoifracture1` — `voronoifracture::2.0`
- inputs: 0 ← `delete4`; 1 ← `scatter1`
- parms: `folder_pieces` = 0 · `namemethod` = "overwrite" · `sepparm3` =  · `computeexteriornormals` = "preserve" · `folder_attribs` = 0 · `sepparm` =  · `sepparm2` =  · `folder_cut` = 0 · `triangulation` = "autodetect"

#### `/CreatePattern_002_Copy/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../BaseGridOut

#### `/CreatePattern_002_Copy/null2` — `null`
- inputs: 0 ← `(__dot1)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_002_Copy/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `null2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 10 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreatePattern_002_Copy/transform1` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePattern_002_Copy/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `voronoifracture1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 6 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePattern_002_Copy/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePattern_002_Copy/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 100 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreatePattern_002_Copy/transform2` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePattern_002_Copy/boolean1` — `boolean::2.0`
- inputs: 0 ← `transform1`; 1 ← `transform2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreatePattern_002_Copy/group2` — `groupcreate`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreatePattern_002_Copy/delete5` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePattern_002_Copy/transform4` — `xform`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreatePattern_002_Copy/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePattern_002_Copy/attribdelete2` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = "dist val" · `primdel` = * · `dtldel` = *

#### `/CreatePattern_002_Copy/output0` — `output`
- inputs: 0 ← `attribdelete2`
- parms: `outputidx` = 0

#### `/CreatePattern_002_Copy/null1` — `null` [display, render]
- inputs: 0 ← `ManhattenDistance3` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_002_Copy/intersectionanalysis2` — `intersectionanalysis`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3)]: `agroup` = "" · `bgroup` = "" · `useproxtol` = "on" · `proxtol` = 0.01 · `detectverts` = "off" · `outputsegs` = "off" · `useinputnumattrib` = "off" · `inputnumattrib` = sourceinput · `useprimnumattrib` = "off" · `primnumattrib` = sourceprim · `useprimuvwattrib` = "off" · `primuvwattrib` = sourceprimuv · `useptnumattrib` = "off" · `ptnumattrib` = sourceptnum

### Network `/CreatePattern_002_Copy/ManhattenDistance3` (61 nodes, context Sop)

- dots: __dot1 ← attribwrangle13 0 1

#### `/CreatePattern_002_Copy/ManhattenDistance3/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 10 10 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = ƒ`int(ceil(sqrt(max(ch("../ScatterPoints"),1))*10))` · `cols` = ƒ`int(ceil(sqrt(max(ch("../ScatterPoints"),1))*10))`

#### `/CreatePattern_002_Copy/ManhattenDistance3/scatter1` — `scatter::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../ScatterPoints")` · `usedensityattrib` = "off" · `seed` = 1 · `relaxiterations` = 0 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/CreatePattern_002_Copy/ManhattenDistance3/Manhattan_Dist` — `attribwrangle`
- inputs: 0 ← `grid1`; 1 ← `scatter1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `vex_strictvariables`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `metric`, `minkowski_p`, `aniso_x`, `aniso_z`, `frame_rotate`, `blend_radius`

#### `/CreatePattern_002_Copy/ManhattenDistance3/Point_rand_Cd_on_val` — `attribwrangle`
- inputs: 0 ← `Manhattan_Dist`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002_Copy/ManhattenDistance3/create_egdes` — `attribwrangle`
- inputs: 0 ← `Point_rand_Cd_on_val`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002_Copy/ManhattenDistance3/fill_triangle` — `attribwrangle`
- inputs: 0 ← `create_egdes`
- parms: `group` = triangle · `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002_Copy/ManhattenDistance3/fuse1` — `fuse::2.0`
- inputs: 0 ← `fill_triangle`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePattern_002_Copy/ManhattenDistance3/attribdelete1` — `attribdelete`
- inputs: 0 ← `fuse1`
- parms: `ptdel` = Cd

#### `/CreatePattern_002_Copy/ManhattenDistance3/Prim_rand_Cd_on_val` — `attribwrangle`
- inputs: 0 ← `attribdelete1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002_Copy/ManhattenDistance3/foreach_begin1` — `block_begin`
- inputs: 0 ← `Prim_rand_Cd_on_val`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreatePattern_002_Copy/ManhattenDistance3/divide1` — `divide`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/CreatePattern_002_Copy/ManhattenDistance3/convert1` — `convert`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreatePattern_002_Copy/ManhattenDistance3/refine1` — `refine`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=19)]: `group` = "" · `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `divsu` = 2 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `divsv` = 2 · `refineu` = 1 · `refinev` = 1 · `refinespace` = "domain" · `unrefineu` = 1 · `unrefinev` = 1 · `tolu` = 0.09 · `tolv` = 0.01 · `subdivspace` = "domain"

#### `/CreatePattern_002_Copy/ManhattenDistance3/null1` — `null`
- inputs: 0 ← `refine1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_002_Copy/ManhattenDistance3/convert4` — `convert`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreatePattern_002_Copy/ManhattenDistance3/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreatePattern_002_Copy/ManhattenDistance3/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `convert4`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002_Copy/ManhattenDistance3/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = val · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreatePattern_002_Copy/ManhattenDistance3/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = Block · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "on" · `sidegrp` = Road

#### `/CreatePattern_002_Copy/ManhattenDistance3/attribdelete2` — `attribdelete`
- inputs: 0 ← `polyextrude1`
- parms: `ptdel` = "dist val" · `primdel` = "nvals val vts Cd"

#### `/CreatePattern_002_Copy/ManhattenDistance3/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = triangle

#### `/CreatePattern_002_Copy/ManhattenDistance3/attribwrangle13` — `attribwrangle`
- inputs: 0 ← `groupdelete1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `seed_GF_signGraphic` = 1 · `GF_signGraphic` = ƒ`ch("../GF_signGraphic")` · `GF_signGraphic1pos` = ƒ`ch("../GF_signGraphic1pos")` · `GF_signGraphic1c` = ƒ`ch("../GF_signGraphic1cr")` ƒ`ch("../GF_signGraphic1cg")` ƒ`ch("../GF_signGraphic1cb")` · `GF_signGraphic1interp` = ƒ`ch("../GF_signGraphic1interp")` · `GF_signGraphic2pos` = ƒ`ch("../GF_signGraphic2pos")` · `GF_signGraphic2c` = ƒ`ch("../GF_signGraphic2cr")` ƒ`ch("../GF_signGraphic2cg")` ƒ`ch("../GF_signGraphic2cb")` · `GF_signGraphic2interp` = ƒ`ch("../GF_signGraphic2interp")` · `GF_signGraphic3pos` = ƒ`ch("../GF_signGraphic3pos")` · `GF_signGraphic3c` = ƒ`ch("../GF_signGraphic3cr")` ƒ`ch("../GF_signGraphic3cg")` ƒ`ch("../GF_signGraphic3cb")` · `GF_signGraphic3interp` = ƒ`ch("../GF_signGraphic3interp")` · `GF_signGraphic4pos` = ƒ`ch("../GF_signGraphic4pos")` · `GF_signGraphic4c` = ƒ`ch("../GF_signGraphic4cr")` ƒ`ch("../GF_signGraphic4cg")` ƒ`ch("../GF_signGraphic4cb")` · `GF_signGraphic4interp` = ƒ`ch("../GF_signGraphic4interp")` · `GF_signGraphic5pos` = ƒ`ch("../GF_signGraphic5pos")` · `GF_signGraphic5c` = ƒ`ch("../GF_signGraphic5cr")` ƒ`ch("../GF_signGraphic5cg")` ƒ`ch("../GF_signGraphic5cb")` · `GF_signGraphic5interp` = ƒ`ch("../GF_signGraphic5interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `seed_GF_signGraphic`, `GF_signGraphic`, `vex_strictvariables`

#### `/CreatePattern_002_Copy/ManhattenDistance3/delete2` — `delete`
- inputs: 0 ← `attribwrangle13`
- parms [defaults: consensus(n=3347)]: `group` = Road · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePattern_002_Copy/ManhattenDistance3/groupdelete2` — `groupdelete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePattern_002_Copy/ManhattenDistance3/connectivity2` — `connectivity`
- inputs: 0 ← `groupdelete2`

#### `/CreatePattern_002_Copy/ManhattenDistance3/foreach_begin5` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/CreatePattern_002_Copy/ManhattenDistance3/convert5` — `convert`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreatePattern_002_Copy/ManhattenDistance3/carve3` — `carve` [bypass]
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../divsu")` · `allubreakpoints` = "off" · `extractop` = "xpoint"

#### `/CreatePattern_002_Copy/ManhattenDistance3/ends2` — `ends`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/CreatePattern_002_Copy/ManhattenDistance3/delete7` — `delete`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=3347)]: `group` = `(chs("../carve3/divsu")-1)` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePattern_002_Copy/ManhattenDistance3/uvtexture3` — `texture`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "saverage" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreatePattern_002_Copy/ManhattenDistance3/foreach_end5` — `block_end`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity2/attribname")` · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/CreatePattern_002_Copy/ManhattenDistance3/connectivity1` — `connectivity`
- inputs: 0 ← `foreach_end5`

#### `/CreatePattern_002_Copy/ManhattenDistance3/RoadLines1` — `groupcreate`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreatePattern_002_Copy/ManhattenDistance3/merge2` — `merge`
- inputs: 0 ← `delete2`; 1 ← `RoadLines1`

#### `/CreatePattern_002_Copy/ManhattenDistance3/foreach_begin4` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/CreatePattern_002_Copy/ManhattenDistance3/carve2` — `carve`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = KEYFRAMED(2 seg) bezier(); bezier() · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreatePattern_002_Copy/ManhattenDistance3/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = Timeshift · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(fit01(rand(detail("../foreach_begin4_metadata1", "iteration", 0)) ,1.0, 100))` 0 0 0 · `string1` = ""

#### `/CreatePattern_002_Copy/ManhattenDistance3/foreach_begin4_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end4

#### `/CreatePattern_002_Copy/ManhattenDistance3/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribcreate1`; 1 ← `foreach_begin4_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreatePattern_002_Copy/ManhattenDistance3/LinesOut` — `null`
- inputs: 0 ← `attribwrangle2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePattern_002_Copy/ManhattenDistance3/timeshift1` — `timeshift`
- inputs: 0 ← `LinesOut`
- parms [defaults: consensus(n=9)]: `method` = "byframe" · `frame` = ƒ`$F-ch("Shift")` · `integerframe` = "on" · `time` = ƒ`$T` · `rangeclamp` = "none" · `frange` = ƒ`$FSTART` ƒ`$FEND` · `trange` = ƒ`$TSTART` ƒ`$TEND` · `Shift` = ƒ`point("../LinesOut", 0, "Timeshift", 0)`
- spare parms: `method`, `frame`, `integerframe`, `time`, `rangeclamp`, `frange`, `trange`, `Shift`

#### `/CreatePattern_002_Copy/ManhattenDistance3/grouprange1` — `grouprange`
- inputs: 0 ← `timeshift1`
- parms [defaults: consensus(n=378)]: `groupname1` = EndPoints · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreatePattern_002_Copy/ManhattenDistance3/foreach_end4` — `block_end`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/CreatePattern_002_Copy/ManhattenDistance3/RoadLines` — `groupcreate`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreatePattern_002_Copy/ManhattenDistance3/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `RoadLines`

#### `/CreatePattern_002_Copy/ManhattenDistance3/switch1` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `merge2`; 2 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 2

#### `/CreatePattern_002_Copy/ManhattenDistance3/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/CreatePattern_002_Copy/ManhattenDistance3/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../FinalSize")`

#### `/CreatePattern_002_Copy/ManhattenDistance3/attribdelete5` — `attribdelete`
- inputs: 0 ← `transform2`
- parms: `ptdel` = "Timeshift bld_id colorid Cd id" · `vtxdel` = uv · `primdel` = "class name" · `dtldel` = xform

#### `/CreatePattern_002_Copy/ManhattenDistance3/name2` — `name`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = Block · `name1` = Block

#### `/CreatePattern_002_Copy/ManhattenDistance3/groupdelete3` — `groupdelete`
- inputs: 0 ← `name2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePattern_002_Copy/ManhattenDistance3/delete5` — `delete`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=3347)]: `group` = @name=RoadLines · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePattern_002_Copy/ManhattenDistance3/uvtexture2` — `texture`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreatePattern_002_Copy/ManhattenDistance3/normal1` — `normal`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/CreatePattern_002_Copy/ManhattenDistance3/strip_debug_attribs` — `attribdelete`
- inputs: 0 ← `normal1`
- comment: vts/nvals are create_egdes scratch - they were reaching the UE export
- parms: `primdel` = "vts nvals"

#### `/CreatePattern_002_Copy/ManhattenDistance3/output0` — `output`
- inputs: 0 ← `strip_debug_attribs`
- parms: `outputidx` = 0

#### `/CreatePattern_002_Copy/ManhattenDistance3/delete6` — `delete`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=3347)]: `group` = @name=RoadLines · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePattern_002_Copy/ManhattenDistance3/output1` — `output`
- inputs: 0 ← `delete6`
- parms: `outputidx` = 1

#### `/CreatePattern_002_Copy/ManhattenDistance3/polyextrude2` — `polyextrude::2.0` [display, render]
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "on" · `frontgrp` = Block · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = Road

#### `/CreatePattern_002_Copy/ManhattenDistance3/output2` — `output`
- inputs: 0 ← `polyextrude2`
- parms: `outputidx` = 2

### Network `/CreatePattern_002_Copy/CreateDensity` (6 nodes, context Vop)


#### `/CreatePattern_002_Copy/CreateDensity/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreatePattern_002_Copy/CreateDensity/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 6)

#### `/CreatePattern_002_Copy/CreateDensity/pow1` — `pow`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=46)]: `exp` = 0.534

#### `/CreatePattern_002_Copy/CreateDensity/colormix1` — `colormix`
- inputs: 2 ← `pow1`
- parms [defaults: consensus(n=42)]: `primary` = 1 1 1 · `secondary` = 0 0 0

#### `/CreatePattern_002_Copy/CreateDensity/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `colormix1`

#### `/CreatePattern_002_Copy/CreateDensity/bind1` — `bind`
- inputs: 0 ← `colormix1`
- parms [defaults: consensus(n=51)]: `parmname` = density · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@BlockNumber = id;
```

### `/CreatePattern_002/ManhattenDistance3/Manhattan_Dist` · `snippet` (attribwrangle)
```c
float mindist = 999999.9;
int index = -1;
for(int i=0; i<npoints(1); i++){
    vector pos = point(1, "P", i);
    
    float dist = abs(pos.x - @P.x) + abs(pos.z - @P.z);
    
    if(mindist > dist){
        mindist = dist;
        index = i;
    }
}

i@val = index;
f@dist = mindist;
```

### `/CreatePattern_002/ManhattenDistance3/create_egdes` · `snippet` (attribwrangle)
```c
int vts[] = primvertices(0, @primnum);
i[]@vts = vts;

int vt0 = vts[0];
int pt0 = vertexpoint(0, vt0);
int val0 = point(0, "val", pt0);

int offset = -1;
int vals[] = array();
for(int i=0; i<len(vts); i++){
    int vt = vts[i];
    int pt = vertexpoint(0, vt);
    int val = point(0, "val", pt);
    
    int vt2 = vts[(i+1) % len(vts)];
    int pt2 = vertexpoint(0, vt2);
    int val2 = point(0, "val", pt2);
    
    if(offset == -1 && val != val2){
        offset = i;
    }
    
    append(vals, val);
}



vals = sort(vals);
int nvals[] = array(vals[0]);
for(int i=0; i < len(vals)-1; i++){
    int val1 = vals[i];
    int val2 = vals[i+1];
    
    if(val1 != val2){
        append(nvals, val2);
    }
}

i[]@nvals = nvals;
int poly = -1;

if(len(nvals) == 1){
    setprimattrib(0, "val", @primnum, nvals[0]);
    //removeprim(0, @primnum, 1);   
}else{
    removeprim(0, @primnum, 1);   
    int vtcount = 0;
    for(int i=offset; i<=len(vts) + offset; i++){
        int vt1 = vts[i % len(vts)];
        int vt2 = vts[(i+1) % len(vts)];
        
        int pt1 = vertexpoint(0, vt1);
        int pt2 = vertexpoint(0, vt2);
        
        vector pos1 = point(0, "P", pt1);
        vector pos2 = point(0, "P", pt2);
        
        vector cd1 = point(0, "Cd", pt1);
        vector cd2 = point(0, "Cd", pt2);
        
        int val1 = point(0, "val", pt1);
        int val2 = point(0, "val", pt2);
        
        if(val1 != val2){
        
           int mpt = addpoint(0, (pos1 + pos2) * 0.5);
           
           if(poly < 0){
             poly = addprim(0, "poly");
             addvertex(0, poly, mpt);
             setprimattrib(0, "val", poly, val2);
             vtcount = 1;
           }else{
             addvertex(0, poly, mpt);
             vtcount ++;
             
             if(len(nvals) >= 3 && vtcount == 3){
                setprimgroup(0, "triangle", poly, 1);
             }
             
             poly = addprim(0, "poly");
             setprimattrib(0, "val", poly, val2);
             addvertex(0, poly, mpt);
             vtcount = 1;
           }
        }
        
        if(poly >= 0){
            addvertex(0, poly, pt2);
            vtcount++;
        }
    }
}
```

### `/CreatePattern_002/ManhattenDistance3/fill_triangle` · `snippet` (attribwrangle)
```c
vector cen = getbbox_center(0, itoa(@primnum));

int pts[] = primpoints(0, @primnum);

int newtri = addprim(0, "poly");
for(int i=0; i<len(pts); i++){
    int pt = pts[i];
    vector pos = point(0, "P", pt);
    matrix mat = ident();
    rotate(mat, $PI, set(0, 1, 0));
    
    pos -= cen;
    pos *= mat;
    pos += cen;
    
    int npt = addpoint(0, pos);
    addvertex(0, newtri, npt);
}
setprimattrib(0, "val", newtri, i@val);
```

### `/CreatePattern_002/ManhattenDistance3/Prim_rand_Cd_on_val` · `snippet` (attribwrangle)
```c
@Cd = rand(@val);
```

### `/CreatePattern_002/ManhattenDistance3/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "colorid", pts[i], id, "set");
    setpointattrib(0, "bld_id", pts[i], id, "set");
    
}
```

### `/CreatePattern_002/ManhattenDistance3/attribwrangle13` · `snippet` (attribwrangle)
```c
float r = rand(@colorid*chi("seed_GF_signGraphic"));
v@Cd=vector(chramp('GF_signGraphic', r));
```

### `/CreatePattern_002/ManhattenDistance3/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "colorid", pts[i], id, "set");
    setpointattrib(0, "bld_id", pts[i], id, "set");
    
}
```

### `/CreatePattern_003/ManhattenDistance3/Manhattan_Dist` · `snippet` (attribwrangle)
```c
float mindist = 999999.9;
int index = -1;
for(int i=0; i<npoints(1); i++){
    vector pos = point(1, "P", i);
    
    float dist = abs(pos.x - @P.x) + abs(pos.z - @P.z);
    
    if(mindist > dist){
        mindist = dist;
        index = i;
    }
}

i@val = index;
f@dist = mindist;
```

### `/CreatePattern_003/ManhattenDistance3/create_egdes` · `snippet` (attribwrangle)
```c
int vts[] = primvertices(0, @primnum);
i[]@vts = vts;

int vt0 = vts[0];
int pt0 = vertexpoint(0, vt0);
int val0 = point(0, "val", pt0);

int offset = -1;
int vals[] = array();
for(int i=0; i<len(vts); i++){
    int vt = vts[i];
    int pt = vertexpoint(0, vt);
    int val = point(0, "val", pt);
    
    int vt2 = vts[(i+1) % len(vts)];
    int pt2 = vertexpoint(0, vt2);
    int val2 = point(0, "val", pt2);
    
    if(offset == -1 && val != val2){
        offset = i;
    }
    
    append(vals, val);
}



vals = sort(vals);
int nvals[] = array(vals[0]);
for(int i=0; i < len(vals)-1; i++){
    int val1 = vals[i];
    int val2 = vals[i+1];
    
    if(val1 != val2){
        append(nvals, val2);
    }
}

i[]@nvals = nvals;
int poly = -1;

if(len(nvals) == 1){
    setprimattrib(0, "val", @primnum, nvals[0]);
    //removeprim(0, @primnum, 1);   
}else{
    removeprim(0, @primnum, 1);   
    int vtcount = 0;
    for(int i=offset; i<=len(vts) + offset; i++){
        int vt1 = vts[i % len(vts)];
        int vt2 = vts[(i+1) % len(vts)];
        
        int pt1 = vertexpoint(0, vt1);
        int pt2 = vertexpoint(0, vt2);
        
        vector pos1 = point(0, "P", pt1);
        vector pos2 = point(0, "P", pt2);
        
        vector cd1 = point(0, "Cd", pt1);
        vector cd2 = point(0, "Cd", pt2);
        
        int val1 = point(0, "val", pt1);
        int val2 = point(0, "val", pt2);
        
        if(val1 != val2){
        
           int mpt = addpoint(0, (pos1 + pos2) * 0.5);
           
           if(poly < 0){
             poly = addprim(0, "poly");
             addvertex(0, poly, mpt);
             setprimattrib(0, "val", poly, val2);
             vtcount = 1;
           }else{
             addvertex(0, poly, mpt);
             vtcount ++;
             
             if(len(nvals) >= 3 && vtcount == 3){
                setprimgroup(0, "triangle", poly, 1);
             }
             
             poly = addprim(0, "poly");
             setprimattrib(0, "val", poly, val2);
             addvertex(0, poly, mpt);
             vtcount = 1;
           }
        }
        
        if(poly >= 0){
            addvertex(0, poly, pt2);
            vtcount++;
        }
    }
}
```

### `/CreatePattern_003/ManhattenDistance3/fill_triangle` · `snippet` (attribwrangle)
```c
vector cen = getbbox_center(0, itoa(@primnum));

int pts[] = primpoints(0, @primnum);

int newtri = addprim(0, "poly");
for(int i=0; i<len(pts); i++){
    int pt = pts[i];
    vector pos = point(0, "P", pt);
    matrix mat = ident();
    rotate(mat, $PI, set(0, 1, 0));
    
    pos -= cen;
    pos *= mat;
    pos += cen;
    
    int npt = addpoint(0, pos);
    addvertex(0, newtri, npt);
}
setprimattrib(0, "val", newtri, i@val);
```

### `/CreatePattern_003/ManhattenDistance3/Prim_rand_Cd_on_val` · `snippet` (attribwrangle)
```c
@Cd = rand(@val);
```

### `/CreatePattern_003/ManhattenDistance3/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "colorid", pts[i], id, "set");
    setpointattrib(0, "bld_id", pts[i], id, "set");
    
}
```

### `/CreatePattern_003/ManhattenDistance3/attribwrangle13` · `snippet` (attribwrangle)
```c
float r = rand(@colorid*chi("seed_GF_signGraphic"));
v@Cd=vector(chramp('GF_signGraphic', r));
```

### `/CreatePattern_003/ManhattenDistance3/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "colorid", pts[i], id, "set");
    setpointattrib(0, "bld_id", pts[i], id, "set");
    
}
```

### `/DivideSidewalks/detailwrangle1` · `snippet` (attribwrangle)
```c
// Read detail attribute "xform" from input 1
matrix x = detail(1, "xform", 0);

// Write it as a detail attribute "xform" on input 0
setdetailattrib(0, "xform", x, "set");
```

### `/GenerateCurves/attribwrangle1` · `snippet` (attribwrangle)
```c
p@orient = dihedral({0,1,0}, @N);
```

### `/SidewalkPrep/attribwrangle3` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/SidewalkPrep/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/SidewalkPrep/attribwrangle6` · `snippet` (attribwrangle)
```c
vector Cd = @Cd;

// Create readable group name
string grp = sprintf(
    "Cd_%0.3f_%0.3f_%0.3f",
    Cd.r, Cd.g, Cd.b
);

// Replace dots so group names are valid
grp = replace(grp, ".", "_");

setprimgroup(0, grp, @primnum, 1);
```

### `/SidewalkPrep/attribwrangle5` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/ProcessPlanes/SubdivideLots1/aim_normal_to_other_point` · `snippet` (attribwrangle)
```c
// Upstream 'remove_non_max_perimeter' blasts down to a single edge, so
// global point 0/1 ARE that edge's two ends. Guard anyway, and normalise --
// GenerateCurves/attribwrangle1 feeds @N straight into dihedral().
if (npoints(0) < 2) return;
v@N = normalize(point(0, "P", 1) - point(0, "P", 0));
```

### `/ProcessPlanes/SubdivideLots1/set_cluster_attribute` · `snippet` (attribwrangle)
```c
@cluster = @primnum;
```

### `/ProcessPlanes/SubdivideLots1/add_random_color` · `snippet` (attribwrangle)
```c
f@rand_color = rand(@primnum);
```

### `/ProcessPlanes/SubdivideLots1/primitivewrangle1` · `snippet` (attribwrangle)
```c
float time = chf("time");
float seed = chf("seed");

float x = flownoise(@P+seed, time*2);
float y =  flownoise(@P-seed, time+.5);

int pnts[] = primpoints(0, @primnum);

vector pos_0, pos_1, pos_2, pos_3;
vector pos_a,  pos_b,  pos_c,  pos_d,  pos_e,  pos_f;

pos_0 = point(0, "P", pnts[0]);
pos_1 = point(0, "P", pnts[1]);
pos_2 = point(0, "P", pnts[2]);
pos_3 = point(0, "P", pnts[3]);

pos_a = lerp(pos_0, pos_1, y);
pos_b = lerp(pos_1, pos_2, x);
pos_c = lerp(pos_3, pos_2, 1-y);
pos_d = lerp(pos_0, pos_3, x);
pos_e = lerp(pos_d, pos_b, y);
pos_f = lerp(pos_d, pos_b, 1-y);

int pnt_a = addpoint(0, pos_a);
int pnt_b = addpoint(0, pos_b);
int pnt_c = addpoint(0, pos_c);
int pnt_d = addpoint(0, pos_d);
int pnt_e = addpoint(0, pos_e);
int pnt_f = addpoint(0, pos_f);

addprim(0, "poly", pnts[0], pnt_a, pnt_e, pnt_d);
addprim(0, "poly", pnt_a, pnts[1], pnt_b, pnt_e);
addprim(0, "poly", pnt_b, pnts[2], pnt_c, pnt_f);
addprim(0, "poly", pnt_d, pnt_f, pnt_c, pnts[3]);

removeprim(0, @primnum, 0);
```

### `/ProcessPlanes/SubdivideLots1/primitivewrangle2` · `snippet` (attribwrangle)
```c
float time = chf("time");
float seed = chf("seed");

float x = flownoise(@P+seed, time*2);
float y =  flownoise(@P-seed, time+.5);

int pnts[] = primpoints(0, @primnum);

vector pos_0, pos_1, pos_2, pos_3;
vector pos_a,  pos_b,  pos_c,  pos_d,  pos_e,  pos_f;

pos_0 = point(0, "P", pnts[0]);
pos_1 = point(0, "P", pnts[1]);
pos_2 = point(0, "P", pnts[2]);
pos_3 = point(0, "P", pnts[3]);

pos_a = lerp(pos_0, pos_1, y);
pos_b = lerp(pos_1, pos_2, x);
pos_c = lerp(pos_3, pos_2, 1-y);
pos_d = lerp(pos_0, pos_3, x);
pos_e = lerp(pos_d, pos_b, y);
pos_f = lerp(pos_d, pos_b, 1-y);

int pnt_a = addpoint(0, pos_a);
int pnt_b = addpoint(0, pos_b);
int pnt_c = addpoint(0, pos_c);
int pnt_d = addpoint(0, pos_d);
int pnt_e = addpoint(0, pos_e);
int pnt_f = addpoint(0, pos_f);

addprim(0, "poly", pnts[0], pnt_a, pnt_e, pnt_d);
addprim(0, "poly", pnt_a, pnts[1], pnt_b, pnt_e);
addprim(0, "poly", pnt_b, pnts[2], pnt_c, pnt_f);
addprim(0, "poly", pnt_d, pnt_f, pnt_c, pnts[3]);

removeprim(0, @primnum, 0);
```

### `/ProcessPlanes/SubdivideLots1/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/ProcessPlanes/SubdivideLots1/attribwrangle3` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/ProcessPlanes/SubdivideLots1/BETTER_ATTR_TRANSFER` · `snippet` (attribwrangle)
```c
int posprim;
vector param_uv;
float maxdist = 10;
float dist = xyzdist(1, @P, posprim, param_uv, maxdist);

// xyzdist leaves posprim < 0 when nothing lies within maxdist. Reading
// primuv() on an invalid prim returns garbage, so only write on a real hit
// and leave Cd untouched otherwise.
if (posprim >= 0) {
    v@Cd = primuv(1, "Cd", posprim, param_uv);
}
```

### `/CreatePattern_002_Copy/ManhattenDistance3/Manhattan_Dist` · `snippet` (attribwrangle)
```c
// Nearest seed under a selectable distance metric.
// L1 gives rectilinear cells (city grid); L2 gives organic ones. Anisotropy
// and frame rotation apply to every metric -- anisotropy is what gives real
// Manhattan its long east-west / short north-south blocks, and rotation
// skews a district off true north (Manhattan's actual ~29 degrees).
// Brute force is deliberate: no KD-tree acceleration exists for L1/Linf.

int   metric = chi("metric");
float pexp   = max(chf("minkowski_p"), 0.01);
float ax     = chf("aniso_x");
float az     = chf("aniso_z");
float rot    = radians(chf("frame_rotate"));
float br     = chf("blend_radius");
float cs = cos(rot), sn = sin(rot);

float mindist = 1e18;
int   index   = -1;

for (int i = 0; i < npoints(1); i++) {
    vector pos = point(1, "P", i);
    float dx = pos.x - @P.x;
    float dz = pos.z - @P.z;

    float rx = abs(dx*cs - dz*sn) * ax;
    float rz = abs(dx*sn + dz*cs) * az;

    float dist;
    if      (metric == 0) dist = rx + rz;
    else if (metric == 1) dist = max(rx, rz);
    else if (metric == 2) dist = sqrt(rx*rx + rz*rz);
    else if (metric == 3) dist = pow(pow(rx, pexp) + pow(rz, pexp), 1.0/pexp);
    else {
        float l1 = rx + rz;
        float l2 = sqrt(rx*rx + rz*rz);
        float t  = (br > 0) ? clamp(length(set(@P.x, 0, @P.z)) / br, 0, 1) : 0;
        dist = lerp(l1, l2, t);
    }

    if (dist < mindist) { mindist = dist; index = i; }
}

i@val  = index;
f@dist = mindist;
```

### `/CreatePattern_002_Copy/ManhattenDistance3/Point_rand_Cd_on_val` · `snippet` (attribwrangle)
```c
// rand() returns a float, so "@Cd = rand(@val)" broadcast to grey.
// Offset the seed per channel for actual colour separation.
@Cd = set(rand(@val + 0.137), rand(@val + 7.31), rand(@val + 19.73));
```

### `/CreatePattern_002_Copy/ManhattenDistance3/create_egdes` · `snippet` (attribwrangle)
```c
int vts[] = primvertices(0, @primnum);
i[]@vts = vts;

int vt0 = vts[0];
int pt0 = vertexpoint(0, vt0);
int val0 = point(0, "val", pt0);

int offset = -1;
int vals[] = array();
for(int i=0; i<len(vts); i++){
    int vt = vts[i];
    int pt = vertexpoint(0, vt);
    int val = point(0, "val", pt);
    
    int vt2 = vts[(i+1) % len(vts)];
    int pt2 = vertexpoint(0, vt2);
    int val2 = point(0, "val", pt2);
    
    if(offset == -1 && val != val2){
        offset = i;
    }
    
    append(vals, val);
}



vals = sort(vals);
int nvals[] = array(vals[0]);
for(int i=0; i < len(vals)-1; i++){
    int val1 = vals[i];
    int val2 = vals[i+1];
    
    if(val1 != val2){
        append(nvals, val2);
    }
}

i[]@nvals = nvals;

// The rebuild below branches only on len(nvals)==1 vs everything else and
// uses a single `offset` (first val change), which assumes a clean 2-cell
// split. Count prims that straddle 3+ cells so the assumption is visible
// rather than silent -- read detail attrib "multicell_prims".
if (len(nvals) > 2) {
    setdetailattrib(0, "multicell_prims", 1, "add");
}
int poly = -1;

if(len(nvals) == 1){
    setprimattrib(0, "val", @primnum, nvals[0]);
    //removeprim(0, @primnum, 1);   
}else{
    removeprim(0, @primnum, 1);   
    int vtcount = 0;
    for(int i=offset; i<=len(vts) + offset; i++){
        int vt1 = vts[i % len(vts)];
        int vt2 = vts[(i+1) % len(vts)];
        
        int pt1 = vertexpoint(0, vt1);
        int pt2 = vertexpoint(0, vt2);
        
        vector pos1 = point(0, "P", pt1);
        vector pos2 = point(0, "P", pt2);
        
        vector cd1 = point(0, "Cd", pt1);
        vector cd2 = point(0, "Cd", pt2);
        
        int val1 = point(0, "val", pt1);
        int val2 = point(0, "val", pt2);
        
        if(val1 != val2){
        
           int mpt = addpoint(0, (pos1 + pos2) * 0.5);
           
           if(poly < 0){
             poly = addprim(0, "poly");
             addvertex(0, poly, mpt);
             setprimattrib(0, "val", poly, val2);
             vtcount = 1;
           }else{
             addvertex(0, poly, mpt);
             vtcount ++;
             
             if(len(nvals) >= 3 && vtcount == 3){
                setprimgroup(0, "triangle", poly, 1);
             }
             
             poly = addprim(0, "poly");
             setprimattrib(0, "val", poly, val2);
             addvertex(0, poly, mpt);
             vtcount = 1;
           }
        }
        
        if(poly >= 0){
            addvertex(0, poly, pt2);
            vtcount++;
        }
    }
}
```

### `/CreatePattern_002_Copy/ManhattenDistance3/fill_triangle` · `snippet` (attribwrangle)
```c
vector cen = getbbox_center(0, itoa(@primnum));

int pts[] = primpoints(0, @primnum);

int newtri = addprim(0, "poly");
for(int i=0; i<len(pts); i++){
    int pt = pts[i];
    vector pos = point(0, "P", pt);
    matrix mat = ident();
    rotate(mat, $PI, set(0, 1, 0));
    
    pos -= cen;
    pos *= mat;
    pos += cen;
    
    int npt = addpoint(0, pos);
    addvertex(0, newtri, npt);
}
setprimattrib(0, "val", newtri, i@val);
```

### `/CreatePattern_002_Copy/ManhattenDistance3/Prim_rand_Cd_on_val` · `snippet` (attribwrangle)
```c
// rand() returns a float, so "@Cd = rand(@val)" broadcast to grey.
// Offset the seed per channel for actual colour separation.
@Cd = set(rand(@val + 0.137), rand(@val + 7.31), rand(@val + 19.73));
```

### `/CreatePattern_002_Copy/ManhattenDistance3/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
// Was: loop this prim's points and set colorid/bld_id on each, once per
// point -- O(k^2) writes per prim. Running over points, writing directly
// gives the identical result in O(1).
i@id     = id;
i@colorid = id;
i@bld_id  = id;
```

### `/CreatePattern_002_Copy/ManhattenDistance3/attribwrangle13` · `snippet` (attribwrangle)
```c
// rand(@colorid * seed) collapses to rand(0) for every point when the
// seed is 0. Offsetting instead of multiplying keeps it well behaved.
float r = rand(@colorid + chi("seed_GF_signGraphic") * 0.6180339887);
v@Cd = vector(chramp('GF_signGraphic', r));
```

### `/CreatePattern_002_Copy/ManhattenDistance3/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
// Was: loop this prim's points and set colorid/bld_id on each, once per
// point -- O(k^2) writes per prim. Running over points, writing directly
// gives the identical result in O(1).
i@id     = id;
i@colorid = id;
i@bld_id  = id;
```
