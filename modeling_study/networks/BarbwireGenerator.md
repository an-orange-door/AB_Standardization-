# BarbwireGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modeling/AB.BarbwireGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/BarbwireGenerator_2.0/AB_8_8Sop_1BarbwireGenerator_8_82.0`
- operator: `AB::BarbwireGenerator::2.0` label "Barbwire Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 63
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `PathShape` "Path Shape" ordinal · default `0` · menu: 0 `0` Straight, 1 `1` Deformed
- `UVLayoutOn` "UV Layout" toggle · default `0`
- `BarbwireLength` "Length" float · default `20` · range `0 10` · help: Vertical Size of the Spiral
- `loops` "Loops" float · default `10` · range `0 1` · help: Number of turns the spiral will make. 
- `points` "Points" integer · default `200` · range `0! 500` · help: Increases the Resolution of the Spiral
- `DeformPoint01` "Deform Point One" float · default `5` · range `-20 20`
- `DeformPoint02` "Deform Point Two" float · default `-5` · range `-20 20`
- `labelparm` "Noise" label · default ``
- `lac` "Lacunarity" float · default `1.841` · range `0 4`
- `offset` "Offset" vector size 3 · default `0 0 0` · range `0 10`
- `elementscale` "Scale" vector size 3 · default `2 2 2` · range `0 10`
- `height` "Height" float · default `1` · range `0 10`
- `elementsize` "Element Size" float · default `1` · range `0 10`
- `basis` "Noise Type" string · default `simplex` · range `0 1` · menu: 0 `sine` Sinusoid, 1 `perlin` Perlin, 2 `pperlin` Periodic Perlin, 3 `simplex` Simplex (Improved Perlin), 4 `sparse` Sparse Convolution, 5 `flow` Flow, 6 `pflow` Periodic Flow, 7 `worleyFA` Worley (cellular) F1, 8 `worleyFB` Worley (cellular) F2-F1, 9 `mworleyFA` Manhattan Worley (cellular) F1, 10 `mworleyFB` Manhattan Worley (cellular) F2-F1, 11 `cworleyFA` Chebyshev Worley (cellular) F1, 12 `cworleyFB` Chebyshev Worley (cellular) F2-F1, 13 `alligator` Alligator
- `fractal` "Fractal Type" string · default `hmfT` · range `0 1` · menu: 0 `none` None, 1 `fBm` Standard (fBm), 2 `mfT` Terrain, 3 `hmfT` Hybrid Terrain
- `oct` "Max Octaves" integer · default `8` · range `0 16`
- `rough` "Roughness" float · default `0.5` · range `0 1`
- `Barb_Color` "Barb Color" ramp_rgb · default `6` · range `1! 10`
- `seed_Barb_Color` "Seed Barb Color" integer · default `1` · range `0 10`
- `color` "Color" color size 3 · default `0.1 0.1 0.1` · range `0 1`

## Node type census

`xform` 10, `null` 3, `switch` 3, `merge` 2, `edit` 2, `convert` 2, `reverse` 2, `block_begin` 2, `normal` 2, `attribwrangle` 2, `uvlayout::3.0` 2, `attribdelete` 2, `partition` 2, `groupdelete` 2, `attribcreate::2.0` 2, `circle` 1, `curve` 1, `sweep` 1, `texture` 1, `polyframe` 1, `copytopoints::2.0` 1, `block_end` 1, `sweep::2.0` 1, `uvunwrap` 1, `attribcopy` 1, `connectivity` 1, `pack` 1, `polysoup` 1, `material` 1, `matnet` 1, `principledshader::2.0` 1, `color` 1, `mountain::2.0` 1, `output` 1, `line` 1, `pathdeform` 1, `labs::spiral::1.1` 1

## Nested HDA types used

- `labs::spiral::1.1` ×1

## Networks

### Network `/ (asset root)` (61 nodes, context Sop)


#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = ƒ`ch("radx")` 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 10 · `arc` = "closed" · `angle` = 0 360

#### `/xform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../circle1/radx")*2` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/merge1` — `merge`
- inputs: 0 ← `circle1`; 1 ← `xform2`

#### `/xform3` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.0299999993 · `updateaffectednmls` = "off"

#### `/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "-0.115738,-0.0274909,0 -0.0822287,0.00227735,0 -0.0519724,0.0234242,0 -0.036519,0.0313949,0 -0.00658805,0.0333469,0 0.0301749,0.0317203,0 0.0475804,0.0268402,0 0.0630338,0.00976008,0 0.0620578,-0.0105734,0 0.0505084,-0.0278162,0 0.0373323,-0.0313949,0 0.0163481,-0.035299,0 -0.0222042,-0.0351363,0 -0.0383083,-0.0312322,0 -0.0516471,-0.0234242,0 -0.0604311,-0.0128508,0 -0.0618952,-0.00113868,0 -0.0610818,0.0130134,0 -0.0542498,0.0201708,0 -0.0331029,0.0310696,0 0.0145588,0.0326963,0 0.0505084,0.0258642,0 0.0651485,0.0081334,0 0.0923141,-0.0148028,0 0.106466,-0.0268402,0.0137899 " · `close` = "off"

#### `/xform4` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.019999999599999999 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/xform8` — `xform`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.7899999600000001 · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/edit1` — `edit`
- inputs: 0 ← `xform8`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "10 " · `grouptype` = "points" · `t` = 0 -0.0030836835499999998 0 · `s` = 1 1 1 · `p` = 0.037267528500000001 -0.0652663037 0.015949007099999999 · `leadislandhint` = "" · `distmetric` = "globalconnected" · `depth` = 0.10000000100000001 0.10000000100000001

#### `/sweep2` — `sweep`
- inputs: 0 ← `xform4`; 1 ← `edit1`; 2 ← `edit1`
- parms [defaults: consensus(n=18)]: `xgrp` = "" · `pathgrp` = "" · `refgrp` = "" · `cycle` = "all" · `angle` = "off" · `noflip` = "off" · `skipcoin` = "on" · `aimatref` = "off" · `usevtx` = "off" · `vertex` = 0 · `xformbyattribs` = "off" · `scale` = 1 · `twist` = 0 · `roll` = 0 · `newg` = "off" · `sweepgrp` = sweepGroup · `ptattribs` = "uv Cd Alpha v" · `skin` = "auto" · `fast` = "off" · `polyout` = "off"

#### `/edit2` — `edit`
- inputs: 0 ← `sweep2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = "240-249 " · `grouptype` = "points" · `t` = 0 0 0 · `s` = 0 0 0 · `p` = 0.30192017599999998 -0.136653051 0.033766038700000001 · `leadislandhint` = "" · `distmetric` = "globalconnected" · `depth` = 0.10000000100000001 0.10000000100000001

#### `/texture2` — `texture`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "sarclen" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/convert2` — `convert`
- inputs: 0 ← `texture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/xform5` — `xform`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updatenmls` = "on" · `updateaffectednmls` = "off"

#### `/reverse1` — `reverse`
- inputs: 0 ← `xform5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/spiral2` — `labs::spiral::1.1`
- nested HDA instance, locked (matches definition)
- parms: `fd_basesettings` = 0 · `radius` = 1 1 · `height` = ƒ`ch("../BarbwireLength")` · `loops` = ƒ`ch("../loops")` · `fd_transformsettings` = 0 · `fd_advancedsettings` = 0 · `points` = ƒ`ch("../points")`

#### `/transform4` — `xform`
- inputs: 0 ← `spiral2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/mountain2` — `mountain::2.0`
- inputs: 0 ← `transform4`
- parms: `height` = ƒ`ch("../height")` · `elementsize` = ƒ`ch("../elementsize")` · `elementscale` = ƒ`ch("../elementscalex")` ƒ`ch("../elementscaley")` ƒ`ch("../elementscalez")` · `offset` = ƒ`ch("../offsetx")` ƒ`ch("../offsety")` ƒ`ch("../offsetz")` · `basis` = ƒ`chs("../basis")` · `fractal` = ƒ`chs("../fractal")` · `oct` = ƒ`ch("../oct")` · `lac` = ƒ`ch("../lac")` · `rough` = ƒ`ch("../rough")`

#### `/transform3` — `xform`
- inputs: 0 ← `mountain2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/MainCurveOut` — `null`
- inputs: 0 ← `transform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 0 0 1 · `dist` = ƒ`bbox("../MainCurveOut", D_ZSIZE)` · `points` = 6 · `order` = 4

#### `/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `group` = 2 · `grouptype` = "points" · `t` = ƒ`ch("../DeformPoint01")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `group` = 4 · `grouptype` = "points" · `t` = ƒ`ch("../DeformPoint02")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/pathdeform2` — `pathdeform`
- inputs: 0 ← `transform3`; 1 ← `transform2`
- parms: `mapdeform` = 0 0 0 · `mapping` = 0 · `curve_endunit` = "fractiongeolength" · `curve_posoffsetunit` = "fractioncurvelength" · `curve_posoffset` = 0.14199999999999999 · `sepparm2` =  · `startbehavior` = "extend" · `endbehavior` = "extend" · `deform` = 0 · `taper_enable` = "on" · `taper_enableramp` = "on" · `taper_ramp` = 3 · `rotate_enable` = "on" · `rotate_ramp` = 3 · `rigid_folder` = 0 · `rigid_method` = "rigidgroup" · `soften_metric` = "edge" · `geo_align` = 0 · `geo_controlaxis` = "z" · `geo_controlup` = "y" · `curve_align` = 0 · `curve_controlup` = "yaxis" · `sepparm` =  · `geo_capture` = 0 · `geo_origin` = "relativebbox" · `sepparm4` =  · `geo_offsetunit` = "fractiongeolength" · `sepparm3` =  · `taper_ramp1pos` = 0 · `taper_ramp1value` = 1 · `taper_ramp1interp` = "linear" · `taper_ramp2pos` = 0.32865169644355774 · `taper_ramp2value` = 0.75555557012557983 · `taper_ramp2interp` = "linear" · `rotate_ramp1pos` = 0 · `rotate_ramp1value` = 0 · `rotate_ramp1interp` = "linear" · `rotate_ramp2pos` = 0.34691011905670166 · `rotate_ramp2value` = 0.3695652186870575 · `rotate_ramp2interp` = "linear" · `soften_fallofframp1pos` = 0 · `soften_fallofframp1value` = 1 · `soften_fallofframp1interp` = "monotonecubic" · `soften_fallofframp2pos` = 1 · `soften_fallofframp2value` = 0 · `soften_fallofframp2interp` = "monotonecubic" · `taper_ramp3pos` = 1 · `taper_ramp3value` = 1 · `taper_ramp3interp` = "linear" · `rotate_ramp3pos` = 1 · `rotate_ramp3value` = 1 · `rotate_ramp3interp` = "linear"

#### `/MainCurveOutDeformed` — `null`
- inputs: 0 ← `pathdeform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch1` — `switch`
- inputs: 0 ← `MainCurveOut`; 1 ← `MainCurveOutDeformed`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../PathShape")`

#### `/CurveOut` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/polyframe1` — `polyframe`
- inputs: 0 ← `CurveOut`

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `normal1`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/asign_instance_id` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_begin1_metadata1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `asign_instance_id`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 2 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `rect_center0` = 0.14965635538101196 0.5 · `rect_size0` = 0.29931271076202393 1

#### `/switch2` — `switch`
- inputs: 0 ← `foreach_end1`; 1 ← `uvlayout2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../UVLayoutOn")`

#### `/attribcopy1` — `attribcopy`
- inputs: 0 ← `switch2`; 1 ← `switch2`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "vertices" · `destgrouptype` = "vertices" · `attribname` = uv · `usenewname` = "on" · `newname` = uv1

#### `/partition1` — `partition`
- inputs: 0 ← `attribcopy1`
- parms [defaults: consensus(n=51)]: `rule` = BW_barb_`@colorid

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `partition1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `seed_Barb_Color` = ƒ`ch("../seed_Barb_Color")` · `Barb_Color` = ƒ`ch("../Barb_Color")` · `Barb_Color1pos` = ƒ`ch("../Barb_Color1pos")` · `Barb_Color1c` = ƒ`ch("../Barb_Color1cr")` ƒ`ch("../Barb_Color1cg")` ƒ`ch("../Barb_Color1cb")` · `Barb_Color1interp` = ƒ`ch("../Barb_Color1interp")` · `Barb_Color2pos` = ƒ`ch("../Barb_Color2pos")` · `Barb_Color2c` = ƒ`ch("../Barb_Color2cr")` ƒ`ch("../Barb_Color2cg")` ƒ`ch("../Barb_Color2cb")` · `Barb_Color2interp` = ƒ`ch("../Barb_Color2interp")` · `Barb_Color3pos` = ƒ`ch("../Barb_Color3pos")` · `Barb_Color3c` = ƒ`ch("../Barb_Color3cr")` ƒ`ch("../Barb_Color3cg")` ƒ`ch("../Barb_Color3cb")` · `Barb_Color3interp` = ƒ`ch("../Barb_Color3interp")` · `Barb_Color4pos` = ƒ`ch("../Barb_Color4pos")` · `Barb_Color4c` = ƒ`ch("../Barb_Color4cr")` ƒ`ch("../Barb_Color4cg")` ƒ`ch("../Barb_Color4cb")` · `Barb_Color4interp` = ƒ`ch("../Barb_Color4interp")` · `Barb_Color5pos` = ƒ`ch("../Barb_Color5pos")` · `Barb_Color5c` = ƒ`ch("../Barb_Color5cr")` ƒ`ch("../Barb_Color5cg")` ƒ`ch("../Barb_Color5cb")` · `Barb_Color5interp` = ƒ`ch("../Barb_Color5interp")` · `Barb_Color6pos` = ƒ`ch("../Barb_Color6pos")` · `Barb_Color6c` = ƒ`ch("../Barb_Color6cr")` ƒ`ch("../Barb_Color6cg")` ƒ`ch("../Barb_Color6cb")` · `Barb_Color6interp` = ƒ`ch("../Barb_Color6interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `seed_Barb_Color`, `Barb_Color`

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = "colorid tangentu class" · `primdel` = id · `dtldel` = "coverage numnonpacked"

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Barbs

#### `/sweep3` — `sweep::2.0`
- inputs: 0 ← `CurveOut`; 1 ← `xform3`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/reverse2` — `reverse`
- inputs: 0 ← `sweep3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/convert5` — `convert`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/normal2` — `normal`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 2

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `rect_center0` = 0.65165956318378448 0.5 · `rect_size0` = 0.69668087363243103 1

#### `/switch3` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvlayout1`
- comment: Referenced from switch2
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch2/input")`

#### `/connectivity1` — `connectivity`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=108)]: `connecttype` = "point"

#### `/partition2` — `partition`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=51)]: `rule` = BW_wire`@class

#### `/color1` — `color`
- inputs: 0 ← `partition2`
- parms: `color` = ƒ`ch("../colorr")` ƒ`ch("../colorg")` ƒ`ch("../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/groupdelete2` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `groupdelete2`
- parms: `ptdel` = "colorid tangentu class" · `primdel` = id · `dtldel` = "coverage numnonpacked"

#### `/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Wire

#### `/merge2` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `attribcreate2`

#### `/XformAndCenter` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/material1` — `material`
- inputs: 0 ← `XformAndCenter`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ../mats/BW_barbwire

#### `/polysoup1` — `polysoup`
- inputs: 0 ← `material1`
- parms [defaults: consensus(n=2)]: `group` = "" · `ignoreattribs` = "off" · `ignoregroups` = "off" · `minpolys` = 1 · `convex` = "off" · `usemaxsides` = "on" · `maxsides` = 3 · `mergeverts` = "on"

#### `/pack1` — `pack` [bypass]
- inputs: 0 ← `polysoup1`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = Cd · `transfer_groups` = ""

#### `/mats` — `matnet`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `pack1`
- parms: `outputidx` = 0

### Network `/mats` (1 nodes, context Vop)


#### `/mats/BW_barbwire` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `basecolor_usePackedColor` = "on" · `rough` = 0.45000000000000001 · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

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
float r = rand(@colorid*chi("seed_Barb_Color"));
v@Cd=vector(chramp('Barb_Color', r));
```
