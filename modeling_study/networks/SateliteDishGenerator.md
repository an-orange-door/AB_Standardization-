# SateliteDishGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.SateliteDishGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/SateliteDishGenerator_1.0/AB_8_8Sop_1SateliteDishGenerator_8_83.0`
- operator: `AB::SateliteDishGenerator::3.0` label "AB Satelite Dish "
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 65
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `PropTypeToolMode` "Prop Type" integer · default `0` · range `0! 10` · hidewhen `{ ToolModeOn != 1 }`
- `ToolModeOn` "Tool Mode On" toggle · default `0`
- `uv_layout_on` "UV Layout" toggle · default `0`
- `light_map_uvs` "Light Maps On" toggle · default `0`
- `vis_uvs` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`

## Node type census

`xform` 12, `merge` 8, `carve` 6, `reverse` 6, `skin` 6, `convert` 3, `ends` 3, `null` 3, `output` 2, `switch` 2, `resample` 2, `uvquickshade` 1, `attribdelete` 1, `subnet` 1, `line` 1, `knife` 1, `revolve::2.0` 1, `fuse::2.0` 1, `groupcreate` 1, `box` 1, `bound` 1, `grid` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (7 nodes, context Sop)


#### `/CreateSateliteDish` — `subnet`

#### `/null1` — `null`
- inputs: 0 ← `CreateSateliteDish`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `null1`
- parms: `g0` = 0

#### `/vis_uv` — `switch`
- inputs: 0 ← `null1`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vis_uvs")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `vis_uv`
- parms: `vtxdel` = Cd

#### `/switch3` — `switch` [display, render]
- inputs: 0 ← `attribdelete1`; 1 ← `vis_uv`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../use_color")`

#### `/output0` — `output`
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

### Network `/CreateSateliteDish` (57 nodes, context Sop)

- dots: __dot1 ← carve4 0 1; __dot2 ← revolve1 0 1; __dot3 ← ends1 0 1; __dot4 ← ends2 0 1; __dot5 ← reverse5 0 1

#### `/CreateSateliteDish/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `origin` = 0 ƒ`-ch("dist")*0.5` 0 · `dir` = 0 1 0 · `dist` = 1 · `points` = 3 · `order` = 4

#### `/CreateSateliteDish/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `group` = "0 2" · `grouptype` = "points" · `t` = 0 0 0.40000000000000002 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSateliteDish/convert1` — `convert`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 3

#### `/CreateSateliteDish/resample1` — `resample`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.01 · `dosegs` = "off" · `segs` = 10

#### `/CreateSateliteDish/knife1` — `knife`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/CreateSateliteDish/resample2` — `resample`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.050000000000000003 · `dosegs` = "off" · `segs` = 10

#### `/CreateSateliteDish/convert2` — `convert`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateSateliteDish/transform2` — `xform`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSateliteDish/revolve1` — `revolve::2.0`
- inputs: 0 ← `transform2`
- parms: `sepparm3` =  · `dir` = 0 0 1 · `divs` = 60 · `sepparm` =  · `sepparm2` =  · `uv_folder` = 1

#### `/CreateSateliteDish/transform3` — `xform`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.02 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSateliteDish/carve1` — `carve`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateSateliteDish/carve2` — `carve`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateSateliteDish/merge1` — `merge`
- inputs: 0 ← `carve1`; 1 ← `carve2`

#### `/CreateSateliteDish/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateSateliteDish/reverse1` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateSateliteDish/carve6` — `carve`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.20000000000000001 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateSateliteDish/reverse2` — `reverse`
- inputs: 0 ← `carve6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateSateliteDish/carve7` — `carve`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = ƒ`ch("../carve6/domainv1")` · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateSateliteDish/ends2` — `ends`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/CreateSateliteDish/transform5` — `xform`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.040000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateSateliteDish/transform6` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.01 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.90000000000000002 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateSateliteDish/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.64200000000000002 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateSateliteDish/merge5` — `merge`
- inputs: 0 ← `transform5`; 1 ← `transform6`; 2 ← `transform7`

#### `/CreateSateliteDish/skin4` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateSateliteDish/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.5 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateSateliteDish/merge6` — `merge`
- inputs: 0 ← `transform7`; 1 ← `transform8`

#### `/CreateSateliteDish/skin5` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateSateliteDish/NeckOut` — `null`
- inputs: 0 ← `skin5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSateliteDish/merge7` — `merge`
- inputs: 0 ← `skin4`; 1 ← `NeckOut`

#### `/CreateSateliteDish/merge4` — `merge`
- inputs: 0 ← `transform5`; 1 ← `(__dot4)`

#### `/CreateSateliteDish/skin3` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateSateliteDish/reverse4` — `reverse`
- inputs: 0 ← `skin3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateSateliteDish/carve5` — `carve`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = ƒ`ch("../carve4/domainv1")` · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateSateliteDish/ends1` — `ends`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/CreateSateliteDish/transform4` — `xform`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.040000000000000001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateSateliteDish/merge3` — `merge`
- inputs: 0 ← `(__dot3)`; 1 ← `transform4`

#### `/CreateSateliteDish/skin2` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateSateliteDish/reverse3` — `reverse`
- inputs: 0 ← `skin2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateSateliteDish/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `type` = "nurbs" · `orient` = "xy" · `size` = ƒ`bbox("../EndOut", D_XSIZE)*.8` ƒ`ch("sizex")*0.5` · `t` = 0 0 ƒ`centroid("../EndOut", D_Z)` · `r` = 0 180 0 · `rows` = 2 · `cols` = 2 · `orderu` = 2 · `orderv` = 2

#### `/CreateSateliteDish/transform12` — `xform`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.78787754103541374 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateSateliteDish/merge8` — `merge`
- inputs: 0 ← `grid1`; 1 ← `transform12`

#### `/CreateSateliteDish/skin6` — `skin`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateSateliteDish/reverse6` — `reverse`
- inputs: 0 ← `skin6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateSateliteDish/merge2` — `merge`
- inputs: 0 ← `merge7`; 1 ← `reverse4`; 2 ← `reverse2`; 3 ← `reverse1`; 4 ← `(__dot1)`; 5 ← `reverse3`; 6 ← `(__dot5)`; 7 ← `reverse6`

#### `/CreateSateliteDish/convert3` — `convert`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateSateliteDish/carve4` — `carve`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.113 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateSateliteDish/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateSateliteDish/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateSateliteDish/transform10` — `xform`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 0 ƒ`centroid("../NeckOut", D_Z)`

#### `/CreateSateliteDish/output0` — `output` [display, render]
- inputs: 0 ← `transform10`
- parms: `outputidx` = 0

#### `/CreateSateliteDish/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.20000000000000001 1 0.29999999999999999 · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateSateliteDish/transform9` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN+bbox("../NeckOut", D_XMAX)` 0 ƒ`centroid("../NeckOut", D_Z)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMIN` 0 0

#### `/CreateSateliteDish/bound1` — `bound`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/CreateSateliteDish/ends3` — `ends`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/CreateSateliteDish/EndOut` — `null`
- inputs: 0 ← `ends3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSateliteDish/reverse5` — `reverse`
- inputs: 0 ← `EndOut`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateSateliteDish/transform11` — `xform`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

## Code (wrangles, Python, multi-line strings) in full
