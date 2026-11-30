# SignHighway 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Signs/AB.SignHighway.2.0.hda`
- extracted: `C:/abtmp/mx/SignHighway_2.0/AB_8_8Sop_1SignHighway_8_82.0`
- operator: `AB::SignHighway::1.0` label "AB Sign Highway"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 236
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `UVLayoutOn` "UV Layout On" toggle · default `0`
- `HwySignWidth` "Sign Width" float · default `4` · range `0.0001 10`
- `HwySignHeight` "Sign Height" float · default `2` · range `0.0001 10`
- `VerticalBackSupports` "Vertical Back Supports" integer · default `5` · range `0! 10`
- `HorizontalBackSupports` "Horizontal Back Supports" integer · default `4` · range `0! 20`
- `PlatformFrameWidth` "Platform Frame Width " float · default `0.03` · range `0.0001! 1`
- `PlatformFrameHeight` "Platform Frame Height" float · default `0.05` · range `-1 1`
- `PlatformMetalGridWidth` "Grid Width" integer · default `10` · range `1! 50`
- `PlatformMetalGridDepth` "Grid Depth" integer · default `20` · range `1! 40`
- `AddBevels` "Add Bevels" toggle · default `1`
- `Triangulate` "Triangulate" toggle · default `0`
- `LightCasingColor` "Light Casing" color size 3 · default `0.5 0.5 0.5` · range `0 1`
- `LightEmitColor` "Light Emit" color size 3 · default `1 0.8815 0.763` · range `0 1`
- `LightPipeColor` "Light Pipe" color size 3 · default `0.75 0.75 0.75` · range `0 1`
- `PlatformMetalColor` "Platform Metal" color size 3 · default `0.5 0.5 0.5` · range `0 1`
- `MetalSupportColor` "Metal Support" color size 3 · default `0.5 0.5 0.5` · range `0 1`
- `SignBackColor` "Sign Back" color size 3 · default `0.2 0.2 0.2` · range `0 1`
- `SignFrontColor` "Sign Front" color size 3 · default `0.075 0.269 0.075` · range `0 1`
- `WhiteReflectiveColor` "Reflective" color size 3 · default `1 1 1` · range `0 1`

## Node type census

`xform` 22, `polyextrude::2.0` 19, `delete` 18, `null` 14, `merge` 13, `attribcreate::2.0` 13, `groupcreate` 12, `color` 10, `polybevel::3.0` 9, `groupdelete` 9, `object_merge` 9, `switch` 8, `uvtransform::2.0` 8, `uvunwrap` 7, `normal` 6, `reverse` 5, `grid` 4, `fuse::2.0` 4, `output` 3, `attribdelete` 3, `divide` 3, `subnet` 3, `copyxform` 3, `AB::MetalExtrusionMaker::2.0` 3, `attribwrangle` 3, `uvlayout::3.0` 2, `block_end` 2, `block_begin` 2, `add` 2, `copytopoints::2.0` 2, `grouprange` 2, `knife` 1, `circle` 1, `grouprename` 1, `uvflatten::3.0` 1, `bound` 1, `convert` 1, `carve` 1, `line` 1, `polywire` 1, `name` 1, `clean` 1, `polydoctor` 1

## Nested HDA types used

- `AB::MetalExtrusionMaker::2.0` ×3

## Networks

### Network `/ (asset root)` (178 nodes, context Sop)

- dots: __dot1 ← polyextrude8 0 1; __dot2 ← (__dot3) 0 1; __dot3 ← polyextrude7 0 1; __dot4 ← copytopoints1 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`, `__netbox6`

#### `/SignBaseIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignBaseOut

#### `/ReflectiveBorderIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ReflectiveBorderOut

#### `/PlatformIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PlatformOut

#### `/LightsIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LightsOut

#### `/merge3` — `merge`
- inputs: 0 ← `SignBaseIn1`; 1 ← `ReflectiveBorderIn`; 2 ← `PlatformIn1`; 3 ← `LightsIn1`

#### `/transform3` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HorizontalBackSupportsOut

#### `/merge2` — `merge`
- inputs: 0 ← `transform3`; 1 ← `object_merge3`

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/switch7` — `switch`
- inputs: 0 ← `merge2`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UVLayoutOn")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch7`
- parms: `dtldel` = *

#### `/divide1` — `divide`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/divide2` — `divide`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/switchTriangulate` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `divide2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../Triangulate")`

#### `/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `switchTriangulate`
- parms [defaults: consensus(n=1005)]: `group` = "@name=HorizontalSupportsMetal @name=LightPipeMetal @name=PlatformSupportsMetal @name=SignMetal @name=SignPlatformMetal @name=VerticalSupportsMetal @name=LightPipe" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_03.Metal_Galvanized_03'

#### `/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightEmit · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Emits/Emit_VertexColors.Emit_VertexColors'

#### `/unreal_material2` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material1`
- parms [defaults: consensus(n=1005)]: `group` = @name=SignFront · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Signs/HighwaySignFronts.HighwaySignFronts'

#### `/unreal_material3` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material2`
- parms [defaults: consensus(n=1005)]: `group` = @name=WhiteReflective · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Signs/Signs_WhireReflective_01.Signs_WhireReflective_01'

#### `/switch6` — `switch`
- inputs: 0 ← `switchTriangulate`; 1 ← `unreal_material3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MaterialStyle")`

#### `/attribdelete3` — `attribdelete`
- inputs: 0 ← `switch6`
- parms: `primdel` = "profile_area profile_loop"

#### `/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete3`
- parms: `outputidx` = 0

#### `/Parts` — `subnet`

#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../HwySignWidth")` ƒ`ch("../HwySignHeight")` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/SignIn` — `null`
- inputs: 0 ← `grid1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MetalExtrusionMaker1` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `axis` = "1" · `width` = 0.1 · `height` = 0.2 · `thick` = 0.02 · `flange_thick` = ƒ`ch("thick")` · `web_thick` = ƒ`ch("thick")` · `bev_size` = 0.001

#### `/transform1` — `xform`
- inputs: 0 ← `MetalExtrusionMaker1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../SignIn", D_XMIN)+.2` ƒ`bbox("../SignIn", D_YMAX)` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/copy1` — `copyxform`
- inputs: 0 ← `transform1`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../VerticalBackSupports")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`(bbox("../SignIn", D_XSIZE) - ch("../MetalExtrusionMaker1/width")-.5) / (ch("./ncy")-1)` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/reverse1` — `reverse`
- inputs: 0 ← `copy1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../grid1/sizey")+ch("../MetalExtrusionMaker3/height")+.1` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `SignIn`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = SignFront · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = SignBack · `outputsidegrp` = "on" · `sidegrp` = SignBack

#### `/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 1

#### `/switch1` — `switch`
- inputs: 0 ← `polyextrude1`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddBevels")`

#### `/VerticalSupportsOut` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `VerticalSupportsOut`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Ibeams

#### `/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../MetalSupportColorr")` ƒ`ch("../MetalSupportColorg")` ƒ`ch("../MetalSupportColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/attribcreate7` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = VerticalSupportsMetal

#### `/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `attribcreate7`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1 · `softparmsgrouper` = 1

#### `/PlatformSupportsOut1` — `null`
- inputs: 0 ← `uvtransform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/EdgeBev2` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 1

#### `/switch2` — `switch`
- inputs: 0 ← `polyextrude2`; 1 ← `polybevel3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddBevels")`

#### `/delete6` — `delete`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3347)]: `group` = SignFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap4`
- parms [defaults: consensus(n=301)]: `t` = 0 ƒ`-$CEY+0.5` 0 · `s` = 1 1 1

#### `/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=301)]: `t` = 0 1 0 · `s` = 1 1 1

#### `/attribcreate8` — `attribcreate::2.0`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignFront

#### `/polydoctor1` — `polydoctor`
- inputs: 0 ← `attribcreate8`
- parms [defaults: consensus(n=23)]: `intersect` = "repair" · `glosmallarea` = "repair" · `locsmallarea` = "repair" · `nonuni` = "repair" · `exportmanifoldnumbers` = "on" · `fixwindings` = "off" · `deletesmallmanifolds` = "on"

#### `/fuse4` — `fuse::2.0`
- inputs: 0 ← `polydoctor1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/delete5` — `delete`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3347)]: `group` = SignFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap5`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1 · `softparmsgrouper` = 1

#### `/attribcreate9` — `attribcreate::2.0`
- inputs: 0 ← `uvtransform4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignMetal

#### `/fuse3` — `fuse::2.0`
- inputs: 0 ← `attribcreate9`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/merge4` — `merge`
- inputs: 0 ← `fuse4`; 1 ← `fuse3`

#### `/clean1` — `clean`
- inputs: 0 ← `merge4`
- parms: `fusepts` = "on" · `fixoverlap` = "on" · `make_manifold` = "on"

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `clean1`
- parms: `ptdel` = "modified_pt valid_pt" · `primdel` = "manifoldnumber repaired_poly valid_poly" · `dtldel` = varmap

#### `/color2` — `color`
- inputs: 0 ← `attribdelete2`
- parms: `group` = @name=SignBack · `class` = 3 · `color` = ƒ`ch("../SignBackColorr")` ƒ`ch("../SignBackColorg")` ƒ`ch("../SignBackColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = @name=SignFront · `class` = 3 · `color` = ƒ`ch("../SignFrontColorr")` ƒ`ch("../SignFrontColorg")` ƒ`ch("../SignFrontColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/SignFaceOut` — `null`
- inputs: 0 ← `color3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PlatformSupportProfilesIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PlatformSupportProfiles

#### `/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `PlatformSupportProfilesIn2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.4 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/delete1` — `delete`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/bound1` — `bound`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=101)]: `minsize` = 0 0 ƒ`ch("../polyextrude7/dist")*0.5` · `minpad` = 1 1 0 · `maxpad` = 1 ƒ`-ch("../MetalExtrusionMaker3/height")+.05` 0

#### `/group1` — `groupcreate`
- inputs: 0 ← `(__dot2)`; 1 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/transform12` — `xform`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3618)]: `group` = group1 · `t` = 0 ƒ`ch("../MetalExtrusionMaker3/height")*0.5` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/color6` — `color`
- inputs: 0 ← `transform12`
- parms: `class` = 3 · `color` = ƒ`ch("../MetalSupportColorr")` ƒ`ch("../MetalSupportColorg")` ƒ`ch("../MetalSupportColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/uvunwrap6` — `uvunwrap`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/attribcreate10` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PlatformSupportsMetal

#### `/uvtransform8` — `uvtransform::2.0`
- inputs: 0 ← `attribcreate10`
- parms [defaults: consensus(n=301)]: `t` = 3 0 0 · `s` = 1 1 1 · `softparmsgrouper` = 1

#### `/PlatformSupportsOut` — `null`
- inputs: 0 ← `uvtransform8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge1` — `merge`
- inputs: 0 ← `PlatformSupportsOut1`; 1 ← `SignFaceOut`; 2 ← `PlatformSupportsOut`

#### `/MetalExtrusionMaker2` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `ext_type` = "1" · `axis` = "2" · `width` = 0.1 · `height` = 0.2 · `thick` = 0.03 · `flange_thick` = ƒ`ch("thick")` · `web_thick` = ƒ`ch("thick")` · `add_bevels` = "on" · `bev_size` = 0.001

#### `/transform4` — `xform`
- inputs: 0 ← `MetalExtrusionMaker2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$YMAX` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../SignIn", D_YMAX)- 0.1` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/copy2` — `copyxform`
- inputs: 0 ← `transform5`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../HorizontalBackSupports")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 ƒ`(-bbox("../SignIn", D_YSIZE) + ch("../MetalExtrusionMaker2/height") + 0.2) /  (ch("./ncy")-1)` 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/transform7` — `xform`
- inputs: 0 ← `copy2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../grid1/sizex") * 0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/reverse2` — `reverse`
- inputs: 0 ← `transform7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../grid1/sizex")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/EdgeBev3` — `groupcreate`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev3`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 1

#### `/switch3` — `switch`
- inputs: 0 ← `reverse2`; 1 ← `polybevel4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddBevels")`

#### `/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = HorizontalSupportsMetal

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SignIn

#### `/transform6` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.02 1 1 · `scale` = 0.96

#### `/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.5 · `filletshape` = "round" · `divisions` = 12

#### `/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.133 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/color4` — `color`
- inputs: 0 ← `uvunwrap3`
- parms: `class` = 3 · `color` = ƒ`ch("../color1/colorr")` ƒ`ch("../color1/colorg")` ƒ`ch("../color1/colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/groupdelete3` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/normal4` — `normal`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/SignBaseOut` — `null`
- inputs: 0 ← `normal4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/EdgeBev4` — `groupcreate`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev4`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4

#### `/switch4` — `switch`
- inputs: 0 ← `polyextrude5`; 1 ← `polybevel5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddBevels")`

#### `/transform8` — `xform`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`bbox("../SignFaceOut", D_ZMAX)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = WhiteReflective

#### `/color5` — `color`
- inputs: 0 ← `attribcreate4`
- parms: `class` = 3 · `color` = ƒ`ch("../WhiteReflectiveColorr")` ƒ`ch("../WhiteReflectiveColorg")` ƒ`ch("../WhiteReflectiveColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/MetalExtrusionMaker3` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `width` = 0.05 · `height` = 0.1114 · `thick` = 0.01 · `flange_thick` = ƒ`ch("thick")` · `web_thick` = ƒ`ch("thick")` · `bev_size` = 0.001

#### `/transform9` — `xform`
- inputs: 0 ← `MetalExtrusionMaker3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`bbox("../SignIn", D_XMIN)+.2` ƒ`-$YMAX` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-bbox("../VerticalSupportsOut", D_YMAX)-(ch("../polyextrude9/dist")*2)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` 0 ƒ`$CEZ`

#### `/copy3` — `copyxform`
- inputs: 0 ← `transform10`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = ƒ`ch("../copy1/ncy")` · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = ƒ`(bbox("../SignIn", D_XSIZE) - ch("../MetalExtrusionMaker3/width")-.5) / (ch("./ncy")-1)` 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`ch("../grid1/sizex")` ƒ`ch("../polyextrude6/dist")+ch("../polyextrude7/dist")` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/transform11` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform13` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../PlatformSupportsOut", D_YMAX)` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../PlatformFrameWidth")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/delete2` — `delete`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/delete3` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../PlatformFrameHeight")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/transform14` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude9/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/PlatformPlane` — `null`
- inputs: 0 ← `transform14`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`bbox("../PlatformPlane", D_XSIZE)` ƒ`bbox("../PlatformPlane", D_ZSIZE)` · `t` = ƒ`centroid("../PlatformPlane", D_X)` ƒ`centroid("../PlatformPlane", D_Y)` ƒ`centroid("../PlatformPlane", D_Z)` · `r` = 0 180 0 · `rows` = ƒ`ch("../PlatformMetalGridWidth")` · `cols` = ƒ`ch("../PlatformMetalGridDepth")`

#### `/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `grid3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `splittype` = "elements" · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/reverse3` — `reverse`
- inputs: 0 ← `polyextrude10`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude9/dist")*0.5` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/merge5` — `merge`
- inputs: 0 ← `polyextrude9`; 1 ← `polyextrude11`

#### `/PlatformSupportProfiles` — `null`
- inputs: 0 ← `copy3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PlatformSupportProfilesIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../PlatformSupportProfiles

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `PlatformSupportProfilesIn1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/transform15` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform15`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/add1` — `add`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/convert1` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/transform16` — `xform`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `fuse2`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 0.6 · `points` = 2 · `order` = 4

#### `/group2` — `groupcreate`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `basegroup` = 1 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `group2`; 1 ← `foreach_end2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/delete4` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/add2` — `add`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `add2`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/LightsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../Parts/LightSignOut_001

#### `/transform17` — `xform`
- inputs: 0 ← `LightsIn`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.4

#### `/grouprange1` — `grouprange`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/delete7` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform17`; 1 ← `delete7`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/grouprange2` — `grouprange`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/delete8` — `delete`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=3347)]: `group` = grouprange* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/polywire1` — `polywire`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../Parts/LightSign_001/circle1/scale")*0.6` · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 44 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=702)]: `spacing` = 0.001

#### `/EdgeBev5` — `groupcreate`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel6` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev5`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev5 · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 1

#### `/switch5` — `switch`
- inputs: 0 ← `uvunwrap2`; 1 ← `polybevel6`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/normal2` — `normal`
- inputs: 0 ← `switch5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SignPlatformMetal

#### `/color10` — `color`
- inputs: 0 ← `attribcreate5`
- parms: `class` = 3 · `color` = ƒ`ch("../PlatformMetalColorr")` ƒ`ch("../PlatformMetalColorg")` ƒ`ch("../PlatformMetalColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/PlatformOut` — `null`
- inputs: 0 ← `color10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/name2` — `name`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = LightCasing · `name1` = LightCasing

#### `/groupdelete5` — `groupdelete`
- inputs: 0 ← `name2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/groupdelete4` — `groupdelete`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate6` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightPipeMetal

#### `/normal3` — `normal`
- inputs: 0 ← `attribcreate6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "on"

#### `/merge6` — `merge`
- inputs: 0 ← `groupdelete5`; 1 ← `normal3`

#### `/color7` — `color`
- inputs: 0 ← `merge6`
- parms: `group` = @name="LightCasing" · `class` = 3 · `color` = ƒ`ch("../LightCasingColorr")` ƒ`ch("../LightCasingColorg")` ƒ`ch("../LightCasingColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color8` — `color`
- inputs: 0 ← `color7`
- parms: `group` = @name=LightEmit · `class` = 3 · `color` = ƒ`ch("../LightEmitColorr")` ƒ`ch("../LightEmitColorg")` ƒ`ch("../LightEmitColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color9` — `color`
- inputs: 0 ← `color8`
- parms: `group` = @name=LightPipe · `class` = 3 · `color` = ƒ`ch("../LightPipeColorr")` ƒ`ch("../LightPipeColorg")` ƒ`ch("../LightPipeColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/uvtransform5` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=301)]: `t` = 4 0 0 · `s` = 1 1 1

#### `/LightsOut` — `null`
- inputs: 0 ← `uvtransform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/groupdelete6` — `groupdelete`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/normal5` — `normal`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/uvtransform6` — `uvtransform::2.0`
- inputs: 0 ← `normal5`
- parms [defaults: consensus(n=301)]: `t` = 5 0 0 · `s` = 1 1 1

#### `/ReflectiveBorderOut` — `null`
- inputs: 0 ← `uvtransform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/groupdelete7` — `groupdelete`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/normal6` — `normal`
- inputs: 0 ← `groupdelete7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/uvtransform7` — `uvtransform::2.0`
- inputs: 0 ← `normal6`
- parms [defaults: consensus(n=301)]: `t` = 6 0 0 · `s` = 1 1 1

#### `/HorizontalBackSupportsOut` — `null`
- inputs: 0 ← `uvtransform7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Parts` (2 nodes, context Sop)


#### `/Parts/LightSign_001` — `subnet` [display, render]

#### `/Parts/LightSignOut_001` — `null`
- inputs: 0 ← `LightSign_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Parts/LightSign_001` (34 nodes, context Sop)

- dots: __dot1 ← polybevel1 0 1

#### `/Parts/LightSign_001/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 0.2 0.3 · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/Parts/LightSign_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 12

#### `/Parts/LightSign_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.005 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off" · `outputbackseamgrp` = "on"

#### `/Parts/LightSign_001/polyext_InsetTop` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/Parts/LightSign_001/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `polyext_InsetTop`
- parms [defaults: consensus(n=385)]: `group` = extrudeBackSeam · `grouptype` = "edges" · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 1

#### `/Parts/LightSign_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../circle1/scale")*2` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = LightTop · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = LightTop

#### `/Parts/LightSign_001/reverse1` — `reverse`
- inputs: 0 ← `(__dot1)`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/LightSign_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.02 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `outputsidegrp` = "off" · `outputbackseamgrp` = "on"

#### `/Parts/LightSign_001/CreateTopDetails` — `subnet`
- inputs: 0 ← `polyextrude2`

#### `/Parts/LightSign_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `CreateTopDetails`
- parms [defaults: consensus(n=1061)]: `group1` = "TopMove LightTop extrudeBack extrudeSide group1 extrudeFront EdgeBev1"

#### `/Parts/LightSign_001/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=385)]: `group` = extrudeBackSeam · `grouptype` = "edges" · `offset` = ƒ`ch("../polybevel3/offset")` · `filletshape` = "round" · `divisions` = 1

#### `/Parts/LightSign_001/groupdelete3` — `groupdelete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/LightSign_001/merge1` — `merge`
- inputs: 0 ← `groupdelete2`; 1 ← `groupdelete3`

#### `/Parts/LightSign_001/transform1` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/LightSign_001/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/LightSign_001/delete1` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = Emit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/delete5` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = Emit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/LightCasing` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/LightSign_001/merge2` — `merge`
- inputs: 0 ← `delete1`; 1 ← `LightCasing`

#### `/Parts/LightSign_001/grouprename1` — `grouprename`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=17)]: `renames` = 1 · `enable1` = "on" · `grouptype1` = "any" · `group1` = Emit · `newname1` = LightEmit · `conflict1` = "warn"

#### `/Parts/LightSign_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.02 · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/LightSign_001/transform3` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN+ 0.01` ƒ`-ch("../polyext_InsetTop/inset")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/LightSign_001/reverse2` — `reverse`
- inputs: 0 ← `transform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/LightSign_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/LightSign_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0 · `inset` = 0.004 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/LightSign_001/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`ch("../../../ModernBillboard/HorizSupports/polyextrude1/dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/LightSign_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/LightSign_001/LightPipe` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/LightSign_001/merge3` — `merge`
- inputs: 0 ← `grouprename1`; 1 ← `LightPipe`

#### `/Parts/LightSign_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/LightSign_001/transform17` — `xform`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/LightSign_001/transform4` — `xform`
- inputs: 0 ← `transform17`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.039661706890910864 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/LightSign_001/normal1` — `normal`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/Parts/LightSign_001/output0` — `output` [display, render]
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/Parts/LightSign_001/CreateTopDetails` (21 nodes, context Sop)

- dots: __dot1 ← TopMove 0 1; __dot2 ← transform1 0 1

#### `/Parts/LightSign_001/CreateTopDetails/knife1` — `knife`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0.03999999910593033 0 0 · `dir` = 1 0 0

#### `/Parts/LightSign_001/CreateTopDetails/IN` — `null`
- inputs: 0 ← `knife1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/LightSign_001/CreateTopDetails/TopMove` — `groupcreate`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../IN", D_XSIZE)*0.75` 0.01 1 · `t` = ƒ`bbox("../IN", D_XMAX)` ƒ`bbox("../IN", D_YMAX)` 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/LightSign_001/CreateTopDetails/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = LightTop · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/delete4` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/merge2` — `merge`
- inputs: 0 ← `delete2`; 1 ← `delete4`

#### `/Parts/LightSign_001/CreateTopDetails/delete1` — `delete`
- inputs: 0 ← `TopMove`
- parms [defaults: consensus(n=3347)]: `group` = LightTop · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Parts/LightSign_001/CreateTopDetails/transform1` — `xform`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=3618)]: `group` = TopMove · `t` = 0 0.02 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/LightSign_001/CreateTopDetails/delete3` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/group1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/Parts/LightSign_001/CreateTopDetails/delete5` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = Emit · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/LightSign_001/CreateTopDetails/delete8` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = Emit · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/divide2` — `divide`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Parts/LightSign_001/CreateTopDetails/delete7` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = Emit · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/delete6` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/LightSign_001/CreateTopDetails/merge1` — `merge`
- inputs: 0 ← `delete7`; 1 ← `delete6`

#### `/Parts/LightSign_001/CreateTopDetails/merge3` — `merge`
- inputs: 0 ← `divide2`; 1 ← `merge1`

#### `/Parts/LightSign_001/CreateTopDetails/merge4` — `merge`
- inputs: 0 ← `merge2`; 1 ← `merge3`

#### `/Parts/LightSign_001/CreateTopDetails/output0` — `output` [display, render]
- inputs: 0 ← `merge4`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
