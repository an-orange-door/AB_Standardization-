# RoadTerrainGenerator 2.9 — network description

- source: `U:/Git/AssetBashTools/Sops/WorldBuilding/AB.RoadTerrainGenerator.2.9.hda`
- extracted: `C:/abtmp/mx/RoadTerrainGenerator_2.9/AB_8_8Sop_1RoadTerrainGenerator_8_82.9`
- operator: `AB::RoadTerrainGenerator::2.9` label "Road Terrain"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 589
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `RD_add_ut_poles` "Add Util. Poles" toggle · default `1`
- **[group] Road Options** (`folder0`)
  - `iterations` "Slope Blur" integer · default `53` · range `0 100`
  - `iterations2` "Position Blur" integer · default `72` · range `0 100`
  - `segs` "Segments" integer · default `600` · range `1! 1000`
  - `Slope_Scalar` "Slope Scalar" float · default `-10` · range `-10 10`
- **[group] Utility Pole Options** (`folder0_1`)
  - `UP_length` "Pole Spacing" float · default `40` · range `0! 5`
  - `UP_normNoise1` "Normal Noise" label · default ``
  - `freq` "Frequency" float size 3 · default `100 100 100` · range `0 10`
  - `offset` "Offset" float size 3 · default `0 0 0` · range `0 10`
  - `amp` "Amplitude" float · default `0.618` · range `-1 1`
  - `rough` "Roughness" float · default `0.5` · range `0 1`
  - `UP_wireOpts` "Wire Options" label · default ``
  - `UP_segs2` "Wire Divisions" integer · default `44` · range `1! 50`
  - `radius` "Wire Radius" float · default `0.01` · range `0 10`
  - `div` "Wire Segments" integer · default `4` · range `3! 10`
- **[group] Color Options** (`folder0_2`)
  - `ut_pole_clr` "Utility Pole Colors" label · default ``
  - `Wood` "Wood" ramp_rgb · default `5` · range `1! 10`
  - `Wires` "Wires" ramp_rgb · default `5` · range `1! 10`
- **[group] Texture Option** (`folder0_3`)

## Node type census

`object_merge` 57, `delete` 52, `null` 52, `attribwrangle` 36, `subnet` 32, `xform` 28, `merge` 27, `resample` 23, `attribdelete` 21, `groupcreate` 21, `carve` 18, `fuse::2.0` 16, `convert` 14, `block_begin` 12, `reverse` 11, `polyframe` 10, `output` 10, `copytopoints::2.0` 9, `block_end` 9, `skin` 8, `uvtransform::2.0` 8, `grouprange` 8, `groupdelete` 8, `color` 6, `parameter` 6, `normal` 5, `texture` 5, `attribpromote` 5, `polyextrude::2.0` 5, `polypath` 5, `principledshader::2.0` 5, `uvlayout::3.0` 3, `material` 3, `add` 3, `line` 2, `sweep::2.0` 2, `matnet` 2, `principledshadercore` 2, `partition` 2, `connectivity` 2, `switch` 2, `attribblur` 2, `uvunwrap` 2, `name` 2, `pack` 2, `edit` 2, `ray` 1, `divide` 1, `polydoctor` 1, `rop_fbx` 1, `attribremap` 1, `convertline` 1, `split` 1, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `aanoise` 1, `turbnoise` 1, `bind` 1, `fit` 1, `floattoint` 1, `sort` 1, `AOD::MOD::UtilityPoleKaker::2.5` 1, `polywire` 1, `attribrandomize` 1, `box` 1, `polybevel::3.0` 1, `curve` 1, `AOD::connect_and_partition::1.0` 1

## Nested HDA types used

- `AOD::MOD::UtilityPoleKaker::2.5` ×1
- `AOD::connect_and_partition::1.0` ×1

## Networks

### Network `/ (asset root)` (26 nodes, context Sop)


#### `/CreateGuardRails` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `side_rails_adjy` = 0.25
- spare parms: `label1`, `side_rails_adjy`, `label2`, `label3`, `label4`

#### `/CreateSidePosts` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `post_adj1` = 0.36699999999999999 · `post_adj2` = -0.29999999999999999 · `post_adj3` = 0.34999999999999998 · `post_adj4` = -0.33600000000000002
- spare parms: `label1`, `label2`, `label3`, `label4`, `post_adj1`, `post_adj2`, `post_adj3`, `post_adj4`

#### `/StreetCurves` — `subnet`

#### `/CreateRoad` — `subnet`

#### `/curveAnalysis` — `subnet`

#### `/CreateUtilityPoles` — `subnet` [display, render]

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoadOut

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../GuardRailsOut

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SidePostsOut

#### `/merge1` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`; 2 ← `object_merge3`

#### `/RoadOut` — `null`
- inputs: 0 ← `CreateRoad`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePostPart` — `subnet`

#### `/SidePostPartOut` — `null`
- inputs: 0 ← `CreatePostPart`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGuardRailCurve` — `subnet`

#### `/GuardRailCurveOut` — `null`
- inputs: 0 ← `CreateGuardRailCurve`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/GuardRailsOut` — `null`
- inputs: 0 ← `CreateGuardRails`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SideRailsCurves` — `subnet`

#### `/SidePostsOut` — `null`
- inputs: 0 ← `CreateSidePosts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoadCurveIn` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TerrainIn` — `null`
- inputs: 0 ← `(1)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/MASTER_CURVE` — `null`
- inputs: 0 ← `curveAnalysis`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/UtilityPolesOut` — `null`
- inputs: 0 ← `CreateUtilityPoles`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UtilityPolesOut

#### `/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `object_merge4`

#### `/switchAddUtilityPoles` — `switch`
- inputs: 0 ← `merge1`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../RD_add_ut_poles")`

#### `/output0` — `output`
- inputs: 0 ← `switchAddUtilityPoles`
- parms: `outputidx` = 0

### Network `/CreateGuardRails` (50 nodes, context Sop)

- network boxes: `__netbox1`

#### `/CreateGuardRails/siderail0` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `domainu2` = 1 · `domainv1` = 0 · `domainv2` = 1
- spare parms: `label1`, `label2`, `label3`, `label4`, `domainu1`, `domainu2`, `domainv1`, `domainv2`

#### `/CreateGuardRails/siderail1` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `domainu2` = 1 · `domainv1` = 0 · `domainv2` = 1
- spare parms: `label1`, `label2`, `label3`, `label4`, `domainu1`, `domainu2`, `domainv1`, `domainv2`

#### `/CreateGuardRails/siderail2` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `domainu2` = 1 · `domainv1` = 0 · `domainv2` = 1
- spare parms: `label1`, `label2`, `label3`, `label4`, `domainu1`, `domainu2`, `domainv1`, `domainv2`

#### `/CreateGuardRails/siderail3` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `domainu2` = 1 · `domainv1` = 0 · `domainv2` = 1
- spare parms: `label1`, `label2`, `label3`, `label4`, `domainu1`, `domainu2`, `domainv1`, `domainv2`

#### `/CreateGuardRails/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../GuardRailCurveOut

#### `/CreateGuardRails/transform8` — `xform`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGuardRails/object_merge12` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SIDE_CURVE_01

#### `/CreateGuardRails/transform1` — `xform`
- inputs: 0 ← `object_merge12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGuardRails/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform8`; 1 ← `transform1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateGuardRails/object_merge24` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SIDE_RAIL_01

#### `/CreateGuardRails/object_merge25` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SIDE_RAIL_02

#### `/CreateGuardRails/object_merge26` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SIDE_RAIL_03

#### `/CreateGuardRails/object_merge27` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SIDE_RAIL_04

#### `/CreateGuardRails/merge4` — `merge`
- inputs: 0 ← `object_merge24`; 1 ← `object_merge25`; 2 ← `object_merge26`; 3 ← `object_merge27`

#### `/CreateGuardRails/convert1_` — `convert`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateGuardRails/transform7` — `xform`
- inputs: 0 ← `convert1_`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../side_rails_adjy")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGuardRails/normal2` — `normal`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateGuardRails/attribdelete2` — `attribdelete`
- inputs: 0 ← `normal2`
- parms: `ptdel` = tangentu

#### `/CreateGuardRails/side_rail_metal` — `groupcreate`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateGuardRails/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../GuardRailCurveOut

#### `/CreateGuardRails/transform12` — `xform`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = -1 1 1 · `scale` = 1

#### `/CreateGuardRails/object_merge14` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SIDE_CURVE_03

#### `/CreateGuardRails/transform4` — `xform`
- inputs: 0 ← `object_merge14`
- comment: Referenced from transform1
- parms [defaults: consensus(n=3618)]: `group` = ƒ`chs("../transform1/group")` · `grouptype` = ƒ`ch("../transform1/grouptype")` · `xOrd` = ƒ`ch("../transform1/xOrd")` · `rOrd` = ƒ`ch("../transform1/rOrd")` · `t` = ƒ`ch("../transform1/tx")` ƒ`ch("../transform1/ty")` ƒ`ch("../transform1/tz")` · `r` = ƒ`ch("../transform1/rx")` ƒ`ch("../transform1/ry")` ƒ`ch("../transform1/rz")` · `s` = ƒ`ch("../transform1/sx")` ƒ`ch("../transform1/sy")` ƒ`ch("../transform1/sz")` · `shear` = ƒ`ch("../transform1/shear1")` ƒ`ch("../transform1/shear2")` ƒ`ch("../transform1/shear3")` · `scale` = ƒ`ch("../transform1/scale")` · `p` = ƒ`ch("../transform1/px")` ƒ`ch("../transform1/py")` ƒ`ch("../transform1/pz")` · `pr` = ƒ`ch("../transform1/prx")` ƒ`ch("../transform1/pry")` ƒ`ch("../transform1/prz")` · `prexform_xOrd` = ƒ`ch("../transform1/prexform_xOrd")` · `prexform_rOrd` = ƒ`ch("../transform1/prexform_rOrd")` · `prexform_t` = ƒ`ch("../transform1/prexform_tx")` ƒ`ch("../transform1/prexform_ty")` ƒ`ch("../transform1/prexform_tz")` · `prexform_r` = ƒ`ch("../transform1/prexform_rx")` ƒ`ch("../transform1/prexform_ry")` ƒ`ch("../transform1/prexform_rz")` · `prexform_s` = ƒ`ch("../transform1/prexform_sx")` ƒ`ch("../transform1/prexform_sy")` ƒ`ch("../transform1/prexform_sz")` · `prexform_shear` = ƒ`ch("../transform1/prexform_shear1")` ƒ`ch("../transform1/prexform_shear2")` ƒ`ch("../transform1/prexform_shear3")` · `movecentroid` = ƒ`ch("../transform1/movecentroid")` · `attribs` = ƒ`chs("../transform1/attribs")` · `updatenmls` = ƒ`ch("../transform1/updatenmls")` · `updateaffectednmls` = ƒ`ch("../transform1/updateaffectednmls")` · `vlength` = ƒ`ch("../transform1/vlength")` · `invertxform` = ƒ`ch("../transform1/invertxform")` · `addattrib` = ƒ`ch("../transform1/addattrib")` · `outputattrib` = ƒ`chs("../transform1/outputattrib")` · `outputmerge` = ƒ`ch("../transform1/outputmerge")`

#### `/CreateGuardRails/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `transform12`; 1 ← `transform4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateGuardRails/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../GuardRailCurveOut

#### `/CreateGuardRails/transform13` — `xform`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGuardRails/object_merge15` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SIDE_CURVE_04

#### `/CreateGuardRails/transform5` — `xform`
- inputs: 0 ← `object_merge15`
- comment: Referenced from transform1
- parms [defaults: consensus(n=3618)]: `group` = ƒ`chs("../transform1/group")` · `grouptype` = ƒ`ch("../transform1/grouptype")` · `xOrd` = ƒ`ch("../transform1/xOrd")` · `rOrd` = ƒ`ch("../transform1/rOrd")` · `t` = ƒ`ch("../transform1/tx")` ƒ`ch("../transform1/ty")` ƒ`ch("../transform1/tz")` · `r` = ƒ`ch("../transform1/rx")` ƒ`ch("../transform1/ry")` ƒ`ch("../transform1/rz")` · `s` = ƒ`ch("../transform1/sx")` ƒ`ch("../transform1/sy")` ƒ`ch("../transform1/sz")` · `shear` = ƒ`ch("../transform1/shear1")` ƒ`ch("../transform1/shear2")` ƒ`ch("../transform1/shear3")` · `scale` = ƒ`ch("../transform1/scale")` · `p` = ƒ`ch("../transform1/px")` ƒ`ch("../transform1/py")` ƒ`ch("../transform1/pz")` · `pr` = ƒ`ch("../transform1/prx")` ƒ`ch("../transform1/pry")` ƒ`ch("../transform1/prz")` · `prexform_xOrd` = ƒ`ch("../transform1/prexform_xOrd")` · `prexform_rOrd` = ƒ`ch("../transform1/prexform_rOrd")` · `prexform_t` = ƒ`ch("../transform1/prexform_tx")` ƒ`ch("../transform1/prexform_ty")` ƒ`ch("../transform1/prexform_tz")` · `prexform_r` = ƒ`ch("../transform1/prexform_rx")` ƒ`ch("../transform1/prexform_ry")` ƒ`ch("../transform1/prexform_rz")` · `prexform_s` = ƒ`ch("../transform1/prexform_sx")` ƒ`ch("../transform1/prexform_sy")` ƒ`ch("../transform1/prexform_sz")` · `prexform_shear` = ƒ`ch("../transform1/prexform_shear1")` ƒ`ch("../transform1/prexform_shear2")` ƒ`ch("../transform1/prexform_shear3")` · `movecentroid` = ƒ`ch("../transform1/movecentroid")` · `attribs` = ƒ`chs("../transform1/attribs")` · `updatenmls` = ƒ`ch("../transform1/updatenmls")` · `updateaffectednmls` = ƒ`ch("../transform1/updateaffectednmls")` · `vlength` = ƒ`ch("../transform1/vlength")` · `invertxform` = ƒ`ch("../transform1/invertxform")` · `addattrib` = ƒ`ch("../transform1/addattrib")` · `outputattrib` = ƒ`chs("../transform1/outputattrib")` · `outputmerge` = ƒ`ch("../transform1/outputmerge")`

#### `/CreateGuardRails/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `transform13`; 1 ← `transform5`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateGuardRails/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../GuardRailCurveOut

#### `/CreateGuardRails/transform3` — `xform`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGuardRails/object_merge13` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SIDE_CURVE_02

#### `/CreateGuardRails/transform6` — `xform`
- inputs: 0 ← `object_merge13`
- comment: Referenced from transform1
- parms [defaults: consensus(n=3618)]: `group` = ƒ`chs("../transform1/group")` · `grouptype` = ƒ`ch("../transform1/grouptype")` · `xOrd` = ƒ`ch("../transform1/xOrd")` · `rOrd` = ƒ`ch("../transform1/rOrd")` · `t` = ƒ`ch("../transform1/tx")` ƒ`ch("../transform1/ty")` ƒ`ch("../transform1/tz")` · `r` = ƒ`ch("../transform1/rx")` ƒ`ch("../transform1/ry")` ƒ`ch("../transform1/rz")` · `s` = ƒ`ch("../transform1/sx")` ƒ`ch("../transform1/sy")` ƒ`ch("../transform1/sz")` · `shear` = ƒ`ch("../transform1/shear1")` ƒ`ch("../transform1/shear2")` ƒ`ch("../transform1/shear3")` · `scale` = ƒ`ch("../transform1/scale")` · `p` = ƒ`ch("../transform1/px")` ƒ`ch("../transform1/py")` ƒ`ch("../transform1/pz")` · `pr` = ƒ`ch("../transform1/prx")` ƒ`ch("../transform1/pry")` ƒ`ch("../transform1/prz")` · `prexform_xOrd` = ƒ`ch("../transform1/prexform_xOrd")` · `prexform_rOrd` = ƒ`ch("../transform1/prexform_rOrd")` · `prexform_t` = ƒ`ch("../transform1/prexform_tx")` ƒ`ch("../transform1/prexform_ty")` ƒ`ch("../transform1/prexform_tz")` · `prexform_r` = ƒ`ch("../transform1/prexform_rx")` ƒ`ch("../transform1/prexform_ry")` ƒ`ch("../transform1/prexform_rz")` · `prexform_s` = ƒ`ch("../transform1/prexform_sx")` ƒ`ch("../transform1/prexform_sy")` ƒ`ch("../transform1/prexform_sz")` · `prexform_shear` = ƒ`ch("../transform1/prexform_shear1")` ƒ`ch("../transform1/prexform_shear2")` ƒ`ch("../transform1/prexform_shear3")` · `movecentroid` = ƒ`ch("../transform1/movecentroid")` · `attribs` = ƒ`chs("../transform1/attribs")` · `updatenmls` = ƒ`ch("../transform1/updatenmls")` · `updateaffectednmls` = ƒ`ch("../transform1/updateaffectednmls")` · `vlength` = ƒ`ch("../transform1/vlength")` · `invertxform` = ƒ`ch("../transform1/invertxform")` · `addattrib` = ƒ`ch("../transform1/addattrib")` · `outputattrib` = ƒ`chs("../transform1/outputattrib")` · `outputmerge` = ƒ`ch("../transform1/outputmerge")`

#### `/CreateGuardRails/copytopoints7` — `copytopoints::2.0`
- inputs: 0 ← `transform3`; 1 ← `transform6`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateGuardRails/subnet4` — `subnet`
- inputs: 0 ← `copytopoints2`

#### `/CreateGuardRails/subnet8` — `subnet`
- inputs: 0 ← `copytopoints7`

#### `/CreateGuardRails/subnet9` — `subnet`
- inputs: 0 ← `copytopoints3`

#### `/CreateGuardRails/subnet10` — `subnet`
- inputs: 0 ← `copytopoints4`

#### `/CreateGuardRails/SIDE_CURVE_01` — `null`
- inputs: 0 ← `siderail0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGuardRails/SIDE_RAIL_01` — `null` [display, render]
- inputs: 0 ← `subnet4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGuardRails/SIDE_RAIL_02` — `null`
- inputs: 0 ← `subnet8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGuardRails/SIDE_RAIL_03` — `null`
- inputs: 0 ← `subnet9`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGuardRails/SIDE_RAIL_04` — `null`
- inputs: 0 ← `subnet10`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGuardRails/SIDE_CURVE_02` — `null`
- inputs: 0 ← `siderail1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGuardRails/SIDE_CURVE_03` — `null`
- inputs: 0 ← `siderail2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGuardRails/SIDE_CURVE_04` — `null`
- inputs: 0 ← `siderail3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateGuardRails/merge1` — `merge`
- inputs: 0 ← `SIDE_CURVE_01`; 1 ← `SIDE_CURVE_02`; 2 ← `SIDE_CURVE_03`; 3 ← `SIDE_CURVE_04`

#### `/CreateGuardRails/attribdelete1` — `attribdelete`
- inputs: 0 ← `side_rail_metal`
- parms: `ptdel` = "Cd class"

#### `/CreateGuardRails/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/CreateGuardRails/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateGuardRails/siderail0` (5 nodes, context Sop)


#### `/CreateGuardRails/siderail0/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../SideRailsCurves/OUT

#### `/CreateGuardRails/siderail0/resample1` — `resample`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 2 · `dosegs` = "off" · `segs` = 10

#### `/CreateGuardRails/siderail0/delete4` — `delete` [display, render]
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3347)]: `group` = `opdigits("../.") · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateGuardRails/siderail0/polyframe2` — `polyframe`
- inputs: 0 ← `delete4`

#### `/CreateGuardRails/siderail0/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `polyframe2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

### Network `/CreateGuardRails/siderail1` (6 nodes, context Sop)


#### `/CreateGuardRails/siderail1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../SideRailsCurves/OUT

#### `/CreateGuardRails/siderail1/resample1` — `resample`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 2 · `dosegs` = "off" · `segs` = 10

#### `/CreateGuardRails/siderail1/delete4` — `delete`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3347)]: `group` = `opdigits("../.") · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateGuardRails/siderail1/transform2` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGuardRails/siderail1/polyframe2` — `polyframe`
- inputs: 0 ← `transform2`

#### `/CreateGuardRails/siderail1/attribwrangle3` — `attribwrangle` [display, render]
- inputs: 0 ← `polyframe2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

### Network `/CreateGuardRails/siderail2` (5 nodes, context Sop)


#### `/CreateGuardRails/siderail2/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../SideRailsCurves/OUT

#### `/CreateGuardRails/siderail2/resample1` — `resample`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 2 · `dosegs` = "off" · `segs` = 10

#### `/CreateGuardRails/siderail2/delete4` — `delete`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3347)]: `group` = `opdigits("../.") · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateGuardRails/siderail2/polyframe2` — `polyframe`
- inputs: 0 ← `delete4`

#### `/CreateGuardRails/siderail2/attribwrangle3` — `attribwrangle` [display, render]
- inputs: 0 ← `polyframe2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

### Network `/CreateGuardRails/siderail3` (6 nodes, context Sop)


#### `/CreateGuardRails/siderail3/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../SideRailsCurves/OUT

#### `/CreateGuardRails/siderail3/resample1` — `resample`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 2 · `dosegs` = "off" · `segs` = 10

#### `/CreateGuardRails/siderail3/delete4` — `delete`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3347)]: `group` = `opdigits("../.") · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateGuardRails/siderail3/transform2` — `xform`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGuardRails/siderail3/polyframe2` — `polyframe`
- inputs: 0 ← `transform2`

#### `/CreateGuardRails/siderail3/attribwrangle3` — `attribwrangle` [display, render]
- inputs: 0 ← `polyframe2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

### Network `/CreateGuardRails/subnet4` (9 nodes, context Sop)


#### `/CreateGuardRails/subnet4/skin1` — `skin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `inc` = 12 · `polys` = "off"

#### `/CreateGuardRails/subnet4/reverse1` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateGuardRails/subnet4/uvtexture1` — `texture`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateGuardRails/subnet4/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 10 1

#### `/CreateGuardRails/subnet4/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `r` = 0 0 -90 · `s` = -1 1 1

#### `/CreateGuardRails/subnet4/foreach_begin1` — `block_begin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateGuardRails/subnet4/carve1` — `carve`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "on" · `domainv1` = 0.10000000000000001 · `secondv` = "on" · `domainv2` = 0.96599999999999997 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateGuardRails/subnet4/foreach_end1` — `block_end`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateGuardRails/subnet4/reverse2` — `reverse` [display, render]
- inputs: 0 ← `uvtransform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/CreateGuardRails/subnet8` (7 nodes, context Sop)


#### `/CreateGuardRails/subnet8/skin4` — `skin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `inc` = 12 · `polys` = "off"

#### `/CreateGuardRails/subnet8/reverse4` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateGuardRails/subnet8/uvtexture4` — `texture`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateGuardRails/subnet8/uvtransform7` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture4`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 10 1

#### `/CreateGuardRails/subnet8/uvtransform8` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform7`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `r` = 0 0 -90 · `s` = -1 1 1

#### `/CreateGuardRails/subnet8/reverse1` — `reverse`
- inputs: 0 ← `uvtransform8`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateGuardRails/subnet8/reverse2` — `reverse` [display, render]
- inputs: 0 ← `reverse1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/CreateGuardRails/subnet9` (6 nodes, context Sop)


#### `/CreateGuardRails/subnet9/skin2` — `skin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `inc` = 12 · `polys` = "on"

#### `/CreateGuardRails/subnet9/reverse2` — `reverse`
- inputs: 0 ← `skin2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateGuardRails/subnet9/uvtexture2` — `texture`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateGuardRails/subnet9/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 10 1

#### `/CreateGuardRails/subnet9/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform4`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `r` = 0 0 -90 · `s` = -1 1 1

#### `/CreateGuardRails/subnet9/reverse1` — `reverse` [display, render]
- inputs: 0 ← `uvtransform3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/CreateGuardRails/subnet10` (5 nodes, context Sop)


#### `/CreateGuardRails/subnet10/skin3` — `skin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `inc` = 12 · `polys` = "on"

#### `/CreateGuardRails/subnet10/uvtexture3` — `texture`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateGuardRails/subnet10/uvtransform6` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 10 1

#### `/CreateGuardRails/subnet10/uvtransform5` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform6`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `r` = 0 0 -90 · `s` = -1 1 1

#### `/CreateGuardRails/subnet10/reverse1` — `reverse` [display, render]
- inputs: 0 ← `uvtransform5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

### Network `/CreateSidePosts` (64 nodes, context Sop)


#### `/CreateSidePosts/object_merge17` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SUPPORT_CURVE_OUT_01

#### `/CreateSidePosts/subnet17` — `subnet`
- inputs: 0 ← `object_merge17`

#### `/CreateSidePosts/object_merge19` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SUPPORT_CURVE_OUT_02

#### `/CreateSidePosts/subnet18` — `subnet`
- inputs: 0 ← `object_merge19`

#### `/CreateSidePosts/object_merge21` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SUPPORT_CURVE_OUT_03

#### `/CreateSidePosts/subnet19` — `subnet`
- inputs: 0 ← `object_merge21`

#### `/CreateSidePosts/object_merge23` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SUPPORT_CURVE_OUT_04

#### `/CreateSidePosts/subnet20` — `subnet`
- inputs: 0 ← `object_merge23`

#### `/CreateSidePosts/polyframe7` — `polyframe`
- inputs: 0 ← `subnet20`

#### `/CreateSidePosts/attribdelete6` — `attribdelete`
- inputs: 0 ← `polyframe7`
- parms: `ptdel` = "Cd tangentu uv"

#### `/CreateSidePosts/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `attribdelete6`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateSidePosts/polyframe6` — `polyframe`
- inputs: 0 ← `subnet19`

#### `/CreateSidePosts/attribdelete5` — `attribdelete`
- inputs: 0 ← `polyframe6`
- parms: `ptdel` = "Cd tangentu uv"

#### `/CreateSidePosts/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `attribdelete5`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateSidePosts/polyframe5` — `polyframe`
- inputs: 0 ← `subnet18`

#### `/CreateSidePosts/attribdelete4` — `attribdelete`
- inputs: 0 ← `polyframe5`
- parms: `ptdel` = "Cd tangentu uv"

#### `/CreateSidePosts/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `attribdelete4`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateSidePosts/polyframe1` — `polyframe`
- inputs: 0 ← `subnet17`

#### `/CreateSidePosts/attribdelete7` — `attribdelete`
- inputs: 0 ← `polyframe1`
- parms: `ptdel` = "Cd tangentu uv"

#### `/CreateSidePosts/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `attribdelete7`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateSidePosts/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../SidePostPartOut

#### `/CreateSidePosts/transform6` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../post_adj1")` 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSidePosts/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform6`; 1 ← `attribwrangle6`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateSidePosts/object_merge28` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../RAIL_SUPPORT_01

#### `/CreateSidePosts/side_rail_support_01` — `groupcreate`
- inputs: 0 ← `object_merge28`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateSidePosts/object_merge29` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../RAIL_SUPPORT_02

#### `/CreateSidePosts/side_rail_support_02` — `groupcreate`
- inputs: 0 ← `object_merge29`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateSidePosts/object_merge30` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../RAIL_SUPPORT_03

#### `/CreateSidePosts/side_rail_support_03` — `groupcreate`
- inputs: 0 ← `object_merge30`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateSidePosts/object_merge31` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../RAIL_SUPPORT_04

#### `/CreateSidePosts/side_rail_support_04` — `groupcreate`
- inputs: 0 ← `object_merge31`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateSidePosts/merge2` — `merge`
- inputs: 0 ← `side_rail_support_01`; 1 ← `side_rail_support_02`; 2 ← `side_rail_support_03`; 3 ← `side_rail_support_04`

#### `/CreateSidePosts/attribdelete3` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = "tangentu class" · `dtldel` = *

#### `/CreateSidePosts/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateSidePosts/side_rail_wood` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateSidePosts/SIDE_RAIL_OUT_01` — `null` [display, render]
- inputs: 0 ← `side_rail_wood`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSidePosts/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../SidePostPartOut

#### `/CreateSidePosts/transform11` — `xform`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../post_adj2")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSidePosts/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `transform11`; 1 ← `attribwrangle5`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateSidePosts/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../SidePostPartOut

#### `/CreateSidePosts/transform9` — `xform`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../post_adj3")` 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSidePosts/copytopoints6` — `copytopoints::2.0`
- inputs: 0 ← `transform9`; 1 ← `attribwrangle4`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateSidePosts/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../SidePostPartOut

#### `/CreateSidePosts/transform15` — `xform`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../post_adj4")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateSidePosts/copytopoints8` — `copytopoints::2.0`
- inputs: 0 ← `transform15`; 1 ← `attribwrangle3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateSidePosts/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `copytopoints5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateSidePosts/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `copytopoints6`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateSidePosts/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `copytopoints8`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateSidePosts/object_merge16` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateGuardRails/SIDE_RAIL_01

#### `/CreateSidePosts/subnet13` — `subnet`
- inputs: 0 ← `object_merge16`

#### `/CreateSidePosts/SUPPORT_CURVE_OUT_01` — `null`
- inputs: 0 ← `subnet13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSidePosts/object_merge18` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateGuardRails/SIDE_RAIL_02

#### `/CreateSidePosts/subnet14` — `subnet`
- inputs: 0 ← `object_merge18`

#### `/CreateSidePosts/SUPPORT_CURVE_OUT_02` — `null`
- inputs: 0 ← `subnet14`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSidePosts/object_merge20` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateGuardRails/SIDE_RAIL_03

#### `/CreateSidePosts/subnet15` — `subnet`
- inputs: 0 ← `object_merge20`

#### `/CreateSidePosts/SUPPORT_CURVE_OUT_03` — `null`
- inputs: 0 ← `subnet15`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSidePosts/object_merge22` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateGuardRails/SIDE_RAIL_04

#### `/CreateSidePosts/subnet16` — `subnet`
- inputs: 0 ← `object_merge22`

#### `/CreateSidePosts/SUPPORT_CURVE_OUT_04` — `null`
- inputs: 0 ← `subnet16`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSidePosts/RAIL_SUPPORT_01` — `null`
- inputs: 0 ← `copytopoints1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSidePosts/RAIL_SUPPORT_02` — `null`
- inputs: 0 ← `copytopoints5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSidePosts/RAIL_SUPPORT_03` — `null`
- inputs: 0 ← `copytopoints6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSidePosts/RAIL_SUPPORT_04` — `null`
- inputs: 0 ← `copytopoints8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateSidePosts/subnet17` (5 nodes, context Sop)


#### `/CreateSidePosts/subnet17/attribwrangle1` — `attribwrangle` [display, render]
- inputs: 0 ← `(0)`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateSidePosts/subnet17/object_merge32` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../RoadOut

#### `/CreateSidePosts/subnet17/delete3` — `delete`
- inputs: 0 ← `object_merge32`
- parms [defaults: consensus(n=3347)]: `group` = road_top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateSidePosts/subnet17/ray1` — `ray`
- inputs: 0 ← `attribwrangle1`; 1 ← `delete3`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/CreateSidePosts/subnet17/attribdelete1` — `attribdelete`
- inputs: 0 ← `ray1`
- parms: `ptdel` = N

### Network `/CreateSidePosts/subnet18` (2 nodes, context Sop)


#### `/CreateSidePosts/subnet18/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `(0)`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateSidePosts/subnet18/attribdelete1` — `attribdelete` [display, render]
- inputs: 0 ← `attribwrangle1`
- parms: `ptdel` = N

### Network `/CreateSidePosts/subnet19` (1 nodes, context Sop)


#### `/CreateSidePosts/subnet19/attribwrangle1` — `attribwrangle` [display, render]
- inputs: 0 ← `(0)`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

### Network `/CreateSidePosts/subnet20` (2 nodes, context Sop)


#### `/CreateSidePosts/subnet20/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `(0)`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateSidePosts/subnet20/attribdelete1` — `attribdelete` [display, render]
- inputs: 0 ← `attribwrangle1`
- parms: `ptdel` = N

### Network `/CreateSidePosts/subnet13` (9 nodes, context Sop)


#### `/CreateSidePosts/subnet13/carve7` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateSidePosts/subnet13/delete4` — `delete`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `groupop` = "range" · `range` = 0 ƒ`$N`

#### `/CreateSidePosts/subnet13/resample1` — `resample`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.5 · `dosegs` = "off" · `segs` = 10

#### `/CreateSidePosts/subnet13/foreach_begin1` — `block_begin`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateSidePosts/subnet13/grouprange5` — `grouprange`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 3 · `end1` = 3 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateSidePosts/subnet13/delete6` — `delete`
- inputs: 0 ← `grouprange5`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateSidePosts/subnet13/resample2` — `resample`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 4 · `dosegs` = "off" · `segs` = 10

#### `/CreateSidePosts/subnet13/fuse1` — `fuse::2.0`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateSidePosts/subnet13/foreach_end1` — `block_end` [display, render]
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

### Network `/CreateSidePosts/subnet14` (9 nodes, context Sop)


#### `/CreateSidePosts/subnet14/carve8` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateSidePosts/subnet14/delete8` — `delete`
- inputs: 0 ← `carve8`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `groupop` = "range" · `range` = 0 ƒ`$N`

#### `/CreateSidePosts/subnet14/resample3` — `resample`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.5 · `dosegs` = "off" · `segs` = 10

#### `/CreateSidePosts/subnet14/foreach_begin2` — `block_begin`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateSidePosts/subnet14/grouprange6` — `grouprange`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 3 · `end1` = 3 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateSidePosts/subnet14/delete9` — `delete`
- inputs: 0 ← `grouprange6`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateSidePosts/subnet14/resample4` — `resample`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 4 · `dosegs` = "off" · `segs` = 10

#### `/CreateSidePosts/subnet14/fuse2` — `fuse::2.0`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateSidePosts/subnet14/foreach_end2` — `block_end` [display, render]
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

### Network `/CreateSidePosts/subnet15` (9 nodes, context Sop)


#### `/CreateSidePosts/subnet15/carve9` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateSidePosts/subnet15/delete10` — `delete`
- inputs: 0 ← `carve9`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `groupop` = "range" · `range` = 0 ƒ`$N`

#### `/CreateSidePosts/subnet15/resample5` — `resample`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.5 · `dosegs` = "off" · `segs` = 10

#### `/CreateSidePosts/subnet15/foreach_begin3` — `block_begin`
- inputs: 0 ← `resample5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateSidePosts/subnet15/grouprange7` — `grouprange`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 3 · `end1` = 3 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateSidePosts/subnet15/delete11` — `delete`
- inputs: 0 ← `grouprange7`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateSidePosts/subnet15/resample6` — `resample`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 4 · `dosegs` = "off" · `segs` = 10

#### `/CreateSidePosts/subnet15/fuse3` — `fuse::2.0`
- inputs: 0 ← `resample6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateSidePosts/subnet15/foreach_end3` — `block_end` [display, render]
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

### Network `/CreateSidePosts/subnet16` (9 nodes, context Sop)


#### `/CreateSidePosts/subnet16/carve10` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateSidePosts/subnet16/delete13` — `delete`
- inputs: 0 ← `carve10`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `groupop` = "range" · `range` = 0 ƒ`$N`

#### `/CreateSidePosts/subnet16/resample7` — `resample`
- inputs: 0 ← `delete13`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.5 · `dosegs` = "off" · `segs` = 10

#### `/CreateSidePosts/subnet16/foreach_begin4` — `block_begin`
- inputs: 0 ← `resample7`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/CreateSidePosts/subnet16/grouprange8` — `grouprange`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 3 · `end1` = 3 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateSidePosts/subnet16/delete12` — `delete`
- inputs: 0 ← `grouprange8`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateSidePosts/subnet16/resample8` — `resample`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 4 · `dosegs` = "off" · `segs` = 10

#### `/CreateSidePosts/subnet16/fuse4` — `fuse::2.0`
- inputs: 0 ← `resample8`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateSidePosts/subnet16/foreach_end4` — `block_end` [display, render]
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

### Network `/StreetCurves` (15 nodes, context Sop)


#### `/StreetCurves/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateRoad/OUT_NURBS_ROAD

#### `/StreetCurves/carve1` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.050000000000000003 · `secondu` = "on" · `domainu2` = 0.94999999999999996 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 3 · `allubreakpoints` = "off"

#### `/StreetCurves/delete1` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/StreetCurves/color1` — `color`
- inputs: 0 ← `delete1`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StreetCurves/carve3` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "on" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/StreetCurves/carve4` — `carve`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.95499999999999996 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/StreetCurves/color2` — `color`
- inputs: 0 ← `carve4`
- parms: `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StreetCurves/delete2` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/StreetCurves/color3` — `color`
- inputs: 0 ← `delete2`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/StreetCurves/MAIN_CENTER_LINE_OUT` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/StreetCurves/OUTER_LINE_OUT` — `null`
- inputs: 0 ← `color3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/StreetCurves/MAIN_CENTER_LINE_OUT1` — `null`
- inputs: 0 ← `color2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/StreetCurves/merge1` — `merge`
- inputs: 0 ← `OUTER_LINE_OUT`; 1 ← `MAIN_CENTER_LINE_OUT`; 2 ← `MAIN_CENTER_LINE_OUT1`

#### `/StreetCurves/transform1` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/StreetCurves/STREET_CURVES_OUT` — `null` [display, render]
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRoad` (65 nodes, context Sop)

- dots: __dot1 ← object_merge2 0 1

#### `/CreateRoad/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = 12 · `points` = 2 · `order` = 2

#### `/CreateRoad/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../MASTER_CURVE

#### `/CreateRoad/resample3` — `resample`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 400

#### `/CreateRoad/delete7` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = color_255_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1` — `subnet`
- inputs: 0 ← `delete7`

#### `/CreateRoad/attribdelete6` — `attribdelete`
- inputs: 0 ← `create_bridge1`
- parms: `ptdel` = "dist id" · `primdel` = "Cd class"

#### `/CreateRoad/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROAD_PROJECT_OUT1

#### `/CreateRoad/delete8` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = color_0_255_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/delete9` — `delete`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3347)]: `group` = "color_0_255_0 color_255_0_0" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/merge1` — `merge`
- inputs: 0 ← `delete8`; 1 ← `delete9`

#### `/CreateRoad/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoad/color1` — `color`
- inputs: 0 ← `fuse1`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/groupdelete4` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoad/attribdelete5` — `attribdelete`
- inputs: 0 ← `groupdelete4`
- parms: `ptdel` = "dist id" · `primdel` = Cd

#### `/CreateRoad/RD_road` — `groupcreate`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `RD_road`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = RD_top · `outputsidegrp` = "on" · `sidegrp` = RD_side

#### `/CreateRoad/reverse4` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/merge4` — `merge`
- inputs: 0 ← `attribdelete6`; 1 ← `reverse4`

#### `/CreateRoad/fuse3` — `fuse::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoad/delete1` — `delete`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/reverse2` — `reverse`
- inputs: 0 ← `delete1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/delete2` — `delete`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/reverse3` — `reverse`
- inputs: 0 ← `delete2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/delete3` — `delete`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/merge3` — `merge`
- inputs: 0 ← `reverse2`; 1 ← `reverse3`; 2 ← `delete3`

#### `/CreateRoad/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge3`
- parms: `primdel` = shop_materialpath

#### `/CreateRoad/delete5` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoad/road_sides` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/delete6` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/groupdelete2` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoad/road_fromt` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/delete4` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeBack · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/groupdelete3` — `groupdelete`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoad/road_top` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/merge2` — `merge`
- inputs: 0 ← `road_sides`; 1 ← `road_fromt`; 2 ← `road_top`

#### `/CreateRoad/fuse2` — `fuse::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoad/attribdelete3` — `attribdelete`
- inputs: 0 ← `resample3`
- parms: `ptdel` = "N curveu"

#### `/CreateRoad/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/sweep1` — `sweep::2.0`
- inputs: 0 ← `attribdelete3`; 1 ← `transform1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/CreateRoad/OUT_NURBS_ROAD` — `null`
- inputs: 0 ← `sweep1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/convert1` — `convert`
- inputs: 0 ← `OUT_NURBS_ROAD`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateRoad/ROAD_PROJECT_OUT` — `null`
- inputs: 0 ← `convert1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/null1` — `null`
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/normal1` — `normal`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/CreateRoad/polydoctor1` — `polydoctor`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "off" · `deletesmallmanifolds` = "off"

#### `/CreateRoad/attribdelete2` — `attribdelete`
- inputs: 0 ← `polydoctor1`
- parms: `ptdel` = "* ^P" · `primdel` = "repaired_poly valid_poly" · `dtldel` = max_slope

#### `/CreateRoad/divide1` — `divide`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/CreateRoad/switch1` — `switch`
- inputs: 0 ← `attribdelete2`; 1 ← `divide1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateRoad/material1` — `material`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = "road_fromt road_sides" · `shop_materialpath1` = ../mats/RoadSides · `group2` = road_top · `shop_materialpath2` = ../mats/RoadTop

#### `/CreateRoad/OUT` — `null`
- inputs: 0 ← `material1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/mats` — `matnet`

#### `/CreateRoad/output0` — `output`
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

#### `/CreateRoad/rop_fbx1` — `rop_fbx`
- inputs: 0 ← `output0`
- parms [defaults: consensus(n=21)]: `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/fbx/desert/FAB_desert_road_temp_v003.fbx

#### `/CreateRoad/attribdelete4` — `attribdelete`
- inputs: 0 ← `attribdelete3`
- parms: `primdel` = Cd

#### `/CreateRoad/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../line1/dist")+10` · `points` = 2 · `order` = 2

#### `/CreateRoad/transform2` — `xform`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/sweep2` — `sweep::2.0`
- inputs: 0 ← `attribdelete4`; 1 ← `transform2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/CreateRoad/carve1` — `carve`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/OUT_EDGE_CURVES` — `null`
- inputs: 0 ← `carve1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/uvtexture1` — `texture`
- inputs: 0 ← `OUT_NURBS_ROAD`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateRoad/convert2` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateRoad/attribpromote1` — `attribpromote`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "last"

#### `/CreateRoad/partition1` — `partition`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/CreateRoad/ROAD_PROJECT_OUT1` — `null` [display, render]
- inputs: 0 ← `partition1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRoad/create_bridge1` (24 nodes, context Sop)


#### `/CreateRoad/create_bridge1/connectivity1` — `connectivity`

#### `/CreateRoad/create_bridge1/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROAD_IN

#### `/CreateRoad/create_bridge1/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../create_vert_supports/MAIN_SUPPORT_CABLES_OUT

#### `/CreateRoad/create_bridge1/object_merge11` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RAILING_OUT

#### `/CreateRoad/create_bridge1/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../create_vert_supports/BRIDGE_VERTICAL_WIRES_OUT

#### `/CreateRoad/create_bridge1/merge4` — `merge`
- inputs: 0 ← `object_merge6`; 1 ← `object_merge8`; 2 ← `object_merge11`; 3 ← `object_merge10`

#### `/CreateRoad/create_bridge1/output0` — `output`
- inputs: 0 ← `merge4`
- parms: `outputidx` = 0

#### `/CreateRoad/create_bridge1/fuse1` — `fuse::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=879)]: `tol3d` = 1 · `deldegenpoints` = "on"

#### `/CreateRoad/create_bridge1/convert1` — `convert`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 2 · `divv` = 2 · `orderu` = 2 · `orderv` = 2

#### `/CreateRoad/create_bridge1/connectivity2` — `connectivity`
- inputs: 0 ← `convert1`

#### `/CreateRoad/create_bridge1/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRoad/create_bridge1/groupdelete3` — `groupdelete`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=1061)]: `group1` = color_255_0_0

#### `/CreateRoad/create_bridge1/fix_vertical` — `attribwrangle`
- inputs: 0 ← `groupdelete3`
- parms: `grouptype` = "points" · `snippet` = "@N = {0,1,0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/create_bridge1/ROAD_IN` — `null`
- inputs: 0 ← `fix_vertical`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/create_bridge1/subnet1` — `subnet`
- inputs: 0 ← `ROAD_IN`

#### `/CreateRoad/create_bridge1/RAILING_OUT` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/create_bridge1/create_vert_supports` — `subnet`
- inputs: 0 ← `ROAD_IN`

#### `/CreateRoad/create_bridge1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROAD_IN

#### `/CreateRoad/create_bridge1/merge1` — `merge`
- inputs: 0 ← `create_vert_supports`; 1 ← `RAILING_OUT`; 2 ← `object_merge1`

#### `/CreateRoad/create_bridge1/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateRoad/create_bridge1/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `merge1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/create_bridge1/BRIDGE_ROAD_OUT` — `null`
- inputs: 0 ← `attribwrangle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/create_bridge1/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../create_vert_supports/BRIDGE_TOWER_OUT

#### `/CreateRoad/create_bridge1/foreach_end1` — `block_end` [display, render]
- inputs: 0 ← `BRIDGE_ROAD_OUT`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

### Network `/CreateRoad/create_bridge1/subnet1` (59 nodes, context Sop)


#### `/CreateRoad/create_bridge1/subnet1/convert5` — `convert`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreateRoad/create_bridge1/subnet1/bridge_bottom_railing_length` — `carve`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/create_bridge1/subnet1/carve11` — `carve`
- inputs: 0 ← `bridge_bottom_railing_length`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/create_bridge1/subnet1/xform_SUPPORT_HEIGHT` — `xform`
- inputs: 0 ← `carve11`
- parms [defaults: consensus(n=3618)]: `t` = 0 -5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/create_bridge1/subnet1/adjust_railing_amount` — `resample`
- inputs: 0 ← `xform_SUPPORT_HEIGHT`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 41

#### `/CreateRoad/create_bridge1/subnet1/left_bridge_curve1` — `delete`
- inputs: 0 ← `adjust_railing_amount`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/subnet1/bridge_bottom_railing_location` — `xform`
- inputs: 0 ← `carve11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/create_bridge1/subnet1/resample4` — `resample`
- inputs: 0 ← `bridge_bottom_railing_location`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../adjust_railing_amount/segs")`

#### `/CreateRoad/create_bridge1/subnet1/left_bottom_railing` — `delete`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/subnet1/merge9` — `merge`
- inputs: 0 ← `left_bridge_curve1`; 1 ← `left_bottom_railing`

#### `/CreateRoad/create_bridge1/subnet1/skin5` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `polys` = "off"

#### `/CreateRoad/create_bridge1/subnet1/right_bridge_curve1` — `delete`
- inputs: 0 ← `adjust_railing_amount`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/subnet1/right_bottom_railing` — `delete`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/subnet1/merge10` — `merge`
- inputs: 0 ← `right_bridge_curve1`; 1 ← `right_bottom_railing`

#### `/CreateRoad/create_bridge1/subnet1/skin6` — `skin`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `polys` = "off"

#### `/CreateRoad/create_bridge1/subnet1/merge11` — `merge`
- inputs: 0 ← `skin5`; 1 ← `skin6`

#### `/CreateRoad/create_bridge1/subnet1/carve13` — `carve`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../adjust_railing_amount/segs") + 1` · `allubreakpoints` = "off"

#### `/CreateRoad/create_bridge1/subnet1/grouprange2` — `grouprange`
- inputs: 0 ← `carve13`
- parms [defaults: consensus(n=378)]: `groupname1` = upward_diag_railing · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/CreateRoad/create_bridge1/subnet1/grouprange3` — `grouprange`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=378)]: `groupname1` = downward_diag_railing · `grouptype1` = "points" · `start1` = 2 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/CreateRoad/create_bridge1/subnet1/delete3` — `delete`
- inputs: 0 ← `grouprange3`
- parms [defaults: consensus(n=3347)]: `group` = 0-`chs("../adjust_railing_amount/segs")` · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/subnet1/vertLines1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/create_bridge1/subnet1/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `vertLines1`
- parms: `group` = upward_diag_railing · `grouptype` = "points" · `snippet` = "addprim(geoself(), "polyline", @ptnum, @ptnum + 1);" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/create_bridge1/subnet1/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `attribwrangle3`
- parms: `group` = downward_diag_railing · `grouptype` = "points" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/create_bridge1/subnet1/delete4` — `delete`
- inputs: 0 ← `grouprange3`
- parms [defaults: consensus(n=3347)]: `group` = 0-`chs("../adjust_railing_amount/segs")` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/subnet1/vertLines2` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/create_bridge1/subnet1/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `vertLines2`
- parms: `group` = upward_diag_railing · `grouptype` = "points" · `snippet` = "addprim(geoself(), "polyline", @ptnum, @ptnum + 1);" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/create_bridge1/subnet1/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `attribwrangle4`
- parms: `group` = downward_diag_railing · `grouptype` = "points" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/create_bridge1/subnet1/delete1` — `delete`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=3347)]: `group` = vertLines1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/subnet1/polypath1` — `polypath`
- inputs: 0 ← `delete1`

#### `/CreateRoad/create_bridge1/subnet1/delete6` — `delete`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=3347)]: `group` = vertLines2 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/subnet1/polypath2` — `polypath`
- inputs: 0 ← `delete6`

#### `/CreateRoad/create_bridge1/subnet1/merge12` — `merge`

#### `/CreateRoad/create_bridge1/subnet1/BR_HorizSupports_L` — `groupcreate`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/create_bridge1/subnet1/fuse2` — `fuse::2.0`
- inputs: 0 ← `polypath1`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.10000000000000001 · `deldegenpoints` = "on"

#### `/CreateRoad/create_bridge1/subnet1/convert1` — `convert`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateRoad/create_bridge1/subnet1/convert4` — `convert`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateRoad/create_bridge1/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.5 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoad/create_bridge1/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoad/create_bridge1/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.5 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRoad/create_bridge1/subnet1/BR_AngledSupport_L` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/create_bridge1/subnet1/delete5` — `delete`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=3347)]: `group` = vertLines1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/subnet1/BR_VertSupport_L` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/create_bridge1/subnet1/merge1` — `merge`
- inputs: 0 ← `BR_HorizSupports_L`; 1 ← `BR_AngledSupport_L`; 2 ← `BR_VertSupport_L`

#### `/CreateRoad/create_bridge1/subnet1/BR_LOWER_SUPPORTS_L` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/create_bridge1/subnet1/BR_HorizSupports_R` — `groupcreate`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/create_bridge1/subnet1/fuse3` — `fuse::2.0`
- inputs: 0 ← `polypath2`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.10000000000000001 · `deldegenpoints` = "on"

#### `/CreateRoad/create_bridge1/subnet1/convert3` — `convert`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateRoad/create_bridge1/subnet1/BR_AngledSupport_R` — `groupcreate`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/create_bridge1/subnet1/delete7` — `delete`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=3347)]: `group` = vertLines2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/subnet1/BR_VertSupport_R` — `groupcreate`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/create_bridge1/subnet1/merge16` — `merge`
- inputs: 0 ← `BR_HorizSupports_R`; 1 ← `BR_AngledSupport_R`; 2 ← `BR_VertSupport_R`

#### `/CreateRoad/create_bridge1/subnet1/BR_LOWER_SUPPORTS_R` — `null`
- inputs: 0 ← `merge16`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/create_bridge1/subnet1/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BR_LOWER_SUPPORTS_L

#### `/CreateRoad/create_bridge1/subnet1/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../BR_LOWER_SUPPORTS_R

#### `/CreateRoad/create_bridge1/subnet1/merge2` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/CreateRoad/create_bridge1/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

#### `/CreateRoad/create_bridge1/subnet1/BR_LOWER_SUPPORTS_R1` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/create_bridge1/subnet1/foreach_begin1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRoad/create_bridge1/subnet1/foreach_end1` — `block_end`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

### Network `/CreateRoad/create_bridge1/create_vert_supports` (38 nodes, context Sop)


#### `/CreateRoad/create_bridge1/create_vert_supports/fuse1` — `fuse::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=879)]: `tol3d` = 1 · `deldegenpoints` = "on"

#### `/CreateRoad/create_bridge1/create_vert_supports/convert2` — `convert`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreateRoad/create_bridge1/create_vert_supports/bridge_drooping_wire_length` — `carve`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/create_bridge1/create_vert_supports/carve5` — `carve`
- inputs: 0 ← `bridge_drooping_wire_length`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/create_bridge1/create_vert_supports/wire_to_height` — `xform`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=3618)]: `t` = 0 50 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/create_bridge1/create_vert_supports/resample2` — `resample`
- inputs: 0 ← `wire_to_height`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/CreateRoad/create_bridge1/create_vert_supports/mid_point` — `attribwrangle`
- inputs: 0 ← `resample2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/create_bridge1/create_vert_supports/wire_droop_height` — `xform`
- inputs: 0 ← `mid_point`
- parms [defaults: consensus(n=3618)]: `group` = midPoint · `t` = 0 -90 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/create_bridge1/create_vert_supports/to_nurbs` — `convert`
- inputs: 0 ← `wire_droop_height`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `lodu` = 0.001 · `divu` = 0 · `divv` = 0 · `orderu` = 3

#### `/CreateRoad/create_bridge1/create_vert_supports/resample11` — `resample`
- inputs: 0 ← `to_nurbs`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 26

#### `/CreateRoad/create_bridge1/create_vert_supports/to_poly` — `convert`
- inputs: 0 ← `resample11`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `lodu` = 0.001 · `lodv` = 0.001 · `divu` = 40 · `divv` = ƒ`ch("divu")` · `orderu` = 4

#### `/CreateRoad/create_bridge1/create_vert_supports/resample3` — `resample`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../resample11/segs")`

#### `/CreateRoad/create_bridge1/create_vert_supports/match_XZ_coords` — `attribwrangle`
- inputs: 0 ← `to_poly`; 1 ← `resample3`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/create_bridge1/create_vert_supports/MAIN_SUPPORT_CABLES_OUT` — `null`
- inputs: 0 ← `match_XZ_coords`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/create_bridge1/create_vert_supports/left_wire` — `delete`
- inputs: 0 ← `MAIN_SUPPORT_CABLES_OUT`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/create_vert_supports/right_wire` — `delete`
- inputs: 0 ← `MAIN_SUPPORT_CABLES_OUT`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/create_vert_supports/left_bridge_curve` — `delete`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/create_vert_supports/merge6` — `merge`
- inputs: 0 ← `left_wire`; 1 ← `left_bridge_curve`

#### `/CreateRoad/create_bridge1/create_vert_supports/right_bridge_curve` — `delete`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/create_vert_supports/merge7` — `merge`
- inputs: 0 ← `right_wire`; 1 ← `right_bridge_curve`

#### `/CreateRoad/create_bridge1/create_vert_supports/skin3` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `polys` = "off"

#### `/CreateRoad/create_bridge1/create_vert_supports/skin4` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `polys` = "off"

#### `/CreateRoad/create_bridge1/create_vert_supports/merge8` — `merge`
- inputs: 0 ← `skin3`; 1 ← `skin4`

#### `/CreateRoad/create_bridge1/create_vert_supports/carve6` — `carve`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../resample11/segs")` · `allubreakpoints` = "off"

#### `/CreateRoad/create_bridge1/create_vert_supports/left_lines` — `delete`
- inputs: 0 ← `carve6`
- parms [defaults: consensus(n=3347)]: `group` = 0-`chs("../../subnet1/adjust_railing_amount/segs")` · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/create_vert_supports/right_lines` — `delete`
- inputs: 0 ← `carve6`
- parms [defaults: consensus(n=3347)]: `group` = 0-`chs("../../subnet1/adjust_railing_amount/segs")` · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/create_vert_supports/left_tower_pole` — `delete`
- inputs: 0 ← `left_lines`
- parms [defaults: consensus(n=3347)]: `group` = "0 `chs("../../subnet1/adjust_railing_amount/segs")`" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/create_vert_supports/right_tower_poles` — `delete`
- inputs: 0 ← `right_lines`
- parms [defaults: consensus(n=3347)]: `group` = "0 `chs("../../subnet1/adjust_railing_amount/segs")`" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/create_vert_supports/left_wires` — `delete`
- inputs: 0 ← `left_lines`
- parms [defaults: consensus(n=3347)]: `group` = "0 `chs("../../subnet1/adjust_railing_amount/segs")`" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/create_vert_supports/right_wires` — `delete`
- inputs: 0 ← `right_lines`
- parms [defaults: consensus(n=3347)]: `group` = "0 `chs("../../subnet1/adjust_railing_amount/segs")`" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/create_bridge1/create_vert_supports/merge13` — `merge`
- inputs: 0 ← `left_tower_pole`; 1 ← `right_tower_poles`

#### `/CreateRoad/create_bridge1/create_vert_supports/grouprange4` — `grouprange`
- inputs: 0 ← `merge13`
- parms [defaults: consensus(n=378)]: `groupname1` = tower_tops · `grouptype1` = "points" · `start1` = 0 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateRoad/create_bridge1/create_vert_supports/add2` — `add`
- inputs: 0 ← `grouprange4`
- parms [defaults: consensus(n=450)]: `points` = 1 · `group` = tower_tops · `add` = "skip" · `closedall` = "off" · `usept0` = "off"

#### `/CreateRoad/create_bridge1/create_vert_supports/BRIDGE_TOWER_OUT` — `null`
- inputs: 0 ← `add2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/create_bridge1/create_vert_supports/merge15` — `merge`
- inputs: 0 ← `left_wires`; 1 ← `right_wires`

#### `/CreateRoad/create_bridge1/create_vert_supports/Br_VertLines` — `groupcreate`
- inputs: 0 ← `merge15`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/create_bridge1/create_vert_supports/attribdelete1` — `attribdelete`
- inputs: 0 ← `Br_VertLines`
- parms: `ptdel` = "* ^P" · `vtxdel` = uv

#### `/CreateRoad/create_bridge1/create_vert_supports/BRIDGE_VERTICAL_WIRES_OUT` — `null` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRoad/mats` (2 nodes, context Vop)


#### `/CreateRoad/mats/RoadTop` — `principledshadercore`
- parms: `surface` = 0 0 0

#### `/CreateRoad/mats/RoadSides` — `principledshadercore` [display, render]
- parms: `surface` = 0 0 0

### Network `/curveAnalysis` (38 nodes, context Sop)

- dots: __dot1 ← attr_terrainProjection 0 1; __dot2 ← (__dot1) 0 1; __dot3 ← object_merge6 0 1; __dot4 ← object_merge5 0 1

#### `/curveAnalysis/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../RoadCurveIn

#### `/curveAnalysis/transform1` — `xform`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 100 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/curveAnalysis/resample1` — `resample`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../../segs")` · `dotangentattr` = "on" · `tangentattr` = N · `docurveuattr` = "on"

#### `/curveAnalysis/fuse3` — `fuse::2.0`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/curveAnalysis/attr_terrainProjection` — `attribwrangle`
- inputs: 0 ← `fuse3`; 1 ← `(__dot4)`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/curveAnalysis/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TerrainIn

#### `/curveAnalysis/grouprange1` — `grouprange`
- inputs: 0 ← `attr_terrainProjection`
- parms [defaults: consensus(n=378)]: `groupname1` = curveEnds · `grouptype1` = "prims" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/curveAnalysis/polyframe1` — `polyframe`
- inputs: 0 ← `grouprange1`

#### `/curveAnalysis/attr_computeSlope` — `attribwrangle`
- inputs: 0 ← `polyframe1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/curveAnalysis/attribpromote1` — `attribpromote`
- inputs: 0 ← `attr_computeSlope`
- parms [defaults: consensus(n=179)]: `inname` = slope · `inclass` = "point" · `outclass` = "detail" · `method` = "max" · `useoutname` = "on" · `outname` = max_slope · `deletein` = "off"

#### `/curveAnalysis/attribremap1` — `attribremap`
- inputs: 0 ← `attribpromote1`
- parms: `inname` = slope · `outname` = slope · `inputmax` = ƒ`detail(0, "max_slope", 0)` · `remap1pos` = 0 · `remap1value` = 0 · `remap1interp` = "linear" · `remap2pos` = 1 · `remap2value` = 1 · `remap2interp` = "linear"

#### `/curveAnalysis/Remove_small_slope` — `attribwrangle`
- inputs: 0 ← `attribremap1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Min_Slope_Value` = 0.29999999999999999
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Min_Slope_Value`

#### `/curveAnalysis/slope_blur` — `attribblur`
- inputs: 0 ← `Remove_small_slope`
- parms: `attributes` = slope · `method` = "uniform" · `iterations` = ƒ`ch("../../iterations")` · `pinborder` = "off" · `influencetype` = "connectivity"

#### `/curveAnalysis/Remove_small_slope_and_color` — `attribwrangle`
- inputs: 0 ← `slope_blur`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Min_Slope_Value` = 0.25
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Min_Slope_Value`

#### `/curveAnalysis/position_blur` — `attribblur`
- inputs: 0 ← `Remove_small_slope_and_color`
- parms: `group` = !curveEnds · `method` = "uniform" · `iterations` = ƒ`ch("../../iterations2")` · `weightattrib` = slope · `pinborder` = "off" · `influencetype` = "connectivity"

#### `/curveAnalysis/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `(__dot2)`; 1 ← `position_blur`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/curveAnalysis/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TerrainIn

#### `/curveAnalysis/bridgeFinder` — `attribwrangle`
- inputs: 0 ← `attribwrangle1`; 1 ← `object_merge6`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Slope_Scalar` = -1.2
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `Slope_Scalar`

#### `/curveAnalysis/nonBridge_attr_terrainProjection` — `attribwrangle`
- inputs: 0 ← `bridgeFinder`; 1 ← `(__dot3)`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/curveAnalysis/resample8` — `resample`
- inputs: 0 ← `nonBridge_attr_terrainProjection`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 2 · `dosegs` = "off" · `segs` = 10

#### `/curveAnalysis/convertline1` — `convertline`
- inputs: 0 ← `resample8`
- parms: `sepparm2` =  · `sepparm` =  · `computelength` = "off"

#### `/curveAnalysis/attribpromote2` — `attribpromote`
- inputs: 0 ← `convertline1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "last"

#### `/curveAnalysis/split1` — `split`
- inputs: 0 ← `attribpromote2`
- parms: `group` = @Cd.r>0 · `grouptype` = "prims"

#### `/curveAnalysis/fuse1` — `fuse::2.0`
- inputs: 0 ← `split1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/curveAnalysis/polypath1` — `polypath`
- inputs: 0 ← `fuse1`

#### `/curveAnalysis/id_bridge` — `attribwrangle`
- inputs: 0 ← `polypath1`
- parms: `snippet` = "i@id = @primnum;" · `bindings` = 0 · `groupbindings` = 0

#### `/curveAnalysis/color1` — `color`
- inputs: 0 ← `id_bridge`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/curveAnalysis/BRIDGE_OUT` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/curveAnalysis/fuse2` — `fuse::2.0`
- inputs: 0 ← `split1` (out 1)
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/curveAnalysis/polypath2` — `polypath`
- inputs: 0 ← `fuse2`

#### `/curveAnalysis/id_road` — `attribwrangle`
- inputs: 0 ← `polypath2`
- parms: `snippet` = "i@id = @primnum;" · `bindings` = 0 · `groupbindings` = 0

#### `/curveAnalysis/color2` — `color`
- inputs: 0 ← `id_road`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/curveAnalysis/ROAD_OUT` — `null`
- inputs: 0 ← `color2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/curveAnalysis/merge7` — `merge`
- inputs: 0 ← `BRIDGE_OUT`; 1 ← `ROAD_OUT`

#### `/curveAnalysis/id_locations` — `attribwrangle`
- inputs: 0 ← `merge7`
- parms: `snippet` = "i@id = @primnum;" · `bindings` = 0 · `groupbindings` = 0

#### `/curveAnalysis/polypath5` — `polypath`
- inputs: 0 ← `id_locations`
- parms: `connectends` = "on"

#### `/curveAnalysis/TOTAL_ROAD_OUT` — `null` [display, render]
- inputs: 0 ← `polypath5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/curveAnalysis/output0` — `output`
- inputs: 0 ← `TOTAL_ROAD_OUT`
- parms: `outputidx` = 0

### Network `/CreateUtilityPoles` (6 nodes, context Sop)


#### `/CreateUtilityPoles/final_geo` — `subnet` [display, render]

#### `/CreateUtilityPoles/output0` — `output`
- inputs: 0 ← `final_geo`
- parms: `outputidx` = 0

#### `/CreateUtilityPoles/create_utility_pole_instances` — `subnet`

#### `/CreateUtilityPoles/UT_POLE_IN` — `null`
- inputs: 0 ← `create_utility_pole_instances`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateUtilityPoles/create_wires` — `subnet`

#### `/CreateUtilityPoles/OUT_WIRES` — `null`
- inputs: 0 ← `create_wires`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateUtilityPoles/final_geo` (20 nodes, context Sop)

- network boxes: `__netbox1`

#### `/CreateUtilityPoles/final_geo/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../UT_POLE_IN

#### `/CreateUtilityPoles/final_geo/delete2` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = wire_pt · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateUtilityPoles/final_geo/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `delete2`
- parms: `group` = "util_pole_wood util_pole_horiz_wood" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `seed_UT_Wood` = 1 · `Wood` = ƒ`ch("../../../Wood")` · `Wood1pos` = ƒ`ch("../../../Wood1pos")` · `Wood1c` = ƒ`ch("../../../Wood1cr")` ƒ`ch("../../../Wood1cg")` ƒ`ch("../../../Wood1cb")` · `Wood1interp` = ƒ`ch("../../../Wood1interp")` · `Wood2pos` = ƒ`ch("../../../Wood2pos")` · `Wood2c` = ƒ`ch("../../../Wood2cr")` ƒ`ch("../../../Wood2cg")` ƒ`ch("../../../Wood2cb")` · `Wood2interp` = ƒ`ch("../../../Wood2interp")` · `Wood3pos` = ƒ`ch("../../../Wood3pos")` · `Wood3c` = ƒ`ch("../../../Wood3cr")` ƒ`ch("../../../Wood3cg")` ƒ`ch("../../../Wood3cb")` · `Wood3interp` = ƒ`ch("../../../Wood3interp")` · `Wood4pos` = ƒ`ch("../../../Wood4pos")` · `Wood4c` = ƒ`ch("../../../Wood4cr")` ƒ`ch("../../../Wood4cg")` ƒ`ch("../../../Wood4cb")` · `Wood4interp` = ƒ`ch("../../../Wood4interp")` · `Wood5pos` = ƒ`ch("../../../Wood5pos")` · `Wood5c` = ƒ`ch("../../../Wood5cr")` ƒ`ch("../../../Wood5cg")` ƒ`ch("../../../Wood5cb")` · `Wood5interp` = ƒ`ch("../../../Wood5interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `seed_UT_Wood`, `Wood`

#### `/CreateUtilityPoles/final_geo/mats` — `matnet`

#### `/CreateUtilityPoles/final_geo/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../OUT_WIRES

#### `/CreateUtilityPoles/final_geo/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `object_merge2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Wires` = ƒ`ch("../../../Wires")` · `Wires1pos` = ƒ`ch("../../../Wires1pos")` · `Wires1c` = ƒ`ch("../../../Wires1cr")` ƒ`ch("../../../Wires1cg")` ƒ`ch("../../../Wires1cb")` · `Wires1interp` = ƒ`ch("../../../Wires1interp")` · `Wires2pos` = ƒ`ch("../../../Wires2pos")` · `Wires2c` = ƒ`ch("../../../Wires2cr")` ƒ`ch("../../../Wires2cg")` ƒ`ch("../../../Wires2cb")` · `Wires2interp` = ƒ`ch("../../../Wires2interp")` · `Wires3pos` = ƒ`ch("../../../Wires3pos")` · `Wires3c` = ƒ`ch("../../../Wires3cr")` ƒ`ch("../../../Wires3cg")` ƒ`ch("../../../Wires3cb")` · `Wires3interp` = ƒ`ch("../../../Wires3interp")` · `Wires4pos` = ƒ`ch("../../../Wires4pos")` · `Wires4c` = ƒ`ch("../../../Wires4cr")` ƒ`ch("../../../Wires4cg")` ƒ`ch("../../../Wires4cb")` · `Wires4interp` = ƒ`ch("../../../Wires4interp")` · `Wires5pos` = ƒ`ch("../../../Wires5pos")` · `Wires5c` = ƒ`ch("../../../Wires5cr")` ƒ`ch("../../../Wires5cg")` ƒ`ch("../../../Wires5cb")` · `Wires5interp` = ƒ`ch("../../../Wires5interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `seed_Wires`, `Wires`

#### `/CreateUtilityPoles/final_geo/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateUtilityPoles/final_geo/material2` — `material`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = RD_utilityWire* · `shop_materialpath1` = ../mats/RD_utilityWire

#### `/CreateUtilityPoles/final_geo/attribdelete2` — `attribdelete`
- inputs: 0 ← `material2`
- parms: `ptdel` = "N bld_id dist id tangentu colorid" · `dtldel` = *

#### `/CreateUtilityPoles/final_geo/name2` — `name`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = RD_utilityWire_* · `group1` = RD_utilityWire_0 · `name1` = RD_utilityWire_0

#### `/CreateUtilityPoles/final_geo/pack1` — `pack`
- inputs: 0 ← `name2`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = *

#### `/CreateUtilityPoles/final_geo/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribwrangle4`
- parms: `ptdel` = " N bld_id dist id tangentu colorid"

#### `/CreateUtilityPoles/final_geo/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateUtilityPoles/final_geo/normal2` — `normal`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateUtilityPoles/final_geo/material1` — `material`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=77)]: `num_materials` = 4 · `group1` = util_pole_wood · `shop_materialpath1` = ../mats/util_pole_wood · `group2` = util_pole_horiz_wood · `shop_materialpath2` = ../mats/util_pole_horiz_wood · `group3` = metal · `shop_materialpath3` = ../mats/util_pole_metal · `group4` = porclain_ins · `shop_materialpath4` = ../mats/util_pole_porclain_ins

#### `/CreateUtilityPoles/final_geo/groupdelete2` — `groupdelete`
- inputs: 0 ← `material1`
- parms [defaults: consensus(n=1061)]: `group1` = "UT_topLine h_line_top metal porclain_ins util_pole_horiz_wood util_pole_wood color_0_255_0"

#### `/CreateUtilityPoles/final_geo/name1` — `name`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = RD_utilityPole_* · `group1` = RD_utilityPole_0 · `name1` = RD_utilityPole_0

#### `/CreateUtilityPoles/final_geo/pack2` — `pack`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = *

#### `/CreateUtilityPoles/final_geo/merge1` — `merge`
- inputs: 0 ← `pack1`; 1 ← `pack2`

#### `/CreateUtilityPoles/final_geo/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateUtilityPoles/final_geo/mats` (5 nodes, context Vop)


#### `/CreateUtilityPoles/final_geo/mats/util_pole_wood` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateUtilityPoles/final_geo/mats/util_pole_horiz_wood` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateUtilityPoles/final_geo/mats/util_pole_metal` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateUtilityPoles/final_geo/mats/util_pole_porclain_ins` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateUtilityPoles/final_geo/mats/RD_utilityWire` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateUtilityPoles/create_utility_pole_instances` (22 nodes, context Sop)


#### `/CreateUtilityPoles/create_utility_pole_instances/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../CreateRoad/OUT_EDGE_CURVES

#### `/CreateUtilityPoles/create_utility_pole_instances/convert1` — `convert`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateUtilityPoles/create_utility_pole_instances/partition1` — `partition`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=51)]: `entity` = "point" · `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/CreateUtilityPoles/create_utility_pole_instances/delete2` — `delete`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=3347)]: `group` = color_0_255_0 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateUtilityPoles/create_utility_pole_instances/resample1` — `resample`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../UP_length")` · `dosegs` = "off" · `segs` = 10

#### `/CreateUtilityPoles/create_utility_pole_instances/delete1` — `delete`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateUtilityPoles/create_utility_pole_instances/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete1`
- parms: `snippet` = "@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateUtilityPoles/create_utility_pole_instances/UtilityPoleKaker1` — `AOD::MOD::UtilityPoleKaker::2.5`
- nested HDA instance, locked (matches definition)
- parms: `AddAttatchPoints` = "on" · `main_height` = ƒ`point("../foreach_begin1", 0, "height", 0)` · `h_wood_number` = ƒ`rand(detail("../foreach_begin1_metadata1", "iteration", 0))*5`

#### `/CreateUtilityPoles/create_utility_pole_instances/transform2` — `xform` [bypass]
- inputs: 0 ← `UtilityPoleKaker1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateUtilityPoles/create_utility_pole_instances/polyframe1` — `polyframe`
- inputs: 0 ← `attribwrangle1`

#### `/CreateUtilityPoles/create_utility_pole_instances/add1` — `add`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/CreateUtilityPoles/create_utility_pole_instances/attribdelete1` — `attribdelete`
- inputs: 0 ← `add1`
- parms: `ptdel` = Cd

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1` — `attribvop`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `freq` = ƒ`ch("../../../freq1")` ƒ`ch("../../../freq2")` ƒ`ch("../../../freq3")` · `offset` = ƒ`ch("../../../offset1")` ƒ`ch("../../../offset2")` ƒ`ch("../../../offset3")` · `amp` = ƒ`ch("../../../amp")` · `rough` = ƒ`ch("../../../rough")`
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`, `freq`, `offset`, `amp`, `rough`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `destmin`, `destmax`

#### `/CreateUtilityPoles/create_utility_pole_instances/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribvop1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateUtilityPoles/create_utility_pole_instances/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateUtilityPoles/create_utility_pole_instances/group1` — `groupcreate`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = "RD_utilityPole_`detail("../foreach_begin1_metadata1", "iteration", 0)" · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateUtilityPoles/create_utility_pole_instances/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateUtilityPoles/create_utility_pole_instances/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `group1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateUtilityPoles/create_utility_pole_instances/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `attribwrangle3`; 1 ← `foreach_begin1_metadata1`
- parms: `group` = "A B" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateUtilityPoles/create_utility_pole_instances/sort1` — `sort`
- inputs: 0 ← `attribwrangle6`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "byy" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "on" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/CreateUtilityPoles/create_utility_pole_instances/foreach_end1` — `block_end`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateUtilityPoles/create_utility_pole_instances/output0` — `output` [display, render]
- inputs: 0 ← `foreach_end1`
- parms: `outputidx` = 0

### Network `/CreateUtilityPoles/create_utility_pole_instances/attribvop1` (14 nodes, context Vop)


#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/freq` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = freq · `parmlabel` = Frequency · `parmtype` = "float3" · `floatdef` = 0 · `float3def` = 1 1 1 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/offset` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = offset · `parmlabel` = Offset · `parmtype` = "point" · `floatdef` = 0 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/amp` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = amp · `parmlabel` = Amplitude · `parmtype` = "float" · `floatdef` = 1 · `float3def` = 0 0 0 · `rangeflt` = -1 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/rough` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = rough · `parmlabel` = Roughness · `parmtype` = "float" · `floatdef` = 0.5 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `freq`; 2 ← `offset`; 3 ← `amp`; 4 ← `rough`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0.5

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1` (out 8); 1 ← `aanoise1`

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 4 ← `add1`

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/turbnoise1` — `turbnoise`
- inputs: 1 ← `geometryvopglobal1`
- parms [defaults: consensus(n=1)]: `signature` = default · `type` = anoise · `pos` = 0 0 0 · `freq` = 1 1 1 · `offset` = 0 0 0 · `amp` = 1 · `rough` = 0.5 · `atten` = 1 · `turb` = 5

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/destmin` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmin · `parmlabel` = "Pole Height Min" · `parmtype` = "float" · `floatdef` = 12 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/destmax` — `parameter`
- parms [defaults: consensus(n=423)]: `parmname` = destmax · `parmlabel` = "Pole Height Max" · `parmtype` = "float" · `floatdef` = 16 · `float3def` = 0 0 0 · `rangeflt` = 0 1 · `exportcontext` = cvex · `invisible` = "off" · `tags` = ""

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/fit1` — `fit`
- inputs: 0 ← `turbnoise1`; 3 ← `destmin`; 4 ← `destmax`
- parms [defaults: consensus(n=86)]: `signature` = default · `srcmin` = 0 · `srcmax` = 0.19700000000000001 · `destmin` = 12 · `destmax` = 16

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/floattoint1` — `floattoint`
- inputs: 0 ← `fit1`
- parms [defaults: consensus(n=3)]: `fval` = 0

#### `/CreateUtilityPoles/create_utility_pole_instances/attribvop1/bind1` — `bind`
- inputs: 0 ← `floattoint1`
- parms [defaults: consensus(n=51)]: `parmname` = height · `parmtype` = "int" · `overridetype` = "on" · `useasparmdefiner` = "on" · `exportparm` = "whenconnected" · `exportcontext` = cvex

### Network `/CreateUtilityPoles/create_wires` (25 nodes, context Sop)

- network boxes: `__netbox2`

#### `/CreateUtilityPoles/create_wires/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../UT_POLE_IN

#### `/CreateUtilityPoles/create_wires/delete6` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = curvePoint_* · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateUtilityPoles/create_wires/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=1061)]: `group1` = curvePoint_*

#### `/CreateUtilityPoles/create_wires/A_side` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = A · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateUtilityPoles/create_wires/B_side` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = B · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateUtilityPoles/create_wires/number_of_instances` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../create_utility_pole_instances/add1

#### `/CreateUtilityPoles/create_wires/conditional_wire_creation` — `attribwrangle`
- inputs: 0 ← `A_side`; 1 ← `B_side`; 2 ← `number_of_instances`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateUtilityPoles/create_wires/delete_only_keep_the_wires` — `delete`
- inputs: 0 ← `conditional_wire_creation`
- parms [defaults: consensus(n=3347)]: `group` = Wire · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateUtilityPoles/create_wires/convert1` — `convert`
- inputs: 0 ← `delete_only_keep_the_wires`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateUtilityPoles/create_wires/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/CreateUtilityPoles/create_wires/attribrandomize1` — `attribrandomize` [display, render]
- inputs: 0 ← `carve1`
- parms: `class` = "primitive" · `name` = CurveXform · `dimensions` = 1 · `min` = 4 0 0 0 · `max` = 10 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 7590 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/CreateUtilityPoles/create_wires/foreach_beginWires` — `block_begin`
- inputs: 0 ← `attribrandomize1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateUtilityPoles/create_wires/resample2` — `resample`
- inputs: 0 ← `foreach_beginWires`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = 2

#### `/CreateUtilityPoles/create_wires/transform1` — `xform`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 ƒ`-prim("../foreach_beginWires", 0, "CurveXform", 0)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateUtilityPoles/create_wires/convert2` — `convert`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 3

#### `/CreateUtilityPoles/create_wires/resample1` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.10000000000000001 · `dosegs` = "on" · `segs` = ƒ`ch("../../../UP_segs2")`

#### `/CreateUtilityPoles/create_wires/polywire1` — `polywire`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../../radius")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../div")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateUtilityPoles/create_wires/group2` — `groupcreate` [bypass]
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=2338)]: `groupname` = "RD_utilityWire_`detail("../foreach_beginWires_metadata1", "iteration", 0)`" · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateUtilityPoles/create_wires/uvunwrap1` — `uvunwrap` [bypass]
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 0.01

#### `/CreateUtilityPoles/create_wires/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateUtilityPoles/create_wires/foreach_end2` — `block_end`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_beginWires · `templatepath` = ../foreach_beginWires

#### `/CreateUtilityPoles/create_wires/foreach_beginWires_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/CreateUtilityPoles/create_wires/delete3` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = wire_pt · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateUtilityPoles/create_wires/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete3`
- parms: `ptdel` = "bld_id dist id tangentu" · `dtldel` = *

#### `/CreateUtilityPoles/create_wires/output0` — `output`
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

### Network `/CreatePostPart` (4 nodes, context Sop)


#### `/CreatePostPart/subnet1` — `subnet` [display, render]

#### `/CreatePostPart/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=385)]: `group` = "p5-1 p6-2 p0-4 p7-3 p1-0 p2-1 p3-2 p0-3 p4-5-8 p4-9 p6-7 p11-10 p11-7 p12-11 p9-8 p12-9 p13-12 p6-10 p13-8 p10-13" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/CreatePostPart/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreatePostPart/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

### Network `/CreatePostPart/subnet1` (6 nodes, context Sop)


#### `/CreatePostPart/subnet1/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.20000000000000001 0.5 0.20000000000000001 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreatePostPart/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2149)]: `group` = 5 · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePostPart/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = 7 · `dist` = 0.20000000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePostPart/subnet1/edit1` — `edit`
- inputs: 0 ← `polyextrude2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 11 · `grouptype` = "points" · `t` = 0 -0.19999998807907104 0 · `s` = 1 1 1 · `p` = -0.10000000149011612 0.44999998807907104 -0.10000000149011612 · `leadislandhint` = 11 · `distmetric` = "surface"

#### `/CreatePostPart/subnet1/transform2` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreatePostPart/subnet1/fuse1` — `fuse::2.0` [display, render]
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

### Network `/CreateGuardRailCurve` (4 nodes, context Sop)


#### `/CreateGuardRailCurve/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0.7,0,0 1,0,0 1,-0.3,0 1,-0.6,0 0.7,-0.8,0 0.7,-1.1,0 0.7,-1.4,0 1,-1.7,0 1,-2,0 1,-2.3,0 0.7,-2.6,0 0.7,-2.9,0 0.7,-3.3,0 1,-3.6,0 1,-3.9,0 1,-4.2,0 0.7,-4.5,0 " · `close` = "off"

#### `/CreateGuardRailCurve/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0 · `grouptype` = "points" · `t` = 0 0.30000001192092896 0 · `s` = 1 1 1 · `p` = 0.69999998807907104 0 0 · `leadislandhint` = 0 · `distmetric` = "surface"

#### `/CreateGuardRailCurve/transform3` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateGuardRailCurve/transform4` — `xform` [display, render]
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.13 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.14000000000000001

### Network `/SideRailsCurves` (6 nodes, context Sop)


#### `/SideRailsCurves/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../StreetCurves/OUTER_LINE_OUT

#### `/SideRailsCurves/carve5` — `carve`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SideRailsCurves/carve6` — `carve`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.58299999999999996 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/SideRailsCurves/merge6` — `merge`
- inputs: 0 ← `carve5`; 1 ← `carve6`

#### `/SideRailsCurves/connect_and_partition1` — `AOD::connect_and_partition::1.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `merge6`
- parms: `groupName` = side_rail

#### `/SideRailsCurves/OUT` — `null` [display, render]
- inputs: 0 ← `connect_and_partition1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

## Code (wrangles, Python, multi-line strings) in full

### `/CreateGuardRails/siderail0/attribwrangle3` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateGuardRails/siderail1/attribwrangle3` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateGuardRails/siderail2/attribwrangle3` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateGuardRails/siderail3/attribwrangle3` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateSidePosts/attribwrangle3` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateSidePosts/attribwrangle4` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateSidePosts/attribwrangle5` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateSidePosts/attribwrangle6` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateRoad/create_bridge1/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{

    setpointattrib(0, "bridge_id", pts[i], id, "set");
    

}
```

### `/CreateRoad/create_bridge1/subnet1/attribwrangle2` · `snippet` (attribwrangle)
```c
addprim(geoself(), "polyline", @ptnum, @ptnum + 3);
```

### `/CreateRoad/create_bridge1/subnet1/attribwrangle5` · `snippet` (attribwrangle)
```c
addprim(geoself(), "polyline", @ptnum, @ptnum + 3);
```

### `/CreateRoad/create_bridge1/create_vert_supports/mid_point` · `snippet` (attribwrangle)
```c
int neighcount = neighbourcount(0, @ptnum);
if(neighcount == 2)
{
    i@group_midPoint = 1;
}
```

### `/CreateRoad/create_bridge1/create_vert_supports/match_XZ_coords` · `snippet` (attribwrangle)
```c
vector otherpos = point(1, "P", @ptnum);
@P.x = otherpos.x;
@P.z = otherpos.z;
```

### `/curveAnalysis/attr_terrainProjection` · `snippet` (attribwrangle)
```c
vector samplepos = set(@P.x, 0, @P.z);
int primid = nametoprim(1, "height");

float height = volumesample(1, primid, samplepos);
@P.y = height;
```

### `/curveAnalysis/attr_computeSlope` · `snippet` (attribwrangle)
```c
// Finding the slope
vector flatnrm = @N;
flatnrm.y = 0;
flatnrm = normalize(flatnrm);

f@slope = degrees(acos(dot(@N, flatnrm)));
```

### `/curveAnalysis/Remove_small_slope` · `snippet` (attribwrangle)
```c
float slopeValue = point(0, "slope", @ptnum);
float minSlope = chf("Min_Slope_Value");
if(slopeValue < minSlope){
    @slope = 0.0;
} 
```

### `/curveAnalysis/Remove_small_slope_and_color` · `snippet` (attribwrangle)
```c
float slopeValue = point(0, "slope", @ptnum);
float minSlope = chf("Min_Slope_Value");
if(slopeValue < minSlope){
    @slope = 0.0;
}
if(@slope > 0.0){
    @Cd = {1,0,0};
}
else{
    @Cd = {0,0,1};
}
```

### `/curveAnalysis/attribwrangle1` · `snippet` (attribwrangle)
```c
vector otherpos = point(1, "P", @ptnum);
@P.y = otherpos.y;
```

### `/curveAnalysis/bridgeFinder` · `snippet` (attribwrangle)
```c
vector samplepos = set(@P.x, 0, @P.z);
int primid = nametoprim(1, "height");
float slopeScalar = ch("Slope_Scalar");

float height = volumesample(1, primid, samplepos);
f@dist = -(@P.y - height);

if(@dist < slopeScalar)
{
    @Cd = {1,0,0};
}
else
{
    @Cd = {0,0,1};
}
```

### `/curveAnalysis/nonBridge_attr_terrainProjection` · `snippet` (attribwrangle)
```c
vector samplepos = set(@P.x, 0, @P.z);
int primid = nametoprim(1, "height");

if(@Cd=={0,0,1}){
float height = volumesample(1, primid, samplepos);
@P.y = height;

}
```

### `/CreateUtilityPoles/final_geo/attribwrangle4` · `snippet` (attribwrangle)
```c
float r = rand(@colorid*chi("seed_UT_Wood"));
v@Cd=vector(chramp('Wood', r));
```

### `/CreateUtilityPoles/final_geo/attribwrangle5` · `snippet` (attribwrangle)
```c
float r = rand(@colorid*chi("seed_Wires"));
v@Cd=vector(chramp('Wires', r));
```

### `/CreateUtilityPoles/create_utility_pole_instances/attribwrangle3` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
int pts[] = primpoints(0, @primnum);
int l = len(pts);
for(int i = 0; i < l; i++)
{
    setpointattrib(0, "colorid", pts[i], id, "set");
    setpointattrib(0, "bld_id", pts[i], id, "set");
    
}
```

### `/CreateUtilityPoles/create_utility_pole_instances/attribwrangle6` · `snippet` (attribwrangle)
```c
int id = i@id;
string idg = "Inst_" + itoa(id);
setpointgroup(0, idg, @ptnum, 1, "set");
```

### `/CreateUtilityPoles/create_wires/conditional_wire_creation` · `snippet` (attribwrangle)
```c
int nIter = npoints(2);
vector p0 = point(2, "P", 0); 
vector p1 = point(2, "P", 1); 
float dir = p1.z - p0.z;

if(dir <0)
{
    for(int i = 0; i < nIter - 1; i++)
    {
        string instA = "Inst_" + itoa(i); 
        string instB = "Inst_" + itoa(i+1); 
        int a[] = expandpointgroup(0, instA);
        int b[] = expandpointgroup(1, instB);
        i[]@aa = a;
        i[]@bb = b;
        //b = sort(b);
        int lenA = len(a); int lenB = len(b);
        if(lenA <= lenB)
        {
            for (int j=0; j<lenA; j++)
            {
                // for pt sorting correction:
                int ptB = 0;
                if(j%2 == 0) ptB = j + 1;
                if(j%2 == 1) ptB = j - 1;
       
                vector bpos = point(1, "P", b[ptB]); // 0 1 2 3 4 5
                int numb = addpoint(0, bpos);
                int wireprim = addprim(0, "poly", a[j], numb);
                setprimgroup(0, "Wire", wireprim, 1, "set");
            }
        }else{
            for (int j=0; j<lenB; j++)
            {
                // for pt sorting correction:
                int ptB = 0;
                if(j%2 == 0) ptB = j + 1;
                if(j%2 == 1) ptB = j - 1;
                
                vector bpos = point(1, "P", b[ptB]);
                int numb = addpoint(0, bpos);
                int wireprim = addprim(0, "poly", a[j], numb);
                setprimgroup(0, "Wire", wireprim, 1, "set");
            }       
        }
    }

}else{
    for(int i = 0; i < nIter - 1; i++)
    {
        string instB = "Inst_" + itoa(i); 
        string instA = "Inst_" + itoa(i+1); 
        int a[] = expandpointgroup(1, instA);
        int b[] = expandpointgroup(0, instB);
        int lenA = len(a); int lenB = len(b);
        if(lenA <= lenB)
        {
            for (int j=0; j<lenA; j++)
            {
                // for pt sorting correction:
                int ptB = 0;
                if(j%2 == 0) ptB = j + 1;
                if(j%2 == 1) ptB = j - 1;
                
                vector bpos = point(1, "P", b[ptB]);
                int numb = addpoint(0, bpos);
                int wireprim = addprim(0, "poly", a[j], numb);
                setprimgroup(0, "Wire", wireprim, 1, "set");
            }
        }else{
            for (int j=0; j<lenB; j++)
            {
                // for pt sorting correction:
                int ptB = 0;
                if(j%2 == 0) ptB = j + 1;
                if(j%2 == 1) ptB = j - 1;
                
                vector bpos = point(1, "P", b[ptB]);
                int numb = addpoint(0, bpos);
                int wireprim = addprim(0, "poly", a[j], numb);
                setprimgroup(0, "Wire", wireprim, 1, "set");
            }       
        }
    }

}
```
