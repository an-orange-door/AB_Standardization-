# SubdivideLots 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityGen/AB.SubdivideLots.2.0.hda`
- extracted: `C:/abtmp/mx/SubdivideLots_2.0/AB_8_8Sop_1SubdivideLots_8_82.0`
- operator: `AB::SubdivideLots::2.0` label "AB Subdivide Lots"
- inputlabel 1 2D Polygon
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `Version`, `OnCreated`, `ExtraFileOptions`, `lotsubdivision.mp4`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 87
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MethodChoice` "Method" ordinal · default `0` · menu: 0 `0` Method 01, 1 `1` Method 02
- **[group] Method 01** (`folder0`)
  - **[groupsimple] Base Settings** (`folder1`)
    - `alignment` "Alignment" ordinal · default `0` · menu: 0 `0` Longest Edge, 1 `1` Bounding Box XZ · help: Method of orientating the cuts. Bounding box is for worldspace cutting, longest edge is relative to the shape. 
    - `min_lot_size` "Minimum Lot Size" float · default `5` · range `0 1` · help: Primitives smaller than this size will no longer be considered for cutting
    - `iterations` "Iterations" integer · default `10` · range `1! 10` · help: Number of Subdivisions of cutting. 1 will give you 2 primitives, 2 will give you 4, etc etc 
    - `shape_seed` "Random Seed" float · default `0` · range `0 10` · help: Randomization control
  - **[groupsimple] Shape Settings** (`folder2`)
    - `irregularity` "Irregularity" float · default `0.3` · range `0 1` · help: Smaller values mean the cuts will be halfway along a primitive, higher values will yield primitives of different sizes. 
    - `vertical_bias` "Vertical Bias" float · default `0` · range `-10 10` · help: Negative numbers will generate horizontal slivers, Positive numbers will generate vertical slivers
    - `vertical_packing` "Vertical Packing" float · default `0` · range `1! 10` · help: Strength on a Gradient that clumps lots together towards the top (or bottom)
    - `cluster_lots` "Cluster Lots" toggle · default `0` · joinnext · help: Enables joining of lots into clusters
    - `number_of_clusters` "Number of Clusters" integer · default `50` · range `1! 200` · joinnext · disablewhen `{ cluster_lots == 0 }` · help: Final Number of Lots after merging them into clusters
    - `seed` "Random Seed" float · default `0` · range `0 10` · disablewhen `{ cluster_lots == 0 }` · help: Randomization control
- **[group] Method 02** (`folder0_1`)
  - `iterations2` "Iterations" integer · default `3` · range `0 10`
  - `iterations3` "Iterations" integer · default `1` · range `0 10`
  - `Ramp_Color` "Ramp Color" ramp_rgb · default `5` · range `1! 10`
- `AreaDelete` "Small Area Size" float · default `100` · range `1! 1000`

## HDA Python sections

### OnCreated
```python
# track creation usage. For more info, including how to disable this please see
# https://www.sidefx.com/legal/houdini-anonymous-usage-statistics/

try:
    import labutils 
    labutils.send_on_create_analytics(kwargs["node"])
except:
    pass
```

## Node type census

`block_begin` 13, `attribwrangle` 11, `block_end` 7, `switch` 6, `null` 5, `attribpromote` 4, `polyextrude::2.0` 3, `color` 3, `clip` 2, `facet` 2, `carve` 2, `measure` 2, `normal` 2, `xform` 2, `output` 2, `divide` 2, `ends` 1, `blast` 1, `add` 1, `subnet` 1, `boolean::2.0` 1, `polyfill` 1, `labs::delete_small_parts` 1, `reverse` 1, `delete` 1, `fuse` 1, `cluster` 1, `labs::color_gradient` 1, `labs::color_adjustment` 1, `compile_end` 1, `compile_begin` 1, `measure::2.0` 1, `attribdelete` 1, `groupexpression` 1

## Nested HDA types used

- `labs::color_gradient` ×1
- `labs::color_adjustment` ×1
- `labs::delete_small_parts` ×1

## Networks

### Network `/ (asset root)` (69 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`

#### `/IN` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/null1` — `null`
- inputs: 0 ← `IN`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=646)]: `method` = "feedback" · `blockpath` = ../foreach_end2

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/IN_PIECE` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/remove_inline` — `facet`
- inputs: 0 ← `IN_PIECE`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/unroll` — `ends`
- inputs: 0 ← `remove_inline`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/edge_to_primitives` — `carve`
- inputs: 0 ← `unroll`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/perimeter_measure` — `measure`
- inputs: 0 ← `edge_to_primitives`
- parms [defaults: consensus(n=4)]: `group` = "" · `type` = "perimeter" · `override` = "off" · `attribname` = area · `curvetype` = "all" · `curve` = 0 1000 · `t` = 0 0 0

#### `/get_max_perimeter` — `attribpromote`
- inputs: 0 ← `perimeter_measure`
- parms [defaults: consensus(n=179)]: `inname` = perimeter · `inclass` = "primitive" · `outclass` = "detail" · `method` = "max" · `useoutname` = "on" · `outname` = max_perimeter · `deletein` = "off"

#### `/remove_non_max_perimeter` — `blast`
- inputs: 0 ← `get_max_perimeter`
- parms [defaults: consensus(n=1024)]: `group` = "@perimeter==`detail(0, "max_perimeter", 0)`" · `negate` = "on" · `removegrp` = "off"

#### `/aim_normal_to_other_point` — `attribwrangle`
- inputs: 0 ← `remove_non_max_perimeter`
- parms: `snippet` = "v@N = point(0, "P", 1) - point(0, "P", 0);" · `bindings` = 0 · `groupbindings` = 0

#### `/clip1` — `clip`
- inputs: 0 ← `IN_PIECE`
- parms [defaults: consensus(n=6)]: `group` = "" · `clipop` = "both" · `origin` = ƒ`point("../CUT_POINT", 0, "P", 0)` ƒ`point("../CUT_POINT", 0, "P", 1)` ƒ`point("../CUT_POINT", 0, "P", 2)` · `dist` = 0 · `dir` = ƒ`point("../CUT_POINT", 0, "N", 0)` ƒ`point("../CUT_POINT", 0, "N", 1)` ƒ`point("../CUT_POINT", 0, "N", 2)` · `newg` = "off" · `above` = above_plane · `below` = below_plane · `clippts` = "on"

#### `/extra_middle_point` — `carve`
- inputs: 0 ← `aim_normal_to_other_point`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`.5 + fit01(rand(ch("../shape_seed") + detail("../outer_meta","iteration", 0) + detail("../inner_meta","iteration", 0)), -ch("../irregularity"), ch("../irregularity"))` · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off" · `extractop` = "xpoint"

#### `/switch1` — `switch`
- inputs: 0 ← `clip1`; 1 ← `IN_PIECE`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`prim("../measure2", 0, "area", 0)<ch("../min_lot_size") * max(1, detail("../promote_cd_to_detail","Cd", 0))` · `pow` = ƒ`max(1, detail("../promote_cd_to_detail","Cd", 0))`
- spare parms: `input`, `mult`, `pow`

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=527)]: `itermethod` = "count" · `method` = "feedback" · `iterations` = ƒ`ch("../iterations")` · `class` = "point" · `useattrib` = "on" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/inner_meta` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/outer_meta` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/measure2` — `measure`
- inputs: 0 ← `IN_PIECE`
- parms [defaults: consensus(n=4)]: `group` = "" · `type` = "area" · `override` = "off" · `attribname` = area · `curvetype` = "all" · `curve` = 0 1000 · `t` = 0 0 0

#### `/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 1 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`centroid("../IN_PIECE/",0) + fit01(rand(detail("../outer_meta","iteration", 0) + ch("../seed") + detail("../inner_meta","iteration", 0)), -fit01(ch("../irregularity"), 0, bbox("../IN_PIECE", D_XSIZE)/2) , fit01(ch("../irregularity"), 0, bbox("../IN_PIECE", D_XSIZE)/2))` ƒ`centroid("../IN_PIECE/",1)` ƒ`centroid("../IN_PIECE/",2) + fit01(rand(detail("../outer_meta","iteration", 0) + ch("../seed")+ detail("../inner_meta","iteration", 0)), -fit01(ch("../irregularity"), 0, bbox("../IN_PIECE", D_ZSIZE)/2) , fit01(ch("../irregularity"), 0, bbox("../IN_PIECE", D_ZSIZE)/2))`

#### `/pointwrangle1` — `attribwrangle`
- inputs: 0 ← `add1`
- parms: `snippet` = "v@N = {1,0,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/pointwrangle4` — `attribwrangle`
- inputs: 0 ← `add1`
- parms: `snippet` = "v@N = {0,0,1};" · `bindings` = 0 · `groupbindings` = 0

#### `/switch2` — `switch`
- inputs: 0 ← `pointwrangle1`; 1 ← `pointwrangle4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`bbox("../IN_PIECE/", D_XSIZE)*max(-ch("../vertical_bias"),1) < bbox("../IN_PIECE/", D_ZSIZE)*max(ch("../vertical_bias"),1)` · `parm` = ƒ`min(ch("../vertical_bias"),1)`
- spare parms: `input`, `parm`

#### `/switch3` — `switch`
- inputs: 0 ← `extra_middle_point`; 1 ← `switch2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../alignment")`

#### `/CUT_POINT` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/cluster_points` — `cluster`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=2)]: `num_clusters` = ƒ`ch("../number_of_clusters")` · `cluster_attrib` = cluster · `output_center` = "off" · `num_controls` = 1 · `sepparm` =  · `iterations` = 50 · `random_seed` = ƒ`ch("../seed")` · `threshold_attrib` = "" · `threshold_weight` = 10 · `initial_threshold` = 0 · `final_threshold` = 0.37 · `use_linf` = "off" · `kmeanpp` = "on" · `control_attrib1` = P · `control_weight1` = 1

#### `/promote_to_primitive` — `attribpromote`
- inputs: 0 ← `cluster_points`
- parms [defaults: consensus(n=179)]: `inname` = cluster · `inclass` = "point" · `outclass` = "primitive" · `method` = "mode"

#### `/foreach_begin3` — `block_begin`
- inputs: 0 ← `promote_to_primitive`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES` — `subnet`
- inputs: 0 ← `foreach_begin3`

#### `/set_cluster_attribute` — `attribwrangle`
- inputs: 0 ← `foreach_end2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end3` — `block_end`
- inputs: 0 ← `BRUTE_FORCE_REMOVE_SHARED_EDGES`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = cluster · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3 · `singlepass` = 5

#### `/on_cluster_lots` — `switch`
- inputs: 0 ← `set_cluster_attribute`; 1 ← `foreach_end3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../cluster_lots")`

#### `/add_random_color` — `attribwrangle`
- inputs: 0 ← `on_cluster_lots`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/color2` — `color`
- inputs: 0 ← `add_random_color`
- parms: `class` = 1 · `colortype` = 3 · `rampattribute` = rand_color · `ramp` = 6 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "constant" · `ramp2pos` = 0.12421874701976776 · `ramp2c` = 1 0 0 · `ramp2interp` = "constant" · `ramp3pos` = 0.33203125 · `ramp3c` = 0 1 0 · `ramp3interp` = "constant" · `ramp4pos` = 0.5562499761581421 · `ramp4c` = 0 0 1 · `ramp4interp` = "constant" · `ramp5pos` = 0.7281249761581421 · `ramp5c` = 1 1 0 · `ramp5interp` = "constant" · `ramp6pos` = 0.8687499761581421 · `ramp6c` = 0 1 1 · `ramp6interp` = "constant"

#### `/compile_begin1` — `compile_begin`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=3)]: `blockpath` = ../compile_end1 · `name` = "" · `optional` = "off" · `createbeginblock` = 0

#### `/foreach_begin5` — `block_begin`
- inputs: 0 ← `compile_begin1`
- parms [defaults: consensus(n=646)]: `method` = "feedback" · `blockpath` = ../foreach_end5

#### `/primitivewrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_begin5`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `time` = 0.463 · `seed` = 0.355
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `time`, `seed`

#### `/foreach_end5` — `block_end`
- inputs: 0 ← `primitivewrangle1`
- parms [defaults: consensus(n=527)]: `itermethod` = "count" · `method` = "feedback" · `iterations` = ƒ`ch("../iterations2")` · `class` = "point" · `useattrib` = "on" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/foreach_begin6` — `block_begin`
- inputs: 0 ← `foreach_end5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/foreach_begin7` — `block_begin`
- inputs: 0 ← `foreach_begin6`
- parms [defaults: consensus(n=646)]: `method` = "feedback" · `blockpath` = ../foreach_end7

#### `/primitivewrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_begin7`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `time` = 0.463 · `seed` = 0.488
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `time`, `seed`

#### `/foreach_end7` — `block_end`
- inputs: 0 ← `primitivewrangle2`
- parms [defaults: consensus(n=527)]: `itermethod` = "count" · `method` = "feedback" · `iterations` = ƒ`ch("../iterations3")` · `class` = "point" · `useattrib` = "on" · `attrib` = "" · `blockpath` = ../foreach_begin7 · `templatepath` = ../foreach_begin7

#### `/foreach_end6` — `block_end`
- inputs: 0 ← `foreach_end7`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/foreach_begin4` — `block_begin`
- inputs: 0 ← `foreach_end6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/foreach_begin4_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end4

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_begin4`; 1 ← `foreach_begin4_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end4` — `block_end`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/compile_end1` — `compile_end`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=3)]: `docompile` = "on" · `unload` = "always" · `primarypath` = "" · `forcerecompile` = 0 · `delayillegal` = "off" · `fallback` = "off"

#### `/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `compile_end1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RampColor` = 4 · `Ramp_Color` = ƒ`ch("../Ramp_Color")` · `Ramp_Color1pos` = ƒ`ch("../Ramp_Color1pos")` · `Ramp_Color1c` = ƒ`ch("../Ramp_Color1cr")` ƒ`ch("../Ramp_Color1cg")` ƒ`ch("../Ramp_Color1cb")` · `Ramp_Color1interp` = ƒ`ch("../Ramp_Color1interp")` · `Ramp_Color2pos` = ƒ`ch("../Ramp_Color2pos")` · `Ramp_Color2c` = ƒ`ch("../Ramp_Color2cr")` ƒ`ch("../Ramp_Color2cg")` ƒ`ch("../Ramp_Color2cb")` · `Ramp_Color2interp` = ƒ`ch("../Ramp_Color2interp")` · `Ramp_Color3pos` = ƒ`ch("../Ramp_Color3pos")` · `Ramp_Color3c` = ƒ`ch("../Ramp_Color3cr")` ƒ`ch("../Ramp_Color3cg")` ƒ`ch("../Ramp_Color3cb")` · `Ramp_Color3interp` = ƒ`ch("../Ramp_Color3interp")` · `Ramp_Color4pos` = ƒ`ch("../Ramp_Color4pos")` · `Ramp_Color4c` = ƒ`ch("../Ramp_Color4cr")` ƒ`ch("../Ramp_Color4cg")` ƒ`ch("../Ramp_Color4cb")` · `Ramp_Color4interp` = ƒ`ch("../Ramp_Color4interp")` · `Ramp_Color5pos` = ƒ`ch("../Ramp_Color5pos")` · `Ramp_Color5c` = ƒ`ch("../Ramp_Color5cr")` ƒ`ch("../Ramp_Color5cg")` ƒ`ch("../Ramp_Color5cb")` · `Ramp_Color5interp` = ƒ`ch("../Ramp_Color5interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RampColor`, `Ramp_Color`

#### `/switch5` — `switch`
- inputs: 0 ← `color2`; 1 ← `attribwrangle3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MethodChoice")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch5`
- parms: `ptdel` = id

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "max"

#### `/measure1` — `measure::2.0`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/groupexpression1` — `groupexpression`
- inputs: 0 ← `measure1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = AreaGroup · `snippet1` = "@area < ch("../AreaDelete")" · `mergeop1` = "replace"

#### `/color3` — `color`
- inputs: 0 ← `groupexpression1`
- parms: `group` = AreaGroup · `class` = 1 · `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/output1` — `output` [display, render]
- inputs: 0 ← `color3`
- parms: `outputidx` = 0

#### `/divide1` — `divide`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 0.01 0.01 0.01 · `removesh` = "off"

#### `/sop_color_gradient1` — `labs::color_gradient`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=2)]: `group` = "" · `grouptype` = "guess" · `axis` = "2" · `fRotationAngle` = 0 · `custom_attribute` = "off" · `custom_attribute_name` = distrib · `ramp` = 2 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/sop_color_adjustment1` — `labs::color_adjustment`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `sop_color_gradient1`
- parms [defaults: consensus(n=2)]: `group` = "" · `grouptype` = "guess" · `custom_attribute` = "off" · `custom_attribute_name` = distrib · `invert` = "off" · `brightness` = 1 · `contrast` = 1 · `saturation` = 1 · `gamma` = ƒ`ch("../vertical_packing")` · `do_clamp` = "off" · `clamp` = 0 0

#### `/color1` — `color`
- inputs: 0 ← `measure2`
- parms: `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/BETTER_ATTR_TRANSFER` — `attribwrangle`
- inputs: 0 ← `measure2`; 1 ← `sop_color_adjustment1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/switch4` — `switch`
- inputs: 0 ← `color1`; 1 ← `BETTER_ATTR_TRANSFER`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vertical_packing") != 1`

#### `/promote_cd_to_detail` — `attribpromote`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "detail" · `method` = "mean"

#### `/DO_NOT_DELETE` — `null`
- inputs: 0 ← `promote_cd_to_detail`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/foreach_count1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end5

#### `/foreach_count2` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end7

#### `/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end6

#### `/transform1` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`ch("../AreaDelete")` 0 0

### Network `/BRUTE_FORCE_REMOVE_SHARED_EDGES` (17 nodes, context Sop)

- sticky note `__stickynote1`: type = postitnote
matchesdef = 0


#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/sop_delete_small_parts2` — `labs::delete_small_parts`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `(0)`
- parms: `fd_general` = 0 · `mode` = "perimeter" · `threshold` = 0.001 · `negate` = "off" · `fd_advanced` = 0

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/pointwrangle1` — `attribwrangle`
- inputs: 0 ← `sop_delete_small_parts2`
- parms: `snippet` = "v@N = {0,1,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/expand_for_boolean` — `polyextrude::2.0`
- inputs: 0 ← `pointwrangle1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `extrusionmode` = "pointnormal" · `ptnormalsrc` = "existing" · `dist` = 0 · `inset` = -0.0001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/add_thickness_for_boolean1` — `polyextrude::2.0`
- inputs: 0 ← `expand_for_boolean`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.1 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/move_back_down` — `xform`
- inputs: 0 ← `add_thickness_for_boolean1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../add_thickness_for_boolean1/translatey")/-2` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/harden_normals` — `normal`
- inputs: 0 ← `move_back_down`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "off"

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/unite` — `boolean::2.0`
- inputs: 0 ← `harden_normals`; 1 ← `harden_normals`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "off" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/clip_at_0` — `clip`
- inputs: 0 ← `unite`
- parms [defaults: consensus(n=6)]: `group` = "" · `clipop` = "above" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 0 1 0 · `newg` = "off" · `above` = above_plane · `below` = below_plane · `clippts` = "on"

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/cap_it` — `polyfill`
- inputs: 0 ← `clip_at_0`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/delete_no_cap` — `delete`
- inputs: 0 ← `cap_it`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `affectnumber` = "off" · `range` = 0 ƒ`$N` · `affectvolume` = "on" · `size` = ƒ`bbox(0, D_XSIZE)+0.01` 0.01 ƒ`bbox(0, D_ZSIZE)+0.01` · `t` = ƒ`centroid(0, 0)` ƒ`bbox(0, D_YMIN)` ƒ`centroid(0, 2)` · `dir` = 0 -1 0 · `angle` = 68.4

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/ensure_no_primitives_exist` — `divide`
- inputs: 0 ← `delete_no_cap`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "on"

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/cleanup_fuse` — `fuse`
- inputs: 0 ← `ensure_no_primitives_exist`
- parms [defaults: consensus(n=215)]: `updatenml` = "off"

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/remove_inline` — `facet`
- inputs: 0 ← `cleanup_fuse`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on"

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/reverse_prim` — `reverse`
- inputs: 0 ← `remove_inline`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/contract_back_to_original` — `polyextrude::2.0`
- inputs: 0 ← `reverse_prim`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`-ch("../expand_for_boolean/inset")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/restore_normals` — `normal`
- inputs: 0 ← `contract_back_to_original`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/BRUTE_FORCE_REMOVE_SHARED_EDGES/output1` — `output` [display, render]
- inputs: 0 ← `restore_normals`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/set_cluster_attribute` · `snippet` (attribwrangle)
```c
@cluster = @primnum;
```

### `/add_random_color` · `snippet` (attribwrangle)
```c
f@rand_color = rand(@primnum);
```

### `/primitivewrangle1` · `snippet` (attribwrangle)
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

### `/primitivewrangle2` · `snippet` (attribwrangle)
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

### `/attribwrangle2` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle3` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/BETTER_ATTR_TRANSFER` · `snippet` (attribwrangle)
```c
int posprim;
vector param_uv;
float maxdist = 10;
float dist = xyzdist(1,@P,posprim,param_uv,maxdist);
vector cd = primuv(1,"Cd",posprim,param_uv);
v@Cd = cd;
```
