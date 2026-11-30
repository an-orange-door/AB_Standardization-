# CycGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.CycGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/CycGenerator_1.0/AB_8_8Sop_1CycGenerator_8_81.0`
- operator: `AB::CycGenerator::1.0` label "AB Cyc Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 22
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `cyc_type` "Cyc Type" ordinal · default `0` · range `0 1` · menu: 0 `0` Straight, 1 `1` Revolved
- `length` "Length" float · default `10` · range `0! 100`
- `height` "Height" float · default `4` · range `0! 100`
- `cove_radius` "Cove Radius" float · default `1` · range `0! 100`
- `cove_div` "Cove Divisions" integer · default `10` · range `1! 20`
- `extrude` "Depth" float · default `10` · range `0! 100` · disablewhen `{ cyc_type != 0 }` · hidewhen `{ cyc_type != 0 }`
- `sepparm` "Separator" separator · default `` · range `0 1` · hidewhen `{ cyc_type != 1 }`
- `revolve_options` "Revolve Options" label · default `` · range `0 1` · hidewhen `{ cyc_type != 1 }`
- `angle` "Start End Angles" angle · default `180` · range `0! 360` · disablewhen `{ cyc_type != 1 }` · hidewhen `{ cyc_type != 1 }`
- `divs` "Divisions" integer · default `10` · range `1! 100` · disablewhen `{ cyc_type != 1 }` · hidewhen `{ cyc_type != 1 }`
- `cap` "End Caps" toggle · default `off` · range `0 1` · disablewhen `{ cyc_type != 1 }` · hidewhen `{ cyc_type != 1 }`

## Node type census

`xform` 4, `null` 2, `convert` 2, `normal` 2, `revolve` 1, `texture` 1, `switch` 1, `uvtransform` 1, `reverse` 1, `add` 1, `polybevel::2.0` 1, `uvunwrap` 1, `uvlayout` 1, `groupcreate` 1, `polyextrude::2.0` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (21 nodes, context Sop)


#### `/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 3 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0 ƒ`ch("../length")` · `pt2` = 0 ƒ`ch("../height")` ƒ`ch("../length")`

#### `/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=259)]: `group` = 1 · `grouptype` = "points" · `offset` = ƒ`ch("../cove_radius")` · `filletshape` = "chamfer" · `divisions` = ƒ`ch("../cove_div")` · `allowvertexsplits` = "on"

#### `/CYC_CURVE_OUT` — `null`
- inputs: 0 ← `polybevel1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `CYC_CURVE_OUT`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = ƒ`ch("../extrude")` 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/xform3` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$ZMAX` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/transform1` — `xform`
- inputs: 0 ← `CYC_CURVE_OUT`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/revolve1` — `revolve`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=16)]: `group` = "" · `surftype` = "quads" · `origin` = 0 0 0 · `dir` = 0 1 0 · `polys` = "off" · `imperfect` = "on" · `type` = "openarc" · `angle` = 0 ƒ`ch("../angle")` · `divs` = ƒ`ch("../divs")` · `order` = 2 · `cap` = ƒ`ch("../cap")`

#### `/texture1` — `texture`
- inputs: 0 ← `xform3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/convert1` — `convert`
- inputs: 0 ← `texture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/uvtransform1` — `uvtransform`
- inputs: 0 ← `convert1`
- extra files (locked/stashed data?): uvtransform1.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$CEZ` · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/normal1` — `normal`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/xform_trans` — `xform`
- inputs: 0 ← `normal1`
- comment: Created from Gallery Entry: Center World YMIN
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `updatenmls` = "on"

#### `/transform2` — `xform`
- inputs: 0 ← `xform_trans`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/convert2` — `convert`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/uvlayout1` — `uvlayout`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=3)]: `group` = "" · `packing` = "oneframe" · `scale` = 1 · `padding` = 10 · `paddingboundary` = "off" · `correctareas` = "off" · `axisalignislands` = "on" · `optimizewastedspace` = "on"

#### `/normal2` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/switch1` — `switch`
- inputs: 0 ← `transform2`; 1 ← `normal2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../cyc_type")`

#### `/cyc` — `groupcreate`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CYC_OUT` — `null` [display, render]
- inputs: 0 ← `cyc`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/reverse2` — `reverse`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

## Code (wrangles, Python, multi-line strings) in full
