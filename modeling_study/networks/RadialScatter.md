# RadialScatter 1.5 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.RadialScatter.1.5.hda`
- extracted: `C:/abtmp/mx/RadialScatter_1.5/AB_8_8Sop_1RadialScatter_8_81.5`
- operator: `AB::RadialScatter::1.5` label "AB Radial Scatter"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 20
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `gradient` "Gradient" ramp_flt · default `5` · range `1! 10`
- `scale` "Uniform Scale" float · default `1` · range `0 10`
- `divs` "Divisions" integer · default `100` · range `1! 50`
- `minedgelength` "Minimum Edge Length" float · default `0.00011` · range `0.0001 0.1`
- `minangle` "Minimum Angle" float · default `89` · range `0! 30`
- `maxnewpts` "Maximum New Points" integer · default `15000` · range `0! 20000`
- `randseed` "Random Seed" integer · default `5678` · range `0 10`
- `npts` "Force Total Count" integer · default `4329` · range `1 100000`
- `emergencylimit` "Max Points" integer · default `1e+06` · range `1000 1e+07`
- `seed` "Global Seed" float · default `0` · range `0 10`
- `relaxiterations` "Relax Iterations" integer · default `10` · range `0! 100`
- `scaleradiiby` "Scale Radii By" float · default `1` · range `0! 2`
- `maxradius` "Max Relax Radius" float · default `10` · range `0! 100`

## Node type census

`parameter` 2, `vectofloat` 2, `attribvop` 1, `length` 1, `subtract` 1, `fit` 1, `rampparm` 1, `bind` 1, `aanoise` 1, `add` 1, `floattovec` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `circle` 1, `triangulate2d::3.0` 1, `scatter::2.0` 1, `null` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (5 nodes, context Sop)


#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../scale")` · `order` = 4 · `divs` = ƒ`ch("../divs")` · `arc` = "closed" · `angle` = 0 360

#### `/triangulate2d1` — `triangulate2d::3.0`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=2)]: `points` = "" · `planepossrc` = "fitplane" · `origin` = 0 0 0 · `dist` = 0 · `dir` = 0 1 0 · `pos2attrib` = "" · `options` = 0 · `useconstredges` = "off" · `constredges` = "" · `useconstrpolys` = "off" · `constrpolys` = "" · `ignorepolybridges` = "off" · `usesilhouettepolys` = "off" · `silhouettepolys` = "" · `allowconstrsplit` = "on" · `useexactconstruction` = "off" · `ignorenonconstrpts` = "off" · `outsideremoval` = 0 · `removefromconvexhull` = "off" · `removefromconstrpolys` = "off" · `removeoutsidesilhouette` = "off" · `refinement` = 0 · `refine` = "on" · `allowrefineonstrsplit` = "on" · `encroachangle` = 180 · `minangle` = ƒ`ch("../minangle")` · `trianglesize` = "unrestricted" · `maxarea` = 10000 · `targetedgelength` = 100 · `minedgelength` = ƒ`ch("../minedgelength")` · `maxnewpts` = ƒ`ch("../maxnewpts")` · `lloydsteps` = 0 · `allowmovinginteriorpts` = "off" · `outputgeo` = 0 · `restorepos` = "off" · `keepprims` = "off" · `updatenmls` = "on" · `removeunusedpoints` = "on" · `removeduplicatepoints` = "on" · `outputgrps` = 0 · `usecontrsplitptgrp` = "off" · `constrsplitptgrp` = constrsplitpts · `useconstrdedges` = "off" · `constrdedges` = constrdedges · `randseed` = ƒ`ch("../randseed")`

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `triangulate2d1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `gradient` = ƒ`ch("../gradient")` · `gradient1pos` = ƒ`ch("../gradient1pos")` · `gradient1value` = ƒ`ch("../gradient1value")` · `gradient1interp` = ƒ`ch("../gradient1interp")` · `gradient2pos` = ƒ`ch("../gradient2pos")` · `gradient2value` = ƒ`ch("../gradient2value")` · `gradient2interp` = ƒ`ch("../gradient2interp")` · `gradient3pos` = ƒ`ch("../gradient3pos")` · `gradient3value` = ƒ`ch("../gradient3value")` · `gradient3interp` = ƒ`ch("../gradient3interp")` · `gradient4pos` = ƒ`ch("../gradient4pos")` · `gradient4value` = ƒ`ch("../gradient4value")` · `gradient4interp` = ƒ`ch("../gradient4interp")` · `gradient5pos` = ƒ`ch("../gradient5pos")` · `gradient5value` = ƒ`ch("../gradient5value")` · `gradient5interp` = ƒ`ch("../gradient5interp")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `radius`, `center`, `gradient`, `P`, `v`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `force`, `life`, `age`, `Cd`, `N`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `vex_precision`, `vexsnippet`, `vex_strict`, `vex_exportlist`

#### `/scatter2` — `scatter::2.0`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=36)]: `npts` = ƒ`ch("../npts")` · `usedensityattrib` = "on" · `emergencylimit` = ƒ`ch("../emergencylimit")` · `seed` = ƒ`ch("../seed")` · `relaxiterations` = ƒ`ch("../relaxiterations")` · `scaleradiiby` = ƒ`ch("../scaleradiiby")` · `maxradius` = ƒ`ch("../maxradius")` · `vertattribs` = ""

#### `/OUT` — `null` [display, render]
- inputs: 0 ← `scatter2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/attribvop1` (14 nodes, context Vop)


#### `/attribvop1/parm1` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = radius · `parmlabel` = Radius · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/parm2` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = center · `parmlabel` = Center · `parmtype` = "vector" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = sop · `invisible` = "off" · `tags` = ""

#### `/attribvop1/subtract1` — `subtract`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `parm2`

#### `/attribvop1/length1` — `length`
- inputs: 0 ← `subtract1`
- parms [defaults: consensus(n=4)]: `signature` = default · `vec` = 1 1 1 · `vec_u` = 1 1 · `vec_p` = 1 1 1 · `vec_n` = 1 1 1 · `vec_v4` = 1 1 1 1 · `vec_uv` = 1 1 1 · `vec_up` = 1 1 1 · `vec_un` = 1 1 1

#### `/attribvop1/fit1` — `fit`
- inputs: 0 ← `length1`; 2 ← `parm1`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `fit1`
- parms [defaults: consensus(n=86)]: `parmname` = gradient · `parmlabel` = Gradient · `ramptype` = "flt" · `rampbasisdefault` = catmull-rom · `rampshowcontrolsdefault` = "off" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/attribvop1/bind1` — `bind`
- inputs: 0 ← `ramp1`
- parms [defaults: consensus(n=51)]: `parmname` = density · `parmtype` = "float" · `overridetype` = "off" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = sop

#### `/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=111)]: `signature` = default · `freq` = 1 1 1 · `amp` = -0.29999999999999999 · `rough` = 0.5

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `aanoise1`

#### `/attribvop1/floattovec1` — `floattovec`
- inputs: 1 ← `vectofloat1` (out 1)

#### `/attribvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/attribvop1/vectofloat2` — `vectofloat`

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`

## Code (wrangles, Python, multi-line strings) in full
