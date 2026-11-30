# VDBBooleans 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Volume/AB.VDBBooleans.1.0.hda`
- extracted: `C:/abtmp/mx/VDBBooleans_1.0/AB_8_8Sop_1VDBooleans_8_81.0`
- operator: `AB::VDBooleans::1.0` label "VDB Booleans"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 15
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`block_begin` 2, `vdbfrompolygons` 2, `attribrandomize` 1, `torus` 1, `sphere` 1, `copy` 1, `block_end` 1, `vdbcombine` 1, `convertvdb` 1, `vdbsmooth` 1, `scatter::2.0` 1, `remesh::2.0` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (14 nodes, context Sop)


#### `/torus1` — `torus`
- parms [defaults: consensus(n=2)]: `type` = "poly" · `surftype` = "quads" · `orient` = "y" · `rad` = 1 0.5 · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `rows` = 30 · `cols` = 50 · `imperfect` = "on" · `orderu` = 4 · `orderv` = 4 · `angleu` = 0 360 · `anglev` = 0 360 · `closeu` = "on" · `closev` = "on" · `capu` = "off" · `capv` = "off"

#### `/scatter1` — `scatter::2.0`
- inputs: 0 ← `torus1`
- parms [defaults: consensus(n=36)]: `npts` = 100 · `usedensityattrib` = "off" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `scatter1`
- parms: `name` = pscale · `min` = 0.10000000000000001 0.10000000000000001 0.10000000000000001 0 · `max` = 2 2 2 1 · `valuetype` = "float" · `values` = 4 · `seed` = 1877 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/sphere1` — `sphere`
- parms: `type` = "prim" · `surftype` = "quads" · `rad` = 0.10000000000000001 0.10000000000000001 0.10000000000000001 · `orient` = "y" · `freq` = 2 · `rows` = 10 · `cols` = ƒ`ch("rows")` · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/copy1` — `copy`
- inputs: 0 ← `sphere1`; 1 ← `attribrandomize1`
- parms [defaults: consensus(n=38)]: `ncy` = 1 · `copyg` = copyGroup`$CY`_`$TPT` · `stamp` = "off" · `param1` = "" · `setpt` = *,^v,^Alpha · `mulpt` = Alpha · `addpt` = v

#### `/vdbfrompolygons1` — `vdbfrompolygons`
- inputs: 0 ← `torus1`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.01 · `group` = "" · `builddistance` = "on" · `distancename` = surface · `buildfog` = "off" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "off" · `unsigneddist` = "off" · `numattrib` = 0

#### `/block_begin1` — `block_begin`
- inputs: 0 ← `vdbfrompolygons1`
- parms [defaults: consensus(n=646)]: `method` = "feedback" · `blockpath` = ../foreach_end2

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `copy1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/vdbfrompolygons2` — `vdbfrompolygons`
- inputs: 0 ← `foreach_begin2`; 1 ← `vdbfrompolygons1`
- parms [defaults: consensus(n=16)]: `voxelsize` = 0.10000000000000001 · `group` = "" · `builddistance` = "on" · `distancename` = surface · `buildfog` = "off" · `fogname` = density · `useworldspaceunits` = "off" · `exteriorbandvoxels` = 3 · `interiorbandvoxels` = 3 · `exteriorband` = 1 · `interiorband` = 1 · `fillinterior` = "off" · `unsigneddist` = "off" · `numattrib` = 0

#### `/vdbcombine1` — `vdbcombine`
- inputs: 0 ← `block_begin1`; 1 ← `vdbfrompolygons2`
- parms [defaults: consensus(n=2)]: `agroup` = "" · `bgroup` = "" · `collation` = pairs · `operation` = "sdfdifference" · `amult` = 1 · `bmult` = 1 · `resample` = "btoa" · `resampleinterp` = "linear" · `deactivate` = "off" · `bgtolerance` = 0 · `prunedegenerate` = "off" · `prune` = "on" · `tolerance` = 0 · `flood` = "off"

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `vdbcombine1`
- parms [defaults: consensus(n=527)]: `method` = "feedback" · `class` = "primitive" · `useattrib` = "off" · `attrib` = name · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/vdbsmooth1` — `vdbsmooth`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=4)]: `group` = "" · `mask` = "on" · `maskname` = "" · `operation` = mean · `worldunits` = "off" · `radius` = 2 · `worldradius` = 0.10000000000000001 · `iterations` = 4 · `invert` = "off" · `minmask` = 0 · `maxmask` = 1

#### `/convertvdb1` — `convertvdb`
- inputs: 0 ← `vdbsmooth1`
- parms [defaults: consensus(n=9)]: `group` = "" · `conversion` = "poly" · `vdbclass` = "none" · `vdbtype` = none · `vdbprecision` = none · `splitdisjointvolumes` = "off" · `isovalue` = 0 · `fogisovalue` = 0.5 · `adaptivity` = 0 · `computenormals` = "off" · `internaladaptivity` = 0 · `transferattributes` = "off" · `sharpenfeatures` = "off" · `edgetolerance` = 0.5 · `surfacegroup` = surface_polygons · `interiorgroup` = interior_polygons · `seamlinegroup` = seam_polygons · `seampoints` = seam_points · `surfacemask` = "on" · `surfacemaskname` = "" · `surfacemaskoffset` = 0 · `invertmask` = "off" · `adaptivityfield` = "off" · `adaptivityfieldname` = "" · `prune` = "on" · `tolerance` = 0 · `flood` = "on" · `activateinsidesdf` = "on"

#### `/remesh1` — `remesh::2.0` [display, render]
- inputs: 0 ← `convertvdb1`
- parms [defaults: consensus(n=8)]: `group` = "" · `hard_edges` = "" · `hardenuvseams` = "off" · `uvattriv` = uv · `meshing` = 0 · `iterations` = 2 · `smoothing` = 0.10000000000000001 · `inputptsonly` = "off" · `detachfromnongroup` = "off" · `recomputenormals` = "on" · `sizinggroup` = 0 · `sizing` = "adaptive" · `targetsize` = 0.20000000000000001 · `usemaxsize` = "off" · `maxsize` = 0.10000000000000001 · `useminsize` = "off" · `minsize` = 0.10000000000000001 · `density` = 1 · `gradation` = 0.25 · `sizingattribs` = 0 · `usemeshsizeattrib` = "off" · `meshsizeattrib` = targetmeshsize · `useminsizeattrib` = "off" · `minsizeattrib` = minmeshsize · `usemaxsizeattrib` = "off" · `maxsizeattrib` = maxmeshsize · `outputattribs` = 0 · `useouthardedgesgroup` = "off" · `outhardedgesgroup` = hardedges · `useoutmeshsizeattrib` = "off" · `outmeshsizeattrib` = meshsize · `useoutmeshqualityattrib` = "off" · `outmeshqualityattrib` = meshquality

## Code (wrangles, Python, multi-line strings) in full
