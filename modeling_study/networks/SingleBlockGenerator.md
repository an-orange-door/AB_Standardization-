# SingleBlockGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityGen/AB.SingleBlockGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/SingleBlockGenerator_2.0/AB_8_8Sop_1SingleBlockGenerator_8_82.0`
- operator: `AB::SingleBlockGenerator::2.0` label "AB Single Block"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 499
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `PackOn` "Pack On" toggle · default `0`
- `UVLayoutOn` "UV Layout On" toggle · default `0`
- `BlockLength` "Block Length" float · default `100` · range `4! 100`
- `BlockWidth` "Block Width" float · default `100` · range `4! 100`
- `CurbRadius` "Curb Radius" float · default `2` · range `0 10`
- `AddStreetProps` "Add Street Props" toggle · default `0`
- `AddPadDetails` "Add Pad Details" toggle · default `0`

## Node type census

`delete` 52, `carve` 36, `groupcreate` 34, `xform` 33, `merge` 32, `null` 27, `reverse` 18, `object_merge` 18, `attribcreate::2.0` 17, `groupdelete` 14, `polyextrude::2.0` 13, `add` 12, `block_begin` 12, `attribwrangle` 11, `block_end` 11, `grouprange` 10, `uvtransform::2.0` 9, `skin` 8, `vectofloat` 8, `divide` 7, `knife` 7, `switch` 6, `color` 6, `copytopoints::2.0` 5, `fuse::2.0` 5, `connectivity` 5, `attribvop` 4, `geometryvopglobal::2.0` 4, `geometryvopoutput` 4, `aaflownoise` 4, `floattovec` 4, `grid` 4, `resample` 4, `sort` 4, `attribdelete` 4, `bound` 4, `output` 3, `normal` 3, `polybevel::3.0` 3, `uvflatten::3.0` 3, `circle` 2, `sphere` 2, `subnet` 2, `ray` 2, `uvunwrap` 2, `uvlayout::3.0` 2, `convert` 2, `xformbyattrib` 2, `groupexpression` 2, `softxform` 1, `mirror` 1, `pack` 1, `attribrandomize` 1, `dissolve::2.0` 1, `polyfill` 1, `texture` 1, `rbdconfigure` 1, `rbdbulletsolver` 1, `boolean::2.0` 1, `AB::StreetSignGenerator::2.0` 1, `AB::FireHydrantGenerator::2.0` 1

## Nested HDA types used

- `AB::FireHydrantGenerator::2.0` ×1
- `AB::StreetSignGenerator::2.0` ×1

## Networks

### Network `/ (asset root)` (397 nodes, context Sop)

- dots: __dot1 ← carve17 0 1; __dot2 ← carve23 0 1; __dot3 ← knife4 0 1; __dot4 ← knife5 0 1; __dot5 ← knife3 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`, `__netbox5`, `__netbox6`, `__netbox7`, `__netbox8`, `__netbox9`

#### `/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`ch("../CurbRadius")` · `order` = 2 · `divs` = 60 · `arc` = "openarc" · `angle` = 0 90

#### `/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `scale` = ƒ`ch("../circle1/scale")*0.5` · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/carve1` — `carve`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/grouprange1` — `grouprange`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 0 · `invert1` = "on" · `selecttotal1` = 1

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `grouprange1`
- parms [defaults: consensus(n=335)]: `targetgroup` = grouprange1 · `idattrib` = name

#### `/group1` — `groupcreate`
- inputs: 0 ← `circle1`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/softtransform1` — `softxform`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3)]: `group` = group1 · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 ƒ`ch("../transform2/ty")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `pr` = 0 0 0 · `distmetric` = "surface" · `applyrolloff` = "off" · `distattr` = "" · `rad` = ƒ`ch("../circle1/scale")* 0.8` · `type` = "meta" · `tandeg` = 0 0 · `kernel` = wyvill · `attribs` = * · `updatenmls` = "off" · `updateaffectednmls` = "on" · `vlength` = "on" · `visualizefalloff` = "state" · `localspace` = "off" · `upvector` = 0 1 0

#### `/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.2

#### `/transform2` — `xform`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/transform15` — `xform`
- inputs: 0 ← `softtransform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMAX` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/merge1` — `merge`
- inputs: 0 ← `transform2`; 1 ← `transform15`; 2 ← `transform1`

#### `/reverse1` — `reverse`
- inputs: 0 ← `merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/skin1` — `skin`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/AntiSlipPads1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../AntiSlipPadsOut

#### `/SidewalkFinalIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SidewalkFinalOut

#### `/merge8` — `merge`
- inputs: 0 ← `AntiSlipPads1`; 1 ← `SidewalkFinalIn`

#### `/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=1005)]: `group` = "@name=BuildingBlock @name=Sidewalk @name=SidewalkCorner @name=SidewalkCornerCurb @name=SidewalkCurb" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Concretes/ConcreteTriplanar_01.ConcreteTriplanar_01'

#### `/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=AntiSlip* · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/Rubber/PlasticYellow_01.PlasticYellow_01'

#### `/switch6` — `switch`
- inputs: 0 ← `merge8`; 1 ← `unreal_material1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../MaterialStyle")`

#### `/StreetEdgeSignIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../StreetEdgeSignOut

#### `/merge11` — `merge`
- inputs: 0 ← `switch6`; 1 ← `StreetEdgeSignIn`

#### `/switch4` — `switch`
- inputs: 0 ← `switch6`; 1 ← `merge11`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddStreetProps")`

#### `/null1` — `null`
- inputs: 0 ← `switch4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/pack1` — `pack`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = ""

#### `/switch5` — `switch`
- inputs: 0 ← `null1`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/output0` — `output`
- inputs: 0 ← `switch5`
- parms: `outputidx` = 0

#### `/Corners` — `groupcreate`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CornersOut` — `null`
- inputs: 0 ← `Corners`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCurves` — `subnet`
- inputs: 0 ← `CornersOut`

#### `/SidewalkProjectNurbsOut` — `null`
- inputs: 0 ← `CreateCurves`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SidewalkCurvesIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SidewalkProjectNurbsOut

#### `/delete21` — `delete`
- inputs: 0 ← `SidewalkCurvesIn`
- parms [defaults: consensus(n=3347)]: `group` = Curb_* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/delete22` — `delete`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/delete23` — `delete`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/delete24` — `delete`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=3347)]: `group` = 2 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/delete25` — `delete`
- inputs: 0 ← `delete21`
- parms [defaults: consensus(n=3347)]: `group` = 3 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/carve2` — `carve`
- inputs: 0 ← `delete22`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.5 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve3` — `carve`
- inputs: 0 ← `delete23`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve4` — `carve`
- inputs: 0 ← `delete24`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve32` — `carve`
- inputs: 0 ← `delete25`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve33` — `carve`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve34` — `carve`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve35` — `carve`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve36` — `carve`
- inputs: 0 ← `carve32`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/merge16` — `merge`
- inputs: 0 ← `carve33`; 1 ← `carve34`; 2 ← `carve35`; 3 ← `carve36`

#### `/CurveIn_01` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SidewalkProjectNurbsOut

#### `/delete1` — `delete` [display, render]
- inputs: 0 ← `CurveIn_01`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk_01 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/carve9` — `carve`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.4 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve10` — `carve`
- inputs: 0 ← `carve9`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/resample1` — `resample`
- inputs: 0 ← `carve10`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 10

#### `/grouprange2` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/attribvop1` — `attribvop`
- inputs: 0 ← `grouprange2`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/delete3` — `delete`
- inputs: 0 ← `CurveIn_01`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk_02 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/carve11` — `carve`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.3199 · `secondu` = "on" · `domainu2` = 0.6 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve12` — `carve`
- inputs: 0 ← `carve11`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/resample2` — `resample`
- inputs: 0 ← `carve12`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 10

#### `/grouprange3` — `grouprange`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/attribvop2` — `attribvop`
- inputs: 0 ← `grouprange3`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/delete4` — `delete`
- inputs: 0 ← `CurveIn_01`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk_03 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/carve13` — `carve`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.3199 · `secondu` = "on" · `domainu2` = 0.6 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve14` — `carve`
- inputs: 0 ← `carve13`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/resample3` — `resample`
- inputs: 0 ← `carve14`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 20

#### `/grouprange4` — `grouprange`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/attribvop3` — `attribvop`
- inputs: 0 ← `grouprange4`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/delete10` — `delete`
- inputs: 0 ← `CurveIn_01`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk_04 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/carve15` — `carve`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.3199 · `secondu` = "on" · `domainu2` = 0.6 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve16` — `carve`
- inputs: 0 ← `carve15`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/resample4` — `resample`
- inputs: 0 ← `carve16`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 10

#### `/grouprange5` — `grouprange`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "off" · `selecttotal1` = 1

#### `/attribvop4` — `attribvop`
- inputs: 0 ← `grouprange5`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../grid2/sizex")` ƒ`ch("../grid2/sizey")` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = ƒ`ch("sizex")*10` · `cols` = ƒ`ch("sizex")*10`

#### `/grid2` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`ch("../CurbRadius")*0.25` ƒ`ch("../CurbRadius")*0.25` · `t` = 0 0 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/transform21` — `xform`
- inputs: 0 ← `grid2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 45 · `s` = 1 1 1 · `scale` = 1

#### `/SidewalkNurbsIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SidewalkProjectNurbsOut

#### `/delete7` — `delete`
- inputs: 0 ← `SidewalkNurbsIn1`
- parms [defaults: consensus(n=3347)]: `group` = Curb_* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/carve7` — `carve`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve8` — `carve`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.65 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/delete8` — `delete`
- inputs: 0 ← `carve8`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `delete8`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform21`; 1 ← `attribwrangle3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/transform22` — `xform`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=3618)]: `t` = 0 2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `transform22`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/ray1` — `ray`
- inputs: 0 ← `attribwrangle2`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = ƒ`bbox("../CircleSize", D_XSIZE)*0.45` · `order` = 4 · `divs` = 24 · `arc` = "closed" · `angle` = 0 360

#### `/foreach_begin3` — `block_begin`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/normal1` — `normal`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/transform25` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform25`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `circle2`; 1 ← `fuse3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/foreach_end3` — `block_end`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/transform23` — `xform`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 45 · `s` = 1 1 1 · `scale` = 1

#### `/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `transform23`; 1 ← `attribwrangle3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/transform24` — `xform`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=3618)]: `t` = 0 2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `transform24`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `ray1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.008 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/delete9` — `delete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/ray2` — `ray`
- inputs: 0 ← `attribwrangle4`; 1 ← `delete9`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `ray2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/groupdelete3` — `groupdelete`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate7` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = AntiSlipBase

#### `/EdgeBev2` — `groupcreate`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev2 · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4

#### `/divide2` — `divide`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/groupdelete1` — `groupdelete`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/attribcreate8` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = AntiSlipPads

#### `/merge7` — `merge`
- inputs: 0 ← `attribcreate7`; 1 ← `attribcreate8`

#### `/switch3` — `switch`
- inputs: 0 ← `attribcreate7`; 1 ← `merge7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../AddPadDetails")`

#### `/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/transform16` — `xform`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CircleSize` — `null`
- inputs: 0 ← `transform16`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `ptdel` = N

#### `/normal3` — `normal`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/color1` — `color`
- inputs: 0 ← `normal3`
- parms: `class` = 3 · `color` = 1 0.748 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/switch1` — `switch`
- inputs: 0 ← `color1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/AntiSlipPadsOut` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/SidewalkNurbsIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SidewalkOut

#### `/convert1` — `convert`
- inputs: 0 ← `SidewalkNurbsIn2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 60 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 6

#### `/sort1` — `sort`
- inputs: 0 ← `attribvop1`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "seed" · `pointseed` = 13 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/KeepPts1` — `grouprange`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/FireHydrantGenerator1` — `AB::FireHydrantGenerator::2.0`
- nested HDA instance, locked (matches definition)

#### `/unreal_material2` — `attribcreate::2.0`
- inputs: 0 ← `FireHydrantGenerator1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = MaterialInstanceConstant'/Game/Materials/StreetProps/Firehydrant_01.Firehydrant_01'

#### `/StreetSignGenerator1` — `AB::StreetSignGenerator::2.0`
- nested HDA instance, locked (matches definition)
- parms: `pole_hgt` = ƒ`point("../foreach_begin1", 0, "SignHeight", 0)` · `sepparm18` =  · `PrimarySignGroup` = ƒ`point("../foreach_begin1", 0, "SignSwitch2", 0)` · `SecondSignType2` = ƒ`point("../foreach_begin1", 0, "SignSwitch3", 0)`

#### `/switch2` — `switch`
- inputs: 0 ← `unreal_material2`; 1 ← `StreetSignGenerator1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`point("../foreach_begin1", 0, "InputSwitch", 0)`

#### `/transform26` — `xform` [bypass]
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `KeepPts1`
- parms: `snippet` = "v@orient = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/sort2` — `sort`
- inputs: 0 ← `attribvop2`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "seed" · `pointseed` = 13 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/KeepPts2` — `grouprange`
- inputs: 0 ← `sort2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `KeepPts2`
- parms: `snippet` = "v@orient = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/attribwrangle7` — `attribwrangle`
- inputs: 0 ← `attribwrangle1`
- parms: `snippet` = "@N = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/sort3` — `sort`
- inputs: 0 ← `attribvop3`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "seed" · `pointseed` = 13 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/KeepPts3` — `grouprange`
- inputs: 0 ← `sort3`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/attribwrangle9` — `attribwrangle`
- inputs: 0 ← `KeepPts3`
- parms: `snippet` = "v@orient = {1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `attribwrangle9`
- parms: `snippet` = "@N = {0.0, 0.0, -1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/sort4` — `sort`
- inputs: 0 ← `attribvop4`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "seed" · `pointseed` = 13 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointreverse` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primreverse` = "off" · `vertexprimorder` = "on"

#### `/KeepPts4` — `grouprange`
- inputs: 0 ← `sort4`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/attribwrangle11` — `attribwrangle`
- inputs: 0 ← `KeepPts4`
- parms: `snippet` = "v@orient = {1.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/attribwrangle10` — `attribwrangle`
- inputs: 0 ← `attribwrangle11`
- parms: `snippet` = "@N = {-1.0, 0.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/merge9` — `merge`
- inputs: 0 ← `attribwrangle5`; 1 ← `attribwrangle7`; 2 ← `attribwrangle8`; 3 ← `attribwrangle10`

#### `/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = SignSwitch · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(rand($PT)*10)` 0 0 0 · `string1` = ""

#### `/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = SignSwitch2 · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(rand($PT)*10)` 0 0 0 · `string1` = ""

#### `/attribcreate5` — `attribcreate::2.0`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = SignSwitch3 · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(rand($PT)*3)` 0 0 0 · `string1` = ""

#### `/attribrandomize1` — `attribrandomize`
- inputs: 0 ← `attribcreate5`
- parms: `name` = SignHeight · `min` = 2 0 0 0 · `max` = 4 1 1 1 · `valuetype` = "float" · `values` = 4 · `seed` = 5759 · `ramp1pos` = 0 · `ramp1value` = 0 · `ramp1interp` = "monotonecubic" · `ramp2pos` = 0.5 · `ramp2value` = 0.5 · `ramp2interp` = "monotonecubic" · `ramp3pos` = 1 · `ramp3value` = 1 · `ramp3interp` = "monotonecubic" · `strvalue0` = "" · `value0` = 0 · `weight0` = 1 · `strvalue1` = "" · `value1` = 0 · `weight1` = 1 · `strvalue2` = "" · `value2` = 0 · `weight2` = 1 · `strvalue3` = "" · `value3` = 0 · `weight3` = 1

#### `/delete2` — `delete`
- inputs: 0 ← `attribrandomize1`
- parms [defaults: consensus(n=3347)]: `group` = KeepPts* · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = InputSwitch · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(rand($PT)*2)` 0 0 0 · `string1` = ""

#### `/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `attribcreate4`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `attribwrangle6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `transform26`; 1 ← `foreach_begin1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `copytopoints5`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `ptdel` = "* ^P"

#### `/StreetEdgeSignOut` — `null`
- inputs: 0 ← `attribdelete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CreateCurves/Curve_04

#### `/reverse5` — `reverse`
- inputs: 0 ← `object_merge2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/carve19` — `carve`
- inputs: 0 ← `reverse5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../carve17/divsu")` · `allubreakpoints` = "off"

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CreateCurves/Curve_06

#### `/reverse6` — `reverse`
- inputs: 0 ← `object_merge3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/carve21` — `carve`
- inputs: 0 ← `reverse6`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../carve17/divsu")` · `allubreakpoints` = "off"

#### `/merge10` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `carve19`; 2 ← `carve21`; 3 ← `(__dot2)`

#### `/skin6` — `skin`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=346)]: `closev` = "wv" · `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/carve25` — `carve`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.5 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve28` — `carve`
- inputs: 0 ← `carve25`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve24` — `carve`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve26` — `carve`
- inputs: 0 ← `carve24`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve29` — `carve`
- inputs: 0 ← `carve24`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.05 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/carve30` — `carve`
- inputs: 0 ← `carve24`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.052 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/transform27` — `xform`
- inputs: 0 ← `carve30`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.004 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/carve31` — `carve`
- inputs: 0 ← `carve24`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.054 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/merge12` — `merge`
- inputs: 0 ← `carve28`; 1 ← `carve26`; 2 ← `carve29`; 3 ← `transform27`; 4 ← `carve31`

#### `/reverse9` — `reverse`
- inputs: 0 ← `merge12`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/skin9` — `skin`
- inputs: 0 ← `reverse9`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/groupdelete4` — `groupdelete`
- inputs: 0 ← `skin9`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Curb` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/carve27` — `carve`
- inputs: 0 ← `carve24`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 1 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/merge13` — `merge`
- inputs: 0 ← `carve31`; 1 ← `carve27`

#### `/reverse10` — `reverse`
- inputs: 0 ← `merge13`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/skin10` — `skin`
- inputs: 0 ← `reverse10`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/groupdelete5` — `groupdelete`
- inputs: 0 ← `skin10`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Sidewalk` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/OutToSidewalkCurves` — `null`
- inputs: 0 ← `Sidewalk`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge3` — `merge`
- inputs: 0 ← `Curb`; 1 ← `OutToSidewalkCurves`

#### `/transform4` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/SidewalkOut` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CreateCurves/Curve_02

#### `/reverse4` — `reverse`
- inputs: 0 ← `object_merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/carve17` — `carve`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 24 · `allubreakpoints` = "off"

#### `/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CreateCurves/Curve_08

#### `/reverse7` — `reverse`
- inputs: 0 ← `object_merge4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/carve23` — `carve`
- inputs: 0 ← `reverse7`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../carve17/divsu")` · `allubreakpoints` = "off"

#### `/CurbsProccesedIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CurbsProccesedOut

#### `/ProcessedSidewalksIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ProcessedSidewalksOut

#### `/BuildingBlockIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ProcessedBuildingBlockOut

#### `/merge4` — `merge`
- inputs: 0 ← `CurbsProccesedIn1`; 1 ← `ProcessedSidewalksIn`; 2 ← `BuildingBlockIn1`

#### `/subnet1` — `subnet`
- inputs: 0 ← `merge4`

#### `/SidewalkFinalOut` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/PolySidewalkOut` — `null`
- inputs: 0 ← `polybevel1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/knife1` — `knife`
- inputs: 0 ← `PolySidewalkOut`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/group2` — `groupcreate`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../PolySidewalkOut", D_XSIZE)+10` 100 1 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/group3` — `groupcreate`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1 100 ƒ`bbox("../PolySidewalkOut", D_ZSIZE)+10` · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/OutToCurbProcessing` — `null`
- inputs: 0 ← `group3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete14` — `delete`
- inputs: 0 ← `OutToCurbProcessing`
- parms [defaults: consensus(n=3347)]: `group` = "group2 group3" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SidewalkProcessingIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToSidewalkProcessing

#### `/delete29` — `delete`
- inputs: 0 ← `SidewalkProcessingIn1`
- parms [defaults: consensus(n=3347)]: `group` = group6 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/connectivity1` — `connectivity`
- inputs: 0 ← `delete29`

#### `/foreach_begin4` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/transform5` — `xform`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `addattrib` = "on"

#### `/delete30` — `delete`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3347)]: `group` = Curb · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/IN1` — `null`
- inputs: 0 ← `delete30`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/divide3` — `divide`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = ƒ`bbox("../IN1", D_ZSIZE)*0.5` ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/delete31` — `delete`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3347)]: `group` = Curb · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/divide4` — `divide`
- inputs: 0 ← `delete31`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = ƒ`bbox("../IN1", D_ZSIZE)*0.5` ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/merge17` — `merge`
- inputs: 0 ← `divide3`; 1 ← `divide4`

#### `/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `merge17`

#### `/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `transformbyattrib1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` 1

#### `/delete19` — `delete`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=3347)]: `group` = Curb · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/attribcreate10` — `attribcreate::2.0`
- inputs: 0 ← `delete19`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SidewalkCurb

#### `/delete20` — `delete`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/attribcreate11` — `attribcreate::2.0`
- inputs: 0 ← `delete20`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Sidewalk

#### `/merge15` — `merge`
- inputs: 0 ← `attribcreate10`; 1 ← `attribcreate11`

#### `/foreach_end4` — `block_end`
- inputs: 0 ← `merge15`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/urbProcessingIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToCurbProcessing

#### `/delete17` — `delete`
- inputs: 0 ← `urbProcessingIn`
- parms [defaults: consensus(n=3347)]: `group` = "group2 group3" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/group6` — `groupcreate`
- inputs: 0 ← `delete14`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 10000 100 20 · `includenotwhollycontained` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/group4` — `groupcreate`
- inputs: 0 ← `group6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../PolySidewalkOut", D_XSIZE)+10` 100 1 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/group5` — `groupcreate`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 1 100 ƒ`bbox("../PolySidewalkOut", D_ZSIZE)+10` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/connectivity2` — `connectivity`
- inputs: 0 ← `delete17`

#### `/foreach_begin5` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvflatten2`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `r` = 0 0 45 · `s` = 1 1 1

#### `/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=301)]: `t` = ƒ`-$XMIN` ƒ`-$YMIN` 0 · `s` = 1 1 1

#### `/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform3`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` 1

#### `/delete15` — `delete`
- inputs: 0 ← `uvtransform4`
- parms [defaults: consensus(n=3347)]: `group` = Curb · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `delete15`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SidewalkCornerCurb

#### `/group15` — `groupcreate`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 85

#### `/delete48` — `delete`
- inputs: 0 ← `group15`
- parms [defaults: consensus(n=3347)]: `group` = group15 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/delete18` — `delete`
- inputs: 0 ← `uvtransform4`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/attribcreate9` — `attribcreate::2.0`
- inputs: 0 ← `delete18`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SidewalkCorner

#### `/merge14` — `merge`
- inputs: 0 ← `delete48`; 1 ← `attribcreate9`

#### `/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.6 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/knife7` — `knife`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/reverse18` — `reverse`
- inputs: 0 ← `knife7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/fuse4` — `fuse::2.0`
- inputs: 0 ← `reverse18`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/polyfill2` — `polyfill`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/foreach_end5` — `block_end`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `group5`
- parms [defaults: consensus(n=160)]: `group` = "group4 group5"

#### `/SidewalkProcessingIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OutToSidewalkProcessing

#### `/delete28` — `delete`
- inputs: 0 ← `SidewalkProcessingIn2`
- parms [defaults: consensus(n=3347)]: `group` = group6 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/connectivity3` — `connectivity`
- inputs: 0 ← `delete28`

#### `/foreach_begin6` — `block_begin`
- inputs: 0 ← `connectivity3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/transform6` — `xform`
- inputs: 0 ← `foreach_begin6`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ` · `addattrib` = "on"

#### `/delete33` — `delete`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3347)]: `group` = Curb · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/IN2` — `null`
- inputs: 0 ← `delete33`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/divide5` — `divide`
- inputs: 0 ← `IN2`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = ƒ`bbox("../IN2", D_XSIZE)*0.5` ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/delete32` — `delete`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3347)]: `group` = Curb · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/divide6` — `divide`
- inputs: 0 ← `delete32`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = ƒ`bbox("../IN2", D_XSIZE)*0.5` ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/merge19` — `merge`
- inputs: 0 ← `divide5`; 1 ← `divide6`

#### `/transformbyattrib2` — `xformbyattrib`
- inputs: 0 ← `merge19`

#### `/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `transformbyattrib2`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/uvtransform5` — `uvtransform::2.0`
- inputs: 0 ← `uvflatten3`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` 1

#### `/delete35` — `delete`
- inputs: 0 ← `uvtransform5`
- parms [defaults: consensus(n=3347)]: `group` = Curb · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/attribcreate15` — `attribcreate::2.0`
- inputs: 0 ← `delete35`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SidewalkCurb

#### `/delete34` — `delete`
- inputs: 0 ← `uvtransform5`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/attribcreate14` — `attribcreate::2.0`
- inputs: 0 ← `delete34`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Sidewalk

#### `/merge18` — `merge`
- inputs: 0 ← `attribcreate15`; 1 ← `attribcreate14`

#### `/foreach_end6` — `block_end`
- inputs: 0 ← `merge18`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/knife3` — `knife`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/delete37` — `delete`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/group7` — `groupcreate`
- inputs: 0 ← `delete37`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/delete38` — `delete`
- inputs: 0 ← `group7`
- parms [defaults: consensus(n=3347)]: `group` = group7 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete38`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.2 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/bound1` — `bound`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=101)]: `minpad` = 0.1 0.1 0.1 · `maxpad` = 0.1 ƒ`ch("../polyextrude1/translatey")+.05` 0.1

#### `/group8` — `groupcreate`
- inputs: 0 ← `polyextrude1`; 1 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/transform7` — `xform`
- inputs: 0 ← `group8`
- parms [defaults: consensus(n=3618)]: `group` = group8 · `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/reverse8` — `reverse`
- inputs: 0 ← `transform7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/delete36` — `delete`
- inputs: 0 ← `(__dot5)`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SidewalkTopIn1` — `null`
- inputs: 0 ← `delete36`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/group16` — `groupcreate`
- inputs: 0 ← `SidewalkTopIn1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupbounding` = "on" · `size` = ƒ`bbox("../SidewalkTopIn1", D_XSIZE)+.1` 1 ƒ`ch("../divide3/sizex")+.1` · `t` = 0 0 ƒ`centroid("../SidewalkTopIn1", D_Z)-(ch("../divide3/sizex")*0.5)` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/color5` — `color`
- inputs: 0 ← `group16`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/color3` — `color`
- inputs: 0 ← `color5`
- parms: `group` = group16 · `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/foreach_begin7` — `block_begin`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end7

#### `/transform8` — `xform`
- inputs: 0 ← `foreach_begin7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9999 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-bbox("../transform8", D_YMAX)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/reverse11` — `reverse`
- inputs: 0 ← `polyextrude5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/grid4` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`bbox("../SidewalkTopIn2", D_XSIZE)` ƒ`bbox("../SidewalkTopIn2", D_ZSIZE)` · `t` = ƒ`centroid("../SidewalkTopIn2", D_X)` ƒ`centroid("../SidewalkTopIn2", D_Y)` ƒ`centroid("../SidewalkTopIn2", D_Z)` · `r` = 0 180 0 · `rows` = 2 · `cols` = 100

#### `/grouprange7` — `grouprange`
- inputs: 0 ← `grid4`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 4

#### `/delete12` — `delete`
- inputs: 0 ← `grouprange7`
- parms [defaults: consensus(n=3347)]: `group` = grouprange7 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/polyextrude14` — `polyextrude::2.0`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.8542404174804688 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/transform31` — `xform`
- inputs: 0 ← `polyextrude14`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/color4` — `color`
- inputs: 0 ← `transform31`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/boolean1` — `boolean::2.0`
- inputs: 0 ← `reverse11`; 1 ← `color4`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "on" · `usebbseamedges` = "on" · `useabseamedges` = "on"

#### `/foreach_end7` — `block_end`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin7 · `templatepath` = ../foreach_begin7

#### `/groupexpression1` — `groupexpression`
- inputs: 0 ← `foreach_end7`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = Red · `snippet1` = "@Cd.r > .9" · `mergeop1` = "replace"

#### `/groupexpression2` — `groupexpression`
- inputs: 0 ← `groupexpression1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = Green · `snippet1` = "@Cd.g > .9" · `mergeop1` = "replace"

#### `/delete16` — `delete`
- inputs: 0 ← `groupexpression2`
- parms [defaults: consensus(n=3347)]: `group` = "Green Red" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/delete50` — `delete`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=3347)]: `group` = Green · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/group17` — `groupcreate`
- inputs: 0 ← `delete50`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/delete51` — `delete`
- inputs: 0 ← `group17`
- parms [defaults: consensus(n=3347)]: `group` = group17 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/delete52` — `delete`
- inputs: 0 ← `delete16`
- parms [defaults: consensus(n=3347)]: `group` = Green · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/merge28` — `merge`
- inputs: 0 ← `delete51`; 1 ← `delete52`

#### `/fuse7` — `fuse::2.0`
- inputs: 0 ← `merge28`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/EdgeBev3` — `groupcreate`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev3`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev3 · `grouptype` = 4 · `offset` = 0.014 · `filletshape` = "round" · `divisions` = 4

#### `/group18` — `groupcreate`
- inputs: 0 ← `delete52`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/delete53` — `delete`
- inputs: 0 ← `group18`
- parms [defaults: consensus(n=3347)]: `group` = group18 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/transform32` — `xform`
- inputs: 0 ← `delete53`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.07 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/color6` — `color`
- inputs: 0 ← `transform32`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/delete54` — `delete`
- inputs: 0 ← `group17`
- parms [defaults: consensus(n=3347)]: `group` = group17 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/delete55` — `delete`
- inputs: 0 ← `groupexpression2`
- parms [defaults: consensus(n=3347)]: `group` = "Green Red" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/merge29` — `merge`
- inputs: 0 ← `polybevel3`; 1 ← `color6`; 2 ← `delete54`; 3 ← `delete55`

#### `/merge21` — `merge`
- inputs: 0 ← `reverse8`; 1 ← `merge29`

#### `/delete41` — `delete`
- inputs: 0 ← `(__dot4)`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/foreach_begin8` — `block_begin`
- inputs: 0 ← `delete41`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end8

#### `/transform10` — `xform`
- inputs: 0 ← `foreach_begin8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9999 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-bbox("../transform10", D_YMAX)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/reverse13` — `reverse`
- inputs: 0 ← `polyextrude6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/foreach_end8` — `block_end`
- inputs: 0 ← `reverse13`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin8 · `templatepath` = ../foreach_begin8

#### `/knife5` — `knife`
- inputs: 0 ← `foreach_end4`
- comment: Referenced from knife3
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../knife3/group")` · `knifeop` = "above" · `origin` = ƒ`ch("../knife3/originx")` ƒ`ch("../knife3/originy")` ƒ`ch("../knife3/originz")` · `dist` = ƒ`ch("../knife3/dist")` · `dir` = ƒ`ch("../knife3/dirx")` ƒ`ch("../knife3/diry")` ƒ`ch("../knife3/dirz")` · `newg` = ƒ`ch("../knife3/newg")` · `above` = ƒ`chs("../knife3/above")` · `below` = ƒ`chs("../knife3/below")` · `clippts` = ƒ`ch("../knife3/clippts")`

#### `/delete39` — `delete`
- inputs: 0 ← `knife5`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/group9` — `groupcreate`
- inputs: 0 ← `delete39`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 1 · `angle` = 0

#### `/delete40` — `delete`
- inputs: 0 ← `group9`
- parms [defaults: consensus(n=3347)]: `group` = group9 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `delete40`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.2 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/bound2` — `bound`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=101)]: `minpad` = 0.1 0.1 0.1 · `maxpad` = 0.1 ƒ`ch("../polyextrude7/translatey")+.05` 0.1

#### `/group10` — `groupcreate`
- inputs: 0 ← `polyextrude7`; 1 ← `bound2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/transform9` — `xform`
- inputs: 0 ← `group10`
- parms [defaults: consensus(n=3618)]: `group` = group10 · `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/reverse12` — `reverse`
- inputs: 0 ← `transform9`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/merge22` — `merge`
- inputs: 0 ← `foreach_end8`; 1 ← `reverse12`

#### `/merge23` — `merge`
- inputs: 0 ← `merge21`; 1 ← `merge22`

#### `/delete44` — `delete`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/foreach_begin9` — `block_begin`
- inputs: 0 ← `delete44`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end9

#### `/transform28` — `xform`
- inputs: 0 ← `foreach_begin9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9999 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `transform28`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-bbox("../transform28", D_YMAX)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/reverse15` — `reverse`
- inputs: 0 ← `polyextrude8`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/foreach_end9` — `block_end`
- inputs: 0 ← `reverse15`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin9 · `templatepath` = ../foreach_begin9

#### `/knife4` — `knife`
- inputs: 0 ← `foreach_end6`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/delete42` — `delete`
- inputs: 0 ← `knife4`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/group11` — `groupcreate`
- inputs: 0 ← `delete42`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/delete43` — `delete`
- inputs: 0 ← `group11`
- parms [defaults: consensus(n=3347)]: `group` = group11 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `delete43`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.2 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/bound3` — `bound`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=101)]: `minpad` = 0.1 0.1 0.1 · `maxpad` = 0.1 ƒ`ch("../polyextrude9/translatey")+.05` 0.1

#### `/group12` — `groupcreate`
- inputs: 0 ← `polyextrude9`; 1 ← `bound3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/transform11` — `xform`
- inputs: 0 ← `group12`
- parms [defaults: consensus(n=3618)]: `group` = group12 · `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/reverse14` — `reverse`
- inputs: 0 ← `transform11`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/merge24` — `merge`
- inputs: 0 ← `foreach_end9`; 1 ← `reverse14`

#### `/knife6` — `knife`
- inputs: 0 ← `foreach_end6`
- comment: Referenced from knife4
- parms [defaults: consensus(n=1007)]: `group` = ƒ`chs("../knife4/group")` · `knifeop` = "above" · `origin` = ƒ`ch("../knife4/originx")` ƒ`ch("../knife4/originy")` ƒ`ch("../knife4/originz")` · `dist` = ƒ`ch("../knife4/dist")` · `dir` = ƒ`ch("../knife4/dirx")` ƒ`ch("../knife4/diry")` ƒ`ch("../knife4/dirz")` · `newg` = ƒ`ch("../knife4/newg")` · `above` = ƒ`chs("../knife4/above")` · `below` = ƒ`chs("../knife4/below")` · `clippts` = ƒ`ch("../knife4/clippts")`

#### `/delete47` — `delete`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/foreach_begin10` — `block_begin`
- inputs: 0 ← `delete47`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end10

#### `/transform29` — `xform`
- inputs: 0 ← `foreach_begin10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9999 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `transform29`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`-bbox("../transform29", D_YMAX)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/reverse17` — `reverse`
- inputs: 0 ← `polyextrude10`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/foreach_end10` — `block_end`
- inputs: 0 ← `reverse17`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin10 · `templatepath` = ../foreach_begin10

#### `/delete45` — `delete`
- inputs: 0 ← `knife6`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/group13` — `groupcreate`
- inputs: 0 ← `delete45`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 1 0 0 · `angle` = 0

#### `/delete46` — `delete`
- inputs: 0 ← `group13`
- parms [defaults: consensus(n=3347)]: `group` = group13 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `delete46`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.2 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/bound4` — `bound`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=101)]: `minpad` = 0.1 0.1 0.1 · `maxpad` = 0.1 ƒ`ch("../polyextrude11/translatey")+.05` 0.1

#### `/group14` — `groupcreate`
- inputs: 0 ← `polyextrude11`; 1 ← `bound4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/transform12` — `xform`
- inputs: 0 ← `group14`
- parms [defaults: consensus(n=3618)]: `group` = group14 · `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 0 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/reverse16` — `reverse`
- inputs: 0 ← `transform12`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/merge25` — `merge`
- inputs: 0 ← `foreach_end10`; 1 ← `reverse16`

#### `/merge26` — `merge`
- inputs: 0 ← `merge24`; 1 ← `merge25`

#### `/merge20` — `merge`
- inputs: 0 ← `merge23`; 1 ← `merge26`

#### `/SidewalkNurbsIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SidewalkOut

#### `/delete49` — `delete`
- inputs: 0 ← `SidewalkNurbsIn3`
- parms [defaults: consensus(n=3347)]: `group` = Sidewalk · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/carve37` — `carve`
- inputs: 0 ← `delete49`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/convert2` — `convert`
- inputs: 0 ← `carve37`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -0.2 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/reverse19` — `reverse`
- inputs: 0 ← `polyextrude13`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/OutToSidewalkProcessing` — `null`
- inputs: 0 ← `dissolve2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CurbsProccesedOut` — `null`
- inputs: 0 ← `foreach_end5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/attribdelete4` — `attribdelete`
- inputs: 0 ← `merge20`
- parms: `primdel` = "class name"

#### `/ProcessedSidewalksOut` — `null`
- inputs: 0 ← `attribdelete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/divide1` — `divide`
- inputs: 0 ← `reverse19`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 2 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/divide7` — `divide`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/attribcreate12` — `attribcreate::2.0`
- inputs: 0 ← `divide7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = BuildingBlock

#### `/ProcessedBuildingBlockOut` — `null`
- inputs: 0 ← `attribcreate12`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/groupdelete6` — `groupdelete`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/connectivity4` — `connectivity`
- inputs: 0 ← `groupdelete6`

#### `/foreach_begin11` — `block_begin`
- inputs: 0 ← `connectivity4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end11

#### `/attribcreate16` — `attribcreate::2.0`
- inputs: 0 ← `foreach_begin11`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = "piece`detail("../foreach_begin11_metadata1", "iteration", 0)"

#### `/foreach_end11` — `block_end`
- inputs: 0 ← `attribcreate16`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = class · `blockpath` = ../foreach_begin11 · `templatepath` = ../foreach_begin11

#### `/foreach_begin11_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end11

#### `/rbdconfigure1` — `rbdconfigure`
- inputs: 0 ← `foreach_end11`
- parms: `bboxonoff` = ƒ`ch("boundingtype")==0` · `attributes` = 1 · `enable1` = "on" · `group1` = "" · `folder0_1_2` = 0 · `addactive1` = "off" · `active1` = 1 · `useactivebounds1` = "off" · `addanimated1` = "off" · `animated1` = 0 · `useanimatedbounds1` = "off" · `adddeforming1` = "off" · `deforming1` = 0 · `usedeformingbounds1` = "off" · `addsleeping1` = "off" · `sleeping1` = 0 · `usesleepingbounds1` = "off" · `addenablesleeping1` = "off" · `enablesleeping1` = 1 · `useenablesleepingbounds1` = "off" · `addsleeplinearthreshold1` = "off" · `sleeplinearthreshold1` = 0.8 · `addsleepangularthreshold1` = "off" · `sleepangularthreshold1` = 1 · `addignore1` = "off" · `bullet_ignore1` = 0 · `useignorebounds1` = "off" · `addcomputecom1` = "off" · `computecom1` = 1 · `usecomputecombounds1` = "off" · `folder0_1_4` = 0 · `addgeorep1` = "off" · `georep1` = convexhull · `addcollisionmargin1` = "off" · `collisionmargin1` = 0.02 · `adjustgeometry1` = "on" · `shrinkamount1` = ƒ`ch("collisionmargin1")` · `addgroupconnected1` = "off" · `groupconnected1` = 1 · `addcollisiongroup1` = "off" · `collisiongroup1` = "" · `addcollisionignore1` = "off" · `collisionignore1` = "" · `addminactivationimpulse1` = "off" · `minactivationimpulse1` = 0 · `addactivationignore1` = "off" · `activationignore1` = "" · `addallowinitialoverlap1` = "off" · `allowinitialoverlap1` = 1 · `addminstickycollisionimpulse1` = "off" · `minstickycollisionimpulse1` = -1 · `addmaxstickycollisionobjects1` = "off" · `maxstickycollisionobjects1` = -1 · `addmaxstickycollisionpoints1` = "off" · `maxstickycollisionpoints1` = -1 · `addstickycollisionignore1` = "off" · `stickycollisionignore1` = "" · `folder0_1_5` = 0 · `addspeedmin1` = "off" · `speedmin1` = -1 · `addspeedmax1` = "off" · `speedmax1` = -1 · `addspinmin1` = "off" · `spinmin1` = -1 · `addspinmax1` = "off" · `spinmax1` = -1 · `addaccelmax1` = "off" · `accelmax1` = -1 · `addangaccelmax1` = "off" · `angaccelmax1` = -1 · `type1` = "0" · `material1` = 1000 · `state1` = 0 · `adddensity1` = "on" · `density1` = ƒ`chs("material"+opdigits($CH))` · `adduserdensity1` = "off" · `userdensity1` = 1000 · `useuserdensityvar1` = "off" · `userdensityvar1` = 0.1 · `addbounce1` = "on" · `bounce1` = 0.25 · `adduserbounce1` = "off" · `userbounce1` = 0.5 · `useuserbouncevar1` = "off" · `userbouncevar1` = 0.1 · `addfriction1` = "off" · `friction1` = 1 · `adduserfriction1` = "off" · `userfriction1` = 1 · `useuserfrictionvar1` = "off" · `userfrictionvar1` = 0.1 · `addrotationalstiffness1` = "off" · `inertialtensorstiffness1` = 1 · `useinertialtensorstiffnessvar1` = "off" · `inertialtensorstiffnessvar1` = 0.1 · `folder0_1_3` = 0 · `addpin1` = "off" · `pin1` = 1 · `pintype1` = "0" · `usepinbounds1` = "off" · `folder0_1_6` = 0 · `addrbdbulletemit1` = "off" · `rbdbulletemit1` = 1 · `userbdbulletemitbounds1` = "off"

#### `/sphere2` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/transform30` — `xform`
- inputs: 0 ← `sphere2`
- parms [defaults: consensus(n=3618)]: `t` = KEYFRAMED(2 seg) bezier(); bezier() KEYFRAMED(2 seg) bezier(); bezier() KEYFRAMED(2 seg) bezier(); bezier() · `r` = 0 0 0 · `s` = 1 0.3778250156909268 2.7825597991911106 · `scale` = 1

#### `/rbdbulletsolver1` — `rbdbulletsolver`
- inputs: 0 ← `rbdconfigure1`; 1 ← `rbdconfigure1` (out 1); 3 ← `transform30`
- parms: `sepparm6` =  · `collision_initialstate` = "deformingstatic" · `setupfolder_2` = 1 · `useground` = 1 · `sepparm10` =  · `sepparm9` =  · `breaks` = 1 · `guidecaptureframe` = ƒ`ch("startframe")` · `emission_cachemaxsize` = ƒ`ch("cachemaxsize")` · `collision_solvefirstframe` = ƒ`ch("solvefirstframe")` · `useconetwist` = "off" · `conetwist_max_twist` = 0 · `conetwist_max_out_rotation` = 180 · `conetwist_max_up_rotation` = 180 · `sepparm` =  · `conetwist_cfm` = 0 · `conetwist_bias_factor` = 0.3 · `conetwist_positioncfm` = 0 · `conetwist_positionerp` = 0.3 · `sepparm2` =  · `conetwist_motor_erp` = 0.2 · `conetwist_motor_cfm` = 0.01 · `guide_startframe` = ƒ`ch("startframe")` · `constraint_names1` = "Soft Hard" · `constraint_group1` = "" · `constraint_mode1` = 0 · `constraint_useatframe1` = "off" · `constraint_atframe1` = 0 · `constraint_usefromframe1` = "off" · `constraint_fromframe1` = 0 · `constraint_useangle1` = "off" · `constraint_anglethreshold1` = 0 · `constraint_scaleangle1` = 0 · `constraint_useanglevar1` = "off" · `constraint_anglevar1` = 0.1 · `constraint_angleattrib1` = "" · `constraint_angleattribupdate1` = "off" · `constraint_usedistance1` = "on" · `constraint_distancethreshold1` = 1 · `constraint_scaledistance1` = 0 · `constraint_usedistancevar1` = "off" · `constraint_distancevar1` = 0.1 · `constraint_distanceattrib1` = "" · `constraint_distanceattribupdate1` = "off" · `constraint_useforce1` = "off" · `constraint_forcethreshold1` = 0 · `constraint_scaleforce1` = 0 · `constraint_useforcevar1` = "off" · `constraint_forcevar1` = 0.1 · `constraint_forceattrib1` = "" · `constraint_forceattribupdate1` = "off" · `constraint_useimpact1` = "off" · `constraint_impactthreshold1` = 0 · `constraint_scaleimpact1` = 0 · `constraint_useimpactvar1` = "off" · `constraint_impactvar1` = 0.1 · `constraint_impactattrib1` = "" · `constraint_impactattribupdate1` = "off" · `constraint_usetorque1` = "off" · `constraint_torquethreshold1` = 0 · `constraint_scaletorque1` = 0 · `constraint_usetorquevar1` = "off" · `constraint_torquevar1` = 0.1 · `constraint_torqueattrib1` = "" · `constraint_torqueattribupdate1` = "off" · `constraint_useplasticflow1` = "off" · `constraint_plasticflowthreshold1` = 0 · `constraint_scaleplasticflow1` = 0 · `constraint_useplasticflowvar1` = "off" · `constraint_plasticflowvar1` = 0.1 · `constraint_plasticflowattrib1` = "" · `constraint_plasticflowattribupdate1` = "off" · `constraint_useangularplasticflow1` = "off" · `constraint_angularplasticflowthreshold1` = 0 · `constraint_scaleangularplasticflow1` = 0 · `constraint_useangularplasticflowvar1` = "off" · `constraint_angularplasticflowvar1` = 0.1 · `constraint_angularplasticflowattrib1` = "" · `constraint_angularplasticflowattribupdate1` = "off" · `usesnippet1` = "off" · `snippet1` = <code below>

#### `/grid3` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 200 200 · `t` = 0 -3.5 0 · `r` = 0 180 0 · `rows` = 2 · `cols` = 2

#### `/merge27` — `merge`
- inputs: 0 ← `grid3`; 1 ← `transform30`

#### `/delete11` — `delete`
- inputs: 0 ← `group16`
- parms [defaults: consensus(n=3347)]: `group` = group16 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/SidewalkTopIn2` — `null`
- inputs: 0 ← `delete11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/fuse6` — `fuse::2.0`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/connectivity5` — `connectivity`
- inputs: 0 ← `fuse6`

### Network `/CreateCurves` (49 nodes, context Sop)


#### `/CreateCurves/carve2` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCurves/transform3` — `xform`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../BlockWidth") - (ch("../../circle1/scale")*2.0)` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCurves/merge2` — `merge`
- inputs: 0 ← `carve2`; 1 ← `transform3`

#### `/CreateCurves/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateCurves/carve3` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 1 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCurves/transform4` — `xform`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-ch("../../BlockLength") + (ch("../../circle1/scale")*2.0)` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCurves/merge4` — `merge`
- inputs: 0 ← `carve3`; 1 ← `transform4`

#### `/CreateCurves/skin3` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateCurves/reverse2` — `reverse`
- inputs: 0 ← `skin3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateCurves/groupdelete2` — `groupdelete`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCurves/Sidewalk_01` — `groupcreate`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCurves/Curve_01` — `null`
- inputs: 0 ← `Sidewalk_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCurves/MainCorner` — `groupcreate`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCurves/groupdelete3` — `groupdelete`
- inputs: 0 ← `MainCorner`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCurves/Curb_01` — `groupcreate`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCurves/Curve_02` — `null`
- inputs: 0 ← `Curb_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCurves/groupdelete4` — `groupdelete`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCurves/Sidewalk_02` — `groupcreate`
- inputs: 0 ← `groupdelete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCurves/Curve_03` — `null`
- inputs: 0 ← `Sidewalk_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCurves/transform5` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../transform3/tx")` 0 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCurves/groupdelete5` — `groupdelete`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCurves/Curb_02` — `groupcreate`
- inputs: 0 ← `groupdelete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCurves/Curve_04` — `null`
- inputs: 0 ← `Curb_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCurves/carve4` — `carve`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCurves/transform6` — `xform`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../transform4/tz")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCurves/merge5` — `merge`
- inputs: 0 ← `carve4`; 1 ← `transform6`

#### `/CreateCurves/skin4` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateCurves/groupdelete6` — `groupdelete`
- inputs: 0 ← `skin4`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCurves/Sidewalk_03` — `groupcreate`
- inputs: 0 ← `groupdelete6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCurves/Curve_05` — `null`
- inputs: 0 ← `Sidewalk_03`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCurves/transform7` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../transform3/tx")` 0 ƒ`ch("../transform6/tz")` · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCurves/groupdelete8` — `groupdelete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCurves/Curb_03` — `groupcreate`
- inputs: 0 ← `groupdelete8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCurves/Curve_06` — `null`
- inputs: 0 ← `Curb_03`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCurves/carve5` — `carve`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCurves/transform9` — `xform`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../transform3/tx")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCurves/merge6` — `merge`
- inputs: 0 ← `carve5`; 1 ← `transform9`

#### `/CreateCurves/skin5` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateCurves/groupdelete7` — `groupdelete`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCurves/Sidewalk_04` — `groupcreate`
- inputs: 0 ← `groupdelete7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCurves/Curve_07` — `null`
- inputs: 0 ← `Sidewalk_04`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCurves/mirror1` — `mirror`
- inputs: 0 ← `(0)`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateCurves/transform8` — `xform`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../transform6/tz")` · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCurves/groupdelete9` — `groupdelete`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCurves/Curb_04` — `groupcreate`
- inputs: 0 ← `groupdelete9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCurves/Curve_08` — `null`
- inputs: 0 ← `Curb_04`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCurves/merge3` — `merge`
- inputs: 0 ← `Curve_01`; 1 ← `Curve_02`; 2 ← `Curve_03`; 3 ← `Curve_04`; 4 ← `Curve_05`; 5 ← `Curve_06`; 6 ← `Curve_07`; 7 ← `Curve_08`

#### `/CreateCurves/transform12` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateCurves/output0` — `output` [display, render]
- inputs: 0 ← `transform12`
- parms: `outputidx` = 0

### Network `/attribvop1` (9 nodes, context Vop)


#### `/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/attribvop1/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=26)]: `signature` = vv · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 1 1 1 1 · `amp` = 0.304 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/attribvop1/vectofloat2` — `vectofloat`
- inputs: 0 ← `aaflownoise1`

#### `/attribvop1/add1` — `add`
- inputs: 0 ← `vectofloat1`; 1 ← `vectofloat2`

#### `/attribvop1/add2` — `add`
- inputs: 0 ← `vectofloat1` (out 2); 1 ← `vectofloat2` (out 2)

#### `/attribvop1/floattovec1` — `floattovec`
- inputs: 0 ← `add1`; 1 ← `vectofloat1` (out 1); 2 ← `add2`

#### `/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

#### `/attribvop1/add3` — `add`
- inputs: 0 ← `vectofloat1` (out 1)

### Network `/attribvop2` (9 nodes, context Vop)


#### `/attribvop2/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop2/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/attribvop2/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=26)]: `signature` = vv · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 1 1 1 1 · `amp` = 0.304 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/attribvop2/vectofloat2` — `vectofloat`
- inputs: 0 ← `aaflownoise1`

#### `/attribvop2/add1` — `add`
- inputs: 0 ← `vectofloat1`; 1 ← `vectofloat2`

#### `/attribvop2/add2` — `add`
- inputs: 0 ← `vectofloat1` (out 2); 1 ← `vectofloat2` (out 2)

#### `/attribvop2/floattovec1` — `floattovec`
- inputs: 0 ← `add1`; 1 ← `vectofloat1` (out 1); 2 ← `add2`

#### `/attribvop2/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

#### `/attribvop2/add3` — `add`
- inputs: 0 ← `vectofloat1` (out 1)

### Network `/attribvop3` (9 nodes, context Vop)


#### `/attribvop3/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop3/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/attribvop3/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=26)]: `signature` = vv · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 1 1 1 1 · `amp` = 0.304 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/attribvop3/vectofloat2` — `vectofloat`
- inputs: 0 ← `aaflownoise1`

#### `/attribvop3/add1` — `add`
- inputs: 0 ← `vectofloat1`; 1 ← `vectofloat2`

#### `/attribvop3/add2` — `add`
- inputs: 0 ← `vectofloat1` (out 2); 1 ← `vectofloat2` (out 2)

#### `/attribvop3/floattovec1` — `floattovec`
- inputs: 0 ← `add1`; 1 ← `vectofloat1` (out 1); 2 ← `add2`

#### `/attribvop3/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

#### `/attribvop3/add3` — `add`
- inputs: 0 ← `vectofloat1` (out 1)

### Network `/attribvop4` (9 nodes, context Vop)


#### `/attribvop4/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/attribvop4/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1`

#### `/attribvop4/aaflownoise1` — `aaflownoise`
- inputs: 0 ← `geometryvopglobal1`
- parms [defaults: consensus(n=26)]: `signature` = vv · `freq_ff` = 1 · `freq` = 1 1 1 · `freq_fp` = 1 1 1 1 · `amp` = 0.304 · `rough` = 0.5 · `flow` = 0 · `flowrate` = 1 · `advect` = 0

#### `/attribvop4/vectofloat2` — `vectofloat`
- inputs: 0 ← `aaflownoise1`

#### `/attribvop4/add1` — `add`
- inputs: 0 ← `vectofloat1`; 1 ← `vectofloat2`

#### `/attribvop4/add2` — `add`
- inputs: 0 ← `vectofloat1` (out 2); 1 ← `vectofloat2` (out 2)

#### `/attribvop4/floattovec1` — `floattovec`
- inputs: 0 ← `add1`; 1 ← `vectofloat1` (out 1); 2 ← `add2`

#### `/attribvop4/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `floattovec1`

#### `/attribvop4/add3` — `add`
- inputs: 0 ← `vectofloat1` (out 1)

### Network `/subnet1` (16 nodes, context Sop)


#### `/subnet1/group16` — `groupcreate`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 60

#### `/subnet1/delete1` — `delete`
- inputs: 0 ← `group16`
- parms [defaults: consensus(n=3347)]: `group` = group16 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/subnet1/uvtexture1` — `texture`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/subnet1/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`bbox("../uvtexture1", D_XSIZE)` ƒ`bbox("../uvtexture1", D_ZSIZE)` 1

#### `/subnet1/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` 1

#### `/subnet1/delete2` — `delete`
- inputs: 0 ← `group16`
- parms [defaults: consensus(n=3347)]: `group` = group16 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/subnet1/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/subnet1/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/subnet1/uvtransform3` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/subnet1/merge1` — `merge`
- inputs: 0 ← `uvtransform2`; 1 ← `uvtransform3`

#### `/subnet1/uvtransform4` — `uvtransform::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = ƒ`ch("../../BlockLength")` ƒ`ch("../../BlockLength")` 1

#### `/subnet1/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvtransform4`
- parms: `primdel` = class · `dtldel` = "coverage numnonpacked"

#### `/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/subnet1/color1` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `class` = 3 · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/subnet1/normal1` — `normal` [display, render]
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/subnet1/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/rbdbulletsolver1` · `snippet1` (rbdbulletsolver)
```c
// Second Input: Bullet Packed Geo
// Third Input: SOP Geometry 
// Fourth Input: SOP Constraint Geometry 
//    use i@__primid for finding SOP constraint primitive number
```
