# MultiAxisPointScatter 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Scatters/AB.MultiAxisPointScatter.1.0.hda`
- extracted: `C:/abtmp/mx/MultiAxisPointScatter_1.0/AB_8_8Sop_1MultiAxisPointScatter_8_81.0`
- operator: `AB::MultiAxisPointScatter::1.0` label "AB Multi Axis Point Scatter"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 25
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `scale` "Scale" float · default `5.65` · range `0 10`
- `separate` "Separate" float · default `3.27` · range `0 10`
- `randomness` "Randomness" float · default `4.82` · range `0 10`
- `speed` "Speed" float · default `0.01` · range `0 10`
- `timeramp` "Time Ramp" ramp_flt · default `4` · range `1! 10`
- `scaletimeramp` "Scale Time Ramp" ramp_flt · default `8` · range `1! 10`
- `ratio` "ratio" float · default `0.281` · range `0 1`

## Node type census

`parameter` 8, `attribwrangle` 3, `pointsfromvolume` 2, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `aaflownoise` 1, `floattoint` 1, `twoway` 1, `removepoint` 1, `color` 1, `sphere` 1, `vdbfrompolygons` 1, `attribtransfer` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (10 nodes, context Sop)


#### `/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 1 1 1 · `orient` = "y" · `freq` = 2 · `rows` = 100 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/vdbfrompolygons1` — `vdbfrompolygons`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.050000000000000003 · `group` = "" · `builddistance` = "off" · `distancename` = surface · `buildfog` = "on" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "on" · `unsigneddist` = "off" · `numattrib` = 0

#### `/pointsfromvolume1` — `pointsfromvolume`
- inputs: 0 ← `vdbfrompolygons1`
- parms: `inittype` = "grid" · `particlesep` = 0.02

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `pointsfromvolume1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = 0.01 0.01 0.01 · `rough` = 1 · `maxoctave` = 13 · `flow` = 1 · `advect` = 1
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`, `maxoctave`, `flow`, `flowrate`, `advect`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/pointsfromvolume2` — `pointsfromvolume`
- inputs: 0 ← `vdbfrompolygons1`
- parms: `inittype` = "grid" · `particlesep` = 0.16

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `pointsfromvolume2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/attribtransfer1` — `attribtransfer`
- inputs: 0 ← `attribvop1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=7)]: `srcgroups` = "" · `srcgrouptype` = "point" · `dstgroups` = "" · `dstgrouptype` = "point" · `cardswitcher` = 0 0 · `detailattribs` = "off" · `detailattriblist` = "" · `primitiveattribs` = "on" · `primattriblist` = "" · `pointattribs` = "on" · `pointattriblist` = "Pcenter cluster" · `vertexattribs` = "off" · `vertexattriblist` = "" · `copyvariable` = "on" · `matchpattrib` = "off" · `kernel` = elendt · `kernelradius` = 10 · `maxsamplecount` = 1 · `threshold` = "on" · `thresholddist` = 10 · `blendwidth` = 0 · `uniformbias` = 0.5

#### `/color1` — `color`
- inputs: 0 ← `attribtransfer1`
- parms: `colortype` = 4 · `rampattribute` = cluster · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `color1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `scale` = ƒ`ch("../scale")` · `separate` = ƒ`ch("../separate")` · `randomness` = ƒ`ch("../randomness")` · `speed` = ƒ`ch("../speed")` · `timeramp` = ƒ`ch("../timeramp")` · `timeramp1pos` = ƒ`ch("../timeramp1pos")` · `timeramp1value` = ƒ`ch("../timeramp1value")` · `timeramp1interp` = ƒ`ch("../timeramp1interp")` · `scaletimeramp` = ƒ`ch("../scaletimeramp")` · `scaletimeramp1pos` = ƒ`ch("../scaletimeramp1pos")` · `scaletimeramp1value` = ƒ`ch("../scaletimeramp1value")` · `scaletimeramp1interp` = ƒ`ch("../scaletimeramp1interp")` · `timeramp2pos` = ƒ`ch("../timeramp2pos")` · `timeramp2value` = ƒ`ch("../timeramp2value")` · `timeramp2interp` = ƒ`ch("../timeramp2interp")` · `timeramp3pos` = ƒ`ch("../timeramp3pos")` · `timeramp3value` = ƒ`ch("../timeramp3value")` · `timeramp3interp` = ƒ`ch("../timeramp3interp")` · `timeramp4pos` = ƒ`ch("../timeramp4pos")` · `timeramp4value` = ƒ`ch("../timeramp4value")` · `timeramp4interp` = ƒ`ch("../timeramp4interp")` · `scaletimeramp2pos` = ƒ`ch("../scaletimeramp2pos")` · `scaletimeramp2value` = ƒ`ch("../scaletimeramp2value")` · `scaletimeramp2interp` = ƒ`ch("../scaletimeramp2interp")` · `scaletimeramp3pos` = ƒ`ch("../scaletimeramp3pos")` · `scaletimeramp3value` = ƒ`ch("../scaletimeramp3value")` · `scaletimeramp3interp` = ƒ`ch("../scaletimeramp3interp")` · `scaletimeramp4pos` = ƒ`ch("../scaletimeramp4pos")` · `scaletimeramp4value` = ƒ`ch("../scaletimeramp4value")` · `scaletimeramp4interp` = ƒ`ch("../scaletimeramp4interp")` · `scaletimeramp5pos` = ƒ`ch("../scaletimeramp5pos")` · `scaletimeramp5value` = ƒ`ch("../scaletimeramp5value")` · `scaletimeramp5interp` = ƒ`ch("../scaletimeramp5interp")` · `scaletimeramp6pos` = ƒ`ch("../scaletimeramp6pos")` · `scaletimeramp6value` = ƒ`ch("../scaletimeramp6value")` · `scaletimeramp6interp` = ƒ`ch("../scaletimeramp6interp")` · `scaletimeramp7pos` = ƒ`ch("../scaletimeramp7pos")` · `scaletimeramp7value` = ƒ`ch("../scaletimeramp7value")` · `scaletimeramp7interp` = ƒ`ch("../scaletimeramp7interp")` · `scaletimeramp8pos` = ƒ`ch("../scaletimeramp8pos")` · `scaletimeramp8value` = ƒ`ch("../scaletimeramp8value")` · `scaletimeramp8interp` = ƒ`ch("../scaletimeramp8interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `scale`, `separate`, `randomness`, `speed`, `timeramp`, `scaletimeramp`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

#### `/attribwrangle3` — `attribwrangle` [display, render]
- inputs: 0 ← `attribwrangle2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "on" · `vex_selectiongroup` = "" · `vex_precision` = auto · `ratio` = ƒ`ch("../ratio")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `ratio`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`

### Network `/attribvop1` (14 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`

#### `/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 10 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 1 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/flow` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flow · `parmlabel` = Flow · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/flowrate` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flowrate · `parmlabel` = "Flow Rate" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/advect` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = advect · `parmlabel` = Self-Advection · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop1/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `flow`; 7 ← `flowrate`; 8 ← `advect`
- parms [defaults: consensus(n=26)]: `signature` = vv · `freq_ff` = 1 · `freq` = 0.10000000000000001 ƒ`ch("freq1")` ƒ`ch("freq1")` · `freq_fp` = 1 1 1 1 · `amp` = 10 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/attribvop1/floattoint1` — `floattoint`
- inputs: 0 ← `aaflownoise1`
- parms [defaults: consensus(n=3)]: `fval` = 0

#### `/attribvop1/twoway1` — `twoway`
- inputs: 0 ← `floattoint1`; 1 ← `geometryvopglobal1` (out 12)
- parms [defaults: consensus(n=7)]: `signature` = i · `condtype` = 0 · `input2` = 0 · `input2_i` = 0 · `input2_s` = "" · `input2_u` = 0 0 · `input2_v` = 0 0 0 · `input2_p` = 0 0 0 · `input2_n` = 0 0 0 · `input2_c` = 1 1 1 · `input2_v4` = 0 0 0 0 · `input2_m2` = 1 0 0 1 · `input2_m3` = 1 0 0 0 1 0 0 0 1 · `input2_m` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `input2_uf` = 0 · `input2_uv` = 0 0 0 · `input2_up` = 0 0 0 · `input2_un` = 0 0 0 · `input2_uc` = 0 0 0 · `input2_um` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1

#### `/attribvop1/removepoint1` — `removepoint`
- inputs: 1 ← `twoway1`
- parms [defaults: consensus(n=1)]: `handle` = 0 · `ptnum` = -1

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
i@cluster = @ptnum;
v@Pcenter = @P;
```

### `/attribwrangle2` · `snippet` (attribwrangle)
```c
vector foo = @P - v@Pcenter;

float randoffs = random(i@cluster) * chf("randomness");
float time = @Time* chf("speed") + randoffs;
vector targetP = v@P + @Pcenter*ch('separate');

time = time % 1;

float targettime = chramp("timeramp", time);
v@P = lerp(v@P, targetP, targettime);

float scaletime = chramp("scaletimeramp", time);
v@P += foo*ch('scale')*scaletime;
```

### `/attribwrangle3` · `snippet` (attribwrangle)
```c
if (rand(@ptnum)< ch('ratio')){
   removepoint(0,@ptnum);
}
```
