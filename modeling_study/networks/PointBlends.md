# PointBlends 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/MotionGraphics/AB.PointBlends.1.0.hda`
- extracted: `C:/abtmp/mx/PointBlends_1.0/AB_8_8Sop_1PointBlends_8_81.0`
- operator: `AB::PointBlends::1.0` label "AB Point Blends"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 60
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`vopsop` 4, `global` 4, `output` 4, `importattrib` 4, `multiply` 4, `constant` 3, `cross` 3, `normalize` 3, `rotate` 3, `parameter` 3, `degtorad` 3, `addattrib` 3, `mix` 2, `color` 2, `scatter` 2, `attribcreate::2.0` 2, `object_merge` 2, `vdbfrompolygons` 2, `point` 2, `add` 1, `aanoise` 1, `null` 1, `switch` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (18 nodes, context Sop)


#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `numobj` = ƒ`ch("../../object_merge1_numobj")` · `xformtype` = "local"

#### `/vdbfrompolygons3` — `vdbfrompolygons`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.10000000000000001 · `group` = "" · `builddistance` = "on" · `distancename` = density · `buildfog` = "off" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "on" · `unsigneddist` = "on" · `numattrib` = 0

#### `/scatter1` — `scatter`
- inputs: 0 ← `vdbfrompolygons3`
- parms [defaults: consensus(n=2)]: `group` = "" · `keep` = "off" · `ptsperarea` = "off" · `npts` = ƒ`ch("../../num_points")` · `nptsperarea` = 10 · `usedensity` = "on" · `seed` = 0 · `area` = "on" · `attrib` = "" · `blend` = lerp · `bias` = 0.5 · `donear` = off · `nearcount` = 4 · `nearname` = ptarea · `dogroup` = "off" · `sgroup` = scatter · `convex` = "on" · `doprimnum` = "off" · `sprimnum` = primnum · `doprimuv` = "off" · `sprimuv` = primuv · `intattrib` = "off"

#### `/attribcreate_blend` — `attribcreate::2.0`
- inputs: 0 ← `scatter1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = blend · `createvarmap1` = "on" · `varname1` = $BLEND · `class1` = "point" · `type1` = "float" · `precision1` = "32" · `value1v` = ƒ`ch("../../blend")` 0 0 0 · `string1` = ""

#### `/attribcreate_noise` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate_blend`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = noise_m · `createvarmap1` = "on" · `varname1` = $NOISE_M · `class1` = "point" · `type1` = "float" · `precision1` = "32" · `value1v` = ƒ`ch("../../noise_mult")` 0 0 0 · `string1` = ""

#### `/color1` — `color`
- inputs: 0 ← `attribcreate_noise`
- parms: `color` = 0.05000000074505806 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `numobj` = ƒ`ch("../../object_merge2_numobj")` · `xformtype` = "local"

#### `/vdbfrompolygons4` — `vdbfrompolygons`
- inputs: 0 ← `object_merge2`
- comment: Referenced from vdbfrompolygons3
- parms [defaults: consensus(n=16)]: `voxelsize` = ƒ`ch("../vdbfrompolygons3/voxelsize")` · `group` = ƒ`chs("../vdbfrompolygons3/group")` · `builddistance` = ƒ`ch("../vdbfrompolygons3/builddistance")` · `distancename` = ƒ`chs("../vdbfrompolygons3/distancename")` · `buildfog` = ƒ`ch("../vdbfrompolygons3/buildfog")` · `fogname` = ƒ`chs("../vdbfrompolygons3/fogname")` · `useworldspaceunits` = ƒ`ch("../vdbfrompolygons3/useworldspaceunits")` · `exteriorbandvoxels` = ƒ`ch("../vdbfrompolygons3/exteriorbandvoxels")` · `interiorbandvoxels` = ƒ`ch("../vdbfrompolygons3/interiorbandvoxels")` · `exteriorband` = ƒ`ch("../vdbfrompolygons3/exteriorband")` · `interiorband` = ƒ`ch("../vdbfrompolygons3/interiorband")` · `fillinterior` = ƒ`ch("../vdbfrompolygons3/fillinterior")` · `unsigneddist` = ƒ`ch("../vdbfrompolygons3/unsigneddist")` · `numattrib` = 0

#### `/scatter2` — `scatter`
- inputs: 0 ← `vdbfrompolygons4`
- parms [defaults: consensus(n=2)]: `group` = "" · `keep` = "off" · `ptsperarea` = "off" · `npts` = ƒ`ch("../scatter1/npts")` · `nptsperarea` = 10 · `usedensity` = "on" · `seed` = 0 · `area` = "on" · `attrib` = "" · `blend` = lerp · `bias` = 0.5 · `donear` = off · `nearcount` = 4 · `nearname` = ptarea · `dogroup` = "off" · `sgroup` = scatter · `convex` = "on" · `doprimnum` = "off" · `sprimnum` = primnum · `doprimuv` = "off" · `sprimuv` = primuv · `intattrib` = "off"

#### `/color2` — `color`
- inputs: 0 ← `scatter2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/vopsop_blends` — `vopsop`
- inputs: 0 ← `color1`; 1 ← `color2`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = ""

#### `/point1` — `point`
- inputs: 0 ← `vopsop_blends`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "remove" · `alpha` = ƒ`$CA` · `donml` = "on" · `n` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/point2` — `point`
- inputs: 0 ← `vopsop_blends`
- parms [defaults: consensus(n=18)]: `group` = "" · `matchbyattribute` = "off" · `attributetomatch` = id · `t` = ƒ`$TX` ƒ`$TY` ƒ`$TZ` · `doweight` = "off" · `weight` = ƒ`$WEIGHT` · `doclr` = "off" · `diff` = ƒ`$CR` ƒ`$CG` ƒ`$CB` · `doalpha` = "remove" · `alpha` = ƒ`$CA` · `donml` = "on" · `n` = 0 1 0 · `douvw` = "off" · `map` = ƒ`$MAPU` ƒ`$MAPV` ƒ`$MAPW` · `domass` = "off" · `mass` = 1 · `drag` = 1 · `dotension` = "off" · `tension` = ƒ`$TENSION` · `dospringk` = "off" · `springk` = ƒ`$SPRINGK` · `dovel` = "off" · `v` = ƒ`$VX` ƒ`$VY` ƒ`$VZ` · `doup` = "off" · `up` = ƒ`$UPX` ƒ`$UPY` ƒ`$UPZ` · `dopscale` = "off" · `pscale` = ƒ`$PSCALE` · `doinstance` = "off" · `instancepath` = "" · `doradius` = "off" · `radiusf` = 1 · `doscale` = "off" · `scalef` = 1 · `doradialf` = "off" · `radialf` = 0 · `donormalf` = "off" · `normalf` = 0 · `doedgef` = "off" · `edgef` = 0 · `dodirf` = "off" · `dirf` = 0 0 0 · `numcustom` = 1 · `apply1` = "on" · `name1` = "" · `val1i` = 0 0 0 0 · `sval1` = ""

#### `/switch1` — `switch`
- inputs: 0 ← `point1`; 1 ← `point2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/vopsop_rotate_x` — `vopsop`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `parm` = ƒ`ch("../../rotsx")`
- spare parms: `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `parm`

#### `/vopsop_rotate_y` — `vopsop`
- inputs: 0 ← `vopsop_rotate_x`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `parm` = ƒ`ch("../../rotsy")`
- spare parms: `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `parm`

#### `/vopsop_rotate_z` — `vopsop`
- inputs: 0 ← `vopsop_rotate_y`
- parms [defaults: consensus(n=18)]: `vex_group` = "" · `vex_numthreads` = "1perproc" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `parm` = ƒ`ch("../../rotsz")`
- spare parms: `vex_group`, `vex_numthreads`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `parm`

#### `/POINTS_OUT` — `null` [display, render]
- inputs: 0 ← `vopsop_rotate_z`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/vopsop_blends` (11 nodes, context Vop)


#### `/vopsop_blends/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop

#### `/vopsop_blends/importattrib_p_2` — `importattrib`
- parms [defaults: consensus(n=16)]: `signature` = default · `attrib` = P · `input_index` = 1

#### `/vopsop_blends/importattrib2` — `importattrib`
- parms [defaults: consensus(n=16)]: `signature` = f · `attrib` = blend · `input_index` = 0

#### `/vopsop_blends/mix1` — `mix`
- inputs: 0 ← `global1`; 1 ← `importattrib_p_2` (out 1); 2 ← `importattrib2` (out 1)
- parms [defaults: consensus(n=8)]: `signature` = v · `bias` = 0 · `input1` = 0 · `input2` = 1 · `input1_u` = 0 0 · `input2_u` = 1 1 · `input1_v` = 0 0 0 · `input2_v` = 1 1 1 · `input1_p` = 0 0 0 · `input2_p` = 1 1 1 · `input1_n` = 0 0 0 · `input2_n` = 1 1 1 · `input1_c` = 0 0 0 · `input2_c` = 1 1 1 · `input1_v4` = 0 0 0 0 · `input2_v4` = 1 1 1 1 · `input1_uf` = 0 · `input2_uf` = 1 · `input1_uv` = 0 0 0 · `input2_uv` = 1 1 1 · `input1_up` = 0 0 0 · `input2_up` = 1 1 1 · `input1_un` = 0 0 0 · `input2_un` = 1 1 1 · `input1_uc` = 0 0 0 · `input2_uc` = 1 1 1

#### `/vopsop_blends/aanoise1` — `aanoise`
- inputs: 0 ← `mix1`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 0.69999999999999996 0.69999999999999996 0.69999999999999996 · `offset` = 1 1 1 · `amp` = 5 · `rough` = 0.070999999999999994 · `maxoctave` = 14

#### `/vopsop_blends/importattrib3` — `importattrib`
- parms [defaults: consensus(n=16)]: `signature` = f · `attrib` = noise_m · `input_index` = 0

#### `/vopsop_blends/multiply1` — `multiply`
- inputs: 0 ← `aanoise1`; 1 ← `importattrib3` (out 1)

#### `/vopsop_blends/add1` — `add`
- inputs: 0 ← `multiply1`; 1 ← `mix1`

#### `/vopsop_blends/importattrib_cd_2` — `importattrib`
- parms [defaults: consensus(n=16)]: `signature` = default · `attrib` = Cd · `input_index` = 1

#### `/vopsop_blends/mix2` — `mix`
- inputs: 0 ← `importattrib_cd_2` (out 1); 1 ← `global1` (out 9); 2 ← `importattrib2` (out 1)
- parms [defaults: consensus(n=8)]: `signature` = v · `bias` = 0.5 · `input1` = 0 · `input2` = 1 · `input1_u` = 0 0 · `input2_u` = 1 1 · `input1_v` = 0 0 0 · `input2_v` = 1 1 1 · `input1_p` = 0 0 0 · `input2_p` = 1 1 1 · `input1_n` = 0 0 0 · `input2_n` = 1 1 1 · `input1_c` = 0 0 0 · `input2_c` = 1 1 1 · `input1_v4` = 0 0 0 0 · `input2_v4` = 1 1 1 1 · `input1_uf` = 0 · `input2_uf` = 1 · `input1_uv` = 0 0 0 · `input2_uv` = 1 1 1 · `input1_up` = 0 0 0 · `input2_up` = 1 1 1 · `input1_un` = 0 0 0 · `input2_un` = 1 1 1 · `input1_uc` = 0 0 0 · `input2_uc` = 1 1 1

#### `/vopsop_blends/output1` — `output`
- inputs: 0 ← `add1`; 8 ← `mix2`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

### Network `/vopsop_rotate_x` (10 nodes, context Vop)


#### `/vopsop_rotate_x/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop

#### `/vopsop_rotate_x/parm1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = parm · `parmlabel` = Parameter · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/vopsop_rotate_x/degtorad1` — `degtorad`
- inputs: 0 ← `parm1`
- parms [defaults: consensus(n=6)]: `signature` = default · `deg` = 1 · `deg_u` = 0 0 · `deg_v` = 1 1 1 · `deg_p` = 1 1 1 · `deg_n` = 1 1 1 · `deg_c` = 1 1 1 · `deg_v4` = 1 1 1 1 · `deg_uf` = 1 · `deg_uv` = 1 1 1 · `deg_up` = 1 1 1 · `deg_un` = 1 1 1 · `deg_uc` = 1 1 1

#### `/vopsop_rotate_x/up` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "vector" · `floatdef` = 0 · `intdef` = 0 · `vectordef` = 0 1 0 · `constname` = constant · `constlabel` = Constant

#### `/vopsop_rotate_x/cross1` — `cross`
- inputs: 0 ← `up`; 1 ← `global1` (out 10)
- parms: `signature` = default · `vec1` = 1 0 0 · `vec2` = 0 1 0

#### `/vopsop_rotate_x/normalize1` — `normalize`
- inputs: 0 ← `cross1`

#### `/vopsop_rotate_x/rotate1` — `rotate`
- inputs: 1 ← `degtorad1`; 2 ← `normalize1`
- parms [defaults: consensus(n=3)]: `signature` = default · `mat` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `mat_m3` = 1 0 0 0 1 0 0 0 1 · `mat_um` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `angle` = 0 · `axis` = 1 0 0

#### `/vopsop_rotate_x/multiply1` — `multiply`
- inputs: 0 ← `global1` (out 10); 1 ← `rotate1`

#### `/vopsop_rotate_x/output1` — `output`
- inputs: 9 ← `multiply1`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

#### `/vopsop_rotate_x/addattrib_up` — `addattrib`
- inputs: 1 ← `normalize1`
- parms [defaults: consensus(n=4)]: `signature` = default · `attrib` = up · `localvar` = "" · `adata_f` = 0 · `adata_i` = 0 · `adata` = 0 0 0 · `adata_v4` = 0 0 0 0 · `adata_m3` = 1 0 0 0 1 0 0 0 1 · `adata_m` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `typemodifier` = ""

### Network `/vopsop_rotate_y` (10 nodes, context Vop)


#### `/vopsop_rotate_y/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop

#### `/vopsop_rotate_y/parm1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = parm · `parmlabel` = Parameter · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/vopsop_rotate_y/degtorad1` — `degtorad`
- inputs: 0 ← `parm1`
- parms [defaults: consensus(n=6)]: `signature` = default · `deg` = 1 · `deg_u` = 0 0 · `deg_v` = 1 1 1 · `deg_p` = 1 1 1 · `deg_n` = 1 1 1 · `deg_c` = 1 1 1 · `deg_v4` = 1 1 1 1 · `deg_uf` = 1 · `deg_uv` = 1 1 1 · `deg_up` = 1 1 1 · `deg_un` = 1 1 1 · `deg_uc` = 1 1 1

#### `/vopsop_rotate_y/up` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "vector" · `floatdef` = 0 · `intdef` = 0 · `vectordef` = 1 0 0 · `constname` = constant · `constlabel` = Constant

#### `/vopsop_rotate_y/cross1` — `cross`
- inputs: 0 ← `up`; 1 ← `global1` (out 10)
- parms: `signature` = default · `vec1` = 1 0 0 · `vec2` = 0 1 0

#### `/vopsop_rotate_y/normalize1` — `normalize`
- inputs: 0 ← `cross1`

#### `/vopsop_rotate_y/rotate1` — `rotate`
- inputs: 1 ← `degtorad1`; 2 ← `normalize1`
- parms [defaults: consensus(n=3)]: `signature` = default · `mat` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `mat_m3` = 1 0 0 0 1 0 0 0 1 · `mat_um` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `angle` = 0 · `axis` = 1 0 0

#### `/vopsop_rotate_y/multiply1` — `multiply`
- inputs: 0 ← `global1` (out 10); 1 ← `rotate1`

#### `/vopsop_rotate_y/output1` — `output`
- inputs: 9 ← `multiply1`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

#### `/vopsop_rotate_y/addattrib_up` — `addattrib`
- inputs: 1 ← `normalize1`
- parms [defaults: consensus(n=4)]: `signature` = default · `attrib` = up · `localvar` = "" · `adata_f` = 0 · `adata_i` = 0 · `adata` = 0 0 0 · `adata_v4` = 0 0 0 0 · `adata_m3` = 1 0 0 0 1 0 0 0 1 · `adata_m` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `typemodifier` = ""

### Network `/vopsop_rotate_z` (10 nodes, context Vop)


#### `/vopsop_rotate_z/global1` — `global` [display, render]
- parms [defaults: consensus(n=48)]: `contexttype` = sop

#### `/vopsop_rotate_z/parm1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = parm · `parmlabel` = Parameter · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/vopsop_rotate_z/degtorad1` — `degtorad`
- inputs: 0 ← `parm1`
- parms [defaults: consensus(n=6)]: `signature` = default · `deg` = 1 · `deg_u` = 0 0 · `deg_v` = 1 1 1 · `deg_p` = 1 1 1 · `deg_n` = 1 1 1 · `deg_c` = 1 1 1 · `deg_v4` = 1 1 1 1 · `deg_uf` = 1 · `deg_uv` = 1 1 1 · `deg_up` = 1 1 1 · `deg_un` = 1 1 1 · `deg_uc` = 1 1 1

#### `/vopsop_rotate_z/up` — `constant`
- parms [defaults: consensus(n=33)]: `consttype` = "vector" · `floatdef` = 0 · `intdef` = 0 · `vectordef` = 0 0 1 · `constname` = constant · `constlabel` = Constant

#### `/vopsop_rotate_z/cross1` — `cross`
- inputs: 0 ← `up`; 1 ← `global1` (out 10)
- parms: `signature` = default · `vec1` = 1 0 0 · `vec2` = 0 1 0

#### `/vopsop_rotate_z/normalize1` — `normalize`
- inputs: 0 ← `cross1`

#### `/vopsop_rotate_z/rotate1` — `rotate`
- inputs: 1 ← `degtorad1`; 2 ← `normalize1`
- parms [defaults: consensus(n=3)]: `signature` = default · `mat` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `mat_m3` = 1 0 0 0 1 0 0 0 1 · `mat_um` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `angle` = 0 · `axis` = 1 0 0

#### `/vopsop_rotate_z/multiply1` — `multiply`
- inputs: 0 ← `global1` (out 10); 1 ← `rotate1`

#### `/vopsop_rotate_z/output1` — `output`
- inputs: 9 ← `multiply1`
- parms: `contexttype` = sop · `outputcodelast` = "on" · `parmorder` = ""

#### `/vopsop_rotate_z/addattrib_up` — `addattrib`
- inputs: 1 ← `normalize1`
- parms [defaults: consensus(n=4)]: `signature` = default · `attrib` = up · `localvar` = "" · `adata_f` = 0 · `adata_i` = 0 · `adata` = 0 0 0 · `adata_v4` = 0 0 0 0 · `adata_m3` = 1 0 0 0 1 0 0 0 1 · `adata_m` = 1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 · `typemodifier` = ""

## Code (wrangles, Python, multi-line strings) in full
