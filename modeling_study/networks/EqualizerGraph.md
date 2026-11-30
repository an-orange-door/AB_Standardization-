# EqualizerGraph 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/MotionGraphics/AB.EqualizerGraph.1.0.hda`
- extracted: `C:/abtmp/mx/EqualizerGraph_1.0/AB_8_8Sop_1EqualizerGraph_8_81.0`
- operator: `AB::EqualizerGraph::1.0` label "AB Equalizer Graph"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 26
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `dist` "Length" float · default `1` · range `0 10`
- `num_lines` "Line Segments" integer · default `100` · range `1! 200`
- `colors` "Ramp Colors" ramp_rgb · default `4` · range `1! 10`
- `max_height` "Max Height" float · default `1` · range `1e-05 10`
- `sepparm` "Separator" separator · default `` · range `0 1`
- `noise_opt` "Noise Options" label · default `` · range `0 1`
- `freq` "Frequency" float size 4 · default `10 2 2 0.96` · range `0 10`
- `offset` "Offset" float size 4 · default `0 0 0 0` · range `0 10`
- `amp` "Amplitude" float · default `1` · range `-1 1`
- `rough` "Roughness" float · default `0.26` · range `0 1`
- `maxoctave` "Max Octaves" integer · default `7` · range `0 32`

## Node type census

`output` 3, `vectofloat` 3, `vopsop` 2, `global` 2, `add` 2, `aanoise` 1, `floattovec` 1, `parameter` 1, `bind` 1, `rampparm` 1, `line` 1, `xform` 1, `merge` 1, `resample` 1, `skin` 1, `carve` 1, `attribcreate::2.0` 1, `texture` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (11 nodes, context Sop)

- dots: __dot1 ← (__dot2) 0 1; __dot2 ← resample1 0 1

#### `/line7` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = ƒ`ch("../dist")` · `points` = 2 · `order` = 4

#### `/resample1` — `resample`
- inputs: 0 ← `line7`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../num_lines")` · `useattribs` = "off" · `allequal` = "off"

#### `/xform13` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../max_height")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/vopsop4` — `vopsop`
- inputs: 0 ← `xform13`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "none" · `vop_compiler` = "vcc -r -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `offset` = 0 0 ƒ`$F * 0.01`
- spare parms: `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `offset`

#### `/merge4` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `vopsop4`

#### `/skin2` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/carve3` — `carve`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/uvtexture1` — `texture`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/vopsop6` — `vopsop`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `ramp` = ƒ`ch("../colors")` · `ramp1pos` = ƒ`ch("../colors1pos")` · `ramp1c` = ƒ`ch("../colors1cr")` ƒ`ch("../colors1cg")` ƒ`ch("../colors1cb")` · `ramp1interp` = ƒ`ch("../colors1interp")` · `ramp2pos` = ƒ`ch("../colors2pos")` · `ramp2c` = ƒ`ch("../colors2cr")` ƒ`ch("../colors2cg")` ƒ`ch("../colors2cb")` · `ramp2interp` = ƒ`ch("../colors2interp")` · `ramp3pos` = ƒ`ch("../colors3pos")` · `ramp3c` = ƒ`ch("../colors3cr")` ƒ`ch("../colors3cg")` ƒ`ch("../colors3cb")` · `ramp3interp` = ƒ`ch("../colors3interp")` · `ramp4pos` = ƒ`ch("../colors4pos")` · `ramp4c` = ƒ`ch("../colors4cr")` ƒ`ch("../colors4cg")` ƒ`ch("../colors4cb")` · `ramp4interp` = ƒ`ch("../colors4interp")`
- spare parms: `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `ramp`

#### `/attribcreate7` — `attribcreate::2.0`
- inputs: 0 ← `vopsop6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = width · `existing1` = "error" · `createvarmap1` = "on" · `class1` = "point" · `type1` = "float" · `precision1` = "32" · `value1v` = 0.0050000000000000001 0 0 0 · `string1` = ""

#### `/output0` — `output` [display, render]
- inputs: 0 ← `attribcreate7`
- parms: `outputidx` = 0

### Network `/vopsop4` (9 nodes, context Vop)


#### `/vopsop4/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop

#### `/vopsop4/vectofloat1` — `vectofloat`
- inputs: 0 ← `global1`

#### `/vopsop4/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/vopsop4/aanoise2` — `aanoise`
- inputs: 0 ← `global1`; 2 ← `offset`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/vopsop4/add1` — `add`
- inputs: 0 ← `global1`; 1 ← `aanoise2`

#### `/vopsop4/vectofloat2` — `vectofloat`
- inputs: 0 ← `add1`

#### `/vopsop4/add2` — `add`
- inputs: 0 ← `vectofloat1` (out 1); 1 ← `vectofloat2` (out 1)

#### `/vopsop4/floattovec1` — `floattovec`
- inputs: 0 ← `vectofloat1`; 1 ← `add2`; 2 ← `vectofloat1` (out 2)

#### `/vopsop4/output1` — `output`
- inputs: 0 ← `floattovec1`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

### Network `/vopsop6` (5 nodes, context Vop)


#### `/vopsop6/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop

#### `/vopsop6/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = uv · `parmtype` = "vector" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = sop

#### `/vopsop6/vectofloat1` — `vectofloat`
- inputs: 0 ← `bind1`

#### `/vopsop6/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = Parameter · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/vopsop6/output1` — `output`
- inputs: 8 ← `ramp1`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

## Code (wrangles, Python, multi-line strings) in full
