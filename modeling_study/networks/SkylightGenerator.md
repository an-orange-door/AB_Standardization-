# SkylightGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.SkylightGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/SkylightGenerator_2.0/AB_8_8Sop_1SkylightGenerator_8_82.0`
- operator: `AB::SkylightGenerator::2.0` label "AB Skylight Creator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `IconSVG`, `ExtraFileOptions`, `VHDA`
- node count (incl. root, excl. locked nested HDA contents): 78
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `work_mode` "Work Mode" ordinal · default `0` · menu: 0 `0` Process, 1 `1` Output
- `uv_layout_on` "UV Layout" toggle · default `0`
- `lightmaps_on` "Lightmaps On" toggle · default `0`
- `vis_uv` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `PackGeo` "Pack Geo" toggle · default `1`
- `width` "Width" float · default `4` · range `0 10`
- `SideWallHeight` "Side Wall Height" float · default `1` · range `0.01! 10`
- `PeakWallHeight` "Peak Height" float · default `1` · range `0.01! 10`
- `depth` "Depth" float · default `6` · range `0 10`
- `divs` "Windows" integer · default `4` · range `1! 50`
- `inset1` "Frame Inset 1" float · default `0.05` · range `0.0001! 1`
- `inset2` "Frame Inset 2" float · default `0.01` · range `0.0001! 1`
- `inset3` "Frame Inset 3" float · default `0.075` · range `0.0001! 1`
- `dist` "Glass Frame Depth" float · default `0.04` · range `1e-05! 1`
- `sepparm` "Separator" separator · default ``
- `labelparm` "Bevel Options" label · default ``
- `add_bev` "Add Bevels" toggle · default `1`
- `bev_size` "Bevel Size" float · default `0.002` · range `0 10` · hidewhen `{ add_bev != 1 }`
- `filletshape` "Shape" ordinal · default `chamfer` · hidewhen `{ add_bev != 1 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round, 5 `profile` Profile
- `divisions` "Divisions" integer · default `2` · range `1! 10` · hidewhen `{ add_bev != 1 }`
- `sepparm2` "Separator" separator · default `` · hidewhen `{ use_color != 1 }`
- `labelparm2` "Color Options" label · default `` · hidewhen `{ use_color != 1 }`
- `EmitInt` "Emission Intensity" float · default `1` · range `0 10`
- `metal_color` "Metal" color size 3 · default `0.2 0.2 0.2` · range `0 1` · hidewhen `{ use_color != 1 }`
- `EmitColor` "Emit Color" color size 3 · default `1 0.824875 0.533` · range `0 1`
- `glass_color` "Glass" color size 3 · default `0.75 0.8 1` · range `0 1` · hidewhen `{ use_color != 1 }`

## Node type census

`polyextrude::2.0` 5, `switch` 5, `delete` 4, `null` 4, `attribcreate::2.0` 4, `object_merge` 4, `groupcreate` 3, `attribdelete` 3, `principledshader::2.0` 2, `texture::2.0` 2, `normal` 2, `merge` 2, `groupdelete` 2, `xform` 2, `uvunwrap` 2, `color` 2, `block_end` 2, `block_begin` 2, `convert` 2, `attribwrangle` 2, `matnet` 1, `colormix` 1, `vectofloat` 1, `add` 1, `polybevel::2.0` 1, `fuse` 1, `uvquickshade` 1, `material` 1, `fuse::2.0` 1, `connectivity` 1, `carve` 1, `ends` 1, `attribcopy` 1, `resample` 1, `copytopoints::2.0` 1, `uvlayout::3.0` 1, `output` 1, `attribpromote` 1, `pack` 1, `uvtransform::2.0` 1, `AB::HardwareMaker::2.0` 1

## Nested HDA types used

- `AB::HardwareMaker::2.0` ×1

## Networks

### Network `/ (asset root)` (71 nodes, context Sop)

- dots: __dot1 ← BaseSkylightIn1 0 1; __dot2 ← switchUVLayout 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`

#### `/mats` — `matnet`

#### `/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 5 · `closedall` = "on" · `usept0` = "on" · `pt0` = ƒ`ch("../width")/2` 0 0 · `pt1` = ƒ`ch("pt0x")` ƒ`ch("../SideWallHeight")` 0 · `pt2` = 0 ƒ`ch("../SideWallHeight")+ch("../PeakWallHeight")` 0 · `pt3` = ƒ`-ch("pt0x")` ƒ`ch("pt1y")` 0 · `pt4` = ƒ`-ch("pt0x")` 0 0

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../depth")` · `inset` = 0 · `divs` = ƒ`ch("../divs")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/BASE_SZ` — `null`
- inputs: 0 ← `polyextrude1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/group1` — `groupcreate`
- inputs: 0 ← `BASE_SZ`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../BASE_SZ", D_XSIZE)+1` ƒ`bbox("../BASE_SZ", D_YSIZE)` ƒ`bbox("../BASE_SZ", D_ZSIZE)+1` · `t` = ƒ`centroid("../BASE_SZ", D_X)` ƒ`centroid("../BASE_SZ", D_Y)+.1` ƒ`centroid("../BASE_SZ", D_Z)` · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2149)]: `group` = group1 · `splittype` = "elements" · `dist` = 0 · `inset` = ƒ`ch("../inset1")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = ƒ`-ch("inset")` · `inset` = ƒ`ch("../inset2")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/delete2` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = glass · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SkylightGlass

#### `/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvunwrap5`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 8 ƒ`ch("sx")` ƒ`ch("sx")`

#### `/BaseSkylightIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseSkylightOut

#### `/delete1` — `delete`
- inputs: 0 ← `BaseSkylightIn1`
- parms [defaults: consensus(n=3347)]: `group` = glass · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/group2` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../BASE_SZ", D_XSIZE)+1` ƒ`bbox("../BASE_SZ", D_YSIZE)` ƒ`bbox("../BASE_SZ", D_ZSIZE)+1` · `t` = ƒ`centroid("../BASE_SZ", D_X)` ƒ`centroid("../BASE_SZ", D_Y)+.01` ƒ`centroid("../BASE_SZ", D_Z)` · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/delete3` — `delete`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=3347)]: `group` = group2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/fuse1` — `fuse`
- inputs: 0 ← `delete3`

#### `/bev_edges` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 22 · `domaxedgeangle` = "on" · `maxedgeangle` = 90

#### `/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `bev_edges`
- parms [defaults: consensus(n=259)]: `group` = bev_edges · `grouptype` = 4 · `offset` = ƒ`ch("../bev_size")` · `filletshape` = ƒ`ch("../filletshape")` · `divisions` = ƒ`ch("../divisions")` · `allowvertexsplits` = "off"

#### `/switch2` — `switch`
- inputs: 0 ← `fuse1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../add_bev")`

#### `/groupdelete3` — `groupdelete`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SkylightMetal

#### `/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/merge1` — `merge`
- inputs: 0 ← `uvtransform1`; 1 ← `uvunwrap4`

#### `/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 12 · `origifzero` = "off"

#### `/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0 · `inset` = ƒ`ch("../inset3")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "on"

#### `/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront2 · `dist` = ƒ`-ch("../dist")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = glass · `outputback` = "off" · `outputsidegrp` = "off"

#### `/material1` — `material`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = @name=SkylightGlass · `shop_materialpath1` = ../mats/SkylightGlass · `group2` = "@name=Rivet_001 @name=SkylightMetal" · `shop_materialpath2` = ../mats/SkylightMetal

#### `/SkylightIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SkylightOut

#### `/RivetsIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RivetsOut

#### `/merge2` — `merge`
- inputs: 0 ← `SkylightIn`; 1 ← `RivetsIn1`

#### `/transform1` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `uvlayout1`

#### `/switchUVLayout` — `switch`
- inputs: 0 ← `transform1`; 1 ← `attribdelete2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../uv_layout_on")`

#### `/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `switchUVLayout`
- parms [defaults: consensus(n=1005)]: `group` = "metal_frame @name=HW_Bolt @name=HW_Nut @name=HW_Washer" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Metals/MetalSkylightFrames.MetalSkylightFrames'

#### `/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = glass · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Glass/Glass_OldDusty_01.Glass_OldDusty_01'

#### `/switchMaterials` — `switch`
- inputs: 0 ← `material1`; 1 ← `unreal_material1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MaterialStyle")`

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `switchMaterials`
- parms: `g0` = 0

#### `/switchUV_Vis` — `switch`
- inputs: 0 ← `switchMaterials`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vis_uv")`

#### `/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `group` = @name=SkylightGlass · `class` = 3 · `color` = ƒ`ch("../glass_colorr")` ƒ`ch("../glass_colorg")` ƒ`ch("../glass_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = @name=SkylightMetal · `class` = 3 · `color` = ƒ`ch("../metal_colorr")` ƒ`ch("../metal_colorg")` ƒ`ch("../metal_colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/BaseSkylightIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BaseSkylightOut

#### `/delete4` — `delete`
- inputs: 0 ← `BaseSkylightIn2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/fuse2` — `fuse::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/connectivity1` — `connectivity`
- inputs: 0 ← `fuse2`

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/normal2` — `normal`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/convert1` — `convert`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/ends1` — `ends`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/convert2` — `convert`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/resample1` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 3

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `resample1`; 1 ← `normal2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = " N" · `usenewname` = "off" · `newname` = ""

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `FinalScale` = 0.20000000000000001 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/transform2` — `xform`
- inputs: 0 ← `HardwareMaker2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_begin2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/pack1` — `pack`
- inputs: 0 ← `switchUV_Vis`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = ""

#### `/switchAddPack` — `switch`
- inputs: 0 ← `switchUV_Vis`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../PackGeo")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switchAddPack`
- parms: `outputidx` = 0

#### `/BaseSkylightOut` — `null`
- inputs: 0 ← `polyextrude5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_end2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Seed_RivetColor` = 1 · `Rivet_Color1pos` = 0 · `Rivet_Color1c` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `Rivet_Color1interp` = "linear" · `Rivet_Color2pos` = 1 · `Rivet_Color2c` = 0.33300000429153442 0.33300000429153442 0.33300000429153442 · `Rivet_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Seed_RivetColor`, `Rivet_Color`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribwrangle2`
- parms: `dtldel` = xform

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/attribdelete3` — `attribdelete`
- inputs: 0 ← `attribpromote1`
- parms: `ptdel` = id

#### `/RivetsOut` — `null`
- inputs: 0 ← `attribdelete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SkylightOut` — `null`
- inputs: 0 ← `color2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/mats` (6 nodes, context Vop)


#### `/mats/SkylightMetal` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `rough` = 0.20000000000000001 · `metallic` = 1 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_Brushed_001_Basecolor.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/texture2` — `texture::2.0`
- parms: `signature` = default · `map` = $AB_TEX/Metal_HexGrid_01_Trans.tga

#### `/mats/vectofloat1` — `vectofloat`
- inputs: 0 ← `texture2`

#### `/mats/colormix1` — `colormix`
- inputs: 2 ← `vectofloat1`
- parms [defaults: consensus(n=42)]: `primary` = 0 0 0 · `secondary` = ƒ`ch("../../EmitColorr")` ƒ`ch("../../EmitColorg")` ƒ`ch("../../EmitColorb")`

#### `/mats/SkylightGlass` — `principledshader::2.0` [display, render]
- inputs: 27 ← `colormix1`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor` = 1 1 1 · `emitint` = ƒ`ch("../../EmitInt")` · `emitcolor` = 1 0.59927332401275635 0.44599997997283936 · `basecolor_useTexture` = "on" · `basecolor_texture` = $AB_TEX/Metal_HexGrid_01_Basecolor.tga · `rough_useTexture` = "on" · `rough_texture` = $AB_TEX/Metal_HexGrid_01_Roughness.tga · `transparency_useTexture` = "on" · `transparency_texture` = opdef:/AB::Sop/SkylightCreator_::2.0?Metal_HexGrid_01_Trans_02.tga · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBumpAndNormal_enable` = "on" · `baseNormal_texture` = $AB_TEX/Metal_HexGrid_01_Normal.tga · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/texture1` — `texture::2.0`
- parms: `signature` = default · `map` = $AB_TEX/Metal_HexGrid_01_Mask.tga

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RivetColor"));
v@Cd=vector(chramp('Rivet_Color', r));
```
