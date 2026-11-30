# FloatingIslands 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Natural/AB.FloatingIslands.1.0.hda`
- extracted: `C:/abtmp/mx/FloatingIslands_1.0/AB_8_8Sop_1FloatingIslands_8_81.0`
- operator: `AB::FloatingIslands::1.0` label "AB Floating Islands"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `IconSVG`, `ExtraFileOptions`, `bake.svg`, `lsystem.svg`
- node count (incl. root, excl. locked nested HDA contents): 171
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `view_mode` "View Mode" buttonstrip · default `0` · menu: 0 `0` Construct, 1 `1` Final · callback `# The general form to test if the "bit" at position n is "on" # in a number is: # number & (1 << n) def strip_to_tokens(parm):     # Takes a reference to a button/icon strip parameter     # instance and returns a list of tokens corresponding     # to the buttons that are on     bitfield1 = parm.eval()     tokens = parm.parmTemplate().menuItems()     return [token for n, token in enumerate(tokens) if bitfield1 & (1 << n)] def is_n_selected(bitfield1, n):     # Returns True if the nth position (starting at zero)     # is "on" in the bitfield1     return bitfield1 & (1 << n) def bitfield1_to_list(bitfield1, size=32):     # Takes a bitfield1 and returns a list of booleans     # (True or False) indicating whether each position     # is "on" or "off" in the bitfield1.     # ("size" is the number of buttons in the strip.)     return [bitfield1 & (1 << n) for n in range(size)] import math # A button strip callback strip that makes the buttons act like # action buttons. This script assumes the menu type is set to "Toggle".  # Read which button was turned on parm = kwargs["parm"] bitfield1 = parm.eval() # Only one item in the bitfield1 should be selected, so the base-2 # log of the bitfield1 should give us the index of the selected button selected_index = int(math.log(bitfield1, 2)) print selected_index `
- `view_style` "View Options" buttonstrip · default `0` · disablewhen `{ view_mode != 0 }` · hidewhen `{ view_mode != 0 }` · menu: 0 `opdef:/bake.svg` Initial, 1 `1` High Res, 2 `2` Low Res, 3 `3` Density · callback `# The general form to test if the "bit" at position n is "on" # in a number is: # number & (1 << n) def strip_to_tokens(parm):     # Takes a reference to a button/icon strip parameter     # instance and returns a list of tokens corresponding     # to the buttons that are on     bitfield = parm.eval()     tokens = parm.parmTemplate().menuItems()     return [token for n, token in enumerate(tokens) if bitfield & (1 << n)] def is_n_selected(bitfield, n):     # Returns True if the nth position (starting at zero)     # is "on" in the bitfield     return bitfield & (1 << n) def bitfield_to_list(bitfield, size=32):     # Takes a bitfield and returns a list of booleans     # (True or False) indicating whether each position     # is "on" or "off" in the bitfield.     # ("size" is the number of buttons in the strip.)     return [bitfield & (1 << n) for n in range(size)] import math # A button strip callback strip that makes the buttons act like # action buttons. This script assumes the menu type is set to "Toggle".  # Read which button was turned on parm = kwargs["parm"] bitfield = parm.eval() # Only one item in the bitfield should be selected, so the base-2 # log of the bitfield should give us the index of the selected button selected_index = int(math.log(bitfield, 2)) print selected_index `
- `add_plants` "Add Plants" button · default `0` · disablewhen `{ view_mode != 1 }` · hidewhen `{ view_mode != 1 }`
- **[group] Inital Layout** (`folder2`)
  - `densityscale` "Initial Scatter" float · default `10` · range `1 10000`
  - `size` "Size" vector size 3 · default `1.21459 5.2051 1.02791` · range `-1 1`
  - `t` "Center" vector size 3 · default `0.107293 2.10255 0.0139558` · range `-1 1`
  - `sz_range` "Size Range" vector2 size 2 · default `0.01 1` · range `-1 1`
  - `pscale_mult_ramp` "Pscale Mult" ramp_flt · default `4` · range `1! 10`
- **[group] High Res Options** (`folder2_1`)
  - `voxelsize` "Voxel Size" float · default `0.1` · range `0! 5`
  - `iterations2` "Sub-D Depth" integer · default `2` · range `0! 3`
  - **[group] Primary Noise** (`folder1`)
    - `noise_ramp` "Primarey Noise Amp" ramp_flt · default `2` · range `1! 10`
    - `freq` "Frequency" float size 3 · default `1.2 1.2 1.2` · range `0 10`
    - `offset` "Offset" float size 3 · default `0 0 0` · range `0 10`
    - `rough` "Roughness" float · default `0.37` · range `0 1`
    - `maxoctave` "Max Octaves" integer · default `8` · range `0 32`
    - `noisetype` "Noise Type" string · default `noise` · menu: 0 `noise` Perlin, 1 `xnoise` Simplex
    - `noise_mult` "Noise Mult" float · default `1` · range `0 1`
  - **[group] Secondary Noise** (`folder1_1`)
    - `noise_ramp2` "Secondary Noise Amp" ramp_flt · default `2` · range `1! 10`
    - `freq4` "Frequency" float size 3 · default `1 1 1` · range `0 10`
    - `offset4` "Offset" float size 3 · default `0 0 0` · range `0 10`
    - `rough2` "Roughness" float · default `0.3` · range `0 1`
    - `maxoctave2` "Max Octaves" integer · default `8` · range `0 32`
    - `noisetype2` "Noise Type" string · default `noise` · menu: 0 `noise` Perlin, 1 `xnoise` Simplex
    - `noise_mult2` "Noise Mult" float · default `0.495` · range `0 1`
  - **[group] Varonoi Noise** (`folder1_2`)
    - `geo_noise_switch` "Add  Varonoi Noise" toggle · default `0`
    - `ramp` "Varonoi Noise Ramp" ramp_flt · default `5` · range `1! 10`
    - `freq5` "Frequency" float size 3 · default `0.2 0.2 0.2` · range `0 10`
    - `offset5` "Offset" float size 3 · default `0 0 0` · range `0 10`
    - `rough3` "Roughness" float · default `0.3` · range `0 1`
    - `maxoctave3` "Max Octaves" integer · default `8` · range `0 32`
    - `noisetype3` "Noise Type" string · default `noise` · menu: 0 `noise` Perlin, 1 `xnoise` Simplex
- **[group] Low Res Options** (`folder2_2`)
  - `remesh_on` "Use Remesh" toggle · default `0`
  - `uv_layout_on` "Use UV Layout" toggle · default `0`
  - `iterations` "Iterations" integer · default `8` · range `0! 10`
  - `gradation` "Gradation" float · default `0.25` · range `0! 1!`
  - `density` "Density" float · default `0.05` · range `0.001! 100`
  - `percentage` "Percent To Keep" float · default `20` · range `0! 100!`
  - `cuspangle` "Cusp Angle" float · default `33` · range `0! 180!`
- **[group] Plants** (`folder2_3`)
  - **[group] Grass** (`folder0`)
    - `labelparm3` "Shape Options" label · default ``
    - `parm2` "Density Type" ordinal · default `0` · menu: 0 `0` Ramp, 1 `1` Ramp + Group, 2 `2` Group
    - `add_grass` "Add Grass" toggle · default `0`
    - `dir` "Direction" direction size 3 · default `0 1 1` · range `0 1`
    - `angle` "Spread Angle" angle · default `10` · range `0! 180!`
    - `npts` "Scatter Pts" integer · default `1000` · range `1 100000`
    - **[group] Ramps** (`folder3`)
      - `color_ramp` "Color Ramp" ramp_rgb · default `2` · range `1! 10`
      - `densityRamp` "Density" ramp_rgb · default `3` · range `1! 10`
      - `dist` "Length" float · default `0.2` · range `0 10`
      - `parm3` "Random Color" toggle · default `0`
      - `sepparm2` "Separator" separator · default ``
      - `width_ramp` "Width" ramp_flt · default `2` · range `1! 10`
      - `destmin` "Width Min" float · default `0` · range `0 1`
      - `destmax` "Width Max" float · default `0.1` · range `0 1`
      - `sepparm` "Separator" separator · default ``
      - `noise_ramp3` "Noise Ramp" ramp_flt · default `3` · range `1! 10`
      - `freq6` "Frequency" float size 3 · default `3.1 3.1 3.1` · range `0 10`
      - `offset6` "Offset" float size 3 · default `0 0 0` · range `0 10`
      - `maxoctave4` "Max Octaves" integer · default `8` · range `1 32`
      - `flow` "Flow" float · default `0` · range `0 1`
      - `flowrate` "Flow Rate" float · default `1` · range `0 1`
      - `advect` "Self-Advection" float · default `0` · range `0 1`
- **[group] Output** (`folder2_4`)
  - `execute` "Save HR to Disk" button · default `0`
  - `sopoutput` "Output Hi Res" file · default `$JOB/bgeo/fl_island_HR.bgeo.sc` · scripted menureplace: `opmenu -l geo_outs/hr_out sopoutput`
  - `execute2` "Save LR to Disk" button · default `0`
  - `sopoutput2` "Output Low Res" file · default `D:/projects/014_MS_dragon_drive/04_project_files/houdini/bgeo/fl_island_HR.bgeo.sc` · scripted menureplace: `opmenu -l geo_outs/lr_out sopoutput`
  - `execute3` "Save to Disk" button · default `0`
  - `sopoutput3` "Output File" file · default `$HIP/geo/$HIPNAME.$OS.$F.bgeo.sc` · scripted menureplace: `opmenu -l geo_outs/geometry1 sopoutput`
  - `trange` "Valid Frame Range" ordinal · default `off` · menu: 0 `off` Render Current Frame, 1 `normal` Render Frame Range, 2 `on` Render Frame Range Only (Strict)
  - `f` "Start/End/Inc" float size 3 · default `[ $FSTART hscript-expr ] [ $FEND hscript-expr ] 1` · range `0 10`

## Node type census

`parameter` 39, `switch` 10, `rampparm` 10, `null` 8, `object_merge` 8, `attribvop` 6, `geometryvopglobal::2.0` 6, `geometryvopoutput` 6, `multiply` 5, `texture` 5, `aanoise` 5, `uvcoords::2.0` 5, `subnet` 4, `add` 4, `geometry` 3, `bind` 3, `mix` 3, `normal` 3, `box` 2, `vdbfrompolygons` 2, `scatter::2.0` 2, `copytopoints` 2, `subdivide` 2, `fit` 2, `color` 2, `groupcreate` 2, `attribrandomize` 1, `ropnet` 1, `merge` 1, `importpoint` 1, `vectofloat` 1, `attribdelete` 1, `pworleynoise` 1, `voronoise` 1, `mulconst` 1, `convertvdb` 1, `remesh` 1, `uvlayout::3.0` 1, `polyreduce::2.0` 1, `uvunwrap` 1, `aaflownoise` 1, `random` 1, `attribcreate::2.0` 1, `line` 1, `convert` 1, `uvtransform::2.0` 1, `polywire` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (30 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`

#### `/box4` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`ch("../sizex")` ƒ`ch("../sizey")` ƒ`ch("../sizez")` · `t` = ƒ`ch("../tx")` ƒ`ch("../ty")` ƒ`ch("../tz")` · `divrate` = 4 4 4

#### `/vdbfrompolygons4` — `vdbfrompolygons`
- inputs: 0 ← `box4`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.10000000000000001 · `group` = "" · `builddistance` = "off" · `distancename` = surface · `buildfog` = "on" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "off" · `unsigneddist` = "off" · `numattrib` = 0

#### `/scatter4` — `scatter::2.0`
- inputs: 0 ← `vdbfrompolygons4`
- parms [defaults: consensus(n=36)]: `forcetotal` = "off" · `npts` = 1000 · `densityscale` = ƒ`ch("../densityscale")` · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = ""

#### `/inputGeo` — `subnet`

#### `/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `scatter4`
- parms: `name` = pscale · `dimensions` = 1 · `min` = ƒ`ch("../sz_rangex")` 1 0 0 · `max` = ƒ`ch("../sz_rangey")` 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 4181 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/uvtexture3` — `texture`
- inputs: 0 ← `attribrandomize1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `attribrandomize1`; 1 ← `uvtexture3`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = ƒ`ch("../pscale_mult_ramp")` · `ramp1pos` = ƒ`ch("../pscale_mult_ramp1pos")` · `ramp1value` = ƒ`ch("../pscale_mult_ramp1value")` · `ramp1interp` = ƒ`ch("../pscale_mult_ramp1interp")` · `ramp2pos` = ƒ`ch("../pscale_mult_ramp2pos")` · `ramp2value` = ƒ`ch("../pscale_mult_ramp2value")` · `ramp2interp` = ƒ`ch("../pscale_mult_ramp2interp")` · `ramp3pos` = ƒ`ch("../pscale_mult_ramp3pos")` · `ramp3value` = ƒ`ch("../pscale_mult_ramp3value")` · `ramp3interp` = ƒ`ch("../pscale_mult_ramp3interp")` · `ramp4pos` = ƒ`ch("../pscale_mult_ramp4pos")` · `ramp4value` = ƒ`ch("../pscale_mult_ramp4value")` · `ramp4interp` = ƒ`ch("../pscale_mult_ramp4interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/copytopoints4` — `copytopoints`
- inputs: 0 ← `inputGeo`; 1 ← `attribvop1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_HR` — `subnet`

#### `/HR_MASTER_OUT` — `null`
- inputs: 0 ← `create_HR`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_lr` — `subnet`

#### `/FL_01_LR_OUT` — `null`
- inputs: 0 ← `create_lr`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HR_IN` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../HR_MASTER_OUT

#### `/LR_IN` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../FL_01_LR_OUT

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../INITIAL_SHAPE_OUT

#### `/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../create_grass/DENSITY_VIS

#### `/switch3` — `switch`
- inputs: 0 ← `object_merge3`; 1 ← `HR_IN`; 2 ← `LR_IN`; 3 ← `object_merge5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../view_style")`

#### `/VIS_OUT` — `null`
- inputs: 0 ← `switch3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/INITIAL_SHAPE_OUT` — `null`
- inputs: 0 ← `copytopoints4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/geo_outs` — `ropnet`
- parms [defaults: consensus(n=2)]: `execute` = 0 · `renderdialog` = 0

#### `/create_grass` — `subnet`

#### `/GRASS_OUT` — `null`
- inputs: 0 ← `create_grass`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../GRASS_OUT

#### `/switch8` — `switch`
- inputs: 0 ← `HR_IN`; 1 ← `LR_IN`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `object_merge4`
- parms: `ptdel` = "density width"

#### `/merge1` — `merge`
- inputs: 0 ← `switch8`; 1 ← `attribdelete1`

#### `/switch9` — `switch`
- inputs: 0 ← `switch8`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../add_grass")`

#### `/FINAL` — `null`
- inputs: 0 ← `switch9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch10` — `switch`
- inputs: 0 ← `VIS_OUT`; 1 ← `FINAL`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../view_mode")`

#### `/OUT` — `null` [display, render]
- inputs: 0 ← `switch10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/inputGeo` (3 nodes, context Sop)


#### `/inputGeo/box5` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/inputGeo/subdivide7` — `subdivide`
- inputs: 0 ← `box5`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 1 · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/inputGeo/switch2` — `switch` [display, render]
- inputs: 0 ← `box5`; 1 ← `subdivide7`
- parms [defaults: consensus(n=1222)]: `input` = 0

### Network `/attribvop1` (8 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`

#### `/attribvop1/importpoint1` — `importpoint`
- parms: `signature` = u · `opinput` = opinput:1 · `attribute` = uv

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `importpoint1`

#### `/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `vectofloat1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop1/bind1` — `bind`
- parms [defaults: consensus(n=51)]: `parmname` = pscale · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "off" · `exportparm` = "off" · `exportcontext` = cvex

#### `/attribvop1/multiply1` — `multiply`
- inputs: 0 ← `bind1`; 1 ← `ramp1`

#### `/attribvop1/bind2` — `bind`
- inputs: 0 ← `multiply1`
- parms [defaults: consensus(n=51)]: `parmname` = pscale · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/create_HR` (11 nodes, context Sop)


#### `/create_HR/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../INITIAL_SHAPE_OUT

#### `/create_HR/vdbfrompolygons5` — `vdbfrompolygons`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=16)]: `voxelsize` = ƒ`ch("../../voxelsize")` · `group` = "" · `builddistance` = "on" · `distancename` = surface · `buildfog` = "off" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "off" · `unsigneddist` = "off" · `numattrib` = 0

#### `/create_HR/convertvdb3` — `convertvdb`
- inputs: 0 ← `vdbfrompolygons5`
- parms [defaults: consensus(n=9)]: `group` = "" · `conversion` = "poly" · `vdbclass` = "none" · `vdbtype` = none · `vdbprecision` = none · `splitdisjointvolumes` = "off" · `isovalue` = 0 · `fogisovalue` = 0.5 · `adaptivity` = 0 · `computenormals` = "off" · `internaladaptivity` = 0 · `transferattributes` = "off" · `sharpenfeatures` = "off" · `edgetolerance` = 0.5 · `surfacegroup` = surface_polygons · `interiorgroup` = interior_polygons · `seamlinegroup` = seam_polygons · `seampoints` = seam_points · `surfacemask` = "on" · `surfacemaskname` = "" · `surfacemaskoffset` = 0 · `invertmask` = "off" · `adaptivityfield` = "off" · `adaptivityfieldname` = "" · `prune` = "on" · `tolerance` = 0 · `flood` = "on" · `activateinsidesdf` = "on"

#### `/create_HR/subdivide5` — `subdivide`
- inputs: 0 ← `convertvdb3`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = ƒ`ch("../../iterations2")` · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/create_HR/uvtexture7` — `texture`
- inputs: 0 ← `subdivide5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/create_HR/init_noise` — `attribvop`
- inputs: 0 ← `uvtexture7`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `noise_ramp` = ƒ`ch("../../noise_ramp")` · `noise_ramp1pos` = ƒ`ch("../../noise_ramp1pos")` · `noise_ramp1value` = ƒ`ch("../../noise_ramp1value")` · `noise_ramp1interp` = ƒ`ch("../../noise_ramp1interp")` · `freq` = ƒ`ch("../../freq1")` ƒ`ch("../../freq2")` ƒ`ch("../../freq3")` · `offset` = ƒ`ch("../../offset1")` ƒ`ch("../../offset2")` ƒ`ch("../../offset3")` · `rough` = ƒ`ch("../../rough")` · `maxoctave` = ƒ`ch("../../maxoctave")` · `noisetype` = ƒ`chs("../../noisetype")` · `noise_mult` = ƒ`ch("../../noise_mult")` · `noise_ramp2pos` = ƒ`ch("../noise_ramp2pos")` · `noise_ramp2value` = ƒ`ch("../noise_ramp2value")` · `noise_ramp2interp` = ƒ`ch("../noise_ramp2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `noise_ramp`, `freq`, `offset`, `rough`, `maxoctave`, `noisetype`, `noise_mult`, `vex_precision`, `st`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/create_HR/2nd_noise` — `attribvop`
- inputs: 0 ← `init_noise`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `noise_ramp` = ƒ`ch("../../noise_ramp2")` · `noise_ramp1pos` = ƒ`ch("../../noise_ramp2_1pos")` · `noise_ramp1value` = ƒ`ch("../../noise_ramp2_1value")` · `noise_ramp1interp` = ƒ`ch("../../noise_ramp2_1interp")` · `freq` = ƒ`ch("../../freq41")` ƒ`ch("../../freq42")` ƒ`ch("../../freq43")` · `offset` = ƒ`ch("../../offset41")` ƒ`ch("../../offset42")` ƒ`ch("../../offset43")` · `rough` = ƒ`ch("../../rough2")` · `maxoctave` = ƒ`ch("../../maxoctave2")` · `noisetype` = ƒ`chs("../../noisetype2")` · `noise_mult` = ƒ`ch("../../noise_mult2")` · `noise_ramp2pos` = ƒ`ch("../noise_ramp2_2pos")` · `noise_ramp2value` = ƒ`ch("../noise_ramp2_2value")` · `noise_ramp2interp` = ƒ`ch("../noise_ramp2_2interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `noise_ramp`, `freq`, `offset`, `rough`, `maxoctave`, `noisetype`, `noise_mult`, `vex_precision`, `st`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/create_HR/uvtexture8` — `texture`
- inputs: 0 ← `2nd_noise`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/create_HR/noise_varonoi` — `attribvop`
- inputs: 0 ← `uvtexture8`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = ƒ`ch("../../ramp")` · `ramp1pos` = ƒ`ch("../../ramp1pos")` · `ramp1value` = ƒ`ch("../../ramp1value")` · `ramp1interp` = ƒ`ch("../../ramp1interp")` · `freq` = ƒ`ch("../../freq51")` ƒ`ch("../../freq52")` ƒ`ch("../../freq53")` · `offset` = ƒ`ch("../../offset51")` ƒ`ch("../../offset52")` ƒ`ch("../../offset53")` · `rough` = ƒ`ch("../../rough3")` · `maxoctave` = ƒ`ch("../../maxoctave3")` · `noisetype` = ƒ`chs("../../noisetype3")` · `input2` = 1 · `freq2` = 1 0.5 0.5 · `ramp1_1interp` = "linear" · `ramp2pos` = ƒ`ch("../ramp2pos")` · `ramp2value` = ƒ`ch("../ramp2value")` · `ramp2interp` = ƒ`ch("../ramp2interp")` · `ramp1_2pos` = 0.39500001072883606 · `ramp1_2interp` = "linear" · `ramp3pos` = ƒ`ch("../ramp3pos")` · `ramp3value` = ƒ`ch("../ramp3value")` · `ramp3interp` = ƒ`ch("../ramp3interp")` · `ramp4pos` = ƒ`ch("../ramp4pos")` · `ramp4value` = ƒ`ch("../ramp4value")` · `ramp4interp` = ƒ`ch("../ramp4interp")` · `ramp5pos` = ƒ`ch("../ramp5pos")` · `ramp5value` = ƒ`ch("../ramp5value")` · `ramp5interp` = ƒ`ch("../ramp5interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `ramp`, `freq`, `offset`, `rough`, `maxoctave`, `noisetype`, `input2`, `freq2`, `offset2`, `periodx`, `periody`, `periodz`, `periodw`, `ramp1`, `freq3`, `offset3`, `jitter`, `period`, `vex_precision`, `st`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/create_HR/switch1` — `switch`
- inputs: 0 ← `uvtexture8`; 1 ← `noise_varonoi`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../geo_noise_switch")`

#### `/create_HR/normal6` — `normal` [display, render]
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "off"

### Network `/create_HR/init_noise` (13 nodes, context Vop)


#### `/create_HR/init_noise/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/create_HR/init_noise/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/init_noise/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/init_noise/uvcoords1` — `uvcoords::2.0`

#### `/create_HR/init_noise/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = noise_ramp · `parmlabel` = "Noise Amp" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/create_HR/init_noise/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.40000000000000002 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/init_noise/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/init_noise/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/create_HR/init_noise/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `ramp1`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 0.20000000000000001 · `rough` = 0.40000000000000002

#### `/create_HR/init_noise/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noise_mult · `parmlabel` = "Noise Mult" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/init_noise/multiply1` — `multiply`
- inputs: 0 ← `aanoise1`; 1 ← `input2`

#### `/create_HR/init_noise/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `multiply1`

#### `/create_HR/init_noise/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/create_HR/2nd_noise` (15 nodes, context Vop)


#### `/create_HR/2nd_noise/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/create_HR/2nd_noise/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noise_mult · `parmlabel` = "Noise Mult" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/2nd_noise/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/2nd_noise/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/2nd_noise/uvcoords1` — `uvcoords::2.0`

#### `/create_HR/2nd_noise/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = noise_ramp · `parmlabel` = "Noise Amp" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/create_HR/2nd_noise/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.40000000000000002 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/2nd_noise/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/2nd_noise/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/create_HR/2nd_noise/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `ramp1`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 0.20000000000000001 · `rough` = 0.40000000000000002

#### `/create_HR/2nd_noise/aanoise2` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 0.20000000000000001 0.20000000000000001 0.20000000000000001 · `amp` = 2 · `rough` = 0.5 · `noisetype` = xnoise

#### `/create_HR/2nd_noise/mix1` — `mix`
- inputs: 0 ← `aanoise1`; 1 ← `aanoise2`
- parms [defaults: consensus(n=8)]: `signature` = v · `bias` = 0.40699999999999997 · `input1` = 0 · `input2` = 1 · `input1_u` = 0 0 · `input2_u` = 1 1 · `input1_v` = 0 0 0 · `input2_v` = 1 1 1 · `input1_p` = 0 0 0 · `input2_p` = 1 1 1 · `input1_n` = 0 0 0 · `input2_n` = 1 1 1 · `input1_c` = 0 0 0 · `input2_c` = 1 1 1 · `input1_v4` = 0 0 0 0 · `input2_v4` = 1 1 1 1 · `input1_uf` = 0 · `input2_uf` = 1 · `input1_uv` = 0 0 0 · `input2_uv` = 1 1 1 · `input1_up` = 0 0 0 · `input2_up` = 1 1 1 · `input1_un` = 0 0 0 · `input2_un` = 1 1 1 · `input1_uc` = 0 0 0 · `input2_uc` = 1 1 1

#### `/create_HR/2nd_noise/multiply1` — `multiply`
- inputs: 0 ← `input2`; 1 ← `mix1`

#### `/create_HR/2nd_noise/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `multiply1`

#### `/create_HR/2nd_noise/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/create_HR/noise_varonoi` (30 nodes, context Vop)


#### `/create_HR/noise_varonoi/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/create_HR/noise_varonoi/input2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = input2 · `parmlabel` = "Input Number 2" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/uvcoords1` — `uvcoords::2.0`

#### `/create_HR/noise_varonoi/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/create_HR/noise_varonoi/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.40000000000000002 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 0 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/noisetype` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = noisetype · `parmlabel` = "Noise Type" · `parmtype` = "string" · `floatdef` = 0 · `float3def` = 0 0 0 · `stringdef` = noise · `rangeflt` = 0 1 · `exportcontext` = cvex · `providemenu` = "on" · `menuchoices` = "noise "Perlin" xnoise "Simplex" " · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `ramp1`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `noisetype`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 0.20000000000000001 · `rough` = 0.40000000000000002

#### `/create_HR/noise_varonoi/freq2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq2 · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0.5 0.5 0.5 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/offset2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset2 · `parmlabel` = Offset · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/periodx` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = periodx · `parmlabel` = "Period x" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/periody` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = periody · `parmlabel` = "Period y" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 2 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `hidewhen` = "{ signature == default }" · `tags` = ""

#### `/create_HR/noise_varonoi/periodz` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = periodz · `parmlabel` = "Period z" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 2 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `hidewhen` = "{ signature == u } { signature == default }" · `tags` = ""

#### `/create_HR/noise_varonoi/periodw` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = periodw · `parmlabel` = "Period w" · `parmtype` = "int" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `hidewhen` = "{ signature != v4 }" · `tags` = ""

#### `/create_HR/noise_varonoi/pworleynoise1` — `pworleynoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq2`; 2 ← `offset2`; 4 ← `periodx`; 5 ← `periody`; 6 ← `periodz`; 7 ← `periodw`
- parms [defaults: consensus(n=4)]: `signature` = v · `four` = 1 · `pos` = 0 · `pos_u` = 0 0 · `pos_v` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_u` = 1 1 · `freq_v` = 0.5 0.5 0.5 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_u` = 0 0 · `offset_v` = 0 0 0 · `offset_v4` = 0 0 0 0 · `periodx` = 1 · `periody` = 2 · `periodz` = 2 · `periodw` = 0 · `metric` = wnoise

#### `/create_HR/noise_varonoi/aanoise2` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 0.20000000000000001 0.20000000000000001 0.20000000000000001 · `amp` = 2 · `rough` = 0.5 · `noisetype` = xnoise

#### `/create_HR/noise_varonoi/mix1` — `mix`
- inputs: 0 ← `aanoise1`; 1 ← `pworleynoise1` (out 1); 2 ← `aanoise2`
- parms [defaults: consensus(n=8)]: `signature` = v · `bias` = 0.5 · `input1` = 0 · `input2` = 1 · `input1_u` = 0 0 · `input2_u` = 1 1 · `input1_v` = 0 0 0 · `input2_v` = 1 1 1 · `input1_p` = 0 0 0 · `input2_p` = 1 1 1 · `input1_n` = 0 0 0 · `input2_n` = 1 1 1 · `input1_c` = 0 0 0 · `input2_c` = 1 1 1 · `input1_v4` = 0 0 0 0 · `input2_v4` = 1 1 1 1 · `input1_uf` = 0 · `input2_uf` = 1 · `input1_uv` = 0 0 0 · `input2_uv` = 1 1 1 · `input1_up` = 0 0 0 · `input2_up` = 1 1 1 · `input1_un` = 0 0 0 · `input2_un` = 1 1 1 · `input1_uc` = 0 0 0 · `input2_uc` = 1 1 1

#### `/create_HR/noise_varonoi/multiply1` — `multiply`
- inputs: 0 ← `input2`; 1 ← `mix1`

#### `/create_HR/noise_varonoi/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `multiply1`

#### `/create_HR/noise_varonoi/freq3` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq3 · `parmlabel` = Frequency · `parmtype` = "normal" · `floatdef` = 0 · `float3def` = 0 0 0 · `normaldef` = 5 5 5 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/offset3` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset3 · `parmlabel` = Offset · `parmtype` = "normal" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/jitter` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = jitter · `parmlabel` = Jitter · `parmtype` = "normal" · `floatdef` = 0 · `float3def` = 0 0 0 · `normaldef` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/period` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = period · `parmlabel` = Periodicity · `parmtype` = "normal" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_HR/noise_varonoi/voronoise1` — `voronoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq3`; 2 ← `offset3`; 3 ← `jitter`; 4 ← `period`
- parms [defaults: consensus(n=10)]: `signature` = n · `pos` = 0 · `pos_v` = 0 0 0 · `pos_p` = 0 0 0 · `pos_n` = 0 0 0 · `pos_c` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_v` = 1 1 1 · `freq_p` = 1 1 1 · `freq_n` = 5 5 5 · `freq_c` = 1 1 1 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_v` = 0 0 0 · `offset_p` = 0 0 0 · `offset_n` = 0 0 0 · `offset_c` = 0 0 0 · `offset_v4` = 0 0 0 0 · `jitter` = 1 · `jitter_v` = 1 1 1 · `jitter_p` = 1 1 1 · `jitter_n` = 1 1 1 · `jitter_c` = 1 1 1 · `jitter_v4` = 1 1 1 1

#### `/create_HR/noise_varonoi/ramp3` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = ramp1 · `parmlabel` = "Noise Mix" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/create_HR/noise_varonoi/mulconst1` — `mulconst`
- inputs: 0 ← `ramp3`
- parms [defaults: consensus(n=7)]: `signature` = default · `mulconst` = 0.5

#### `/create_HR/noise_varonoi/mix2` — `mix`
- inputs: 0 ← `add1`; 1 ← `voronoise1` (out 2); 2 ← `mulconst1`
- parms [defaults: consensus(n=8)]: `signature` = v · `bias` = 0.5 · `input1` = 0 · `input2` = 1 · `input1_u` = 0 0 · `input2_u` = 1 1 · `input1_v` = 0 0 0 · `input2_v` = 1 1 1 · `input1_p` = 0 0 0 · `input2_p` = 1 1 1 · `input1_n` = 0 0 0 · `input2_n` = 1 1 1 · `input1_c` = 0 0 0 · `input2_c` = 1 1 1 · `input1_v4` = 0 0 0 0 · `input2_v4` = 1 1 1 1 · `input1_uf` = 0 · `input2_uf` = 1 · `input1_uv` = 0 0 0 · `input2_uv` = 1 1 1 · `input1_up` = 0 0 0 · `input2_up` = 1 1 1 · `input1_un` = 0 0 0 · `input2_un` = 1 1 1 · `input1_uc` = 0 0 0 · `input2_uc` = 1 1 1

#### `/create_HR/noise_varonoi/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `mix2`

### Network `/create_lr` (8 nodes, context Sop)


#### `/create_lr/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../HR_MASTER_OUT

#### `/create_lr/remesh3` — `remesh`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=1)]: `group` = "" · `hard_edges` = "" · `iterations` = ƒ`ch("../../iterations")` · `recompute_normals` = "off" · `smoothing_level` = 0 · `element_sizing` = 1 1 · `target_edge` = 0.20000000000000001 · `input_pts_only` = "off" · `gradation` = ƒ`ch("../../gradation")` · `density` = ƒ`ch("../../density")` · `limit_below` = "off" · `min_edge_length` = 1.0000000000000001e-05 · `limit_above` = "off" · `max_edge_length` = 10000 · `lfs_only` = "off" · `visualize_lfs` = "off" · `lfs_ramp` = 2 · `lfs_ramp1pos` = 0 · `lfs_ramp1c` = 0 0 1 · `lfs_ramp1interp` = "linear" · `lfs_ramp2pos` = 1 · `lfs_ramp2c` = 1 0 0 · `lfs_ramp2interp` = "linear"

#### `/create_lr/switch4` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `remesh3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../remesh_on")`

#### `/create_lr/polyreduce1` — `polyreduce::2.0`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = ƒ`ch("../../percentage")` · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1.0000000000000001e-05 · `outputgeo` = 0 · `originalpoints` = "off" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `experimental` = 0 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/create_lr/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polyreduce1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/create_lr/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 2 · `paddingboundary` = "off" · `packingadvanced` = 1 · `iterations` = 4 · `resolution` = "res5" · `overlaytolerance` = 0.050000000000000003

#### `/create_lr/switch5` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../uv_layout_on")`

#### `/create_lr/normal4` — `normal` [display, render]
- inputs: 0 ← `switch5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = ƒ`ch("../../cuspangle")` · `origifzero` = "off"

### Network `/geo_outs` (3 nodes, context Driver)


#### `/geo_outs/hr_out` — `geometry`
- parms [defaults: consensus(n=3)]: `execute` = ƒ`ch("../../execute")` · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `soppath` = ../../HR_MASTER_OUT · `sopoutput` = ƒ`chs("../../sopoutput")` · `xformtype` = "none" · `mkpath` = "on" · `initsim` = "off" · `alfprogress` = "off" · `reportnetwork` = "off" · `saveretry` = 0 · `savebackground` = "on" · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostwrite` = "on" · `postwrite` = "" · `lpostwrite` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

#### `/geo_outs/lr_out` — `geometry`
- parms [defaults: consensus(n=3)]: `execute` = ƒ`ch("../../execute2")` · `executebackground` = 0 · `renderdialog` = 0 · `trange` = "off" · `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `take` = _current_ · `soppath` = ../../FL_01_LR_OUT · `sopoutput` = ƒ`chs("../../sopoutput2")` · `xformtype` = "none" · `mkpath` = "on" · `initsim` = "off" · `alfprogress` = "off" · `reportnetwork` = "off" · `saveretry` = 0 · `savebackground` = "on" · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostwrite` = "on" · `postwrite` = "" · `lpostwrite` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

#### `/geo_outs/lr_grass` — `geometry` [display, render]
- parms [defaults: consensus(n=3)]: `execute` = ƒ`ch("../../execute3")` · `executebackground` = 0 · `renderdialog` = 0 · `trange` = ƒ`ch("../../trange")` · `f` = ƒ`ch("../../f1")` ƒ`ch("../../f2")` ƒ`ch("../../f3")` · `take` = _current_ · `soppath` = ../../GRASS_OUT · `sopoutput` = ƒ`chs("../../sopoutput3")` · `xformtype` = "none" · `mkpath` = "on" · `initsim` = "off" · `alfprogress` = "off" · `reportnetwork` = "off" · `saveretry` = 0 · `savebackground` = "on" · `tprerender` = "on" · `prerender` = "" · `lprerender` = hscript · `tpreframe` = "on" · `preframe` = "" · `lpreframe` = hscript · `tpostframe` = "on" · `postframe` = "" · `lpostframe` = hscript · `tpostwrite` = "on" · `postwrite` = "" · `lpostwrite` = hscript · `tpostrender` = "on" · `postrender` = "" · `lpostrender` = hscript

### Network `/create_grass` (19 nodes, context Sop)


#### `/create_grass/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0 1 · `dist` = ƒ`ch("../../dist")` · `points` = 6 · `order` = 2

#### `/create_grass/HR_IN1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../FL_01_LR_OUT

#### `/create_grass/uvtexture1` — `texture`
- inputs: 0 ← `HR_IN1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/create_grass/attribvop3` — `attribvop`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `densityRamp` = ƒ`ch("../../densityRamp")` · `densityRamp1pos` = ƒ`ch("../../densityRamp1pos")` · `densityRamp1c` = ƒ`ch("../../densityRamp1cr")` ƒ`ch("../../densityRamp1cg")` ƒ`ch("../../densityRamp1cb")` · `densityRamp1interp` = ƒ`ch("../../densityRamp1interp")` · `densityRamp2pos` = ƒ`ch("../../densityRamp2pos")` · `densityRamp2c` = ƒ`ch("../../densityRamp2cr")` ƒ`ch("../../densityRamp2cg")` ƒ`ch("../../densityRamp2cb")` · `densityRamp2interp` = ƒ`ch("../../densityRamp2interp")` · `densityRamp3pos` = ƒ`ch("../../densityRamp3pos")` · `densityRamp3c` = ƒ`ch("../../densityRamp3cr")` ƒ`ch("../../densityRamp3cg")` ƒ`ch("../../densityRamp3cb")` · `densityRamp3interp` = ƒ`ch("../../densityRamp3interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `densityRamp`, `vex_precision`, `st`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/create_grass/y_parts` — `groupcreate`
- inputs: 0 ← `attribvop3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = ƒ`ch("../grass_grps/dirx")` ƒ`ch("../grass_grps/diry")` ƒ`ch("../grass_grps/dirz")` · `angle` = ƒ`ch("../grass_grps/angle")`

#### `/create_grass/color1` — `color`
- inputs: 0 ← `y_parts`
- parms: `group` = y_parts · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_grass/grass_grps` — `groupcreate`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = ƒ`ch("../../dirx")` ƒ`ch("../../diry")` ƒ`ch("../../dirz")` · `angle` = ƒ`ch("../../angle")`

#### `/create_grass/color2` — `color`
- inputs: 0 ← `grass_grps`
- parms: `group` = grass_grps · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/create_grass/switch7` — `switch`
- inputs: 0 ← `attribvop3`; 1 ← `color1`; 2 ← `color2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../parm2")`

#### `/create_grass/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `switch7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = density · `class1` = "point" · `type1` = "float" · `precision1` = "32" · `value1v` = ƒ`$CR` 0 0 0 · `string1` = ""

#### `/create_grass/DENSITY_VIS` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/create_grass/normal1` — `normal`
- inputs: 0 ← `DENSITY_VIS`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "off"

#### `/create_grass/scatter1` — `scatter::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../../npts")` · `usedensityattrib` = "on" · `seed` = 0 · `relaxiterations` = 1 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = ""

#### `/create_grass/copytopoints1` — `copytopoints`
- inputs: 0 ← `line1`; 1 ← `scatter1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/create_grass/uvtexture2` — `texture`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "z" · `coord` = "point" · `s` = 1 1 1

#### `/create_grass/convert1` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/create_grass/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEX` 1

#### `/create_grass/attribvop5` — `attribvop`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `color_ramp` = ƒ`ch("../../color_ramp")` · `color_ramp1pos` = ƒ`ch("../../color_ramp1pos")` · `color_ramp1c` = ƒ`ch("../../color_ramp1cr")` ƒ`ch("../../color_ramp1cg")` ƒ`ch("../../color_ramp1cb")` · `color_ramp1interp` = ƒ`ch("../../color_ramp1interp")` · `noise_ramp` = ƒ`ch("../../noise_ramp3")` · `noise_ramp1pos` = ƒ`ch("../../noise_ramp3_1pos")` · `noise_ramp1value` = ƒ`ch("../../noise_ramp3_1value")` · `noise_ramp1interp` = ƒ`ch("../../noise_ramp3_1interp")` · `width_ramp` = ƒ`ch("../../width_ramp")` · `width_ramp1pos` = ƒ`ch("../../width_ramp1pos")` · `width_ramp1value` = ƒ`ch("../../width_ramp1value")` · `width_ramp1interp` = ƒ`ch("../../width_ramp1interp")` · `destmin` = ƒ`ch("../../destmin")` · `destmax` = ƒ`ch("../../destmax")` · `freq` = ƒ`ch("../../freq61")` ƒ`ch("../../freq62")` ƒ`ch("../../freq63")` · `offset` = ƒ`ch("../../offset61")` ƒ`ch("../../offset62")` ƒ`ch("../../offset63")` · `maxoctave` = ƒ`ch("../../maxoctave4")` · `flow` = ƒ`ch("../../flow")` · `flowrate` = ƒ`ch("../../flowrate")` · `advect` = ƒ`ch("../../advect")` · `destmax2` = 3 ƒ`ch("destmax21")` ƒ`ch("destmax21")` · `color_ramp2pos` = ƒ`ch("../../color_ramp2pos")` · `color_ramp2c` = ƒ`ch("../../color_ramp2cr")` ƒ`ch("../../color_ramp2cg")` ƒ`ch("../../color_ramp2cb")` · `color_ramp2interp` = ƒ`ch("../../color_ramp2interp")` · `noise_ramp2pos` = ƒ`ch("../../noise_ramp3_2pos")` · `noise_ramp2value` = ƒ`ch("../../noise_ramp3_2value")` · `noise_ramp2interp` = ƒ`ch("../../noise_ramp3_2interp")` · `width_ramp2pos` = ƒ`ch("../../width_ramp2pos")` · `width_ramp2value` = ƒ`ch("../../width_ramp2value")` · `width_ramp2interp` = ƒ`ch("../../width_ramp2interp")` · `noise_ramp3pos` = ƒ`ch("../../noise_ramp3_3pos")` · `noise_ramp3value` = ƒ`ch("../../noise_ramp3_3value")` · `noise_ramp3interp` = ƒ`ch("../../noise_ramp3_3interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `color_ramp`, `noise_ramp`, `width_ramp`, `destmin`, `destmax`, `freq`, `offset`, `rough`, `maxoctave`, `flow`, `flowrate`, `advect`, `bw_ramp`, `destmin2`, `destmax2`, `vex_precision`, `st`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/create_grass/polywire1` — `polywire` [display, render]
- inputs: 0 ← `attribvop5`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`$WIDTH` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = 3 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

### Network `/create_grass/attribvop3` (4 nodes, context Vop)


#### `/create_grass/attribvop3/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/create_grass/attribvop3/uvcoords1` — `uvcoords::2.0`

#### `/create_grass/attribvop3/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 2)
- parms [defaults: consensus(n=86)]: `parmname` = densityRamp · `parmlabel` = Density · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/create_grass/attribvop3/geometryvopoutput1` — `geometryvopoutput`
- inputs: 3 ← `ramp1`

### Network `/create_grass/attribvop5` (26 nodes, context Vop)


#### `/create_grass/attribvop5/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/create_grass/attribvop5/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 3.1000000000000001 3.1000000000000001 3.1000000000000001 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_grass/attribvop5/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_grass/attribvop5/uvcoords1` — `uvcoords::2.0`

#### `/create_grass/attribvop5/ramp2` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = noise_ramp · `parmlabel` = "Noise Ramp" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/create_grass/attribvop5/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_grass/attribvop5/maxoctave` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = maxoctave · `parmlabel` = "Max Octaves" · `parmtype` = "int" · `floatdef` = 0 · `intdef` = 8 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `rangeint` = 1 32 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_grass/attribvop5/flow` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flow · `parmlabel` = Flow · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_grass/attribvop5/flowrate` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = flowrate · `parmlabel` = "Flow Rate" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_grass/attribvop5/advect` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = advect · `parmlabel` = Self-Advection · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_grass/attribvop5/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `ramp2`; 4 ← `rough`; 5 ← `maxoctave`; 6 ← `flow`; 7 ← `flowrate`; 8 ← `advect`
- parms [defaults: consensus(n=26)]: `signature` = vv · `freq_ff` = 1 · `freq` = 3.1000000000000001 3.1000000000000001 3.1000000000000001 · `freq_fp` = 1 1 1 1 · `amp` = 1 · `rough` = 0 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/create_grass/attribvop5/destmin2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmin2 · `parmlabel` = "Noise Min" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_grass/attribvop5/destmax2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmax2 · `parmlabel` = "Noise Max" · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_grass/attribvop5/fit2` — `fit`
- inputs: 0 ← `aaflownoise1`; 3 ← `destmin2`; 4 ← `destmax2`
- parms [defaults: consensus(n=86)]: `signature` = v · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/create_grass/attribvop5/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `fit2`

#### `/create_grass/attribvop5/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = color_ramp · `parmlabel` = "Color Ramp" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/create_grass/attribvop5/ramp4` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = bw_ramp · `parmlabel` = "Color Ramp" · `ramptype` = "rgb" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/create_grass/attribvop5/random1` — `random`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=6)]: `signature` = vc · `pos` = 0 · `pos_i` = 0 · `pos_v1d` = 0 0 0 · `pos_p1d` = 0 0 0 · `pos_n1d` = 0 0 0 · `pos_c1d` = 0 0 0 · `pos_v41d` = 0 0 0 0 · `pos_uf1d` = 0 · `pos_uv1d` = 0 0 0 · `pos_up1d` = 0 0 0 · `pos_un1d` = 0 0 0 · `pos_uc1d` = 0 0 0 · `roundtoint` = "on"

#### `/create_grass/attribvop5/multiply1` — `multiply`
- inputs: 0 ← `ramp4`; 1 ← `random1`

#### `/create_grass/attribvop5/switch1` — `switch`
- inputs: 1 ← `ramp1`; 2 ← `multiply1`
- parms [defaults: consensus(n=9)]: `outofbounds` = "last"

#### `/create_grass/attribvop5/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`; 3 ← `switch1`

#### `/create_grass/attribvop5/ramp3` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = width_ramp · `parmlabel` = Width · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/create_grass/attribvop5/destmin` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmin · `parmlabel` = "Width Min" · `parmtype` = "float" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_grass/attribvop5/destmax` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmax · `parmlabel` = "Width Max" · `parmtype` = "float" · `floatdef` = 0.10000000000000001 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/create_grass/attribvop5/fit1` — `fit`
- inputs: 0 ← `ramp3`; 3 ← `destmin`; 4 ← `destmax`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 0.10000000000000001

#### `/create_grass/attribvop5/bind1` — `bind`
- inputs: 0 ← `fit1`
- parms [defaults: consensus(n=51)]: `parmname` = width · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

## Code (wrangles, Python, multi-line strings) in full
