# VisTools 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.VisTools.1.0.hda`
- extracted: `C:/abtmp/mx/VisTools_1.0/AB_8_8Sop_1VisTools_8_81.0`
- operator: `AB::VisTools::1.0` label "AB Vis Tools"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 17
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`color` 3, `polyextrude::2.0` 2, `groupcreate` 2, `xform` 2, `box` 1, `fuse` 1, `uvunwrap` 1, `normal` 1, `null` 1, `tube` 1, `switch` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (16 nodes, context Sop)


#### `/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2149)]: `group` = 4-5 · `dist` = 3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/color1` — `color`
- inputs: 0 ← `polyextrude1`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2149)]: `group` = 0-3 · `splittype` = "elements" · `dist` = ƒ`ch("../polyextrude1/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/group1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "10 12 14-17 22-25" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/group2` — `groupcreate`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "11 13 18-21 26-29" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/color2` — `color`
- inputs: 0 ← `group2`
- parms: `group` = group2 · `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = group1 · `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "on" · `t` = 0 0 0 · `rad` = 0 1 · `radscale` = 1 · `height` = 1 · `cols` = 12

#### `/switch1` — `switch`
- inputs: 0 ← `color3`; 1 ← `tube1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/transform1` — `xform`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`1/max(max(bbox(opinputpath(".",0), D_XSIZE), bbox(opinputpath(".",0), D_YSIZE) ), bbox(opinputpath(".",0), D_ZSIZE))` · `updatenmls` = "on"

#### `/fuse1` — `fuse`
- inputs: 0 ← `transform1`

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "off"

#### `/transform2` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 3.3999999999999999

#### `/GNOMON_OUT` — `null` [display, render]
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full
