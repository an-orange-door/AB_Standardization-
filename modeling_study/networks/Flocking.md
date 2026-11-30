# Flocking 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Scatters/AB.Flocking.1.0.hda`
- extracted: `C:/abtmp/mx/Flocking_1.0/AB_8_8Sop_1Flocking_8_81.0`
- operator: `AB::Flocking::1.0` label "AB Flocking"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 38
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `outputType` "Output Type" ordinal · default `0` · menu: 0 `0` Points, 1 `1` Boid
- `npts` "Number Of Points" integer · default `10000` · range `0! 10000`
- `sepparm` "Separator" separator · default ``
- `labelparm` "Cohesion" label · default ``
- `min_dist` "Min Dist" float · default `1` · range `0 1`
- `max_dist` "Max Dist" float · default `100` · range `0 1`
- `max_accel` "Max acceleration" float · default `2.5` · range `0 50`
- `sepparm2` "Separator" separator · default ``
- `labelparm2` "Alignment" label · default ``
- `align_weight` "Align Weight" float · default `0.5` · range `0 1`
- `max_neighbors` "Max Neighbors" integer · default `7` · range `0 10`
- `sepparm3` "Separator" separator · default ``
- `labelparm3` "Seperation" label · default ``
- `min_dist2` "Min Dist" float · default `0` · range `0 1`
- `max_dist2` "Max Dist" float · default `5` · range `0 1`
- `sepparm4` "Separator" separator · default ``
- `labelparm4` "Integration" label · default ``
- `min_speed_limit` "Min Speed Limit" float · default `4` · range `0 1`
- `max_speed_limit` "Max Speed Limit" float · default `12` · range `0 1`
- `min_accel_limit` "Min Accel Limit" float · default `0` · range `0 1`
- `max_accel_limit` "Max Accel Limit" float · default `50` · range `0 1`

## Node type census

`parameter` 6, `null` 5, `object_merge` 3, `attribwrangle` 2, `color` 2, `xform` 2, `attribvop` 2, `geometryvopglobal::2.0` 2, `geometryvopoutput` 2, `solver` 1, `subnet` 1, `tube` 1, `polyextrude::2.0` 1, `groupcreate` 1, `pointgenerate` 1, `copytopoints::2.0` 1, `switch` 1, `aanoise` 1, `add` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (17 nodes, context Sop)


#### `/pointgenerate1` — `pointgenerate`
- parms [defaults: consensus(n=3)]: `group` = "" · `keep` = "off" · `ptsperpt` = "off" · `npts` = ƒ`ch("../npts")` · `nptsperpt` = 10 · `doattrib` = "off" · `attrib` = "" · `seed` = 0 · `dogroup` = "off" · `ggroup` = generated · `dopointnum` = "off" · `spointnum` = pointnum · `dopointidx` = "off" · `spointidx` = pointidx · `docopyattribs` = "off" · `attribstocopy` = *

#### `/initial_state` — `attribwrangle`
- inputs: 0 ← `pointgenerate1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/attribvop1` — `attribvop` [display, render]
- inputs: 0 ← `initial_state`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `amp` = 15 · `rough` = 0
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`, `maxoctave`, `noisetype`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/boid_solver` — `solver`
- inputs: 0 ← `attribvop1`
- parms: `substep` = 2 · `cacheenabled` = "off"

#### `/create_boid` — `subnet`

#### `/attribvop2` — `attribvop`
- inputs: 0 ← `boid_solver`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/FLOCK_OUT` — `null`
- inputs: 0 ← `attribvop2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BOID_OUT` — `null`
- inputs: 0 ← `create_boid`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FLOCK_OUT

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BOID_OUT

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FLOCK_OUT

#### `/BOID_COPY` — `null`
- inputs: 0 ← `copytopoints1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/BOID_POINTS` — `null`
- inputs: 0 ← `object_merge3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch2` — `switch`
- inputs: 0 ← `BOID_POINTS`; 1 ← `BOID_COPY`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../outputType")`

#### `/output0` — `output`
- inputs: 0 ← `switch2`
- parms: `outputidx` = 0

#### `/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/attribvop1` (10 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/attribvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `aanoise1`

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/create_boid` (8 nodes, context Sop)


#### `/create_boid/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 0.10000000000000001 · `radscale` = 1 · `height` = 1 · `cols` = 48

#### `/create_boid/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=2149)]: `group` = 1 · `dist` = 0.74502754211425781 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/create_boid/transform1` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`1/max(max(bbox(opinputpath(".",0), D_XSIZE), bbox(opinputpath(".",0), D_YSIZE) ), bbox(opinputpath(".",0), D_ZSIZE))` · `updatenmls` = "on"

#### `/create_boid/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 0.29999999999999999

#### `/create_boid/color1` — `color`
- inputs: 0 ← `transform2`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_boid/group1` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = 0-48 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/create_boid/color2` — `color`
- inputs: 0 ← `group1`
- parms: `group` = group1 · `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_boid/attribwrangle2` — `attribwrangle` [display, render]
- inputs: 0 ← `color2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

### Network `/attribvop2` (2 nodes, context Vop)


#### `/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 4 ← `geometryvopglobal1` (out 1)

## Code (wrangles, Python, multi-line strings) in full

### `/initial_state` · `snippet` (attribwrangle)
```c
v@P = fit01(rand(@ptnum), {-4,-3,-3}, {3,3,3});
v@v = {-9,1,0};    // meters per second (or houdini units ps)
v@v += fit01(rand(@P), {-12,-12,-12}, {12,12,12});

v@accel = {0,0,0}; // meters per second (or houdini units ps)

f@mass = 1.0;      // not worrying about units here
i@id = @ptnum;     // ptnum can change, but id should be unique
v@N = normalize(@v);
v@up = {0,1,0};

// this intiger is used for giving each bird a random
// start frame in the flapping cycle during instancing
i@start_frame = (int)(fit01(rand(@ptnum), 0, 8) + 0.5);
```

### `/create_boid/attribwrangle2` · `snippet` (attribwrangle)
```c
v@orient = {0.0, 0.0, 1.0};
v@up = {0.0, 1.0, 0.0};
```
