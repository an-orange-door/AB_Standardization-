# SimplePipe 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Parts/AB.SimplePipe.2.0.hda`
- extracted: `C:/abtmp/mx/SimplePipe_2.0/AB_8_8Sop_1SimplePipe_8_82.0`
- operator: `AB::SimplePipe::2.0` label "AB Simple Pipe"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 47
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `main_shape` "Main Shape" ordinal · default `0` · menu: 0 `0` Round, 1 `1` Square
- `pipe_rad` "Pipe Radius" float · default `0.1` · range `0.0001 1`
- `leng_1` "Length 1" float · default `1` · range `0.001! 10`
- `leng_2` "Length 2" float · default `1` · range `0.001! 10`
- `leng_3` "Length 3" float · default `1` · range `0.0001! 10`
- `sepparm` "Separator" separator · default `` · range `0 1`
- `elb_rad_1` "Elbow radius 1" float · default `1` · range `0.001! 2`
- `elb_rad_2` "Elbow radius 2" float · default `1` · range `0.0001! 2`
- `sepparm2` "Separator" separator · default `` · range `0 1`
- `add_flange` "Add Flange" toggle · default `1` · range `0 1`
- `flange_len` "Flange Length" float · default `1` · range `0.0001! 1`
- `flange_scale` "Flange Scale" float · default `2` · range `1 10`
- `flange_bev` "Flange Bevel" float · default `0.1` · range `0.001 1`

## Node type census

`xform` 11, `delete` 7, `circle` 4, `merge` 4, `line` 3, `texture` 3, `convert` 3, `carve` 2, `skin` 2, `switch` 2, `reverse` 2, `join` 1, `sweep` 1, `null` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (46 nodes, context Sop)


#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0 -1 · `dist` = ƒ`ch("../leng_1")` · `points` = 2 · `order` = 2

#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = ƒ`ch("../elb_rad_1")` ƒ`ch("../elb_rad_1")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 19 · `arc` = "openarc" · `angle` = 0 90

#### `/xform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMAX` 0 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/xform2` — `xform`
- inputs: 0 ← `xform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`centroid("../delete1", D_X)` ƒ`centroid("../delete1", D_Y)` ƒ`centroid("../delete1", D_Z)` · `r` = -90 0 -90 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/delete1` — `delete`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `pattern` = 1 · `range` = 0 ƒ`$N`

#### `/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 1 0 · `dist` = ƒ`ch("../leng_2")` · `points` = 2 · `order` = 2

#### `/xform3` — `xform`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`centroid("../delete3", D_X)` ƒ`centroid("../delete3", D_Y)` ƒ`centroid("../delete3", D_Z)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/delete2` — `delete`
- inputs: 0 ← `xform3`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `pattern` = 1 · `range` = 0 ƒ`$N`

#### `/delete3` — `delete`
- inputs: 0 ← `xform2`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `filter` = ƒ`'npoints("../xform2")-1'` · `pattern` = `npoints("../xform2")-1` · `range` = 0 ƒ`$N`

#### `/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = ƒ`ch("../elb_rad_2")` ƒ`ch("../elb_rad_2")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = ƒ`ch("../circle1/divs")` · `arc` = "openarc" · `angle` = 0 90

#### `/xform4` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMAX` 0 0 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/xform5` — `xform`
- inputs: 0 ← `xform4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`centroid("../delete2", D_X)` ƒ`centroid("../delete2", D_Y)` ƒ`centroid("../delete2", D_Z)` · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0 1 · `dist` = ƒ`ch("../leng_3")` · `points` = 2 · `order` = 2

#### `/xform6` — `xform`
- inputs: 0 ← `line3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`centroid("../delete4", D_X)` ƒ`centroid("../delete4", D_Y)` ƒ`centroid("../delete4", D_Z)` · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/merge1` — `merge`
- inputs: 0 ← `line1`; 1 ← `xform2`; 2 ← `xform3`; 3 ← `xform5`; 4 ← `xform6`

#### `/delete4` — `delete`
- inputs: 0 ← `xform5`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `filter` = ƒ`'npoints("../xform2")-1'` · `pattern` = `npoints("../xform5")-1` · `range` = 0 ƒ`$N`

#### `/delete5` — `delete`
- inputs: 0 ← `xform6`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `entity` = "point" · `pattern` = 1 · `range` = 0 ƒ`$N`

#### `/join1` — `join`
- inputs: 0 ← `merge1`
- parms: `group` = "" · `blend` = "off" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "on" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = ƒ`ch("../pipe_rad")` ƒ`ch("../pipe_rad")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 30 · `arc` = "openarc" · `angle` = 0 360

#### `/circle4` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `rad` = ƒ`ch("../pipe_rad")` ƒ`ch("../pipe_rad")` · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 4 · `arc` = "openarc" · `angle` = 0 360

#### `/transform1` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 45 · `s` = 1 1 1 · `scale` = 1

#### `/switch2` — `switch`
- inputs: 0 ← `circle3`; 1 ← `transform1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../main_shape")`

#### `/sweep1` — `sweep`
- inputs: 0 ← `switch2`; 1 ← `join1`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "on" · `noflip` = "on" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "off" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "uv Cd Alpha v" · `skin` = "on" · `fast` = "off" · `polyout` = "off"

#### `/uvtexture1` — `texture`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/reverse2` — `reverse`
- inputs: 0 ← `uvtexture1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/convert1` — `convert`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/carve1` — `carve`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 0 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve2` — `carve`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 1 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/delete6` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `pattern` = 1 · `range` = 0 ƒ`$N`

#### `/delete7` — `delete`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `pattern` = 1 · `range` = 0 ƒ`$N`

#### `/xform8` — `xform`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../flange_bev")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../flange_scale")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/xform9` — `xform`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../flange_len")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../xform8/scale")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/merge2` — `merge`
- inputs: 0 ← `delete6`; 1 ← `xform8`; 2 ← `xform9`

#### `/skin1` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/xform10` — `xform`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../xform8/tz")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../xform8/scale")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/xform11` — `xform`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../flange_len")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../xform8/scale")` · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/merge3` — `merge`
- inputs: 0 ← `delete7`; 1 ← `xform10`; 2 ← `xform11`

#### `/skin2` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/uvtexture2` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/convert2` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/uvtexture3` — `texture`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/convert3` — `convert`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/reverse1` — `reverse`
- inputs: 0 ← `convert3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/merge4` — `merge`
- inputs: 0 ← `convert1`; 1 ← `convert2`; 2 ← `reverse1`

#### `/switch1` — `switch`
- inputs: 0 ← `convert1`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../add_flange")`

#### `/SIMPLE_PIPE_OUT` — `null` [display, render]
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
