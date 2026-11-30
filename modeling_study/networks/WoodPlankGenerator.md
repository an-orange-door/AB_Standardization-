# WoodPlankGenerator 1.0.1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.WoodPlankGenerator.1.0.1.0.hda`
- extracted: `C:/abtmp/mx/WoodPlankGenerator_1.0.1.0/AB_8_8Sop_1WoodPlankGenerator_8_81.0`
- operator: `AB::WoodPlankGenerator::1.0` label "AB Wood Planks"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 44
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `UVStyle` "UV Style" ordinal · default `0` · menu: 0 `0` Normal, 1 `1` Unity, 2 `2` Unreal
- `TotalLength` "Length" float · default `100` · range `0 10`
- `TotalWidth` "Width" float · default `12` · range `-1 1`
- `PlankHeight` "Plank Height" float · default `0.2` · range `-1 1`
- `Seed_Wood_Slats` "Seed Wood Slats" integer · default `1` · range `0 10`
- `Wood_Slats` "Wood Slats" ramp_rgb · default `10` · range `1! 10`
- `freq` "Frequency" float size 3 · default `-2 -2 -2` · range `0 10`
- `offset` "Offset" float size 3 · default `0 0 0` · range `0 10`
- `amp` "Amplitude" float · default `3.3` · range `-1 1`
- `rough` "Roughness" float · default `0` · range `0 1`
- `offset4` "Distance" float · default `0.018` · range `0! 1`
- `AddVisions` "Add Divisions" toggle · default `0`

## Node type census

`parameter` 6, `vectofloat` 2, `polyextrude::2.0` 2, `fuse::2.0` 2, `block_begin` 2, `attribwrangle` 2, `switch` 2, `attribcopy` 2, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `aanoise` 1, `add` 1, `floattovec` 1, `line` 1, `texture` 1, `convert` 1, `primitive` 1, `carve` 1, `connectivity` 1, `block_end` 1, `polybevel::3.0` 1, `divide` 1, `normal` 1, `blast` 1, `edit` 1, `attribdelete` 1, `uvunwrap` 1, `attribpromote` 1, `uvlayout::3.0` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (30 nodes, context Sop)

- dots: __dot1 ← uvlayout1 0 1

#### `/line5` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../TotalLength")` · `points` = 100 · `order` = 11

#### `/uvtexture3` — `texture`
- inputs: 0 ← `line5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/convert4` — `convert`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/attribvop8` — `attribvop`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../freq1")` ƒ`ch("../freq2")` ƒ`ch("../freq3")` · `offset` = ƒ`ch("../offset1")` ƒ`ch("../offset2")` ƒ`ch("../offset3")` · `amp` = ƒ`ch("../amp")` · `rough` = ƒ`ch("../rough")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`, `maxoctave`, `noisetype`

#### `/carve1` — `carve`
- inputs: 0 ← `attribvop8`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/primitive1` — `primitive`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=73)]: `s` = 0.93400000000000005 0.93400000000000005 0.93400000000000005 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/fuse2` — `fuse::2.0`
- inputs: 0 ← `primitive1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../TotalWidth")` · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 6 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/blast2` — `blast`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1024)]: `group` = 65 · `negate` = "off"

#### `/edit1` — `edit`
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 64 · `grouptype` = "prims" · `t` = -0.03264617919921875 0 0 · `s` = 0.97384855163819739 1 1 · `p` = 66.521469116210938 0 -3 · `leadislandhint` = 64 · `distmetric` = "surface"

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../PlankHeight")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/connectivity3` — `connectivity`
- inputs: 0 ← `fuse1`

#### `/foreach_WoodPier` — `block_begin`
- inputs: 0 ← `connectivity3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end9

#### `/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `foreach_WoodPier`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = 4 · `offset` = ƒ`ch("../offset4")` · `filletshape` = "round" · `divisions` = 1

#### `/WoodPier_Meta` — `block_begin` [render]
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end9

#### `/asign_instance_id` — `attribwrangle`
- inputs: 0 ← `polybevel1`; 1 ← `WoodPier_Meta`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end9` — `block_end`
- inputs: 0 ← `asign_instance_id`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_WoodPier · `templatepath` = ../foreach_WoodPier

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_end9`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_Wood_Slats` = ƒ`ch("../Seed_Wood_Slats")` · `Wood_Slats` = ƒ`ch("../Wood_Slats")` · `Wood_Slats1pos` = ƒ`ch("../Wood_Slats1pos")` · `Wood_Slats1c` = ƒ`ch("../Wood_Slats1cr")` ƒ`ch("../Wood_Slats1cg")` ƒ`ch("../Wood_Slats1cb")` · `Wood_Slats1interp` = ƒ`ch("../Wood_Slats1interp")` · `Wood_Slats2pos` = ƒ`ch("../Wood_Slats2pos")` · `Wood_Slats2c` = ƒ`ch("../Wood_Slats2cr")` ƒ`ch("../Wood_Slats2cg")` ƒ`ch("../Wood_Slats2cb")` · `Wood_Slats2interp` = ƒ`ch("../Wood_Slats2interp")` · `Wood_Slats3pos` = ƒ`ch("../Wood_Slats3pos")` · `Wood_Slats3c` = ƒ`ch("../Wood_Slats3cr")` ƒ`ch("../Wood_Slats3cg")` ƒ`ch("../Wood_Slats3cb")` · `Wood_Slats3interp` = ƒ`ch("../Wood_Slats3interp")` · `Wood_Slats4pos` = ƒ`ch("../Wood_Slats4pos")` · `Wood_Slats4c` = ƒ`ch("../Wood_Slats4cr")` ƒ`ch("../Wood_Slats4cg")` ƒ`ch("../Wood_Slats4cb")` · `Wood_Slats4interp` = ƒ`ch("../Wood_Slats4interp")` · `Wood_Slats5pos` = ƒ`ch("../Wood_Slats5pos")` · `Wood_Slats5c` = ƒ`ch("../Wood_Slats5cr")` ƒ`ch("../Wood_Slats5cg")` ƒ`ch("../Wood_Slats5cb")` · `Wood_Slats5interp` = ƒ`ch("../Wood_Slats5interp")` · `Wood_Slats6pos` = ƒ`ch("../Wood_Slats6pos")` · `Wood_Slats6c` = ƒ`ch("../Wood_Slats6cr")` ƒ`ch("../Wood_Slats6cg")` ƒ`ch("../Wood_Slats6cb")` · `Wood_Slats6interp` = ƒ`ch("../Wood_Slats6interp")` · `Wood_Slats7pos` = ƒ`ch("../Wood_Slats7pos")` · `Wood_Slats7c` = ƒ`ch("../Wood_Slats7cr")` ƒ`ch("../Wood_Slats7cg")` ƒ`ch("../Wood_Slats7cb")` · `Wood_Slats7interp` = ƒ`ch("../Wood_Slats7interp")` · `Wood_Slats8pos` = ƒ`ch("../Wood_Slats8pos")` · `Wood_Slats8c` = ƒ`ch("../Wood_Slats8cr")` ƒ`ch("../Wood_Slats8cg")` ƒ`ch("../Wood_Slats8cb")` · `Wood_Slats8interp` = ƒ`ch("../Wood_Slats8interp")` · `Wood_Slats9pos` = ƒ`ch("../Wood_Slats9pos")` · `Wood_Slats9c` = ƒ`ch("../Wood_Slats9cr")` ƒ`ch("../Wood_Slats9cg")` ƒ`ch("../Wood_Slats9cb")` · `Wood_Slats9interp` = ƒ`ch("../Wood_Slats9interp")` · `Wood_Slats10pos` = ƒ`ch("../Wood_Slats10pos")` · `Wood_Slats10c` = ƒ`ch("../Wood_Slats10cr")` ƒ`ch("../Wood_Slats10cg")` ƒ`ch("../Wood_Slats10cb")` · `Wood_Slats10interp` = ƒ`ch("../Wood_Slats10interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_Wood_Slats`, `Wood_Slats`

#### `/divide1` — `divide`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 1 1 1 · `removesh` = "off"

#### `/switch1` — `switch`
- inputs: 0 ← `attribwrangle1`; 1 ← `divide1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddVisions")`

#### `/normal4` — `normal`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/attribcopy2` — `attribcopy`
- inputs: 0 ← `uvlayout1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `uvlayout1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = uv · `usenewname` = "on" · `newname` = uv2

#### `/switch2` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `attribcopy2`; 2 ← `attribcopy1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UVStyle")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch2`
- parms: `ptdel` = "bld_id colorid " · `primdel` = "class id"

#### `/output0` — `output` [display]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/attribvop8` (13 nodes, context Vop)


#### `/attribvop8/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop8/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/attribvop8/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop8/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop8/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 119 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop8/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop8/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/attribvop8/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/attribvop8/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 119 · `rough` = 0.5

#### `/attribvop8/vectofloat2` — `vectofloat`
- inputs: 0 ← `aanoise1`

#### `/attribvop8/add1` — `add`
- inputs: 0 ← `vectofloat1`; 1 ← `vectofloat2`

#### `/attribvop8/floattovec1` — `floattovec`
- inputs: 0 ← `add1`; 1 ← `vectofloat1` (out 1); 2 ← `vectofloat1` (out 2)

#### `/attribvop8/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

## Code (wrangles, Python, multi-line strings) in full

### `/asign_instance_id` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "colorid", pts[i], id, "set");
    
}
```

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
float r = rand(@colorid*chi("Seed_Wood_Slats"));
v@Cd=vector(chramp('Wood_Slats', r));
```
