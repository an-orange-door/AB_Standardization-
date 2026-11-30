# ChainGenerator 3.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.ChainGenerator.3.0.hda`
- extracted: `C:/abtmp/mx/ChainGenerator_3.0/AB_8_8Sop_1ChainGenerator_8_83.0`
- operator: `AB::ChainGenerator::3.0` label "AB Chain Generator"
- inputlabel 1 Curve Input
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 43
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `link_segs` "Link Number" integer · default `50` · range `1! 100`
- `divu` "U Divisions" integer · default `0` · range `0! 5`
- `divv` "V Divisions" integer · default `0` · range `0! 5`
- `type` "Add Normals to" ordinal · default `typevertex` · menu: 0 `typepoint` Points, 1 `typevertex` Vertices, 2 `typeprim` Primitives, 3 `typedetail` Detail
- `cuspangle` "Cusp Angle" float · default `60` · range `0! 180!`
- `method` "Weighting Method" integer · default `1` · range `0! 2!` · menu: 0 `uniform` Each Vertex Equally, 1 `angle` By Vertex Angle, 2 `area` By Face Area
- `uvlayout_on` "UV Layout" toggle · default `0`

## Node type census

`attribwrangle` 4, `xform` 4, `null` 4, `fuse` 3, `convert` 3, `knife` 2, `carve` 2, `switch` 2, `block_begin` 2, `copytopoints` 1, `object_merge` 1, `resample` 1, `subnet` 1, `torus` 1, `merge` 1, `skin` 1, `texture` 1, `uvtransform` 1, `normal` 1, `polysoup` 1, `pack` 1, `uvlayout::2.0` 1, `attribdelete` 1, `circle` 1, `block_end` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (20 nodes, context Sop)


#### `/INPUT_1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CURVE_OUT` — `null`
- inputs: 0 ← `INPUT_1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 1 · `order` = 4 · `divs` = 200 · `arc` = "closed" · `angle` = 0 360

#### `/switch4` — `switch`
- inputs: 0 ← `CURVE_OUT`; 1 ← `circle1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`npoints("../INPUT_1/") == 0`

#### `/resample1` — `resample`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../link_segs")`

#### `/compute_tangent` — `attribwrangle`
- inputs: 0 ← `resample1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/compute_parallel_frame` — `attribwrangle`
- inputs: 0 ← `compute_tangent`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/chain_piece_in` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../link_01/LINK_OUT

#### `/transform4` — `xform`
- inputs: 0 ← `chain_piece_in`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.5800000000000001

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `compute_parallel_frame`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/copytopoints1` — `copytopoints`
- inputs: 0 ← `transform4`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=54)]: `targetgroup` = ""

#### `/link_01` — `subnet`

#### `/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/uvlayout1` — `uvlayout::2.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=16)]: `uvattr` = uv · `groupparams` = 0 · `group` = "" · `packbetween` = "off" · `additionalseams` = "" · `packingstyle` = 0 · `packing` = "oneframe" · `scale` = 1 · `padding` = 1 · `paddingboundary` = "off" · `packincavities` = "on" · `bboxcenter` = 0.5 0.5 · `bboxsize` = 1 1 · `transformations` = 0 · `correctareas` = "off" · `axisalignislands` = "on" · `optimizations` = 0 · `rotations` = 4 · `iterations` = 1 · `randseed` = 5489 · `advanced` = 0 · `resolution` = "res3" · `uvtolerance` = 1.0000000000000001e-05 · `scaletolerance` = 0.0050000000000000001

#### `/switch_layout_uvs` — `switch`
- inputs: 0 ← `foreach_end1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../uvlayout_on")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch_layout_uvs`
- parms: `ptdel` = "orient pscale tangent"

#### `/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `attribdelete1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `seed_Link_Color` = 1 · `Link_Color1pos` = 0 · `Link_Color1c` = 0.05000000074505806 0.05000000074505806 0.05000000074505806 · `Link_Color1interp` = "linear" · `Link_Color2pos` = 1 · `Link_Color2c` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `Link_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `seed_Link_Color`, `Link_Color`

#### `/OUT` — `null` [display, render]
- inputs: 0 ← `attribwrangle3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/link_01` (22 nodes, context Sop)


#### `/link_01/torus1` — `torus`
- parms [defaults: consensus(n=2)]: `type` = "poly" · `surftype` = "quads" · `orient` = "y" · `rad` = 1 0.5 · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `rows` = 6 · `cols` = 6 · `imperfect` = "on" · `orderu` = 4 · `orderv` = 4 · `angleu` = 0 360 · `anglev` = 0 360 · `closeu` = "on" · `closev` = "on" · `capu` = "off" · `capv` = "off"

#### `/link_01/knife1` — `knife`
- inputs: 0 ← `torus1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/link_01/transform1` — `xform`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../transform2/tx")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/link_01/knife2` — `knife`
- inputs: 0 ← `torus1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/link_01/transform2` — `xform`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=3618)]: `t` = 1.1000000000000001 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/link_01/fuse1` — `fuse`
- inputs: 0 ← `transform2`

#### `/link_01/fuse2` — `fuse`
- inputs: 0 ← `transform1`

#### `/link_01/convert1` — `convert`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/link_01/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsv` = 16 · `allubreakpoints` = "off"

#### `/link_01/convert2` — `convert`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/link_01/carve2` — `carve`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsv` = ƒ`ch("../carve1/divsv")` · `allubreakpoints` = "off"

#### `/link_01/merge2` — `merge`
- inputs: 0 ← `carve1`; 1 ← `carve2`

#### `/link_01/skin1` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `closev` = "wv" · `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/link_01/uvtexture1` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "z" · `coord` = "vertex" · `s` = 1 1 1

#### `/link_01/convert3` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../divu")` · `divv` = ƒ`ch("../../divv")` · `orderu` = 4

#### `/link_01/uvtransform1` — `uvtransform`
- inputs: 0 ← `convert3`
- extra files (locked/stashed data?): uvtransform1.gdelta
- parms [defaults: consensus(n=14)]: `group` = "" · `grouptype` = "guess" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = ƒ`-$XMIN` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`1/$SIZEY` 1 · `shear` = 0 0 0 · `p` = ƒ`$XMIN` ƒ`$YMIN` ƒ`$CEZ` · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state"

#### `/link_01/transform3` — `xform`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`1/max(max(bbox(opinputpath(".",0), D_XSIZE), bbox(opinputpath(".",0), D_YSIZE) ), bbox(opinputpath(".",0), D_ZSIZE))` · `updatenmls` = "on"

#### `/link_01/fuse3` — `fuse`
- inputs: 0 ← `transform3`

#### `/link_01/normal1` — `normal`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=907)]: `type` = ƒ`ch("../../type")` · `cuspangle` = ƒ`ch("../../cuspangle")` · `method` = ƒ`ch("../../method")` · `origifzero` = "off"

#### `/link_01/polysoup1` — `polysoup`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=2)]: `group` = "" · `ignoreattribs` = "off" · `ignoregroups` = "off" · `minpolys` = 1 · `convex` = "off" · `usemaxsides` = "on" · `maxsides` = 3 · `mergeverts` = "on"

#### `/link_01/pack1` — `pack`
- inputs: 0 ← `polysoup1`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "off" · `packedfragments` = "on" · `transfer_attributes` = * · `transfer_groups` = *

#### `/link_01/LINK_OUT` — `null` [display, render]
- inputs: 0 ← `pack1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full

### `/compute_tangent` · `snippet` (attribwrangle)
```c
// compute tangents at each point

// grab the next point by walking on the half Edge
int halfEdge = pointhedge(0,@ptnum);
vector nextP = attrib(0,'point','P',hedge_dstpoint(0,halfEdge));

// get edge Vector
vector edgeVector = nextP-@P;
// expection for end point
if (halfEdge==-1){edgeVector={0,0,0};}

// create attributes
f@pscale = length(edgeVector);
v@tangent = normalize(edgeVector);
p@orient; // this vector4 quaternion will be specified in the next node.
```

### `/compute_parallel_frame` · `snippet` (attribwrangle)
```c
// compute parallel frame node

// include math.h is only for using PI
#include "math.h"

// get number of points in the input geometry
int n = npoints(0);

// first point orientation is arbitrary
vector xaxis = {1,0,0};
vector tangent = attrib(0,"point","tangent",0);
vector rotaxis = normalize(cross(xaxis,tangent));
float rotangle = acos(dot(xaxis,tangent));
vector4 orientQ = quaternion(rotangle,rotaxis);
// save orientation in the point for the copy node
setpointattrib(geoself(),"orient",0,orientQ);

// parallel transport
int currPoint = 0;
vector4 cumQ=orientQ; // total rotation
do{
  // for every next point, rotate a little more 
  
  // grab next point
  int halfEdge = pointhedge(0,currPoint);
  int nextPoint = hedge_dstpoint(0,halfEdge);
  if (nextPoint==-1){break;}// end point
  
  // get tangents
  vector currTan = attrib(0,"point","tangent",currPoint);
  vector nextTan = attrib(0,"point","tangent",nextPoint);
  
  // prepare rotation
  rotaxis = normalize(cross(currTan,nextTan));
  rotangle = acos(dot(currTan,nextTan));
  orientQ = quaternion(rotangle,rotaxis);
  cumQ = qmultiply(orientQ,cumQ);
  
  // optional: additional twist by PI/2 for interlocking rings on closed curves
  vector4 R = quaternion(PI/2,nextTan);
  cumQ = qmultiply(R,cumQ);
  
  // store result
  setpointattrib(geoself(),"orient",nextPoint,cumQ);
  
  // advance one point in the loop
  currPoint = nextPoint;
}while(currPoint!=0);
```

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle3` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("seed_Link_Color"));
v@Cd=vector(chramp('Link_Color', r));
```
