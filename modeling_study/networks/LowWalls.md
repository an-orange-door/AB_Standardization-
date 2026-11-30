# LowWalls 1.1 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.LowWalls.1.1.hda`
- extracted: `C:/abtmp/mx/LowWalls_1.1/AB_8_8Sop_1LowWalls_8_81.1`
- operator: `AB::LowWalls::1.1` label "AB Walls Low"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 282
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `WallStyle` "Wall Style" ordinal · default `1` · menu: 0 `0` Flat Top, 1 `1` Curved Top
- `UVLayoutOn` "UV Layout " toggle · default `0`
- `WallLength` "Wall Length" float · default `10` · range `0.01 10`
- `PostWidth` "Post Width" float · default `0.5` · range `0.001 4`
- `PostHeight` "Post Height" float · default `2.5` · range `0.0001! 4`
- `PostDepth` "Post Width" float · default `0.75` · range `0.001! 2`
- `wallCurveHeight1` "Center Curve Height" float · default `-2` · range `-2! 3!`

## Node type census

`delete` 26, `polyextrude::2.0` 24, `merge` 19, `xform` 15, `null` 13, `groupcreate` 11, `color` 10, `knife` 10, `object_merge` 8, `output` 8, `subnet` 7, `uvlayout::3.0` 6, `attribdelete` 6, `groupdelete` 6, `skin` 6, `uvunwrap` 5, `normal` 5, `attribcreate::2.0` 5, `copytopoints::2.0` 5, `switch` 5, `fuse::2.0` 4, `convert` 4, `reverse` 4, `sweep::2.0` 4, `polybevel::3.0` 3, `attribvop` 3, `geometryvopglobal::2.0` 3, `geometryvopoutput` 3, `box` 3, `attribrandomize` 3, `line` 3, `grid` 3, `copyxform` 3, `attribpromote` 2, `add` 2, `texture` 2, `resample` 2, `carve` 2, `polyfill` 2, `uvtransform::2.0` 2, `attribwrangle` 2, `scatter::2.0` 1, `subdivide` 1, `vectofloat` 1, `bind` 1, `pworleynoise` 1, `displacenml` 1, `normalize` 1, `boolean::2.0` 1, `divide` 1, `uvcoords::2.0` 1, `rampparm` 1, `fit` 1, `parameter` 1, `floattovec` 1, `grouprange` 1, `edit` 1, `clean` 1, `curve` 1, `blast` 1, `mirror` 1, `join` 1, `ends` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (22 nodes, context Sop)


#### `/CreatePosts` — `subnet`

#### `/CreateGate` — `subnet`

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CreatePosts/PostBaseOut

#### `/copy1` — `copyxform`
- inputs: 0 ← `object_merge3`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`-ch("../CreateWall_001/box2/sizex")-ch("../CreatePosts/CreatePostBase/box1/sizex")` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = copyGroup · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../PostsOut

#### `/copy3` — `copyxform`
- inputs: 0 ← `object_merge4`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 3 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`-ch("../CreateWall_001/box2/sizex")-ch("../CreatePosts/CreatePostBase/box1/sizex")` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = post · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `copy3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 4 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CreateWall_001/OUT_WALL

#### `/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../CreateWall_002/OUT_WALL

#### `/switch2` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../WallStyle")`

#### `/copy2` — `copyxform`
- inputs: 0 ← `switch2`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`-ch("../WallLength") - ch("../PostWidth")` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "on" · `newgroupprefix` = wall · `docopyattrib` = "on" · `copyattrib` = copynum

#### `/merge1` — `merge`
- inputs: 0 ← `uvlayout1`; 1 ← `copy2`

#### `/CreateWall_001` — `subnet`

#### `/CreateWallOut_001` — `null`
- inputs: 0 ← `CreateWall_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PostsOut` — `null`
- inputs: 0 ← `CreatePosts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=301)]: `group` = wall1 · `t` = 1 0 0 · `s` = 1 1 1

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvtransform1`
- parms: `vtxdel` = Cd · `primdel` = "* copynum" · `dtldel` = *

#### `/CreateWall_002` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `wallCurveHeight1` = ƒ`ch("../wallCurveHeight1")` · `sideSize` = 0.961
- spare parms: `label1`, `label2`, `label3`, `label4`, `wallCurveHeight1`, `sideSize`

#### `/CreateWallOut_002` — `null`
- inputs: 0 ← `CreateWall_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/OUT_post` — `null`
- inputs: 0 ← `CreateGate`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/output1` — `output` [display, render]
- inputs: 0 ← `copy1`
- parms: `outputidx` = 1

### Network `/CreatePosts` (10 nodes, context Sop)


#### `/CreatePosts/CreatePostBase` — `subnet`

#### `/CreatePosts/PostBaseOut` — `null`
- inputs: 0 ← `CreatePostBase`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePosts/CreatePost_001` — `subnet`

#### `/CreatePosts/PostOut_001` — `null`
- inputs: 0 ← `CreatePost_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePosts/CreatePost_002` — `subnet`

#### `/CreatePosts/PostOut_002` — `null`
- inputs: 0 ← `CreatePost_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePosts/PostIn_001` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PostOut_001

#### `/CreatePosts/PostIn_002` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PostOut_002

#### `/CreatePosts/switch1` — `switch`
- inputs: 0 ← `PostIn_001`; 1 ← `PostIn_002`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreatePosts/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/CreatePosts/CreatePostBase` (5 nodes, context Sop)


#### `/CreatePosts/CreatePostBase/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`ch("../../../PostWidth")` ƒ`ch("../../../PostHeight")` ƒ`ch("../../../PostDepth")` · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreatePosts/CreatePostBase/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePosts/CreatePostBase/main_base` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreatePosts/CreatePostBase/topExt1` — `groupcreate`
- inputs: 0 ← `main_base`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreatePosts/CreatePostBase/output0` — `output` [display, render]
- inputs: 0 ← `topExt1`
- parms: `outputidx` = 0

### Network `/CreatePosts/CreatePost_001` (28 nodes, context Sop)


#### `/CreatePosts/CreatePost_001/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../PostBaseOut

#### `/CreatePosts/CreatePost_001/ext_inset1` — `polyextrude::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=2149)]: `group` = topExt1 · `dist` = 0 · `inset` = -0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_001/ext_ext1` — `polyextrude::2.0`
- inputs: 0 ← `ext_inset1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.15 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_001/ext_inset2` — `polyextrude::2.0`
- inputs: 0 ← `ext_ext1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = -0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_001/ext_ext2` — `polyextrude::2.0`
- inputs: 0 ← `ext_inset2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.14 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_001/ext_inset3` — `polyextrude::2.0`
- inputs: 0 ← `ext_ext2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_001/ext_ext3` — `polyextrude::2.0`
- inputs: 0 ← `ext_inset3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.14 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_001/ext_inset4` — `polyextrude::2.0`
- inputs: 0 ← `ext_ext3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_001/ext_ext4` — `polyextrude::2.0`
- inputs: 0 ← `ext_inset4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.3 · `inset` = 0.2 · `divs` = 12 · `spinetype` = "curved" · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `frontstiffness` = 1

#### `/CreatePosts/CreatePost_001/ext_inset5` — `polyextrude::2.0`
- inputs: 0 ← `ext_ext4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.04 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_001/delete1` — `delete`
- inputs: 0 ← `ext_inset5`
- parms [defaults: consensus(n=3347)]: `group` = main_base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePosts/CreatePost_001/delete4` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = topExt1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePosts/CreatePost_001/color1` — `color`
- inputs: 0 ← `delete4`
- parms: `group` = main_base · `class` = 3 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePosts/CreatePost_001/delete2` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = topExt1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePosts/CreatePost_001/delete3` — `delete`
- inputs: 0 ← `ext_inset5`
- parms [defaults: consensus(n=3347)]: `group` = main_base · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePosts/CreatePost_001/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `delete3`

#### `/CreatePosts/CreatePost_001/color2` — `color`
- inputs: 0 ← `merge1`
- parms: `class` = 3 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePosts/CreatePost_001/PostBase` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreatePosts/CreatePost_001/PostTop` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreatePosts/CreatePost_001/merge2` — `merge`
- inputs: 0 ← `PostBase`; 1 ← `PostTop`

#### `/CreatePosts/CreatePost_001/bev1` — `groupcreate`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 39 · `domaxedgeangle` = "on" · `maxedgeangle` = 92

#### `/CreatePosts/CreatePost_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `bev1`
- parms [defaults: consensus(n=385)]: `group` = bev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 2

#### `/CreatePosts/CreatePost_001/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreatePosts/CreatePost_001/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreatePosts/CreatePost_001/normal1` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreatePosts/CreatePost_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `dtldel` = *

#### `/CreatePosts/CreatePost_001/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePosts/CreatePost_001/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/CreatePosts/CreatePost_002` (64 nodes, context Sop)

- dots: __dot1 ← ext_inset5 0 1

#### `/CreatePosts/CreatePost_002/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../PostBaseOut

#### `/CreatePosts/CreatePost_002/delete5` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = topExt1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePosts/CreatePost_002/ext_inset1` — `polyextrude::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2149)]: `group` = topExt1 · `dist` = 0 · `inset` = -0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_002/ext_ext1` — `polyextrude::2.0`
- inputs: 0 ← `ext_inset1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.15 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_002/ext_inset2` — `polyextrude::2.0`
- inputs: 0 ← `ext_ext1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = -0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_002/ext_ext2` — `polyextrude::2.0`
- inputs: 0 ← `ext_inset2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.14 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_002/ext_inset3` — `polyextrude::2.0`
- inputs: 0 ← `ext_ext2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_002/ext_ext3` — `polyextrude::2.0`
- inputs: 0 ← `ext_inset3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.14 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_002/ext_inset4` — `polyextrude::2.0`
- inputs: 0 ← `ext_ext3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_002/ext_ext4` — `polyextrude::2.0`
- inputs: 0 ← `ext_inset4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.3 · `inset` = 0.2 · `divs` = 12 · `spinetype` = "curved" · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `frontstiffness` = 1

#### `/CreatePosts/CreatePost_002/ext_inset5` — `polyextrude::2.0`
- inputs: 0 ← `ext_ext4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.04 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_002/delete1` — `delete`
- inputs: 0 ← `ext_inset5`
- parms [defaults: consensus(n=3347)]: `group` = main_base · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePosts/CreatePost_002/delete4` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = topExt1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePosts/CreatePost_002/color1` — `color`
- inputs: 0 ← `delete4`
- parms: `group` = main_base · `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePosts/CreatePost_002/delete2` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = topExt1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePosts/CreatePost_002/delete3` — `delete`
- inputs: 0 ← `ext_inset5`
- parms [defaults: consensus(n=3347)]: `group` = main_base · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePosts/CreatePost_002/merge1` — `merge`
- inputs: 0 ← `delete2`; 1 ← `delete3`

#### `/CreatePosts/CreatePost_002/color2` — `color`
- inputs: 0 ← `merge1`
- parms: `class` = 1 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePosts/CreatePost_002/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color2`

#### `/CreatePosts/CreatePost_002/bev1` — `groupcreate`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 39 · `domaxedgeangle` = "on" · `maxedgeangle` = 92

#### `/CreatePosts/CreatePost_002/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `bev1`
- parms [defaults: consensus(n=385)]: `group` = bev1 · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 2

#### `/CreatePosts/CreatePost_002/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreatePosts/CreatePost_002/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreatePosts/CreatePost_002/normal1` — `normal`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreatePosts/CreatePost_002/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `dtldel` = *

#### `/CreatePosts/CreatePost_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePosts/CreatePost_002/attribpromote1` — `attribpromote`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/CreatePosts/CreatePost_002/delete6` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = topExt1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePosts/CreatePost_002/knife1` — `knife`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.4 0 0 · `dir` = 1 0 0

#### `/CreatePosts/CreatePost_002/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = ƒ`-ch("../knife1/originx")` 0 0 · `dir` = 1 0 0

#### `/CreatePosts/CreatePost_002/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 ƒ`ch("../knife1/originx")` · `dir` = 0 0 1

#### `/CreatePosts/CreatePost_002/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 ƒ`-ch("../knife1/originx")` · `dir` = 0 0 1

#### `/CreatePosts/CreatePost_002/knife5` — `knife`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0.3 0 · `dir` = 0 1 0

#### `/CreatePosts/CreatePost_002/knife6` — `knife`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.6096000075340271 2.9260802268981934 0 · `dir` = 0 1 0

#### `/CreatePosts/CreatePost_002/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=2149)]: `group` = 27-28 · `dist` = -0.11613545417785645 · `inset` = 0.1 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_002/knife7` — `knife`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.7315200567245483 2.5603201389312744 0 · `dir` = 0 1 0

#### `/CreatePosts/CreatePost_002/knife8` — `knife`
- inputs: 0 ← `knife7`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.7315200567245483 2.3774399757385254 0 · `dir` = 0 1 0

#### `/CreatePosts/CreatePost_002/knife9` — `knife`
- inputs: 0 ← `knife8`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0.7315200567245483 0 · `dir` = 0 1 0

#### `/CreatePosts/CreatePost_002/knife10` — `knife`
- inputs: 0 ← `knife9`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0.9448800086975098 0 · `dir` = 0 1 0

#### `/CreatePosts/CreatePost_002/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `knife10`
- parms [defaults: consensus(n=2149)]: `group` = "66 68-82 85-98 101-102" · `dist` = 0.019402310252189636 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreatePosts/CreatePost_002/delete9` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePosts/CreatePost_002/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.037 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_002/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.015 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePosts/CreatePost_002/delete10` — `delete`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront extrudeSide" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePosts/CreatePost_002/merge3` — `merge`
- inputs: 0 ← `polyextrude4`; 1 ← `delete10`; 2 ← `(__dot1)`

#### `/CreatePosts/CreatePost_002/subdivide1` — `subdivide`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 3 · `overridecrease` = "on" · `creaseweight` = ƒ`ch("iterations")` · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/CreatePosts/CreatePost_002/color3` — `color`
- inputs: 0 ← `subdivide1`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePosts/CreatePost_002/group1` — `groupcreate`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `domaxedgeangle` = "on" · `maxedgeangle` = 135.1

#### `/CreatePosts/CreatePost_002/color4` — `color`
- inputs: 0 ← `group1`
- parms: `group` = group1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePosts/CreatePost_002/attribvop1` — `attribvop`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/CreatePosts/CreatePost_002/scatter1` — `scatter::2.0`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=36)]: `npts` = 30 · `usedensityattrib` = "on" · `seed` = 0 · `relaxiterations` = 10 · `scaleradiiby` = 1 · `maxradius` = 10 · `vertattribs` = "N uv*"

#### `/CreatePosts/CreatePost_002/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 1 1 0.4 · `t` = 0 0 0 · `divrate` = 15 15 15

#### `/CreatePosts/CreatePost_002/fuse3` — `fuse::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreatePosts/CreatePost_002/attribvop2` — `attribvop`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/CreatePosts/CreatePost_002/transform1` — `xform`
- inputs: 0 ← `attribvop2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.30930339170179316 1 1 · `scale` = 1

#### `/CreatePosts/CreatePost_002/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `scatter1`
- parms: `name` = pscale · `max` = 0.2 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 1367 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/CreatePosts/CreatePost_002/attribrandomize2` — `attribrandomize`
- inputs: 0 ← `attribrandomize1`
- parms: `name` = orient · `min` = -1 -1 -1 0 · `valuetype` = "float" · `values` = 4 · `seed` = 1367 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/CreatePosts/CreatePost_002/attribrandomize3` — `attribrandomize`
- inputs: 0 ← `attribrandomize2`
- parms: `name` = N · `min` = -1 -1 -1 0 · `valuetype` = "float" · `values` = 4 · `seed` = 1367 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/CreatePosts/CreatePost_002/attribdelete2` — `attribdelete`
- inputs: 0 ← `attribrandomize3`
- parms: `ptdel` = Cd

#### `/CreatePosts/CreatePost_002/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `attribdelete2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreatePosts/CreatePost_002/boolean1` — `boolean::2.0`
- inputs: 0 ← `merge3`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreatePosts/CreatePost_002/divide1` — `divide`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreatePosts/CreatePost_002/normal2` — `normal`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreatePosts/CreatePost_002/output0` — `output` [display, render]
- inputs: 0 ← `normal2`
- parms: `outputidx` = 0

### Network `/CreatePosts/CreatePost_002/attribvop1` (4 nodes, context Vop)


#### `/CreatePosts/CreatePost_002/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreatePosts/CreatePost_002/attribvop1/geometryvopoutput1` — `geometryvopoutput`

#### `/CreatePosts/CreatePost_002/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 6)

#### `/CreatePosts/CreatePost_002/attribvop1/bind1` — `bind`
- inputs: 0 ← `vectofloat1`
- parms [defaults: consensus(n=51)]: `parmname` = density · `parmtype` = "float" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/CreatePosts/CreatePost_002/attribvop2` (6 nodes, context Vop)


#### `/CreatePosts/CreatePost_002/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreatePosts/CreatePost_002/attribvop2/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`

#### `/CreatePosts/CreatePost_002/attribvop2/normalize1` — `normalize`
- inputs: 0 ← `geometryvopglobal1` (out 8)

#### `/CreatePosts/CreatePost_002/attribvop2/pworleynoise1` — `pworleynoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=4)]: `signature` = v · `four` = 0 · `pos` = 0 · `pos_u` = 0 0 · `pos_v` = 0 0 0 · `pos_v4` = 0 0 0 0 · `freq` = 1 · `freq_u` = 1 1 · `freq_v` = 1 1 1 · `freq_v4` = 1 1 1 1 · `offset` = 0 · `offset_u` = 0 0 · `offset_v` = 0 0 0 · `offset_v4` = 0 0 0 0 · `periodx` = 0 · `periody` = 0 · `periodz` = 0 · `periodw` = 0 · `metric` = wnoise

#### `/CreatePosts/CreatePost_002/attribvop2/displacenml1` — `displacenml`
- inputs: 0 ← `add1`; 1 ← `normalize1`; 2 ← `pworleynoise1`
- parms [defaults: consensus(n=7)]: `amount` = 0 · `scale` = 1 · `sshear` = 0 · `tshear` = 0 · `polys` = "on" · `objspace` = "off" · `bump` = "off"

#### `/CreatePosts/CreatePost_002/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `displacenml1`; 1 ← `displacenml1` (out 1)

### Network `/CreateGate` (37 nodes, context Sop)

- dots: __dot1 ← resample1 0 1

#### `/CreateGate/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = 6 · `points` = 12 · `order` = 4

#### `/CreateGate/uvtexture1` — `texture`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "suniform" · `axis` = "y" · `coord` = "point" · `s` = 1 1 1

#### `/CreateGate/attribvop1` — `attribvop`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vex_strictvariables` = "on" · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `ramp` = 5 · `ramp1pos` = 0 · `ramp1interp` = "bezier" · `destmax` = 3 · `ramp2pos` = 0.3949579894542694 · `ramp2value` = 0 · `ramp2interp` = "bezier" · `ramp3pos` = 0.794910192489624 · `ramp3value` = 0.9655172228813171 · `ramp3interp` = "bezier" · `ramp4pos` = 1 · `ramp4value` = 1 · `ramp4interp` = "bezier" · `ramp5pos` = 1 · `ramp5value` = 1 · `ramp5interp` = "bezier"
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `st`, `ramp`, `destmax`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vex_strictvariables`

#### `/CreateGate/transform2` — `xform`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=3618)]: `t` = 0 3 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGate/resample1` — `resample`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `method` = "x" · `dolength` = "on" · `length` = 0.1 · `dosegs` = "off" · `segs` = 22

#### `/CreateGate/transform7` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1

#### `/CreateGate/merge1` — `merge`
- inputs: 0 ← `transform7`; 1 ← `(__dot1)`

#### `/CreateGate/convert1` — `convert`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 2 · `orderu` = 2

#### `/CreateGate/transform3` — `xform`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMAX` 0.2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGate/skin1` — `skin`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "off"

#### `/CreateGate/carve1` — `carve`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../resample1/segs")+1` · `allubreakpoints` = "off"

#### `/CreateGate/delete1` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = `nprims("../carve1")-1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateGate/delete2` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = `nprims("../carve1")-2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateGate/delete3` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = `nprims("../carve1")-1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateGate/delete4` — `delete`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3347)]: `group` = `nprims("../carve1")-2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateGate/grouprange1` — `grouprange`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=378)]: `groupname1` = int_post · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/CreateGate/delete5` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = int_post · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateGate/delete6` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = int_post · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateGate/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.1 0.04 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreateGate/reverse1` — `reverse`
- inputs: 0 ← `grid1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateGate/transform5` — `xform`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGate/sweep3` — `sweep::2.0`
- inputs: 0 ← `delete4`; 1 ← `transform5`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateGate/null3` — `null`
- inputs: 0 ← `sweep3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGate/transform6` — `xform`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGate/sweep4` — `sweep::2.0`
- inputs: 0 ← `delete3`; 1 ← `transform6`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateGate/null4` — `null`
- inputs: 0 ← `sweep4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGate/merge2` — `merge`
- inputs: 0 ← `null3`; 1 ← `null4`

#### `/CreateGate/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../grid1/sizey")` ƒ`ch("../grid1/sizex")` · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreateGate/reverse2` — `reverse`
- inputs: 0 ← `grid3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateGate/sweep1` — `sweep::2.0`
- inputs: 0 ← `delete6`; 1 ← `reverse2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateGate/null1` — `null`
- inputs: 0 ← `sweep1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGate/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = 0.08 0.04 · `t` = 0 0 0 · `r` = 0 0 0 · `rows` = 2 · `cols` = 2

#### `/CreateGate/transform4` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGate/sweep2` — `sweep::2.0`
- inputs: 0 ← `delete5`; 1 ← `transform4`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateGate/null2` — `null`
- inputs: 0 ← `sweep2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGate/merge3` — `merge`
- inputs: 0 ← `null1`; 1 ← `null2`

#### `/CreateGate/merge4` — `merge` [display, render]
- inputs: 0 ← `merge3`; 1 ← `merge2`

### Network `/CreateGate/attribvop1` (8 nodes, context Vop)


#### `/CreateGate/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreateGate/attribvop1/uvcoords1` — `uvcoords::2.0`

#### `/CreateGate/attribvop1/ramp1` — `rampparm`
- inputs: 0 ← `uvcoords1` (out 1)
- parms [defaults: consensus(n=86)]: `parmname` = ramp · `parmlabel` = "" · `ramptype` = "flt" · `rampcolordefault1c` = 0 0 0 · `rampcolordefault2c` = 1 1 1

#### `/CreateGate/attribvop1/destmax` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmax · `parmlabel` = "Maximum Value In Destination Range" · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateGate/attribvop1/fit1` — `fit`
- inputs: 0 ← `ramp1`; 4 ← `destmax`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 1 · `destmin` = 0 · `destmax` = 1

#### `/CreateGate/attribvop1/floattovec1` — `floattovec`
- inputs: 1 ← `fit1`

#### `/CreateGate/attribvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `floattovec1`

#### `/CreateGate/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

### Network `/CreateWall_001` (33 nodes, context Sop)


#### `/CreateWall_001/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = ƒ`ch("../../WallLength")` 2 0.4 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateWall_001/transform2` — `xform`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`$XMIN-(ch("../../CreatePosts/CreatePostBase/box1/sizex")*0.5)` ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWall_001/main_box` — `groupcreate`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWall_001/topExt2` — `groupcreate`
- inputs: 0 ← `main_box`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateWall_001/ext_inset6` — `polyextrude::2.0`
- inputs: 0 ← `topExt2`
- parms [defaults: consensus(n=2149)]: `group` = topExt2 · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWall_001/sideExt` — `groupcreate`
- inputs: 0 ← `ext_inset6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `basegroup` = "9 7" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWall_001/ext_inset7` — `polyextrude::2.0`
- inputs: 0 ← `sideExt`
- parms [defaults: consensus(n=2149)]: `group` = sideExt · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateWall_001/edit1` — `edit`
- inputs: 0 ← `ext_inset7`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "prims" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/CreateWall_001/delete2` — `delete`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3347)]: `group` = main_box · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWall_001/delete4` — `delete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3347)]: `group` = topExt2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateWall_001/polyfill1` — `polyfill`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "quads" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateWall_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateWall_001/color1` — `color`
- inputs: 0 ← `groupdelete2`
- parms: `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateWall_001/delete1` — `delete`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3347)]: `group` = "main_box " · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateWall_001/delete3` — `delete`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3347)]: `group` = topExt2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWall_001/merge2` — `merge`
- inputs: 0 ← `delete1`; 1 ← `delete3`

#### `/CreateWall_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateWall_001/color2` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateWall_001/WallUpperDetail` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateWall_001/WallLower` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateWall_001/merge3` — `merge`
- inputs: 0 ← `WallUpperDetail`; 1 ← `WallLower`

#### `/CreateWall_001/clean1` — `clean`
- inputs: 0 ← `merge3`
- parms: `fusepts` = "on" · `orientpoly` = "on" · `fixoverlap` = "on" · `make_manifold` = "on"

#### `/CreateWall_001/fuse1` — `fuse::2.0`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateWall_001/edgBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 23.4 · `domaxedgeangle` = "on" · `maxedgeangle` = 92

#### `/CreateWall_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `edgBev1`
- parms [defaults: consensus(n=385)]: `group` = edgBev1 · `grouptype` = 4 · `offset` = 0.007 · `filletshape` = "round" · `divisions` = 2

#### `/CreateWall_001/groupdelete3` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateWall_001/switch1` — `switch`
- inputs: 0 ← `fuse1`; 1 ← `groupdelete3`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateWall_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateWall_001/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateWall_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `packbetween` = "on" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/CreateWall_001/switch_UV_layout1` — `switch`
- inputs: 0 ← `normal1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UVLayoutOn")`

#### `/CreateWall_001/OUT_WALL` — `null`
- inputs: 0 ← `switch_UV_layout1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWall_001/output0` — `output` [display, render]
- inputs: 0 ← `OUT_WALL`
- parms: `outputidx` = 0

### Network `/CreateWall_002` (64 nodes, context Sop)

- dots: __dot1 ← attribdelete2 0 1; __dot2 ← resample1 0 1; __dot3 ← join1 0 1; __dot4 ← transform3 0 1; __dot5 ← transform3 0 1

#### `/CreateWall_002/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "poly" · `coords` = "0,1.09728,0 -0.1524,1.09728,0 -0.18288,1.0668,0 -0.27432,1.0668,0 -0.27432,1.03632,0 -0.33528,1.03632,0 -0.33528,1.00584,0 -0.36576,1.00584,0 -0.36576,0.94488,0 -0.3048,0.88392,0 -0.24384,0.88392,0 -0.24384,0.85344,0 -0.21336,0.85344,0 -0.21336,0.82296,0 -0.18288,0.82296,0 -0.18288,0.27432,0 -0.21336,0.24384,0 -0.21336,0,0 " · `close` = "off"

#### `/CreateWall_002/blast1` — `blast`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=1024)]: `group` = 15-17 · `grouptype` = "points" · `negate` = "off"

#### `/CreateWall_002/mirror1` — `mirror`
- inputs: 0 ← `blast1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateWall_002/transform4` — `xform`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWall_002/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateWall_002/mid_point` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.060394078493118286 1 1 · `t` = -0.00028295814990997314 0 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWall_002/convert1` — `convert`
- inputs: 0 ← `mid_point`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateWall_002/join1` — `join`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateWall_002/ends1` — `ends`
- inputs: 0 ← `join1`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/CreateWall_002/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `ends1`; 1 ← `(__dot5)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateWall_002/skin1` — `skin`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/CreateWall_002/uvtexture1` — `texture`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateWall_002/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 15 1

#### `/CreateWall_002/convert2` — `convert`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateWall_002/polyfill2` — `polyfill`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/CreateWall_002/delete3` — `delete`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWall_002/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateWall_002/merge10` — `merge`
- inputs: 0 ← `polyfill2`; 1 ← `uvunwrap1`

#### `/CreateWall_002/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateWall_002/color2` — `color`
- inputs: 0 ← `uvlayout4`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateWall_002/WallTop` — `attribcreate::2.0`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateWall_002/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `(__dot3)`; 1 ← `(__dot4)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateWall_002/skin5` — `skin`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "off"

#### `/CreateWall_002/carve1` — `carve`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateWall_002/delete5` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = "0 1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWall_002/delete7` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWall_002/transform6` — `xform`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateWall_002/merge5` — `merge`
- inputs: 0 ← `delete7`; 1 ← `transform6`

#### `/CreateWall_002/skin2` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateWall_002/reverse1` — `reverse`
- inputs: 0 ← `skin2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateWall_002/delete6` — `delete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateWall_002/transform5` — `xform`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateWall_002/merge4` — `merge`
- inputs: 0 ← `delete6`; 1 ← `transform5`

#### `/CreateWall_002/skin3` — `skin` [display, render]
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateWall_002/merge7` — `merge`
- inputs: 0 ← `transform6`; 1 ← `transform5`

#### `/CreateWall_002/skin4` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateWall_002/reverse3` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateWall_002/merge6` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `skin3`; 2 ← `reverse3`

#### `/CreateWall_002/color1` — `color`
- inputs: 0 ← `merge6`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateWall_002/wall` — `groupcreate`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateWall_002/convert3` — `convert`
- inputs: 0 ← `wall`
- comment: Referenced from convert2
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert2/group")` · `fromtype` = ƒ`ch("../convert2/fromtype")` · `totype` = ƒ`ch("../convert2/totype")` · `surftype` = ƒ`ch("../convert2/surftype")` · `lodu` = ƒ`ch("../convert2/lodu")` · `lodv` = ƒ`ch("../convert2/lodv")` · `lodtrim` = ƒ`ch("../convert2/lodtrim")` · `divu` = ƒ`ch("../convert2/divu")` · `divv` = ƒ`ch("../convert2/divv")` · `divtrim` = ƒ`ch("../convert2/divtrim")` · `orderu` = ƒ`ch("../convert2/orderu")` · `orderv` = ƒ`ch("../convert2/orderv")` · `pastecoord` = ƒ`ch("../convert2/pastecoord")` · `pasteattrib` = ƒ`ch("../convert2/pasteattrib")` · `new` = ƒ`ch("../convert2/new")` · `interphull` = ƒ`ch("../convert2/interphull")` · `offset` = ƒ`ch("../convert2/offset")`

#### `/CreateWall_002/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateWall_002/merge8` — `merge`
- inputs: 0 ← `WallTop`; 1 ← `uvunwrap2`

#### `/CreateWall_002/normal1` — `normal`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateWall_002/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `packbetween` = "on" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/CreateWall_002/switch_UV_layout1` — `switch`
- inputs: 0 ← `normal1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../UVLayoutOn")`

#### `/CreateWall_002/attribpromote1` — `attribpromote`
- inputs: 0 ← `switch_UV_layout1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "primitive" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateWall_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=1061)]: `group1` = mid_point

#### `/CreateWall_002/transform7` — `xform`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../PostWidth")*0.5` 0 0 · `r` = 0 -90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWall_002/OUT_WALL` — `null`
- inputs: 0 ← `transform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateWall_002/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0 1 · `dist` = ƒ`ch("../sideSize")` · `points` = 2 · `order` = 2

#### `/CreateWall_002/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0 1 · `dist` = ƒ`ch("../../WallLength")-(ch("../sideSize")*2)` · `points` = 3 · `order` = 3

#### `/CreateWall_002/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `line1`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateWall_002/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `line2`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = 1 · `idattrib` = variant

#### `/CreateWall_002/transform1` — `xform`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 ƒ`ch("../wallCurveHeight1")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWall_002/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `transform1`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateWall_002/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `line1`; 1 ← `attribwrangle2`
- parms [defaults: consensus(n=335)]: `targetgroup` = 2 · `idattrib` = variant

#### `/CreateWall_002/merge1` — `merge`
- inputs: 0 ← `line1`; 1 ← `(__dot2)`; 2 ← `(__dot1)`

#### `/CreateWall_002/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribwrangle2`
- parms: `ptdel` = N

#### `/CreateWall_002/attribdelete2` — `attribdelete`
- inputs: 0 ← `copytopoints2`
- parms: `ptdel` = N

#### `/CreateWall_002/resample1` — `resample`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.1 · `dosegs` = "off" · `segs` = 10

#### `/CreateWall_002/fuse2` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateWall_002/transform3` — `xform`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=3618)]: `t` = 0 2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateWall_002/output0` — `output`
- inputs: 0 ← `OUT_WALL`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
