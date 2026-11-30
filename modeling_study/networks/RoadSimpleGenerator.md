# RoadSimpleGenerator 3.4 — network description

- source: `U:/Git/AssetBashTools/Sops/WorldBuilding/AB.RoadSimpleGenerator.3.4.hda`
- extracted: `C:/abtmp/mx/RoadSimpleGenerator_3.4/AB_8_8Sop_1RoadSimpleGenerator_8_83.4`
- operator: `AB::RoadSimpleGenerator::3.4` label "Roads Simple"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `IconSVG`, `ExtraFileOptions`, `VHDA`
- node count (incl. root, excl. locked nested HDA contents): 2330
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal
- `UE_Attributes` "UE Attributes" toggle · default `0`
- `Pack` "Pack" toggle · default `0`
- `RoadType` "Road Type" ordinal · default `0` · menu: 0 `0` Roadway, 1 `1` Highway, 2 `2` Freeway, 3 `3` City Rail, 4 `4` Train Track
- `RoadOptions` "Road Options" label · default `Road Options` · hidewhen `{ RoadType != 0 }`
- `HighwayOptions` "Highway Options" label · default `Highway Options` · hidewhen `{ RoadType != 1 }`
- `FreewayOptions` "Freeway Options" label · default `Freeway Options` · hidewhen `{ RoadType != 2 }`
- `CityRailOptions` "City Rail Options" label · default `City Rail Options` · hidewhen `{ RoadType != 3 }`
- `TrainTracksOptions` "Train Tracks Options" label · default `Train Tracks Options` · hidewhen `{ RoadType != 4 }`
- `RoadWdth` "Road Witdh" float · default `20` · range `2! 120` · hidewhen `{ RoadType != 0 }`
- `RD_AddUtilPoles` "Add Util. Poles" toggle · default `1` · hidewhen `{ RoadType != 0 }`
- `UtilityPoleOptions` "Utility Pole Options" label · default `Utility Pole Options` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `UP_length` "Pole Spacing" float · default `40` · range `0! 5` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `UP_normNoise1` "Normal Noise" label · default `` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `freq` "Frequency" float size 3 · default `100 100 100` · range `0 10` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `offset` "Offset" float size 3 · default `0 0 0` · range `0 10` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `amp` "Amplitude" float · default `0.618` · range `-1 1` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `rough` "Roughness" float · default `0.5` · range `0 1` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `UP_wireOpts` "Wire Options" label · default `` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `UP_segs2` "Wire Divisions" integer · default `44` · range `1! 50` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `radius` "Wire Radius" float · default `0.01` · range `0 10` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `div` "Wire Segments" integer · default `4` · range `3! 10` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `ut_pole_clr` "Utility Pole Colors" label · default `` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `Wood` "Wood" ramp_rgb · default `5` · range `1! 10` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `Wires` "Wires" ramp_rgb · default `5` · range `1! 10` · hidewhen `{ RD_AddUtilPoles != 1 } { RoadType != 0 }`
- `HighwayWdth` "Highway Wdth" float · default `40` · range `2! 120` · hidewhen `{ RoadType != 1 }`
- `FWY_FreewayWdth` "Freeway Wdth" float · default `60` · range `2! 120` · hidewhen `{ RoadType != 2 }`
- `FWY_FreewayOptions` "Freeway Options" label · default `Freeway Options` · hidewhen `{ RoadType != 2 }`
- `FWY_AddMedian` "Add Median" toggle · default `0` · hidewhen `{ RoadType != 2 }`
- `FWY_AddLanes` "Add Lanes" toggle · default `0` · hidewhen `{ RoadType != 2 }`
- `MedianLeft` "Median Left" float · default `0.45` · range `0! 1!`
- `MedianRight` "Median Right" float · default `0.55` · range `0! 1!`
- `RoadSides` "Road Sides" float · default `0.05` · range `0! 1!`
- `FWY_SideHeight` "Side Height" float · default `2` · range `0.25! 4` · hidewhen `{ RoadType != 2 }`
- `FWY_SideRailThickness` "Side Rail Thickness" float · default `0.5` · range `0.05! 2` · hidewhen `{ RoadType != 2 }`
- `FWY_UndersideInset` "Underside Inset" float · default `0.25` · range `0.01! 0.45!` · hidewhen `{ RoadType != 2 }`
- `FWY_InteriorWallHeight` "Interior Wall Height" float · default `0.8` · range `0.01! 0.8!` · hidewhen `{ RoadType != 2 }`
- `FWY_UndersideHeightOffset` "Height Offset" float · default `2` · range `0! 10` · hidewhen `{ RoadType != 2 }`
- `FWY_MainRoadArcHeight` "MainRoad Arc Height" float · default `1` · range `0! 3` · hidewhen `{ RoadType != 2 }`
- `SupportOptions` "Support Options" label · default `Support Options` · hidewhen `{ RoadType != 2 }`
- `FWY_TotalHeight` "Total Height" float · default `2` · range `0 10` · hidewhen `{ RoadType != 2 }`
- `FWY_OverhangAmount` "Overhang Amount" float · default `20` · range `0 10` · hidewhen `{ RoadType != 2 }`
- `FWY_LowerChamferLength` "Lower Chamfer Length" float · default `4` · range `0 10` · hidewhen `{ RoadType != 2 }`
- `FWY_LowerChamferDepth` "Lower Chamfer Depth" float · default `2` · range `0 10` · hidewhen `{ RoadType != 2 }`
- `FWY_ColumnSpacing` "Column Spacing" float · default `30` · range `4! 100` · hidewhen `{ RoadType != 2 }`
- `NumberOfColums` "FWY_Column Supports" integer · default `6` · range `3! 10` · hidewhen `{ RoadType != 2 }`
- `I_BeamOptions` "I_Beam Options" label · default `I_Beam Options` · hidewhen `{ RoadType != 2 }`
- `NumberOfIbeams` "Number of I-Beams" integer · default `12` · range `2! 20` · hidewhen `{ RoadType != 2 }`
- `IbeamsWidth` "I-Beams Width" float · default `1` · range `0.0001 1` · hidewhen `{ RoadType != 2 }`
- `IbeamsHeight` "I-Beams Height" float · default `1` · range `0.0001 1` · hidewhen `{ RoadType != 2 }`
- `IbeamsThick` "I-Beams Thickness" float · default `0.1` · range `0.0001! 0.5` · hidewhen `{ RoadType != 2 }`
- `length` "Length" float · default `10` · range `0! 5` · disablewhen `{ dolength == 0 }`
- `UEMaterials` "UE Materials" label · default `UE Materials` · hidewhen `{ MaterialStyle != 1 }`
- `Road_Concrete` "Concrete" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayConcrete_PropsWS02.MI_FreewayConcrete_PropsWS02'me/Material/Masters/M_Freeway_Asphalt.M_Freeway_Asphalt'` · hidewhen `{ RoadType != 0 } { MaterialStyle != 1 }`
- `Road_Emits` "Emits" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MAT_EmirSimple_Inst.MAT_EmirSimple_Inst'` · hidewhen `{ RoadType != 0 } { MaterialStyle != 1 }`
- `Road_Lines` "Lines" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MAT_aerial_asphalt_01_inst.MAT_aerial_asphalt_01_inst'` · hidewhen `{ RoadType != 0 } { MaterialStyle != 1 }`
- `Road_Metal` "Metal" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MAT_UtilityPoles_01.MAT_UtilityPoles_01'` · hidewhen `{ RoadType != 0 } { MaterialStyle != 1 }`
- `Road_Porclain` "Porclain" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_Prop_Plastic.MI_Prop_Plastic'` · hidewhen `{ RoadType != 0 } { MaterialStyle != 1 }`
- `Road_Reflectors` "Reflectors" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MAT_Reflectors.MAT_Reflectors'` · hidewhen `{ RoadType != 0 } { MaterialStyle != 1 }`
- `Road_Asphalt` "Asphalt" string · default `/Script/Engine.Material'/Game/Material/Masters/M_Freeway_Asphalt.M_Freeway_Asphalt'` · hidewhen `{ RoadType != 0 } { MaterialStyle != 1 }`
- `Road_UtilityPole` "Utility Pole" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MAT_UtilityPoles_01.MAT_UtilityPoles_01'` · hidewhen `{ RoadType != 0 } { MaterialStyle != 1 }`
- `Road_Wires` "Wires" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_Prop_Plastic.MI_Prop_Plastic'` · hidewhen `{ RoadType != 0 } { MaterialStyle != 1 }`
- `ConcreteMat` "Concrete" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayConcrete_Under.MI_FreewayConcrete_Under'` · hidewhen `{ RoadType != 2 } { MaterialStyle != 1 }`
- `IBeams_UEMat` "I Beams" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayAsphalt_Shoulder.MI_FreewayAsphalt_Shoulder'` · hidewhen `{ RoadType != 2 } { MaterialStyle != 1 }`
- `Rails_UEMat` "Rails" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayAsphalt_Shoulder.MI_FreewayAsphalt_Shoulder'` · hidewhen `{ RoadType != 2 } { MaterialStyle != 1 }`
- `RoadMainMat` "Road Main" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayAsphalt_Road.MI_FreewayAsphalt_Road'` · hidewhen `{ RoadType != 2 } { MaterialStyle != 1 }`
- `RoadSidesMat` "Road Sides" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayAsphalt_Shoulder.MI_FreewayAsphalt_Shoulder'` · hidewhen `{ RoadType != 2 } { MaterialStyle != 1 }`
- `UE_MAT_Lanes` "Lanes" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Road/Material/MI/M_Sidewalk_Master_Inst.M_Sidewalk_Master_Inst'` · hidewhen `{ RoadType != 2 } { MaterialStyle != 1 } { FWY_AddLanes != 1 }`
- `UE_MAT_Median` "Median" string · default `/Script/Engine.MaterialInstanceConstant'/Game/Road/Material/MI/M_Sidewalk_Master_Inst.M_Sidewalk_Master_Inst'` · hidewhen `{ RoadType != 2 } { MaterialStyle != 1 } { FWY_AddMedian != 1 }`
- `TrainTracks_Ties` "Railroad Ties" string · default `relative/path/to/shader/inside/Unreal/project` · hidewhen `{ RoadType != 4 } { MaterialStyle != 1 }`
- `TrainTracks_Tracks` "Tracks" string · default `relative/path/to/shader/inside/Unreal/project` · hidewhen `{ RoadType != 4 } { MaterialStyle != 1 }`
- `TrainTracks_Terrain` "Terrain" string · default `relative/path/to/shader/inside/Unreal/project` · hidewhen `{ RoadType != 4 } { MaterialStyle != 1 }`

## Node type census

`null` 186, `delete` 144, `object_merge` 133, `xform` 128, `attribwrangle` 98, `merge` 94, `output` 86, `attribcreate::2.0` 86, `color` 85, `convert` 83, `subnet` 82, `attribdelete` 81, `carve` 75, `groupcreate` 69, `switch` 69, `block_begin` 55, `resample` 54, `add` 48, `polyextrude::2.0` 44, `block_end` 42, `principledshader::2.0` 39, `normal` 37, `fuse::2.0` 37, `sweep::2.0` 31, `groupdelete` 29, `reverse` 28, `copytopoints::2.0` 26, `uvunwrap` 23, `polybevel::3.0` 21, `grouprange` 19, `material` 16, `matnet` 15, `attribpromote` 14, `orientalongcurve` 13, `pack` 13, `blast` 13, `polyframe` 12, `uvtransform::2.0` 12, `box` 11, `connectivity` 11, `texture` 11, `uvlayout::3.0` 11, `clip::2.0` 10, `facet` 10, `groupexpression` 8, `clean` 7, `line` 7, `edit` 6, `measure::2.0` 6, `divide` 6, `polysplit::2.0` 6, `curve::2.0` 6, `polyfill` 5, `ray` 5, `skin` 5, `sort` 4, `AB::UtilityPoleGenerator::3.0` 4, `polywire` 4, `primitive` 4, `AB::GroupWalls::2.0` 4, `grid` 3, `ends` 3, `curve` 3, `circle` 3, `boolean::2.0` 3, `bound` 2, `convertline` 2, `polydoctor` 2, `name` 2, `unpack` 2, `dissolve::2.0` 2, `AB::MaterialAssignments::1.0` 2, `subdivide` 2, `AB::MetalExtrusionMaker::2.0` 1, `attribcopy` 1, `deformationwrangle` 1, `attribnoise::2.0` 1, `polyreduce::2.0` 1, `uvedit` 1, `tube` 1

## Nested HDA types used

- `AB::GroupWalls::2.0` ×4
- `AB::UtilityPoleGenerator::3.0` ×4
- `AB::MaterialAssignments::1.0` ×2
- `AB::MetalExtrusionMaker::2.0` ×1

## Networks

### Network `/ (asset root)` (42 nodes, context Sop)

- sticky note `__stickynote1`: type = postitnote
matchesdef = 0

- sticky note `__stickynote2`: type = postitnote
matchesdef = 0

- sticky note `__stickynote3`: type = postitnote
matchesdef = 0

- sticky note `__stickynote4`: type = postitnote
matchesdef = 0

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`

#### `/CreateRailSupport_01` — `subnet`

#### `/RailSupportOut_01` — `null`
- inputs: 0 ← `CreateRailSupport_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRailCurve` — `subnet`

#### `/RailCurveOut` — `null`
- inputs: 0 ← `CreateRailCurve`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRailSupport_02` — `subnet`

#### `/RailSupportOut_02` — `null`
- inputs: 0 ← `CreateRailSupport_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/null1` — `null`
- inputs: 0 ← `(1)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway` — `subnet`

#### `/CreateRoad` — `subnet`

#### `/CreateHighway` — `subnet`

#### `/CreateCityRail` — `subnet`

#### `/TrainTracks` — `subnet`

#### `/CurveIn` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 0 0 1 · `dist` = 1000 · `points` = 2 · `order` = 4

#### `/switch4` — `switch`
- inputs: 0 ← `CurveIn`; 1 ← `line1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`npoints("../CurveIn/") == 0`

#### `/resample1` — `resample`
- inputs: 0 ← `switch4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 10 · `dotangentattr` = "on" · `tangentattr` = N · `docurveuattr` = "on"

#### `/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `resample1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/MasterCurveIn` — `null`
- inputs: 0 ← `attribwrangle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoadOut

#### `/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HighwayOut

#### `/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FreewayOut

#### `/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CityRailOut

#### `/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrainTracksOut

#### `/switch5` — `switch`
- inputs: 0 ← `object_merge6`; 1 ← `object_merge7`; 2 ← `object_merge8`; 3 ← `object_merge9`; 4 ← `object_merge10`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../RoadType")`

#### `/output0` — `output`
- inputs: 0 ← `switch5`
- parms: `outputidx` = 0

#### `/FreewayOut` — `null`
- inputs: 0 ← `CreateFreeway`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/RoadOut` — `null`
- inputs: 0 ← `CreateRoad`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwayOut` — `null`
- inputs: 0 ← `CreateHighway`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CityRailOut` — `null`
- inputs: 0 ← `CreateCityRail`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracksOut` — `null`
- inputs: 0 ← `TrainTracks`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FreewayCurves` — `null` [display, render]
- inputs: 0 ← `CreateFreeway` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge11` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoadCurves

#### `/object_merge12` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HighwayCurves

#### `/object_merge14` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FreewayCurves

#### `/object_merge13` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CityRailCurves

#### `/object_merge15` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrainCurves

#### `/switch6` — `switch`
- inputs: 0 ← `object_merge11`; 1 ← `object_merge12`; 2 ← `object_merge14`; 3 ← `object_merge13`; 4 ← `object_merge15`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../RoadType")`

#### `/output1` — `output`
- inputs: 0 ← `switch6`
- parms: `outputidx` = 1

#### `/RoadCurves` — `null`
- inputs: 0 ← `CreateRoad` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/HighwayCurves` — `null`
- inputs: 0 ← `CreateHighway` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CityRailCurves` — `null`
- inputs: 0 ← `CreateCityRail` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainCurves` — `null`
- inputs: 0 ← `TrainTracks` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRailSupport_01` (6 nodes, context Sop)


#### `/CreateRailSupport_01/subnet1` — `subnet`

#### `/CreateRailSupport_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=385)]: `group` = "p5-1 p6-2 p0-4 p7-3 p1-0 p2-1 p3-2 p0-3 p4-5-8 p4-9 p6-7 p11-10 p11-7 p12-11 p9-8 p12-9 p13-12 p6-10 p13-8 p10-13" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/CreateRailSupport_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRailSupport_01/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateRailSupport_01/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SideSupportPost

#### `/CreateRailSupport_01/output0` — `output` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

### Network `/CreateRailSupport_01/subnet1` (6 nodes, context Sop)


#### `/CreateRailSupport_01/subnet1/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.2 0.5 0.2 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateRailSupport_01/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2149)]: `group` = 5 · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRailSupport_01/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = 7 · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRailSupport_01/subnet1/edit1` — `edit`
- inputs: 0 ← `polyextrude2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 11 · `grouptype` = "points" · `t` = 0 -0.19999998807907104 0 · `s` = 1 1 1 · `p` = -0.10000000149011612 0.44999998807907104 -0.10000000149011612 · `leadislandhint` = 11 · `distmetric` = "surface"

#### `/CreateRailSupport_01/subnet1/transform2` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRailSupport_01/subnet1/fuse1` — `fuse::2.0` [display, render]
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

### Network `/CreateRailCurve` (5 nodes, context Sop)


#### `/CreateRailCurve/curve1` — `curve`
- extra files (locked/stashed data?): curve1.data
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0.7,0,0 1,0,0 1,-0.3,0 1,-0.6,0 0.7,-0.8,0 0.7,-1.1,0 0.7,-1.4,0 1,-1.7,0 1,-2,0 1,-2.3,0 0.7,-2.6,0 0.7,-2.9,0 0.7,-3.3,0 1,-3.6,0 1,-3.9,0 1,-4.2,0 0.7,-4.5,0 " · `close` = "off"

#### `/CreateRailCurve/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0 · `grouptype` = "points" · `t` = 0 0.30000001192092896 0 · `s` = 1 1 1 · `p` = 0.699999988079071 0 0 · `leadislandhint` = 0 · `distmetric` = "surface"

#### `/CreateRailCurve/transform3` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRailCurve/transform4` — `xform` [display, render]
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.13 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.14

#### `/CreateRailCurve/output0` — `output`
- inputs: 0 ← `transform4`
- parms: `outputidx` = 0

### Network `/CreateRailSupport_02` (41 nodes, context Sop)


#### `/CreateRailSupport_02/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `reverse` = "on" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 0.1 · `order` = 4 · `divs` = 100 · `arc` = "closed" · `angle` = 0 360

#### `/CreateRailSupport_02/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.22859999537467957 0.6096000075340271 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRailSupport_02/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRailSupport_02/curve1` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "bezier" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm6` =  · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry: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 · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEOKwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMTEtMzAgMTE6MzA6NDcmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8s4BICAgIDMyIHBvaW50IGF0dHJpYnV0ZXM6CWFjdGl2ZXBvaW50cywgc2NhbGUsIGFwcHJveGVuZHRhbmdlbnRzLCBtYWludGFpbnBvaW50LCBjb25zdHJhaW5zdHJhaWdodGVuLCBwbGFuZW9yaWcsIHNtb290aHB0cywgaGFuZGxlcDBwb3MsIHNlZ21lbnRiZXppZXJjbG9zZSwgY29ybmVycHRzLCByb3VuZGNvcm5lcnJhZGl1cywgYXV0b3B0cywgaGFuZGxlcDFwb3MsIGhhbmRsZXB0cywgcGxhbmVubWwsIHBpdm90dHJhbnNsYXRlLCByb3VuZGNvcm5lcnB0cywgaGFuZGxlcDJwb3MsIG9yZGVyLCBzb2Z0dHJhbnNmb3JtLCBwaXZvdHJvdGF0ZSwgb3B0eXBlLCBzb2Z0dHJhbnNmb3JtcmFkLCBhdXRvYmV6aWVyLCBpbnRlcnBtZXRob2QsIGFkZHB0cywgb3V0cHV0dHlwZSwgdHJhbnNsYXRlLCBQLCBhY3RpdmVwcmltLCByb3RhdGUsIGNvbnZlcnRjdXJ2ZXMKICAgICAxIGdsb2JhbCBhdHRyaWJ1dGVzOgl2YXJtYXAKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5hbWUmGisbAVAmGyscB29wdGlvbnMmHHsmGHsmGCsdBnN0cmluZyYdKx4FdmFsdWUmHisfBXBvaW50Jh99fV1bKyAEc2l6ZSYgEQMrIQdzdG9yYWdlJiErIghmcHJlYWwzMiYiKyMIZGVmYXVsdHMmI1smIBEBJiErJAhmcHJlYWw2NCYkKyUGdmFsdWVzJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIismCHBhZ2VzaXplJiYSAAQrJxFjb25zdGFudHBhZ2VmbGFncyYnW0AQAQEAAABdKygLcmF3cGFnZWRhdGEmKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJh0mGispDGFjdGl2ZXBvaW50cyYpJhx7fV1bJiARASYhKyoFaW50MzImKisrB3N0cmluZ3MmK1srLAQwIDE4JiwrLQE2Ji0rLgEzJi4rLwEyJi8rMAE1JjArMQE0JjFdJhNbJiARASYhJiomJhIABCYoQBMO////////////////////////////////AAAAAAEAAAACAAAAAwAAAAQAAAAFAAAABQAAAAUAAABdXV1bWyYWJhcmGCYZJhorMgphY3RpdmVwcmltJjImHHsmGHsmGCYdJh4rMxVub25hcml0aG1ldGljX2ludGVnZXImM319XVsmIBEBJiEmKiYjWyYgEQEmISs0BWludDY0JjQmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJh0mGis1BmFkZHB0cyY1Jhx7fV1bJiARASYhJiomK1srNqwwLjE1MjQwMDAwMTg4MzUwNjc3LDAuNjA5NjAwMDA3NTM0MDI3MSwwLjAgMC4xNTI0MDAwMDE4ODM1MDY3NywwLjYwOTYwMDAwNzUzNDAyNzEsMC4wIDAuMTYwNTI2ODk0MDMyOTU1MTcsMC41MjUyMjY4NjEyMzg0Nzk2LDAuMCAwLjE0MjI4ODU4MDUzNjg0MjM1LDAuNDMyODU4NjE2MTEzNjYyNywwLjAgJjYrN4MwLjEyNDA1MDI1OTU5MDE0ODkzLDAuMzQwNDkwNDAwNzkxMTY4MiwwLjAgMC4xMDE4OTEzMjM5MjQwNjQ2NCwwLjIwNzg3OTM3OTM5MTY3MDIzLDAuMCAwLjA3NjIwMDAwMDk0MTc1MzM5LDAuMTUyNDAwMDAxODgzNTA2NzcsMC4wICY3KzhEMC4wNTA1MDg2Nzc5NTk0NDIxNCwwLjA5NjkyMDYyNDM3NTM0MzMyLDAuMCAwLjAsMC4wLDAuMCAwLjAsMC4wLDAuMCAmOCs5RDAuMCwwLjAsMC4wIDAuMzA0ODAwMDAzNzY3MDEzNTUsMC4wLDAuMCAwLjMwNDgwMDAwMzc2NzAxMzU1LDAuMCwwLjAgJjkrOnIwLjMwNDgwMDAwMzc2NzAxMzU1LDAuMCwwLjAgMC4zMDQ4MDAwMDM3NjcwMTM1NSwwLjYwOTYwMDAwNzUzNDAyNzEsMC4wIDAuMzA0ODAwMDAzNzY3MDEzNTUsMC42MDk2MDAwMDc1MzQwMjcxLDAuMCAmOis7gTAuMzA0ODAwMDAzNzY3MDEzNTUsMC42MDk2MDAwMDc1MzQwMjcxLDAuMCAwLjE1MjQwMDAwMTg4MzUwNjc3LDAuNjA5NjAwMDA3NTM0MDI3MSwwLjAgMC4xNTI0MDAwMDE4ODM1MDY3NywwLjYwOTYwMDAwNzUzNDAyNzEsMC4wICY7XSYTWyYgEQEmISYqJiYSAAQmKEATDgAAAAABAAAAAgAAAAMAAAAEAAAABQAAAP//////////////////////////////////////////XV1dW1smFiYXJhgmGSYaKzwRYXBwcm94ZW5kdGFuZ2VudHMmPCYceyYYeyYYJh0mHiYzfX1dWyYgEQEmISYqJiNbJiARASYhJjQmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJhkmGis9CmF1dG9iZXppZXImPSYceyYYeyYYJh0mHiYzfX1dWyYgEQEmISYqJiNbJiARASYhJjQmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJh0mGis+B2F1dG9wdHMmPiYce31dWyYgEQEmISYqJitbXSYTWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMB/////11dXVtbJhYmFyYYJhkmGis/E2NvbnN0cmFpbnN0cmFpZ2h0ZW4mPyYceyYYeyYYJh0mHiYzfX1dWyYgEQEmISYqJiNbJiARASYhJjQmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJhkmGitADWNvbnZlcnRjdXJ2ZXMmQCYceyYYeyYYJh0mHiYzfX1dWyYgEQEmISYqJiNbJiARASYhJjQmJUAUAQEAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJh0mGitBCWNvcm5lcnB0cyZBJhx7fV1bJiARASYhJiomK1srQgEwJkIrQwMwIDkmQytEBjAgOSAxMiZEK0UJMCA5IDEyIDE1JkVdJhNbJiARASYhJiomJhIABCYoQBMO/////wAAAAAAAAAAAQAAAAIAAAADAAAAAwAAAAMAAAADAAAAAwAAAAMAAAADAAAAAwAAAAMAAABdXV1bWyYWJhcmGCYZJhorRgtoYW5kbGVwMHBvcyZGJhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYnW0AQAQEAAABdJihAGQMAAIC/AAAAAAAAAABdXV1bWyYWJhcmGCYZJhorRwtoYW5kbGVwMXBvcyZHJhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYnW0AQAQEAAABdJihAGQMAAAAAAAAAAAAAAABdXV1bWyYWJhcmGCYZJhorSAtoYW5kbGVwMnBvcyZIJhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYnW0AQAQEAAABdJihAGQMAAIA/AAAAAAAAAABdXV1bWyYWJhcmGCYZJhorSQloYW5kbGVwdHMmSSYceyYYeyYYJh0mHiYzfX1dWyYgEQMmISYqJiNbJiARASYhJjQmJUAUAf//////////XSYlWyYgEQMmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMD////////////////XV1dW1smFiYXJhgmGSYaK0oMaW50ZXJwbWV0aG9kJkomHHsmGHsmGCYdJh4mM319XVsmIBEBJiEmKiYjWyYgEQEmISY0JiVAFAEAAAAAAAAAAF0mJVsmIBEBJiEmKiYmEgAEJidbQBABAQAAAF0mKEATAQAAAABdXV1bWyYWJhcmGCYZJhorSw1tYWludGFpbnBvaW50JksmHHsmGHsmGCYdJh4mM319XVsmIBEBJiEmKiYjWyYgEQEmISY0JiVAFAEAAAAAAAAAAF0mJVsmIBEBJiEmKiYmEgAEJidbQBABAQAAAF0mKEATAQAAAABdXV1bWyYWJhcmGCYdJhorTAZvcHR5cGUmTCYce31dWyYgEQEmISYqJitbK00LYXBwZW5kcG9pbnQmTStOBGZ1c2UmTitPCXRyYW5zZm9ybSZPXSYTWyYgEQEmISYqJiYSAAQmKEATDgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAEAAAACAAAAAgAAAAIAAAACAAAAAgAAAAIAAAACAAAAXV1dW1smFiYXJhgmGSYaK1AFb3JkZXImUCYceyYYeyYYJh0mHiYzfX1dWyYgEQEmISYqJiNbJiARASYhJjQmJUAUAQQAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBBAAAAF1dXVtbJhYmFyYYJh0mGitRCm91dHB1dHR5cGUmUSYce31dWyYgEQEmISYqJitbK1IGYmV6aWVyJlJdJhNbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmGSYaK1MLcGl2b3Ryb3RhdGUmUyYce31dWyYgEQMmISYiJiNbJiARASYhJiQmJUAaAQAAAAAAAAAAXSYlWyYgEQMmISYiJiYSAAQmJ1tAEAEBAAAAXSYoQBkDAAAAAAAAAAAAAAAAXV1dW1smFiYXJhgmGSYaK1QOcGl2b3R0cmFuc2xhdGUmVCYce31dWyYgEQMmISYiJiNbJiARASYhJiQmJUAaAQAAAAAAAAAAXSYlWyYgEQMmISYiJiYSAAQmKEAZKgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAL8OnD2/Dhw+AAAAABm0ET6ln90+AAAAANC7Lj6AsAw/AAAAAME++z1rNEA+AAAAAASGGj4K47k+AAAAAG6iGz6Y4bk+AAAAAPCZHj7G5bk+AAAAAF1dXVtbJhYmFyYYJhkmGitVCHBsYW5lbm1sJlUmHHt9XVsmIBEDJiEmIiYjWyYgEQEmISYkJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIiYmEgAEJidbQBABAQAAAF0mKEAZAwAAAAAAAIA/AAAAAF1dXVtbJhYmFyYYJhkmGitWCXBsYW5lb3JpZyZWJhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYnW0AQAQEAAABdJihAGQMAAAAAAAAAAAAAAABdXV1bWyYWJhcmGCYZJhorVwZyb3RhdGUmVyYce31dWyYgEQMmISYiJiNbJiARASYhJiQmJUAaAQAAAAAAAAAAXSYlWyYgEQMmISYiJiYSAAQmJ1tAEAEBAAAAXSYoQBkDAAAAAAAAAAAAAAAAXV1dW1smFiYXJhgmHSYaK1gOcm91bmRjb3JuZXJwdHMmWCYce31dWyYgEQEmISYqJitbXSYTWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMB/////11dXVtbJhYmFyYYJhkmGitZEXJvdW5kY29ybmVycmFkaXVzJlkmHHt9XVsmIBEBJiEmIiYjWyYgEQEmISYkJiVAGgEAAAAAAAAAAF0mJVsmIBEBJiEmIiYmEgAEJidbQBABAQAAAF0mKEAZAQAAAABdXV1bWyYWJhcmGCYZJhorWgVzY2FsZSZaJhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAA8D9dJiVbJiARAyYhJiImJhIABCYnW0AQAQEAAABdJihAGQMAAIA/AACAPwAAgD9dXV1bWyYWJhcmGCYZJhorWxJzZWdtZW50YmV6aWVyY2xvc2UmWyYceyYYeyYYJh0mHiYzfX1dWyYgEQEmISYqJiNbJiARASYhJjQmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAQAAAF1dXVtbJhYmFyYYJh0mGitcCXNtb290aHB0cyZcJhx7fV1bJiARASYhJiomK1srXQEqJl0mLiteAzMgNiZeXSYTWyYgEQEmISYqJiYSAAQmKEATDgAAAAABAAAAAgAAAAIAAAACAAAAAgAAAAIAAAACAAAAAgAAAAIAAAACAAAAAgAAAAIAAAACAAAAXV1dW1smFiYXJhgmGSYaK18Nc29mdHRyYW5zZm9ybSZfJhx7Jhh7JhgmHSYeJjN9fV1bJiARASYhJiomI1smIBEBJiEmNCYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmGSYaK2AQc29mdHRyYW5zZm9ybXJhZCZgJhx7fV1bJiARASYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAA4D9dJiVbJiARASYhJiImJhIABCYnW0AQAQEAAABdJihAGQEAAAA/XV1dW1smFiYXJhgmGSYaK2EJdHJhbnNsYXRlJmEmHHt9XVsmIBEDJiEmIiYjWyYgEQEmISYkJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIiYmEgAEJihAGSoAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAABsSao8UE+lvAAAAABgqiU8kGfHPAAAAABwB4O8UB1HPQAAAACUZvc8Bh+nPQAAAADrNI46JcY4twAAAAB64D07VKsFOAAAAABAzCK7oMqSPAAAAABdXV1dK2IQZ2xvYmFsYXR0cmlidXRlcyZiW1tbJhYmFyYYJh0mGitjBnZhcm1hcCZjJhx7K2QOYmxvYjpzdHJpbmdzZXQmZHsmGCtlBGJvb2wmZSYeMX19XVsmIBEfJiEmKiYrWytmEG9wdHlwZSAtPiBPUFRZUEUmZitnHGFjdGl2ZXBvaW50cyAtPiBBQ1RJVkVQT0lOVFMmZytoEGFkZHB0cyAtPiBBRERQVFMmaCtpGGFjdGl2ZXByaW0gLT4gQUNUSVZFUFJJTSZpK2oebWFpbnRhaW5wb2ludCAtPiBNQUlOVEFJTlBPSU5UJmorayZhcHByb3hlbmR0YW5nZW50cyAtPiBBUFBST1hFTkRUQU5HRU5UUyZrK2wYb3V0cHV0dHlwZSAtPiBPVVRQVVRUWVBFJmwrbQ5vcmRlciAtPiBPUkRFUiZtK24mcm91bmRjb3JuZXJyYWRpdXMgLT4gUk9VTkRDT1JORVJSQURJVVMmbitvFmNvcm5lcnB0cyAtPiBDT1JORVJQVFMmbytwFnNtb290aHB0cyAtPiBTTU9PVEhQVFMmcCtxEmF1dG9wdHMgLT4gQVVUT1BUUyZxK3Igcm91bmRjb3JuZXJwdHMgLT4gUk9VTkRDT1JORVJQVFMmcitzKmNvbnN0cmFpbnN0cmFpZ2h0ZW4gLT4gQ09OU1RSQUlOU1RSQUlHSFRFTiZzK3QcaW50ZXJwbWV0aG9kIC0+IElOVEVSUE1FVEhPRCZ0K3UeY29udmVydGN1cnZlcyAtPiBDT05WRVJUQ1VSVkVTJnUrdh5zb2Z0dHJhbnNmb3JtIC0+IFNPRlRUUkFOU0ZPUk0mdit3JHNvZnR0cmFuc2Zvcm1yYWQgLT4gU09GVFRSQU5TRk9STVJBRCZ3K3gWdHJhbnNsYXRlIC0+IFRSQU5TTEFURSZ4K3kQcm90YXRlIC0+IFJPVEFURSZ5K3oOc2NhbGUgLT4gU0NBTEUmeit7IHBpdm90dHJhbnNsYXRlIC0+IFBJVk9UVFJBTlNMQVRFJnsrfBpwaXZvdHJvdGF0ZSAtPiBQSVZPVFJPVEFURSZ8K30WaGFuZGxlcHRzIC0+IEhBTkRMRVBUUyZ9K34aaGFuZGxlcDBwb3MgLT4gSEFORExFUDBQT1Mmfit/GmhhbmRsZXAxcG9zIC0+IEhBTkRMRVAxUE9TJn8rgBpoYW5kbGVwMnBvcyAtPiBIQU5ETEVQMlBPUyaAK4EWcGxhbmVvcmlnIC0+IFBMQU5FT1JJRyaBK4IUcGxhbmVubWwgLT4gUExBTkVOTUwmgiuDGGF1dG9iZXppZXIgLT4gQVVUT0JFWklFUiaDK4Qoc2VnbWVudGJlemllcmNsb3NlIC0+IFNFR01FTlRCRVpJRVJDTE9TRSaEXSYTWyYgER8mISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMfAAAAAAEAAAACAAAAAwAAAAQAAAAFAAAABgAAAAcAAAAIAAAACQAAAAoAAAALAAAADAAAAA0AAAAOAAAADwAAABAAAAARAAAAEgAAABMAAAAUAAAAFQAAABYAAAAXAAAAGAAAABkAAAAaAAAAGwAAABwAAAAdAAAAHgAAAF1dXV1dK4UKcHJpbWl0aXZlcyaFW10nBWluZGV4WycOaW50ZWdlcmVudHJpZXN7fScNc3RyaW5nZW50cmllc3t9JxFpbnRlZ2Vya2V5ZW50aXJlc3t9JxBzdHJpbmdrZXllbnRyaWVze31dJw1pbmRleHBvc2l0aW9uFGYAAAAAAAAAXQ== · `stashid` = ; · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `cornerpts` = "0 9 12 15" · `smoothpts` = "3 6" · `pivottransformfolder` = 0 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/CreateRailSupport_02/convert1` — `convert`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/CreateRailSupport_02/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- comment: Referenced from polyextrude1
- parms [defaults: consensus(n=2149)]: `group` = ƒ`chs("../polyextrude1/group")` · `splittype` = ƒ`ch("../polyextrude1/splittype")` · `usesplitgroup` = ƒ`ch("../polyextrude1/usesplitgroup")` · `splitgroup` = ƒ`chs("../polyextrude1/splitgroup")` · `extrusionmode` = ƒ`ch("../polyextrude1/extrusionmode")` · `ptnormalsrc` = ƒ`ch("../polyextrude1/ptnormalsrc")` · `ptnormalattrib` = ƒ`chs("../polyextrude1/ptnormalattrib")` · `dist` = ƒ`ch("../polyextrude1/dist")` · `inset` = ƒ`ch("../polyextrude1/inset")` · `twist` = ƒ`ch("../polyextrude1/twist")` · `divs` = ƒ`ch("../polyextrude1/divs")` · `spinetype` = ƒ`ch("../polyextrude1/spinetype")` · `xformfront` = ƒ`ch("../polyextrude1/xformfront")` · `xformspace` = ƒ`ch("../polyextrude1/xformspace")` · `rst` = ƒ`ch("../polyextrude1/rst")` · `xyz` = ƒ`ch("../polyextrude1/xyz")` · `translate` = ƒ`ch("../polyextrude1/translatex")` ƒ`ch("../polyextrude1/translatey")` ƒ`ch("../polyextrude1/translatez")` · `rotate` = ƒ`ch("../polyextrude1/rotatex")` ƒ`ch("../polyextrude1/rotatey")` ƒ`ch("../polyextrude1/rotatez")` · `scale` = ƒ`ch("../polyextrude1/scalex")` ƒ`ch("../polyextrude1/scaley")` ƒ`ch("../polyextrude1/scalez")` · `shear` = ƒ`ch("../polyextrude1/shear1")` ƒ`ch("../polyextrude1/shear2")` ƒ`ch("../polyextrude1/shear3")` · `pivot` = ƒ`ch("../polyextrude1/pivotx")` ƒ`ch("../polyextrude1/pivoty")` ƒ`ch("../polyextrude1/pivotz")` · `pivotrotate` = ƒ`ch("../polyextrude1/pivotrotatex")` ƒ`ch("../polyextrude1/pivotrotatey")` ƒ`ch("../polyextrude1/pivotrotatez")` · `prexform_rst` = ƒ`ch("../polyextrude1/prexform_rst")` · `prexform_xyz` = ƒ`ch("../polyextrude1/prexform_xyz")` · `prexform_translate` = ƒ`ch("../polyextrude1/prexform_translatex")` ƒ`ch("../polyextrude1/prexform_translatey")` ƒ`ch("../polyextrude1/prexform_translatez")` · `prexform_rotate` = ƒ`ch("../polyextrude1/prexform_rotatex")` ƒ`ch("../polyextrude1/prexform_rotatey")` ƒ`ch("../polyextrude1/prexform_rotatez")` · `prexform_scale` = ƒ`ch("../polyextrude1/prexform_scalex")` ƒ`ch("../polyextrude1/prexform_scaley")` ƒ`ch("../polyextrude1/prexform_scalez")` · `prexform_shear` = ƒ`ch("../polyextrude1/prexform_shear1")` ƒ`ch("../polyextrude1/prexform_shear2")` ƒ`ch("../polyextrude1/prexform_shear3")` · `outputfront` = ƒ`ch("../polyextrude1/outputfront")` · `outputfrontgrp` = ƒ`ch("../polyextrude1/outputfrontgrp")` · `frontgrp` = ƒ`chs("../polyextrude1/frontgrp")` · `outputback` = ƒ`ch("../polyextrude1/outputback")` · `outputbackgrp` = ƒ`ch("../polyextrude1/outputbackgrp")` · `backgrp` = ƒ`chs("../polyextrude1/backgrp")` · `outputside` = ƒ`ch("../polyextrude1/outputside")` · `outputsidegrp` = ƒ`ch("../polyextrude1/outputsidegrp")` · `sidegrp` = ƒ`chs("../polyextrude1/sidegrp")` · `outputfrontseamgrp` = ƒ`ch("../polyextrude1/outputfrontseamgrp")` · `frontseamgrp` = ƒ`chs("../polyextrude1/frontseamgrp")` · `outputbackseamgrp` = ƒ`ch("../polyextrude1/outputbackseamgrp")` · `backseamgrp` = ƒ`chs("../polyextrude1/backseamgrp")` · `preservegroups` = ƒ`ch("../polyextrude1/preservegroups")` · `limitinset` = ƒ`ch("../polyextrude1/limitinset")` · `commonlimit` = ƒ`ch("../polyextrude1/commonlimit")` · `addvertexnomrals` = ƒ`ch("../polyextrude1/addvertexnomrals")` · `cuspangle` = ƒ`ch("../polyextrude1/cuspangle")` · `cuspfront` = ƒ`ch("../polyextrude1/cuspfront")` · `cuspback` = ƒ`ch("../polyextrude1/cuspback")` · `genuvs` = ƒ`ch("../polyextrude1/genuvs")` · `uvstyle` = ƒ`ch("../polyextrude1/uvstyle")` · `uvscaling` = ƒ`ch("../polyextrude1/uvscaling")` · `frontmagnitude` = ƒ`ch("../polyextrude1/frontmagnitude")` · `backmagnitude` = ƒ`ch("../polyextrude1/backmagnitude")` · `frontstiffness` = ƒ`ch("../polyextrude1/frontstiffness")` · `backstiffness` = ƒ`ch("../polyextrude1/backstiffness")` · `interpolation` = ƒ`ch("../polyextrude1/interpolation")` · `spacing` = ƒ`ch("../polyextrude1/spacing")` · `reversespinedirection` = ƒ`ch("../polyextrude1/reversespinedirection")` · `axialrotation` = ƒ`ch("../polyextrude1/axialrotation")` · `frontblend` = ƒ`ch("../polyextrude1/frontblend")` · `backblend` = ƒ`ch("../polyextrude1/backblend")` · `thicknessscale` = ƒ`ch("../polyextrude1/thicknessscale")` · `usethicknessattrib` = ƒ`ch("../polyextrude1/usethicknessattrib")` · `thicknessattrib` = ƒ`chs("../polyextrude1/thicknessattrib")` · `usethicknessramp` = ƒ`ch("../polyextrude1/usethicknessramp")` · `usetwistattrib` = ƒ`ch("../polyextrude1/usetwistattrib")` · `twistattrib` = ƒ`chs("../polyextrude1/twistattrib")` · `usetwistramp` = ƒ`ch("../polyextrude1/usetwistramp")` · `twistscale` = ƒ`ch("../polyextrude1/twistscale")` · `uselocalzscaleattrib` = ƒ`ch("../polyextrude1/uselocalzscaleattrib")` · `localzscaleattrib` = ƒ`chs("../polyextrude1/localzscaleattrib")` · `uselocalinsetscaleattrib` = ƒ`ch("../polyextrude1/uselocalinsetscaleattrib")` · `localinsetscaleattrib` = ƒ`chs("../polyextrude1/localinsetscaleattrib")` · `uselocaltwistattrib` = ƒ`ch("../polyextrude1/uselocaltwistattrib")` · `localtwistscaleattrib` = ƒ`chs("../polyextrude1/localtwistscaleattrib")` · `uselocaldivsattrib` = ƒ`ch("../polyextrude1/uselocaldivsattrib")` · `locadivscaleattrib` = ƒ`chs("../polyextrude1/locadivscaleattrib")` · `uselocalxattrib` = ƒ`ch("../polyextrude1/uselocalxattrib")` · `localxattrib` = ƒ`chs("../polyextrude1/localxattrib")` · `uselocalzattirb` = ƒ`ch("../polyextrude1/uselocalzattirb")` · `localzattirb` = ƒ`chs("../polyextrude1/localzattirb")` · `uselocalctrattrib` = ƒ`ch("../polyextrude1/uselocalctrattrib")` · `localctrattrib` = ƒ`chs("../polyextrude1/localctrattrib")` · `thicknessramp1pos` = ƒ`ch("../polyextrude1/thicknessramp1pos")` · `thicknessramp1value` = ƒ`ch("../polyextrude1/thicknessramp1value")` · `thicknessramp1interp` = ƒ`ch("../polyextrude1/thicknessramp1interp")` · `thicknessramp2pos` = ƒ`ch("../polyextrude1/thicknessramp2pos")` · `thicknessramp2value` = ƒ`ch("../polyextrude1/thicknessramp2value")` · `thicknessramp2interp` = ƒ`ch("../polyextrude1/thicknessramp2interp")` · `twistramp1pos` = ƒ`ch("../polyextrude1/twistramp1pos")` · `twistramp1value` = ƒ`ch("../polyextrude1/twistramp1value")` · `twistramp1interp` = ƒ`ch("../polyextrude1/twistramp1interp")` · `twistramp2pos` = ƒ`ch("../polyextrude1/twistramp2pos")` · `twistramp2value` = ƒ`ch("../polyextrude1/twistramp2value")` · `twistramp2interp` = ƒ`ch("../polyextrude1/twistramp2interp")`

#### `/CreateRailSupport_02/boolean1` — `boolean::2.0`
- inputs: 0 ← `polyextrude1`; 1 ← `polyextrude2`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateRailSupport_02/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `boolean1`

#### `/CreateRailSupport_02/delete1` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = z* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRailSupport_02/polyfill1` — `polyfill`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateRailSupport_02/GroupWalls2` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `polyfill1`

#### `/CreateRailSupport_02/delete2` — `delete`
- inputs: 0 ← `GroupWalls2`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRailSupport_02/transform2` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateRailSupport_02/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRailSupport_02/facet1` — `facet`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on" · `inlinedist` = 0.0002

#### `/CreateRailSupport_02/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=385)]: `group` = "31 32" · `grouptype` = "points" · `offset` = 0.015770381030836 · `filletshape` = "round" · `divisions` = 6

#### `/CreateRailSupport_02/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.16 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRailSupport_02/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRailSupport_02/GroupWalls3` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `fuse2`

#### `/CreateRailSupport_02/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `GroupWalls3`
- parms [defaults: consensus(n=2149)]: `group` = z* · `dist` = 0 · `inset` = 0.015 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRailSupport_02/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -0.040195971250534056 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRailSupport_02/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 0.5 0.5 · `radscale` = 0.16 · `height` = 1 · `cols` = 48

#### `/CreateRailSupport_02/transform3` — `xform`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3618)]: `t` = 0.06453193724155426 0.6099529266357422 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRailSupport_02/TubeOut` — `null` [display, render]
- inputs: 0 ← `transform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRailSupport_02/boolean2` — `boolean::2.0`
- inputs: 0 ← `polyextrude5`; 1 ← `TubeOut`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateRailSupport_02/knife1` — `clip::2.0`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 0.017508719116449356 0 · `dir` = -6.123233995736766e-17 1 1.2246467991473532e-16

#### `/CreateRailSupport_02/transform4` — `xform`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateRailSupport_02/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.01269999984651804 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRailSupport_02/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.45719999074935913 0.01269999984651804 0.30480003356933594 · `t` = 0 0.00634999992325902 0 · `divrate` = 2 2 2

#### `/CreateRailSupport_02/merge2` — `merge`
- inputs: 0 ← `transform5`; 1 ← `box1`

#### `/CreateRailSupport_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRailSupport_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRailSupport_02/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateRailSupport_02/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SideSupportPost

#### `/CreateRailSupport_02/blast1` — `blast`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=1024)]: `group` = 290-337 · `negate` = "on"

#### `/CreateRailSupport_02/transform6` — `xform`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateRailSupport_02/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateRailSupport_02/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = TubeRadius · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`bbox("../TubeOut", D_XSIZE)` 0 0 0 · `string1` = ""

#### `/CreateRailSupport_02/CenterPoint` — `groupcreate`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRailSupport_02/merge1` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `CenterPoint`

#### `/CreateRailSupport_02/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateFreeway` (89 nodes, context Sop)

- sticky note `__stickynote1`: type = postitnote
matchesdef = 0

- sticky note `__stickynote2`: type = postitnote
matchesdef = 0

- sticky note `__stickynote3`: type = postitnote
matchesdef = 0

- sticky note `__stickynote4`: type = postitnote
matchesdef = 0

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`

#### `/CreateFreeway/InjestCurve` — `subnet`

#### `/CreateFreeway/MainCurveOut` — `null`
- inputs: 0 ← `InjestCurve`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/FreewayShape_01_Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `SideHeight` = ƒ`ch("../../FWY_SideHeight")` · `SideRailThickness` = ƒ`ch("../../FWY_SideRailThickness")`
- spare parms: `copyinput`, `cacheinput`, `SideHeight`, `SideRailThickness`

#### `/CreateFreeway/FreewayMasterIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FreewayMasterOut

#### `/CreateFreeway/FreewayMasterIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SideSupportsOut

#### `/CreateFreeway/merge1` — `merge`
- inputs: 0 ← `FreewayMasterIn`; 1 ← `FreewayMasterIn1`

#### `/CreateFreeway/FreewayMasterIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UnderSupportsOut

#### `/CreateFreeway/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `FreewayMasterIn2`

#### `/CreateFreeway/color1` — `color`
- inputs: 0 ← `merge2`
- parms: `group` = "@name=FreewaySupportRail @name=SideSupportPost" · `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = "@name=RoadConcrete @name=RoadSides" · `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = @name=RoadMain · `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/MedianIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MedianOut

#### `/CreateFreeway/color4` — `color`
- inputs: 0 ← `MedianIn`
- parms: `group` = "@name=FreewaySupportRail @name=SideSupportPost" · `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/merge3` — `merge`
- inputs: 0 ← `color3`; 1 ← `color4`

#### `/CreateFreeway/switch1` — `switch`
- inputs: 0 ← `color3`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../FWY_AddMedian")`

#### `/CreateFreeway/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LaneLinesOut

#### `/CreateFreeway/merge4` — `merge`
- inputs: 0 ← `switch1`; 1 ← `object_merge1`

#### `/CreateFreeway/switch_AddLanes` — `switch`
- inputs: 0 ← `switch1`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../FWY_AddLanes")`
- spare parms: `input`, `FWY_AddLanes`

#### `/CreateFreeway/knife1` — `clip::2.0`
- inputs: 0 ← `switch_AddLanes`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/CreateFreeway/null1` — `null`
- inputs: 0 ← `knife1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/material1` — `material`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = "@name=RoadBottom @name=RoadSides" · `shop_materialpath1` = ../mats/Road_Concrete · `group2` = @name=RoadTop · `shop_materialpath2` = ../mats/Road_Asphalt

#### `/CreateFreeway/UE_MAT_Concrete` — `attribcreate::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1005)]: `group` = "@name=RoadConcrete @name=RoadMainEnds @name=SideSupportPost @name=SupportBeam @name=SupportColumn @name=Median" · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../ConcreteMat")`

#### `/CreateFreeway/UE_MAT_Ibeams` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Concrete`
- parms [defaults: consensus(n=1005)]: `group` = " @name=Ibeams" · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../IBeams_UEMat")`

#### `/CreateFreeway/UE_MAT_Rails` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Ibeams`
- parms [defaults: consensus(n=1005)]: `group` = @name=FreewaySupportRail · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../Rails_UEMat")`

#### `/CreateFreeway/UE_MAT_RoadSides` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Rails`
- parms [defaults: consensus(n=1005)]: `group` = @name=RoadSides · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../RoadSidesMat")`

#### `/CreateFreeway/UE_MAT_RoadMain` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_RoadSides`
- parms [defaults: consensus(n=1005)]: `group` = @name=RoadMain · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../RoadMainMat")`

#### `/CreateFreeway/UE_MAT_Median` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_RoadMain`
- parms [defaults: consensus(n=1005)]: `group` = @unreal_output_name=Median · `name1` = unreal_material · `type1` = "index" · `string1` = `chs("../../UE_MAT_Median")`

#### `/CreateFreeway/switch3` — `switch`
- inputs: 0 ← `UE_MAT_RoadMain`; 1 ← `UE_MAT_Median`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../FWY_AddMedian")`

#### `/CreateFreeway/UE_MAT_Lanes` — `attribcreate::2.0`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=1005)]: `group` = @name=LaneStripes · `name1` = unreal_material · `type1` = "index" · `string1` = `chs("../../UE_MAT_Lanes")`

#### `/CreateFreeway/switch6` — `switch`
- inputs: 0 ← `switch3`; 1 ← `UE_MAT_Lanes`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../switch_AddLanes/input")`

#### `/CreateFreeway/switch2` — `switch`
- inputs: 0 ← `material1`; 1 ← `switch6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MaterialStyle")`

#### `/CreateFreeway/clean1` — `clean`
- inputs: 0 ← `switch2`
- parms: `delete_small` = "off" · `prim_count` = 4

#### `/CreateFreeway/pack1` — `pack`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = "" · `transfer_groups` = ""

#### `/CreateFreeway/switch5` — `switch`
- inputs: 0 ← `clean1`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../Pack")`

#### `/CreateFreeway/output0` — `output`
- inputs: 0 ← `switch5`
- parms: `outputidx` = 0

#### `/CreateFreeway/InjetCurve` — `subnet`

#### `/CreateFreeway/CreateFreewayProfile_01` — `subnet`

#### `/CreateFreeway/sweep1` — `sweep::2.0`
- inputs: 0 ← `InjetCurve`; 1 ← `CreateFreewayProfile_01`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/CreateFreeway/OUT_NURBS_ROAD` — `null`
- inputs: 0 ← `sweep1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CleanUp_01` — `subnet`
- inputs: 0 ← `OUT_NURBS_ROAD`

#### `/CreateFreeway/FreewayMasterOut` — `null`
- inputs: 0 ← `CleanUp_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_NURBS_ROAD

#### `/CreateFreeway/delete1` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = Road · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/carve1` — `carve`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.04 · `secondu` = "on" · `domainu2` = 0.96 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/RoadEdgeCurvesOut` — `null`
- inputs: 0 ← `carve1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_NURBS_ROAD

#### `/CreateFreeway/delete4` — `delete`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=3347)]: `group` = SideOutside* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/carve2` — `carve`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.2 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/EdgeCurvesOut_02` — `null`
- inputs: 0 ← `carve2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_NURBS_ROAD

#### `/CreateFreeway/delete2` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = Road · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/carve4` — `carve`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/RoadCenterLineOut` — `null`
- inputs: 0 ← `carve4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_NURBS_ROAD

#### `/CreateFreeway/delete3` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = SideTop* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/carve5` — `carve`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/SideSupportCenterlinesOut` — `null`
- inputs: 0 ← `carve5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_NURBS_ROAD

#### `/CreateFreeway/delete5` — `delete`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3347)]: `group` = Underside · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/carve6` — `carve`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/subnet1` — `subnet`
- inputs: 0 ← `OUT_NURBS_ROAD`

#### `/CreateFreeway/UnderSideOut` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateSideSupports` — `subnet`

#### `/CreateFreeway/SideSupportsOut` — `null`
- inputs: 0 ← `CreateSideSupports`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/FreewayUndersideCurve` — `null`
- inputs: 0 ← `CreateFreewayProfile_01` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateUnderSupports` — `subnet`

#### `/CreateFreeway/UnderSupportsOut` — `null`
- inputs: 0 ← `CreateUnderSupports`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/UndersideOut` — `null`
- inputs: 0 ← `subnet1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/subnet2` — `subnet`
- inputs: 0 ← `OUT_NURBS_ROAD`

#### `/CreateFreeway/TopsideOut` — `null`
- inputs: 0 ← `subnet2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateMedian` — `subnet`

#### `/CreateFreeway/MedianOut` — `null`
- inputs: 0 ← `CreateMedian`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/mats` — `matnet`

#### `/CreateFreeway/CreateLanes` — `subnet`

#### `/CreateFreeway/LaneLinesOut` — `null`
- inputs: 0 ← `CreateLanes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/MedianCenterLineOut` — `null`
- inputs: 0 ← `CreateMedian` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/MedianIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MedianCenterLineOut

#### `/CreateFreeway/MedianCenterLine` — `groupcreate`
- inputs: 0 ← `MedianIn1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/color5` — `color` [display, render]
- inputs: 0 ← `MedianCenterLine`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/MedianIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoadEdgeCurvesOut

#### `/CreateFreeway/RoadEdge` — `groupcreate`
- inputs: 0 ← `MedianIn2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/color6` — `color`
- inputs: 0 ← `RoadEdge`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/MedianIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../LaneLinesOut1

#### `/CreateFreeway/color7` — `color`
- inputs: 0 ← `MedianIn3`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/merge6` — `merge`
- inputs: 0 ← `color5`; 1 ← `color6`; 2 ← `color7`

#### `/CreateFreeway/ends1` — `ends`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=70)]: `closeu` = "unrollshared"

#### `/CreateFreeway/resample1` — `resample`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../length")` · `dosegs` = "off" · `segs` = 1

#### `/CreateFreeway/output1` — `output`
- inputs: 0 ← `resample1`
- parms: `outputidx` = 1

#### `/CreateFreeway/LaneLinesOut1` — `null`
- inputs: 0 ← `CreateLanes` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateFreeway/InjestCurve` (5 nodes, context Sop)


#### `/CreateFreeway/InjestCurve/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../MasterCurveIn

#### `/CreateFreeway/InjestCurve/resample3` — `resample`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 400

#### `/CreateFreeway/InjestCurve/attribdelete3` — `attribdelete`
- inputs: 0 ← `resample3`
- parms: `ptdel` = "N curveu"

#### `/CreateFreeway/InjestCurve/attribdelete4` — `attribdelete` [display, render]
- inputs: 0 ← `attribdelete3`
- parms: `primdel` = Cd

#### `/CreateFreeway/InjestCurve/output0` — `output`
- inputs: 0 ← `attribdelete4`
- parms: `outputidx` = 0

### Network `/CreateFreeway/InjetCurve` (2 nodes, context Sop)


#### `/CreateFreeway/InjetCurve/MainCurveIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../MainCurveOut

#### `/CreateFreeway/InjetCurve/output0` — `output` [display, render]
- inputs: 0 ← `MainCurveIn1`
- parms: `outputidx` = 0

### Network `/CreateFreeway/CreateFreewayProfile_01` (55 nodes, context Sop)


#### `/CreateFreeway/CreateFreewayProfile_01/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../../FreewayShape_01_Control/SideHeight")` 0

#### `/CreateFreeway/CreateFreewayProfile_01/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 ƒ`ch("../add1/pt1y")` 0 · `pt1` = ƒ`ch("../../FreewayShape_01_Control/SideRailThickness")` ƒ`ch("pt0y")` 0

#### `/CreateFreeway/CreateFreewayProfile_01/convert5` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateFreeway/CreateFreewayProfile_01/color4` — `color`
- inputs: 0 ← `convert5`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateFreewayProfile_01/SideOutside1` — `groupcreate`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateFreewayProfile_01/convert6` — `convert`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateFreeway/CreateFreewayProfile_01/color5` — `color`
- inputs: 0 ← `convert6`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateFreewayProfile_01/SideTop1` — `groupcreate`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateFreewayProfile_01/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt1x")` ƒ`ch("../add2/pt1y")` 0 · `pt1` = ƒ`ch("pt0x")` ƒ`ch("../add2/pt1y") * ch("../../../FWY_InteriorWallHeight")` 0

#### `/CreateFreeway/CreateFreewayProfile_01/convert7` — `convert`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateFreeway/CreateFreewayProfile_01/color6` — `color`
- inputs: 0 ← `convert7`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateFreewayProfile_01/SideInside1` — `groupcreate`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateFreewayProfile_01/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt1x")` ƒ`ch("../add2/pt1y") * ch("../../../FWY_InteriorWallHeight")` 0 · `pt1` = ƒ`ch("../../../FWY_FreewayWdth") - (ch("../add3/pt1x")*2)` ƒ`ch("pt0y")` 0

#### `/CreateFreeway/CreateFreewayProfile_01/resample1` — `resample`
- inputs: 0 ← `add5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/CreateFreeway/CreateFreewayProfile_01/transform5` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 ƒ`-ch("../../../FWY_MainRoadArcHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` 0 · `invertxform` = "on"

#### `/CreateFreeway/CreateFreewayProfile_01/convert4` — `convert`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 4 · `orderu` = 4

#### `/CreateFreeway/CreateFreewayProfile_01/resample4` — `resample`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 20

#### `/CreateFreeway/CreateFreewayProfile_01/convert12` — `convert`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateFreeway/CreateFreewayProfile_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `convert12`
- parms: `ptdel` = Pw

#### `/CreateFreeway/CreateFreewayProfile_01/carve1` — `carve`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = ƒ`ch("../../../RoadSides")` · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateFreewayProfile_01/color12` — `color`
- inputs: 0 ← `carve1`
- parms: `class` = 1 · `color` = 1 0 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateFreewayProfile_01/RoadEdge1` — `groupcreate`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateFreewayProfile_01/carve3` — `carve`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`ch("../carve1/domainu2")` · `secondu` = "on" · `domainu2` = ƒ`1 -ch("../carve1/domainu2")` · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateFreewayProfile_01/color7` — `color`
- inputs: 0 ← `carve3`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateFreewayProfile_01/Road` — `groupcreate`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateFreewayProfile_01/carve2` — `carve`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`ch("../carve3/domainu2")` · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateFreewayProfile_01/color13` — `color`
- inputs: 0 ← `carve2`
- parms: `class` = 1 · `color` = 1 0 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateFreewayProfile_01/RoadEdge2` — `groupcreate`
- inputs: 0 ← `color13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateFreewayProfile_01/merge2` — `merge`
- inputs: 0 ← `RoadEdge1`; 1 ← `Road`; 2 ← `RoadEdge2`

#### `/CreateFreeway/CreateFreewayProfile_01/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt1x")` ƒ`ch("../add5/pt1y")` 0 · `pt1` = ƒ`ch("pt0x")` ƒ`ch("../add3/pt0y")` 0

#### `/CreateFreeway/CreateFreewayProfile_01/convert8` — `convert`
- inputs: 0 ← `add6`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateFreeway/CreateFreewayProfile_01/color8` — `color`
- inputs: 0 ← `convert8`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateFreewayProfile_01/SideInside2` — `groupcreate`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateFreewayProfile_01/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt1x")` ƒ`ch("../add6/pt1y")` 0 · `pt1` = ƒ`ch("pt0x") + ch("../add2/pt1x")` ƒ`ch("pt0y")` 0

#### `/CreateFreeway/CreateFreewayProfile_01/convert9` — `convert`
- inputs: 0 ← `add7`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateFreeway/CreateFreewayProfile_01/color9` — `color`
- inputs: 0 ← `convert9`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateFreewayProfile_01/SideTop2` — `groupcreate`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateFreewayProfile_01/add8` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add7/pt1x")` ƒ`ch("../add7/pt1y")` ƒ`ch("../add7/pt1z")` · `pt1` = ƒ`ch("../add7/pt1x")` 0 ƒ`ch("../add7/pt1z")`

#### `/CreateFreeway/CreateFreewayProfile_01/convert10` — `convert`
- inputs: 0 ← `add8`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateFreeway/CreateFreewayProfile_01/color10` — `color`
- inputs: 0 ← `convert10`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateFreewayProfile_01/SideOutside2` — `groupcreate`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateFreewayProfile_01/add9` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add8/pt1x")` ƒ`ch("../add8/pt1y")` ƒ`ch("../add8/pt1z")` · `pt1` = ƒ`ch("../add8/pt1x") - (ch("../add8/pt1x")*ch("../../../FWY_UndersideInset"))` ƒ`-ch("../../../FWY_UndersideHeightOffset")` 0 · `pt2` = ƒ`(ch("../add8/pt1x")*ch("../../../FWY_UndersideInset"))` ƒ`ch("pt1y")` 0 · `pt3` = 0 0 0

#### `/CreateFreeway/CreateFreewayProfile_01/convert11` — `convert`
- inputs: 0 ← `add9`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateFreeway/CreateFreewayProfile_01/Underside` — `groupcreate`
- inputs: 0 ← `convert11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateFreewayProfile_01/delete1` — `delete`
- inputs: 0 ← `convert11`
- parms [defaults: consensus(n=3347)]: `group` = "1 2" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateFreewayProfile_01/UndersideForSupports` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateFreewayProfile_01/merge3` — `merge`
- inputs: 0 ← `Underside`; 1 ← `UndersideForSupports`

#### `/CreateFreeway/CreateFreewayProfile_01/color11` — `color`
- inputs: 0 ← `merge3`
- parms: `class` = 1 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateFreewayProfile_01/merge1` — `merge`
- inputs: 0 ← `SideOutside1`; 1 ← `SideTop1`; 2 ← `SideInside1`; 3 ← `merge2`; 4 ← `SideInside2`; 5 ← `SideTop2`; 6 ← `SideOutside2`; 7 ← `color11`

#### `/CreateFreeway/CreateFreewayProfile_01/transform4` — `xform` [display, render]
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFreeway/CreateFreewayProfile_01/delete3` — `delete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3347)]: `group` = UndersideForSupports · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateFreewayProfile_01/output0` — `output`
- inputs: 0 ← `delete3`
- parms: `outputidx` = 0

#### `/CreateFreeway/CreateFreewayProfile_01/delete2` — `delete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3347)]: `group` = UndersideForSupports · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateFreewayProfile_01/output1` — `output`
- inputs: 0 ← `delete2`
- parms: `outputidx` = 1

#### `/CreateFreeway/CreateFreewayProfile_01/transform1` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../FWY_FreewayWdth")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

### Network `/CreateFreeway/CleanUp_01` (32 nodes, context Sop)

- dots: __dot1 ← attribdelete1 0 1

#### `/CreateFreeway/CleanUp_01/convert1` — `convert`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateFreeway/CleanUp_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `convert1`
- parms: `ptdel` = right · `primdel` = Cd

#### `/CreateFreeway/CleanUp_01/delete1` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = Road · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CleanUp_01/RoadMain` — `attribcreate::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateFreeway/CleanUp_01/delete2` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = RoadEdge* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CleanUp_01/RoadSides` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateFreeway/CleanUp_01/edgeBev1` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateFreeway/CleanUp_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `edgeBev1`
- parms [defaults: consensus(n=385)]: `group` = edgeBev1 · `grouptype` = "guess" · `offset` = 0.05 · `filletshape` = "round" · `divisions` = 1

#### `/CreateFreeway/CleanUp_01/RoadConcrete` — `attribcreate::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateFreeway/CleanUp_01/merge1` — `merge`
- inputs: 0 ← `RoadMain`; 1 ← `RoadSides`; 2 ← `RoadConcrete`

#### `/CreateFreeway/CleanUp_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFreeway/CleanUp_01/fuse2` — `fuse::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateFreeway/CleanUp_01/polyfill1` — `polyfill`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/CreateFreeway/CleanUp_01/delete7` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CleanUp_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateFreeway/CleanUp_01/RoadMainEnds` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateFreeway/CleanUp_01/merge3` — `merge`
- inputs: 0 ← `groupdelete1`; 1 ← `RoadMainEnds`

#### `/CreateFreeway/CleanUp_01/fuse3` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateFreeway/CleanUp_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateFreeway/CleanUp_01/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 3

#### `/CreateFreeway/CleanUp_01/groupdelete2` — `groupdelete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFreeway/CleanUp_01/normal1` — `normal`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateFreeway/CleanUp_01/IN1` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CleanUp_01/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CleanUp_01/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateFreeway/CleanUp_01/output0` — `output`
- inputs: 0 ← `switch_UE_Attributes`
- parms: `outputidx` = 0

#### `/CreateFreeway/CleanUp_01/delete3` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = SideInside* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CleanUp_01/delete4` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = SideOutside* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CleanUp_01/delete5` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = SideTop* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CleanUp_01/delete6` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = Underside · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CleanUp_01/merge2` — `merge`
- inputs: 0 ← `delete3`; 1 ← `delete4`; 2 ← `delete5`; 3 ← `delete6`

#### `/CreateFreeway/CleanUp_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

### Network `/CreateFreeway/subnet1` (3 nodes, context Sop)


#### `/CreateFreeway/subnet1/delete6` — `delete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Underside · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/subnet1/carve7` — `carve` [display, render]
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.35 · `secondu` = "on" · `domainu2` = 0.65 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/subnet1/output0` — `output`
- inputs: 0 ← `carve7`
- parms: `outputidx` = 0

### Network `/CreateFreeway/CreateSideSupports` (38 nodes, context Sop)

- dots: __dot1 ← orientalongcurve2 0 1; __dot2 ← orientalongcurve1 0 1

#### `/CreateFreeway/CreateSideSupports/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SideSupportCenterlinesOut

#### `/CreateFreeway/CreateSideSupports/delete6` — `delete`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateSideSupports/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `delete6`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateSideSupports/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../RailSupportOut_02

#### `/CreateFreeway/CreateSideSupports/transform6` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 180 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFreeway/CreateSideSupports/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = FreewaySupportRail

#### `/CreateFreeway/CreateSideSupports/IN1` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateSideSupports/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateSideSupports/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateFreeway/CreateSideSupports/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch_UE_Attributes`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateFreeway/CreateSideSupports/delete7` — `delete`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateSideSupports/convert1` — `convert`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateFreeway/CreateSideSupports/attribwrangle7` — `attribwrangle`
- inputs: 0 ← `convert1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateSideSupports/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../RailSupportOut_02

#### `/CreateFreeway/CreateSideSupports/transform7` — `xform`
- inputs: 0 ← `object_merge10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 180 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFreeway/CreateSideSupports/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = FreewaySupportRail

#### `/CreateFreeway/CreateSideSupports/IN2` — `null`
- inputs: 0 ← `attribcreate2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateSideSupports/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `IN2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateSideSupports/switch_UE_Attributes1` — `switch`
- inputs: 0 ← `IN2`; 1 ← `attribwrangle8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateFreeway/CreateSideSupports/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `switch_UE_Attributes1`; 1 ← `(__dot2)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateFreeway/CreateSideSupports/merge1` — `merge`
- inputs: 0 ← `copytopoints1`; 1 ← `copytopoints2`

#### `/CreateFreeway/CreateSideSupports/delete8` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = CenterPoint · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateSideSupports/add1` — `add`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/CreateFreeway/CreateSideSupports/delete9` — `delete`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=3347)]: `group` = CenterPoint · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateSideSupports/add2` — `add`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/CreateFreeway/CreateSideSupports/sweep2` — `sweep::2.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "tube" · `cols` = 24 · `radius` = ƒ`point("../add1",0, "TubeRadius", 0)* 0.5` · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/CreateFreeway/CreateSideSupports/sweep3` — `sweep::2.0`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "tube" · `cols` = ƒ`ch("../sweep2/cols")` · `radius` = ƒ`ch("../sweep2/radius")` · `endcaptype` = ƒ`ch("../sweep2/endcaptype")` · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/CreateFreeway/CreateSideSupports/normal1` — `normal`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateFreeway/CreateSideSupports/delete10` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = CenterPoint · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateSideSupports/normal2` — `normal`
- inputs: 0 ← `sweep3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateFreeway/CreateSideSupports/merge2` — `merge`
- inputs: 0 ← `normal1`; 1 ← `delete10`; 2 ← `normal2`

#### `/CreateFreeway/CreateSideSupports/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = "TubeRadius right"

#### `/CreateFreeway/CreateSideSupports/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = CenterPoint

#### `/CreateFreeway/CreateSideSupports/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

#### `/CreateFreeway/CreateSideSupports/orientalongcurve1` — `orientalongcurve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/CreateFreeway/CreateSideSupports/resample1` — `resample`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.1 · `dosegs` = "off" · `segs` = 10

#### `/CreateFreeway/CreateSideSupports/convert2` — `convert`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateFreeway/CreateSideSupports/orientalongcurve2` — `orientalongcurve`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

### Network `/CreateFreeway/CreateUnderSupports` (75 nodes, context Sop)

- dots: __dot1 ← copytopoints1 0 1; __dot2 ← attribdelete4 0 1; __dot3 ← object_merge9 0 1; __dot4 ← attribdelete2 0 1

#### `/CreateFreeway/CreateUnderSupports/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../FreewayUndersideCurve

#### `/CreateFreeway/CreateUnderSupports/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 6 · `closedall` = "on" · `usept0` = "on" · `pt1` = ƒ`ch("../Control/TotalLength")` 0 0 · `pt2` = ƒ`ch("pt1x")` ƒ`-ch("../Control/TotalHeight")` 0 · `pt3` = ƒ`ch("pt1x") - ch("../Control/LowerChamferLength")` ƒ`ch("pt2y")-ch("../Control/LowerChamferDepth")` 0 · `pt4` = ƒ`ch("../Control/LowerChamferLength")` ƒ`ch("pt3y")` 0 · `pt5` = 0 ƒ`-ch("../Control/LowerChamferDepth")` 0

#### `/CreateFreeway/CreateUnderSupports/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 6 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateFreeway/CreateUnderSupports/polybevel_Chamfer` — `polybevel::3.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "guess" · `offset` = 0.06 · `filletshape` = "round" · `divisions` = 1

#### `/CreateFreeway/CreateUnderSupports/polybevel_Bevel` — `polybevel::3.0`
- inputs: 0 ← `polybevel_Chamfer`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "guess" · `offset` = 0.006 · `filletshape` = "round" · `divisions` = 2

#### `/CreateFreeway/CreateUnderSupports/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel_Bevel`
- parms [defaults: consensus(n=702)]: `spacing` = 0.01

#### `/CreateFreeway/CreateUnderSupports/SupportBeam` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateFreeway/CreateUnderSupports/normal1` — `normal`
- inputs: 0 ← `SupportBeam`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateFreeway/CreateUnderSupports/transform3` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = -90 0 90 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateFreeway/CreateUnderSupports/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 90 90 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFreeway/CreateUnderSupports/transform9` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFreeway/CreateUnderSupports/Underside` — `groupcreate`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateFreeway/CreateUnderSupports/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = ƒ`bbox("../UndersideOut", D_XSIZE)` ƒ`bbox("../UndersideOut", D_ZSIZE)` · `t` = ƒ`centroid("../UndersideOut", D_X)` ƒ`centroid("../UndersideOut", D_Y)` ƒ`centroid("../UndersideOut", D_Z)` · `r` = 0 0 0 · `rows` = 2 · `cols` = ƒ`ch("../../../NumberOfColums")+1`

#### `/CreateFreeway/CreateUnderSupports/UndersideColums` — `groupcreate`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateFreeway/CreateUnderSupports/merge3` — `merge`
- inputs: 0 ← `Underside`; 1 ← `UndersideColums`

#### `/CreateFreeway/CreateUnderSupports/IN2` — `null`
- inputs: 0 ← `merge3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateUnderSupports/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `IN2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateUnderSupports/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN2`; 1 ← `attribwrangle5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateFreeway/CreateUnderSupports/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../UndersideOut

#### `/CreateFreeway/CreateUnderSupports/carve2` — `carve`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateUnderSupports/carve1` — `carve`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.02 · `secondu` = "on" · `domainu2` = 0.98 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateUnderSupports/convert1` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/CreateFreeway/CreateUnderSupports/resample1` — `resample`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../FWY_ColumnSpacing")` · `dosegs` = "off" · `segs` = 10

#### `/CreateFreeway/CreateUnderSupports/CopyGroup` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = 2 · `selecttotal1` = 4

#### `/CreateFreeway/CreateUnderSupports/polyframe1` — `polyframe`
- inputs: 0 ← `CopyGroup`

#### `/CreateFreeway/CreateUnderSupports/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `polyframe1`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateUnderSupports/transform10` — `xform`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-ch("../MetalExtrusionMaker1/height")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFreeway/CreateUnderSupports/orientalongcurve1` — `orientalongcurve`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/CreateFreeway/CreateUnderSupports/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch_UE_Attributes`; 1 ← `orientalongcurve1`
- parms [defaults: consensus(n=335)]: `targetgroup` = CopyGroup · `idattrib` = name

#### `/CreateFreeway/CreateUnderSupports/delete1` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = " UndersideColums" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateUnderSupports/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateFreeway/CreateUnderSupports/IN1` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateUnderSupports/transform5` — `xform`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateFreeway/CreateUnderSupports/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateFreeway/CreateUnderSupports/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateUnderSupports/bound1` — `bound`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=101)]: `minpad` = 10 0 10 · `maxpad` = 10 0 10

#### `/CreateFreeway/CreateUnderSupports/RayPlane` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateFreeway/CreateUnderSupports/delete2` — `delete`
- inputs: 0 ← `RayPlane`
- parms [defaults: consensus(n=3347)]: `group` = RayPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateUnderSupports/transform6` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$CEY` 0

#### `/CreateFreeway/CreateUnderSupports/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 -10 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFreeway/CreateUnderSupports/ray1` — `ray`
- inputs: 0 ← `attribwrangle2`; 1 ← `transform7`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/CreateFreeway/CreateUnderSupports/merge1` — `merge`
- inputs: 0 ← `attribwrangle2`; 1 ← `ray1`

#### `/CreateFreeway/CreateUnderSupports/add2` — `add`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/CreateFreeway/CreateUnderSupports/sweep1` — `sweep::2.0` [display, render]
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "tube" · `cols` = 24 · `radius` = ƒ`ch("../polyextrude1/dist") * 0.4` · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/CreateFreeway/CreateUnderSupports/SupportColumn` — `attribcreate::2.0`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateFreeway/CreateUnderSupports/normal2` — `normal`
- inputs: 0 ← `SupportColumn`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "on"

#### `/CreateFreeway/CreateUnderSupports/IN3` — `null`
- inputs: 0 ← `normal2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateUnderSupports/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `IN3`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateUnderSupports/switch_UE_Attributes1` — `switch`
- inputs: 0 ← `IN3`; 1 ← `attribwrangle6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateFreeway/CreateUnderSupports/foreach_end1` — `block_end`
- inputs: 0 ← `switch_UE_Attributes1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateFreeway/CreateUnderSupports/attribdelete3` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `ptdel` = "right tangentu" · `primdel` = Cd

#### `/CreateFreeway/CreateUnderSupports/merge2` — `merge`
- inputs: 0 ← `(__dot2)`; 1 ← `attribdelete3`; 2 ← `(__dot4)`

#### `/CreateFreeway/CreateUnderSupports/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = right

#### `/CreateFreeway/CreateUnderSupports/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFreeway/CreateUnderSupports/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

#### `/CreateFreeway/CreateUnderSupports/transform1` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateFreeway/CreateUnderSupports/SupportCurveIn` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateUnderSupports/Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `TotalLength` = ƒ`bbox("../SupportCurveIn", D_XSIZE) + ch("../../../FWY_OverhangAmount")` · `TotalHeight` = ƒ`ch("../../../FWY_TotalHeight")` · `LowerChamferLength` = ƒ`ch("../../../FWY_LowerChamferLength")` · `LowerChamferDepth` = ƒ`ch("../../../FWY_LowerChamferDepth")`
- spare parms: `copyinput`, `cacheinput`, `TotalLength`, `TotalHeight`, `LowerChamferLength`, `LowerChamferDepth`

#### `/CreateFreeway/CreateUnderSupports/carve3` — `carve`
- inputs: 0 ← `(__dot3)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.05 · `secondu` = "on" · `domainu2` = 0.95 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../../../NumberOfIbeams")` · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateUnderSupports/convert2` — `convert`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateFreeway/CreateUnderSupports/orientalongcurve2` — `orientalongcurve`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/CreateFreeway/CreateUnderSupports/foreach_begin2` — `block_begin`
- inputs: 0 ← `orientalongcurve2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateFreeway/CreateUnderSupports/MetalExtrusionMaker1` — `AB::MetalExtrusionMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `width` = ƒ`ch("../../../IbeamsWidth")` · `height` = ƒ`ch("../../../IbeamsHeight")` · `thick` = ƒ`ch("../../../IbeamsThick")` · `flange_thick` = ƒ`ch("thick")` · `web_thick` = ƒ`ch("thick")`

#### `/CreateFreeway/CreateUnderSupports/sweep2` — `sweep::2.0`
- inputs: 0 ← `foreach_begin2`; 1 ← `MetalExtrusionMaker1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/CreateFreeway/CreateUnderSupports/Ibeams` — `attribcreate::2.0`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateFreeway/CreateUnderSupports/normal3` — `normal`
- inputs: 0 ← `Ibeams`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateFreeway/CreateUnderSupports/IN4` — `null`
- inputs: 0 ← `normal3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateUnderSupports/attribwrangle7` — `attribwrangle`
- inputs: 0 ← `IN4`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateUnderSupports/switch_UE_Attributes2` — `switch`
- inputs: 0 ← `IN4`; 1 ← `attribwrangle7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateFreeway/CreateUnderSupports/foreach_end2` — `block_end`
- inputs: 0 ← `switch_UE_Attributes2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateFreeway/CreateUnderSupports/delete3` — `delete`
- inputs: 0 ← `Underside`
- parms [defaults: consensus(n=3347)]: `group` = Underside · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateUnderSupports/UndersideOut` — `null`
- inputs: 0 ← `delete3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateUnderSupports/attribdelete2` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `ptdel` = right · `primdel` = Cd

#### `/CreateFreeway/CreateUnderSupports/delete4` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = " UndersideColums" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateUnderSupports/attribdelete4` — `attribdelete`
- inputs: 0 ← `delete4`
- parms: `ptdel` = "right tangentu" · `primdel` = Cd

### Network `/CreateFreeway/subnet2` (2 nodes, context Sop)


#### `/CreateFreeway/subnet2/delete6` — `delete` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3347)]: `group` = Road · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/subnet2/output0` — `output`
- inputs: 0 ← `delete6`
- parms: `outputidx` = 0

### Network `/CreateFreeway/CreateMedian` (18 nodes, context Sop)


#### `/CreateFreeway/CreateMedian/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TopsideOut

#### `/CreateFreeway/CreateMedian/carve7` — `carve` [display, render]
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.46 · `secondu` = "on" · `domainu2` = 0.54 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateMedian/convert1` — `convert`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateFreeway/CreateMedian/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateFreeway/CreateMedian/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateFreeway/CreateMedian/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.2 · `filletshape` = "round" · `divisions` = 12

#### `/CreateFreeway/CreateMedian/Median` — `attribcreate::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateFreeway/CreateMedian/normal2` — `normal`
- inputs: 0 ← `Median`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "on"

#### `/CreateFreeway/CreateMedian/IN3` — `null`
- inputs: 0 ← `normal2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateMedian/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `IN3`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateMedian/switch_UE_Attributes1` — `switch`
- inputs: 0 ← `IN3`; 1 ← `attribwrangle6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateFreeway/CreateMedian/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch_UE_Attributes1`
- parms: `ptdel` = right · `primdel` = Cd

#### `/CreateFreeway/CreateMedian/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFreeway/CreateMedian/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

#### `/CreateFreeway/CreateMedian/carve1` — `carve`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateMedian/MedianCtrLine` — `attribcreate::2.0`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateFreeway/CreateMedian/output1` — `output`
- inputs: 0 ← `MedianCtrLine`
- parms: `outputidx` = 1

#### `/CreateFreeway/CreateMedian/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.6771025657653809 3.4089341163635254 1.71 · `t` = 0.8385512828826904 1.2044670581817627 157.38272857666016 · `divrate` = 2 2 2

### Network `/CreateFreeway/mats` (2 nodes, context Vop)


#### `/CreateFreeway/mats/Road_Concrete` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateFreeway/mats/Road_Asphalt` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateFreeway/CreateLanes` (67 nodes, context Sop)


#### `/CreateFreeway/CreateLanes/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TopsideOut

#### `/CreateFreeway/CreateLanes/attribdelete3` — `attribdelete`
- inputs: 0 ← `object_merge1`
- parms: `primdel` = Cd

#### `/CreateFreeway/CreateLanes/carve8` — `carve`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 1 · `secondu` = "on" · `domainu2` = 0.56 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateLanes/carve1` — `carve`
- inputs: 0 ← `carve8`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.04 · `secondu` = "on" · `domainu2` = 0.96 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 4 · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateLanes/delete6` — `delete` [display, render]
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = "1 2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateLanes/carve9` — `carve`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.447 · `secondu` = "on" · `domainu2` = 0 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateLanes/carve2` — `carve`
- inputs: 0 ← `carve9`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.04 · `secondu` = "on" · `domainu2` = 0.96 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 4 · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateLanes/delete7` — `delete`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3347)]: `group` = "1 2" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateLanes/merge3` — `merge`
- inputs: 0 ← `delete6`; 1 ← `delete7`

#### `/CreateFreeway/CreateLanes/foreach_begin4` — `block_begin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/CreateFreeway/CreateLanes/resample2` — `resample`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.5 · `dosegs` = "off" · `segs` = 10

#### `/CreateFreeway/CreateLanes/sweep2` — `sweep::2.0`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "ribbon" · `cols` = 1 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/CreateFreeway/CreateLanes/foreach_end4` — `block_end`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/CreateFreeway/CreateLanes/connectivity2` — `connectivity`
- inputs: 0 ← `foreach_end4`

#### `/CreateFreeway/CreateLanes/foreach_begin5` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/CreateFreeway/CreateLanes/LaneStripesEdges` — `attribcreate::2.0`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateFreeway/CreateLanes/IN2` — `null`
- inputs: 0 ← `LaneStripesEdges`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateLanes/attribwrangle7` — `attribwrangle`
- inputs: 0 ← `IN2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateLanes/switch_UE_Attributes2` — `switch`
- inputs: 0 ← `IN2`; 1 ← `attribwrangle7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateFreeway/CreateLanes/attribdelete4` — `attribdelete`
- inputs: 0 ← `switch_UE_Attributes2`
- parms: `ptdel` = right · `primdel` = Cd

#### `/CreateFreeway/CreateLanes/foreach_end5` — `block_end`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity2/attribname")` · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/CreateFreeway/CreateLanes/delete4` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = "1 2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateLanes/color4` — `color`
- inputs: 0 ← `delete4`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateLanes/delete5` — `delete`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3347)]: `group` = "1 2" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateLanes/color2` — `color`
- inputs: 0 ← `delete5`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateLanes/merge2` — `merge`
- inputs: 0 ← `color4`; 1 ← `color2`

#### `/CreateFreeway/CreateLanes/foreach_begin1` — `block_begin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateFreeway/CreateLanes/resample1` — `resample`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.5 · `dosegs` = "off" · `segs` = 10

#### `/CreateFreeway/CreateLanes/sweep1` — `sweep::2.0`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "ribbon" · `cols` = 1 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/CreateFreeway/CreateLanes/grouprange1` — `grouprange`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = 5 · `selecttotal1` = 15

#### `/CreateFreeway/CreateLanes/delete1` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateLanes/foreach_end1` — `block_end`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateFreeway/CreateLanes/connectivity1` — `connectivity`
- inputs: 0 ← `foreach_end1`

#### `/CreateFreeway/CreateLanes/foreach_begin3` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateFreeway/CreateLanes/LaneStripes` — `attribcreate::2.0`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateFreeway/CreateLanes/IN1` — `null`
- inputs: 0 ← `LaneStripes`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateFreeway/CreateLanes/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateLanes/switch_UE_Attributes1` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateFreeway/CreateLanes/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch_UE_Attributes1`
- parms: `ptdel` = right · `primdel` = Cd

#### `/CreateFreeway/CreateLanes/foreach_end3` — `block_end`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity1/attribname")` · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/CreateFreeway/CreateLanes/merge4` — `merge`
- inputs: 0 ← `foreach_end5`; 1 ← `foreach_end3`

#### `/CreateFreeway/CreateLanes/transform1` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFreeway/CreateLanes/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `transform1`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateFreeway/CreateLanes/ray1` — `ray`
- inputs: 0 ← `attribwrangle1`; 1 ← `attribdelete3`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/CreateFreeway/CreateLanes/transform2` — `xform`
- inputs: 0 ← `ray1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.0002 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateFreeway/CreateLanes/reverse1` — `reverse`
- inputs: 0 ← `transform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateFreeway/CreateLanes/attribdelete2` — `attribdelete`
- inputs: 0 ← `reverse1`
- parms: `primdel` = class

#### `/CreateFreeway/CreateLanes/color1` — `color`
- inputs: 0 ← `attribdelete2`
- parms: `class` = 3 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateLanes/normal1` — `normal`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateFreeway/CreateLanes/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateFreeway/CreateLanes/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

#### `/CreateFreeway/CreateLanes/carve4` — `carve`
- inputs: 0 ← `carve8`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.1 · `secondu` = "on" · `domainu2` = 0.9 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 7 · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateLanes/ends2` — `ends`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=70)]: `closeu` = "unrollshared"

#### `/CreateFreeway/CreateLanes/grouprange3` — `grouprange`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateFreeway/CreateLanes/color5` — `color`
- inputs: 0 ← `grouprange3`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateLanes/delete3` — `delete`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateLanes/DrivingLanesLeft` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateLanes/carve3` — `carve`
- inputs: 0 ← `carve9`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.04 · `secondu` = "on" · `domainu2` = 0.812 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 7 · `allubreakpoints` = "off"

#### `/CreateFreeway/CreateLanes/ends1` — `ends`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=70)]: `closeu` = "unrollshared"

#### `/CreateFreeway/CreateLanes/grouprange2` — `grouprange`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateFreeway/CreateLanes/color3` — `color`
- inputs: 0 ← `grouprange2`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateFreeway/CreateLanes/delete2` — `delete`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateFreeway/CreateLanes/DrivingLanesRight` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateFreeway/CreateLanes/merge1` — `merge`
- inputs: 0 ← `DrivingLanesLeft`; 1 ← `DrivingLanesRight`

#### `/CreateFreeway/CreateLanes/output1` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 1

#### `/CreateFreeway/CreateLanes/attribcopy1` — `attribcopy`
- parms [defaults: consensus(n=71)]: `srcgrouptype` = "points" · `destgrouptype` = "points" · `attribname` = Cd · `usenewname` = "off" · `newname` = ""

#### `/CreateFreeway/CreateLanes/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = /obj/Road/RoadSimpleGenerator7/CreateFreeway/CreateMedian/Median

### Network `/CreateRoad` (49 nodes, context Sop)

- dots: __dot1 ← material1 0 1
- network boxes: `__netbox1`, `__netbox2`, `__netbox3`

#### `/CreateRoad/StreetCurves` — `subnet`

#### `/CreateRoad/CreateRailSupport` — `subnet`

#### `/CreateRoad/RailSupportOut` — `null`
- inputs: 0 ← `CreateRailSupport`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateRailCurve` — `subnet`

#### `/CreateRoad/RailCurveOut` — `null`
- inputs: 0 ← `CreateRailCurve`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/SideRailsCurves` — `subnet`

#### `/CreateRoad/SideRailsCurvesOut` — `null`
- inputs: 0 ← `SideRailsCurves`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/StreetCurvesOut` — `null`
- inputs: 0 ← `StreetCurves`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateUtilityPoles` — `subnet`

#### `/CreateRoad/CreateSideRails` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `side_rails_adjy` = 0.25
- spare parms: `label1`, `side_rails_adjy`, `label2`, `label3`, `label4`

#### `/CreateRoad/CreateSidePosts` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `post_adj1` = 0.367 · `post_adj2` = -0.3 · `post_adj3` = 0.35 · `post_adj4` = -0.336
- spare parms: `label1`, `label2`, `label3`, `label4`, `post_adj1`, `post_adj2`, `post_adj3`, `post_adj4`

#### `/CreateRoad/CreateMainRoad` — `subnet`

#### `/CreateRoad/CreateRoadDetails` — `subnet`

#### `/CreateRoad/CreateMainRoad_02` — `subnet` [bypass]

#### `/CreateRoad/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainRoadOut

#### `/CreateRoad/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SideRailsOut

#### `/CreateRoad/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SidePostsOut

#### `/CreateRoad/MainRoadOut` — `null`
- inputs: 0 ← `CreateMainRoad`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/SideRailsOut` — `null`
- inputs: 0 ← `CreateSideRails`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/SidePostsOut` — `null`
- inputs: 0 ← `CreateSidePosts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/UtilityPolesOut` — `null`
- inputs: 0 ← `CreateUtilityPoles`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UtilityPolesOut

#### `/CreateRoad/merge3` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/CreateRoad/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateRoad/merge4` — `merge`
- inputs: 0 ← `switch1`; 1 ← `object_merge3`

#### `/CreateRoad/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateRoad/merge2` — `merge`
- inputs: 0 ← `switch2`; 1 ← `object_merge4`

#### `/CreateRoad/switch_ADD_UT_POLES` — `switch`
- inputs: 0 ← `switch2`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../RD_AddUtilPoles")`

#### `/CreateRoad/AddFreewayDetails` — `null`
- inputs: 0 ← `CreateRoadDetails`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../AddFreewayDetails

#### `/CreateRoad/merge1` — `merge`
- inputs: 0 ← `switch_ADD_UT_POLES`; 1 ← `object_merge5`

#### `/CreateRoad/switch_AddFreewayDetails` — `switch` [display, render]
- inputs: 0 ← `switch_ADD_UT_POLES`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRoad/MainRoadOut_02` — `null` [bypass]
- inputs: 0 ← `CreateMainRoad_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/UE_MAT_Concrete` — `attribcreate::2.0`
- inputs: 0 ← `switch_AddFreewayDetails`
- parms [defaults: consensus(n=1005)]: `group` = "@name=RoadBottom @name=RoadSides" · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../Road_Concrete")`

#### `/CreateRoad/UE_MAT_Emit` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Concrete`
- parms [defaults: consensus(n=1005)]: `group` = @name=StreetLightEmit · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../Road_Emits")`

#### `/CreateRoad/UE_MAT_Lines` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Emit`
- parms [defaults: consensus(n=1005)]: `group` = "@name=RoadCenterLine @name=RoadLines @name=RoadLines1" · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../Road_Lines")`

#### `/CreateRoad/UE_MAT_Metal_01` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Lines`
- parms [defaults: consensus(n=1005)]: `group` = "@name=ReflectorBase @name=ReflectorBase1 @name=StreetLightArm @name=StreetLightCase @name=UtilityPole_Bracket_002 @name=VertConnector_001_MetalBottom" · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../Road_Metal")`

#### `/CreateRoad/UE_MAT_Porclain` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Metal_01`
- parms [defaults: consensus(n=1005)]: `group` = "@name=VertConnector_001_PorclainTop @name=VertConnector_001_PorclainMiddle @name=Transformer_001" · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../Road_Porclain")`

#### `/CreateRoad/UE_MAT_Reflectors` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Porclain`
- parms [defaults: consensus(n=1005)]: `group` = "@name=Reflector @name=Reflector1" · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../Road_Reflectors")`

#### `/CreateRoad/UE_MAT_Road` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Reflectors`
- parms [defaults: consensus(n=1005)]: `group` = @name=RoadTop · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../Road_Asphalt")`

#### `/CreateRoad/UE_MAT_UtilityPoleWood` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Road`
- parms [defaults: consensus(n=1005)]: `group` = "@name=UtilityPole_HorizPoleWood @name=UtilityPole_MainPoleWood" · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../Road_UtilityPole")`

#### `/CreateRoad/UE_MAT_Wires` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_UtilityPoleWood`
- parms [defaults: consensus(n=1005)]: `group` = @name=Wires · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../Road_Wires")`

#### `/CreateRoad/switch3` — `switch`
- inputs: 0 ← `(__dot1)`; 1 ← `UE_MAT_Wires`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MaterialStyle")`

#### `/CreateRoad/pack1` — `pack`
- inputs: 0 ← `switch3`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = "" · `transfer_groups` = ""

#### `/CreateRoad/switch5` — `switch`
- inputs: 0 ← `switch3`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../Pack")`

#### `/CreateRoad/output0` — `output`
- inputs: 0 ← `switch5`
- parms: `outputidx` = 0

#### `/CreateRoad/material1` — `material`
- inputs: 0 ← `switch_AddFreewayDetails`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/CreateRoad/null1` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/output1` — `output`
- inputs: 0 ← `null1`
- parms: `outputidx` = 1

### Network `/CreateRoad/StreetCurves` (15 nodes, context Sop)


#### `/CreateRoad/StreetCurves/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateMainRoad/OUT_NURBS_ROAD

#### `/CreateRoad/StreetCurves/carve1` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.05 · `secondu` = "on" · `domainu2` = 0.95 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 3 · `allubreakpoints` = "off"

#### `/CreateRoad/StreetCurves/delete1` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/StreetCurves/color1` — `color`
- inputs: 0 ← `delete1`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/StreetCurves/carve3` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "on" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/StreetCurves/carve4` — `carve`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.955 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/StreetCurves/color2` — `color`
- inputs: 0 ← `carve4`
- parms: `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/StreetCurves/delete2` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/StreetCurves/color3` — `color`
- inputs: 0 ← `delete2`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/StreetCurves/MAIN_CENTER_LINE_OUT` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/StreetCurves/OUTER_LINE_OUT` — `null` [display, render]
- inputs: 0 ← `color3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/StreetCurves/MAIN_CENTER_LINE_OUT1` — `null`
- inputs: 0 ← `color2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/StreetCurves/merge1` — `merge`
- inputs: 0 ← `OUTER_LINE_OUT`; 1 ← `MAIN_CENTER_LINE_OUT`; 2 ← `MAIN_CENTER_LINE_OUT1`

#### `/CreateRoad/StreetCurves/transform1` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/StreetCurves/STREET_CURVES_OUT` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRoad/CreateRailSupport` (6 nodes, context Sop)


#### `/CreateRoad/CreateRailSupport/subnet1` — `subnet`

#### `/CreateRoad/CreateRailSupport/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=385)]: `group` = "p5-1 p6-2 p0-4 p7-3 p1-0 p2-1 p3-2 p0-3 p4-5-8 p4-9 p6-7 p11-10 p11-7 p12-11 p9-8 p12-9 p13-12 p6-10 p13-8 p10-13" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/CreateRoad/CreateRailSupport/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRoad/CreateRailSupport/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateRoad/CreateRailSupport/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SideSupportPost

#### `/CreateRoad/CreateRailSupport/output0` — `output` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

### Network `/CreateRoad/CreateRailSupport/subnet1` (6 nodes, context Sop)


#### `/CreateRoad/CreateRailSupport/subnet1/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.2 0.5 0.2 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateRoad/CreateRailSupport/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2149)]: `group` = 5 · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRailSupport/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = 7 · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRailSupport/subnet1/edit1` — `edit`
- inputs: 0 ← `polyextrude2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 11 · `grouptype` = "points" · `t` = 0 -0.19999998807907104 0 · `s` = 1 1 1 · `p` = -0.10000000149011612 0.44999998807907104 -0.10000000149011612 · `leadislandhint` = 11 · `distmetric` = "surface"

#### `/CreateRoad/CreateRailSupport/subnet1/transform2` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateRailSupport/subnet1/fuse1` — `fuse::2.0` [display, render]
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

### Network `/CreateRoad/CreateRailCurve` (5 nodes, context Sop)


#### `/CreateRoad/CreateRailCurve/curve1` — `curve`
- extra files (locked/stashed data?): curve1.data
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0.7,0,0 1,0,0 1,-0.3,0 1,-0.6,0 0.7,-0.8,0 0.7,-1.1,0 0.7,-1.4,0 1,-1.7,0 1,-2,0 1,-2.3,0 0.7,-2.6,0 0.7,-2.9,0 0.7,-3.3,0 1,-3.6,0 1,-3.9,0 1,-4.2,0 0.7,-4.5,0 " · `close` = "off"

#### `/CreateRoad/CreateRailCurve/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0 · `grouptype` = "points" · `t` = 0 0.30000001192092896 0 · `s` = 1 1 1 · `p` = 0.699999988079071 0 0 · `leadislandhint` = 0 · `distmetric` = "surface"

#### `/CreateRoad/CreateRailCurve/transform3` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateRailCurve/transform4` — `xform` [display, render]
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.13 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.14

#### `/CreateRoad/CreateRailCurve/output0` — `output`
- inputs: 0 ← `transform4`
- parms: `outputidx` = 0

### Network `/CreateRoad/SideRailsCurves` (22 nodes, context Sop)


#### `/CreateRoad/SideRailsCurves/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../MasterCurveIn

#### `/CreateRoad/SideRailsCurves/sweep1` — `sweep::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "ribbon" · `cols` = 1 · `width` = ƒ`ch("../../CreateMainRoad/line1/dist") - 2.0` · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateRoad/SideRailsCurves/measure1` — `measure::2.0`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=21)]: `grouptype` = "points" · `measure` = "curvature" · `curvaturetype` = "gaussian" · `width` = 1 · `attribname` = curvature · `usetotalattrib` = "on" · `totalattribname` = totalcurvature · `bakeintooutput` = "on" · `useremaprange` = "on" · `colorramp2c` = 0 0 0

#### `/CreateRoad/SideRailsCurves/add1` — `add`
- inputs: 0 ← `measure1`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 0 · `add` = "skip" · `closedall` = "off"

#### `/CreateRoad/SideRailsCurves/CurvatureBasedDeletes` — `attribwrangle`
- inputs: 0 ← `add1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/SideRailsCurves/switch1` — `switch`
- inputs: 0 ← `add1`; 1 ← `CurvatureBasedDeletes`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateRoad/SideRailsCurves/delete3` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/SideRailsCurves/Curve0` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/SideRailsCurves/delete4` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/SideRailsCurves/Curve1` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/SideRailsCurves/merge2` — `merge`
- inputs: 0 ← `Curve0`; 1 ← `Curve1`

#### `/CreateRoad/SideRailsCurves/convertline1` — `convertline`
- inputs: 0 ← `merge2`
- parms: `sepparm2` =  · `remove` = "on" · `sepparm` =  · `computelength` = "off"

#### `/CreateRoad/SideRailsCurves/attribpromote1` — `attribpromote`
- inputs: 0 ← `convertline1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/CreateRoad/SideRailsCurves/groupexpression1` — `groupexpression`
- inputs: 0 ← `attribpromote1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = Green · `snippet1` = "@Cd.g > .3" · `mergeop1` = "replace"

#### `/CreateRoad/SideRailsCurves/groupexpression2` — `groupexpression`
- inputs: 0 ← `groupexpression1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = Red · `snippet1` = "@Cd.r > .3" · `mergeop1` = "replace"

#### `/CreateRoad/SideRailsCurves/delete1` — `delete`
- inputs: 0 ← `groupexpression2`
- parms [defaults: consensus(n=3347)]: `group` = Green · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/SideRailsCurves/delete2` — `delete`
- inputs: 0 ← `groupexpression2`
- parms [defaults: consensus(n=3347)]: `group` = Red · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/SideRailsCurves/merge1` — `merge`
- inputs: 0 ← `delete1`; 1 ← `delete2`

#### `/CreateRoad/SideRailsCurves/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `primdel` = Cd

#### `/CreateRoad/SideRailsCurves/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = "Green Red"

#### `/CreateRoad/SideRailsCurves/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

#### `/CreateRoad/SideRailsCurves/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRoad/CreateUtilityPoles` (8 nodes, context Sop)


#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires` — `subnet` [display, render]

#### `/CreateRoad/CreateUtilityPoles/output0` — `output`
- inputs: 0 ← `AssemblePolesAndWires`
- parms: `outputidx` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles` — `subnet`

#### `/CreateRoad/CreateUtilityPoles/UtilityPoleOut` — `null`
- inputs: 0 ← `CreateUtilityPoles`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateUtilityPoles/CreateWires` — `subnet`

#### `/CreateRoad/CreateUtilityPoles/WiresOut` — `null`
- inputs: 0 ← `CreateWires`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateUtilityPoles/WirePointsLeftOut` — `null`
- inputs: 0 ← `CreateUtilityPoles` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateUtilityPoles/WirePointsRightOut` — `null`
- inputs: 0 ← `CreateUtilityPoles` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires` (18 nodes, context Sop)

- network boxes: `__netbox1`

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/mats` — `matnet`

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WiresOut

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/attribdelete2` — `attribdelete`
- inputs: 0 ← `object_merge2`
- parms: `ptdel` = "N bld_id dist id tangentu colorid" · `vtxdel` = uv1 · `dtldel` = *

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/divide1` — `divide`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/switch1` — `switch`
- inputs: 0 ← `attribdelete2`; 1 ← `divide1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/pack1` — `pack` [bypass]
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = "" · `transfer_groups` = ""

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../UtilityPoleOut

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/attribdelete1` — `attribdelete`
- inputs: 0 ← `object_merge1`
- parms: `ptdel` = "N bld_id dist id tangentu colorid right AddTransfomer AddLight MainPoleHeight"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/normal2` — `normal`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/fuse1` — `fuse::2.0`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on" · `delunusedpoints` = "on"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/divide2` — `divide`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/switch2` — `switch`
- inputs: 0 ← `fuse1`; 1 ← `divide2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/pack2` — `pack` [bypass]
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = "" · `transfer_groups` = ""

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/merge1` — `merge`
- inputs: 0 ← `pack1`; 1 ← `pack2`

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/attribdelete3` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `ptdel` = "AddLight right"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/output0` — `output`
- inputs: 0 ← `attribdelete3`
- parms: `outputidx` = 0

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/material1` — `material` [display, render]
- parms [defaults: consensus(n=77)]: `num_materials` = 8 · `group1` = "@name=StreetLightArm @name=StreetLightCase" · `shop_materialpath1` = ../mats/UtilityPole_Metal · `group2` = @name=StreetLightEmit · `shop_materialpath2` = ../mats/UtilityPole_Emits · `group3` = @name=Transformer_001 · `shop_materialpath3` = ../mats/UtilityPole_Plastic · `group4` = @name=UtilityPole_HorizPoleWood · `shop_materialpath4` = ../mats/UtilityPole_HorizWood · `group5` = @name=UtilityPole_HorizPoleWood · `shop_materialpath5` = ../mats/UtilityPole_Wood · `group6` = "@name=UtilityPole_StrapMetal @name=VertConnector_001_MetalBottom" · `shop_materialpath6` = ../mats/UtilityPole_Metal · `group7` = "@name=VertConnector_001_PorclainMiddle @name=VertConnector_001_PorclainTop" · `shop_materialpath7` = ../mats/UtilityPole_Porclain · `group8` = @name=Wires · `shop_materialpath8` = ../mats/UtilityPole_Wires

### Network `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/mats` (7 nodes, context Vop)


#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_Wood` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_HorizWood` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_Metal` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_Porclain` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_Wires` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_Emits` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateRoad/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_Plastic` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles` (58 nodes, context Sop)


#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../CreateMainRoad/EdgeCurvesOut_01

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/resample1` — `resample`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../../UP_length")*0.5` · `dosegs` = "off" · `segs` = 10

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/transform3` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../CreateMainRoad/polyextrude2/translatey")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/null1` — `null`
- inputs: 0 ← `transform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/delete1` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/RangeGroup1` — `grouprange`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/delete3` — `delete`
- inputs: 0 ← `RangeGroup1`
- parms [defaults: consensus(n=3347)]: `group` = RangeGroup* · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/polyframe1` — `polyframe`
- inputs: 0 ← `delete3`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `polyframe1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `max_value` = 1 · `seed` = 1
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `min_value`, `max_value`, `seed`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/UtilityPoleGenerator2` — `AB::UtilityPoleGenerator::3.0`
- nested HDA instance, locked (matches definition)
- parms: `WorkMode` = "1" · `sepparm` =  · `main_height` = ƒ`point("../foreach_UtilityPoles", 0, "MainPoleHeight", 0)` · `h_wood_number` = ƒ`rand(detail("../foreach_begin1_metadata1", "iteration", 0))*5` · `sepparm2` =  · `AddLightScript` = ƒ`point("../foreach_UtilityPoles", 0, "AddLight", 0)` · `AddTransformerScript` = ƒ`point("../foreach_UtilityPoles", 0, "AddTransfomer", 0)` · `rot_porclain` = 0 · `sepparm3` = 

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/IN1` — `null`
- inputs: 0 ← `UtilityPoleGenerator2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle17` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle17`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../UE_Attributes")`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/transform1` — `xform`
- inputs: 0 ← `switch_UE_Attributes`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle11` — `attribwrangle`
- inputs: 0 ← `attribwrangle1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `max_value` = 1 · `seed` = 1
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `min_value`, `max_value`, `seed`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle12` — `attribwrangle`
- inputs: 0 ← `attribwrangle11`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `min_value` = 12 · `max_value` = 14 · `seed` = 1
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `min_value`, `max_value`, `seed`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle10` — `attribwrangle`
- inputs: 0 ← `attribwrangle12`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/add1` — `add`
- inputs: 0 ← `attribwrangle10`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribdelete1` — `attribdelete`
- inputs: 0 ← `add1`
- parms: `ptdel` = Cd

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/foreach_UtilityPoles` — `block_begin`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `foreach_UtilityPoles`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `attribwrangle3`; 1 ← `foreach_begin1_metadata1`
- parms: `group` = "A B" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/sort1` — `sort`
- inputs: 0 ← `attribwrangle6`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "byy" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "on" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/foreach_end1` — `block_end`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_UtilityPoles · `templatepath` = ../foreach_UtilityPoles

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/UtilityPoleGenerator1` — `AB::UtilityPoleGenerator::3.0`
- nested HDA instance, locked (matches definition)
- parms: `WorkMode` = "1" · `sepparm` =  · `main_height` = ƒ`point("../foreach_UtilityPoles", 0, "MainPoleHeight", 0)` · `h_wood_number` = ƒ`rand(detail("../foreach_begin1_metadata2", "iteration", 0))*5` · `sepparm2` =  · `AddLightScript` = ƒ`point("../foreach_UtilityPoles1", 0, "AddLight", 0)` · `AddTransformerScript` = ƒ`point("../foreach_UtilityPoles1", 0, "AddTransfomer", 0)` · `rot_porclain` = 0 · `sepparm3` = 

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/IN2` — `null`
- inputs: 0 ← `UtilityPoleGenerator1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle18` — `attribwrangle`
- inputs: 0 ← `IN2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/switch_UE_Attributes1` — `switch` [display, render]
- inputs: 0 ← `IN2`; 1 ← `attribwrangle18`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../UE_Attributes")`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/transform2` — `xform`
- inputs: 0 ← `switch_UE_Attributes1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/delete5` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/RangeGroup2` — `grouprange`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/delete4` — `delete`
- inputs: 0 ← `RangeGroup2`
- parms [defaults: consensus(n=3347)]: `group` = RangeGroup* · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/polyframe2` — `polyframe`
- inputs: 0 ← `delete4`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle13` — `attribwrangle`
- inputs: 0 ← `polyframe2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `max_value` = 1 · `seed` = 1
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `min_value`, `max_value`, `seed`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle14` — `attribwrangle`
- inputs: 0 ← `attribwrangle13`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `max_value` = 1 · `seed` = 1
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `min_value`, `max_value`, `seed`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle15` — `attribwrangle`
- inputs: 0 ← `attribwrangle14`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `min_value` = 12 · `max_value` = 14 · `seed` = 1
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `min_value`, `max_value`, `seed`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle16` — `attribwrangle`
- inputs: 0 ← `attribwrangle15`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/add2` — `add`
- inputs: 0 ← `attribwrangle16`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribdelete2` — `attribdelete`
- inputs: 0 ← `add2`
- parms: `ptdel` = Cd

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/foreach_UtilityPoles1` — `block_begin`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `foreach_UtilityPoles1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/foreach_begin1_metadata2` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `copytopoints2`; 1 ← `foreach_begin1_metadata2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle9` — `attribwrangle`
- inputs: 0 ← `attribwrangle8`; 1 ← `foreach_begin1_metadata2`
- parms: `group` = "A B" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/sort2` — `sort`
- inputs: 0 ← `attribwrangle9`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "byy" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "on" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/foreach_end2` — `block_end`
- inputs: 0 ← `sort2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_UtilityPoles1 · `templatepath` = ../foreach_UtilityPoles1

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `foreach_end2`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/delete8` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = curvePoint* · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/output0` — `output`
- inputs: 0 ← `delete8`
- parms: `outputidx` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/delete6` — `delete` [template]
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = curvePoint* · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/output1` — `output`
- inputs: 0 ← `delete6`
- parms: `outputidx` = 1

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/delete7` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = curvePoint* · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/output2` — `output`
- inputs: 0 ← `delete7`
- parms: `outputidx` = 2

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/PrincipleMaterials` — `subnet`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/UE_Materials` — `subnet`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/switch_MaterialStyle` — `switch`
- inputs: 0 ← `PrincipleMaterials`; 1 ← `UE_Materials`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

### Network `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/PrincipleMaterials` (3 nodes, context Sop)


#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/PrincipleMaterials/mats` — `matnet`

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/PrincipleMaterials/material1` — `material` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = "@name=RoadBottom @name=RoadSides" · `shop_materialpath1` = ../mats/Road_Concrete · `group2` = @name=RoadTop · `shop_materialpath2` = ../mats/Road_Asphalt

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/PrincipleMaterials/output0` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

### Network `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/PrincipleMaterials/mats` (2 nodes, context Vop)


#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/PrincipleMaterials/mats/Road_Concrete` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/PrincipleMaterials/mats/Road_Asphalt` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/UE_Materials` (2 nodes, context Sop)


#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/UE_Materials/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = relative/path/to/shader/inside/Unreal/project

#### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/UE_Materials/output0` — `output` [display, render]
- inputs: 0 ← `unreal_material`
- parms: `outputidx` = 0

### Network `/CreateRoad/CreateUtilityPoles/CreateWires` (59 nodes, context Sop)

- network boxes: `__netbox2`, `__netbox3`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WirePointsLeftOut

#### `/CreateRoad/CreateUtilityPoles/CreateWires/groupdelete1` — `groupdelete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=1061)]: `group1` = curvePoint_*

#### `/CreateRoad/CreateUtilityPoles/CreateWires/A_side` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = A · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/B_side` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = B · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/number_of_instances` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateUtilityPoles/add1

#### `/CreateRoad/CreateUtilityPoles/CreateWires/conditional_wire_creation` — `attribwrangle`
- inputs: 0 ← `A_side`; 1 ← `B_side`; 2 ← `number_of_instances`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateWires/delete_only_keep_the_wires` — `delete`
- inputs: 0 ← `conditional_wire_creation`
- parms [defaults: consensus(n=3347)]: `group` = Wire · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/convert1` — `convert`
- inputs: 0 ← `delete_only_keep_the_wires`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateRoad/CreateUtilityPoles/CreateWires/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/CreateRoad/CreateUtilityPoles/CreateWires/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `carve1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "primitive" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `min_value` = 1 · `max_value` = 3
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `min_value`, `max_value`, `seed`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/foreach_begin2` — `block_begin`
- inputs: 0 ← `attribwrangle3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateRoad/CreateUtilityPoles/CreateWires/resample2` — `resample`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/CreateRoad/CreateUtilityPoles/CreateWires/transform1` — `xform`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 ƒ`-prim("../foreach_begin2", 0, "WireHeight", 0)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateUtilityPoles/CreateWires/convert2` — `convert`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 3

#### `/CreateRoad/CreateUtilityPoles/CreateWires/resample1` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../../../../UP_segs2")`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/polywire1` — `polywire`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../../../radius")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../div")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/IN1` — `null`
- inputs: 0 ← `polywire1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateUtilityPoles/CreateWires/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateWires/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../UE_Attributes")`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `switch_UE_Attributes`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 0.01

#### `/CreateRoad/CreateUtilityPoles/CreateWires/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateRoad/CreateUtilityPoles/CreateWires/foreach_end2` — `block_end`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateRoad/CreateUtilityPoles/CreateWires/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/CreateRoad/CreateUtilityPoles/CreateWires/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end2`
- parms: `ptdel` = "bld_id dist id tangentu" · `dtldel` = *

#### `/CreateRoad/CreateUtilityPoles/CreateWires/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WirePointsRightOut

#### `/CreateRoad/CreateUtilityPoles/CreateWires/groupdelete2` — `groupdelete`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=1061)]: `group1` = curvePoint_*

#### `/CreateRoad/CreateUtilityPoles/CreateWires/A_side1` — `delete`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=3347)]: `group` = A · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/B_side1` — `delete`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=3347)]: `group` = B · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/number_of_instances1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateUtilityPoles/add1

#### `/CreateRoad/CreateUtilityPoles/CreateWires/conditional_wire_creation1` — `attribwrangle`
- inputs: 0 ← `A_side1`; 1 ← `B_side1`; 2 ← `number_of_instances1`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateWires/delete_only_keep_the_wires1` — `delete`
- inputs: 0 ← `conditional_wire_creation1`
- parms [defaults: consensus(n=3347)]: `group` = Wire · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/convert4` — `convert`
- inputs: 0 ← `delete_only_keep_the_wires1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateRoad/CreateUtilityPoles/CreateWires/carve2` — `carve`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/CreateRoad/CreateUtilityPoles/CreateWires/foreach_begin3` — `block_begin`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateRoad/CreateUtilityPoles/CreateWires/resample4` — `resample`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/CreateRoad/CreateUtilityPoles/CreateWires/transform2` — `xform`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 -2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateUtilityPoles/CreateWires/convert3` — `convert`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 3

#### `/CreateRoad/CreateUtilityPoles/CreateWires/resample3` — `resample`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../../../../UP_segs2")`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/polywire2` — `polywire`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../../../radius")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../div")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/IN2` — `null`
- inputs: 0 ← `polywire2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateUtilityPoles/CreateWires/attribwrangle7` — `attribwrangle`
- inputs: 0 ← `IN2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateWires/switch_UE_Attributes1` — `switch`
- inputs: 0 ← `IN2`; 1 ← `attribwrangle7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../UE_Attributes")`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `switch_UE_Attributes1`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 0.01

#### `/CreateRoad/CreateUtilityPoles/CreateWires/normal2` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateRoad/CreateUtilityPoles/CreateWires/foreach_end3` — `block_end`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/CreateRoad/CreateUtilityPoles/CreateWires/attribdelete2` — `attribdelete`
- inputs: 0 ← `foreach_end3`
- parms: `ptdel` = "bld_id dist id tangentu" · `dtldel` = *

#### `/CreateRoad/CreateUtilityPoles/CreateWires/merge1` — `merge`
- inputs: 0 ← `attribdelete1`; 1 ← `attribdelete2`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/connectivity1` — `connectivity`
- inputs: 0 ← `merge1`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRoad/CreateUtilityPoles/CreateWires/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateRoad/CreateUtilityPoles/CreateWires/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_begin1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateWires/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity1/attribname")` · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateRoad/CreateUtilityPoles/CreateWires/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.012500000186264515 0.012500000186264515 0.012500000186264515 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.02500000037252903 0.02500000037252903 0.02500000037252903 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/CreateRoad/CreateUtilityPoles/CreateWires/Wires` — `attribcreate::2.0`
- inputs: 0 ← `attribwrangle2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRoad/CreateUtilityPoles/CreateWires/groupdelete3` — `groupdelete`
- inputs: 0 ← `Wires`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoad/CreateUtilityPoles/CreateWires/attribdelete3` — `attribdelete`
- inputs: 0 ← `groupdelete3`
- parms: `ptdel` = "colorid right id AddTransfomer AddLight MainPoleHeight" · `vtxdel` = uv1 · `primdel` = "class WireHeight"

#### `/CreateRoad/CreateUtilityPoles/CreateWires/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateRoad/CreateUtilityPoles/CreateWires/outuput0` — `output` [display, render]
- inputs: 0 ← `attribpromote1`
- parms: `outputidx` = 0

#### `/CreateRoad/CreateUtilityPoles/CreateWires/foreach_begin2_metadata2` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end3

### Network `/CreateRoad/CreateSideRails` (62 nodes, context Sop)


#### `/CreateRoad/CreateSideRails/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../RailCurveOut

#### `/CreateRoad/CreateSideRails/transform8` — `xform`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateSideRails/IN1` — `null`
- inputs: 0 ← `transform8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSideRails/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateSideRails/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateRoad/CreateSideRails/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SideRailsCurvesOut

#### `/CreateRoad/CreateSideRails/delete2` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = Curve0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateSideRails/connectivity2` — `connectivity`
- inputs: 0 ← `delete2`

#### `/CreateRoad/CreateSideRails/foreach_begin2` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateRoad/CreateSideRails/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `switch_UE_Attributes`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateRoad/CreateSideRails/object_merge24` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SIDE_RAIL_01

#### `/CreateRoad/CreateSideRails/object_merge25` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SIDE_RAIL_02

#### `/CreateRoad/CreateSideRails/merge4` — `merge`
- inputs: 0 ← `object_merge24`; 1 ← `object_merge25`

#### `/CreateRoad/CreateSideRails/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge4`
- parms: `ptdel` = "tangentu class dist id Cd" · `primdel` = area

#### `/CreateRoad/CreateSideRails/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../RailCurveOut

#### `/CreateRoad/CreateSideRails/transform3` — `xform`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateSideRails/IN2` — `null`
- inputs: 0 ← `transform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSideRails/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `IN2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateSideRails/switch_UE_Attributes1` — `switch`
- inputs: 0 ← `IN2`; 1 ← `attribwrangle6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateRoad/CreateSideRails/delete3` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = Curve1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateSideRails/connectivity3` — `connectivity`
- inputs: 0 ← `delete3`

#### `/CreateRoad/CreateSideRails/foreach_begin3` — `block_begin`
- inputs: 0 ← `connectivity3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateRoad/CreateSideRails/copytopoints7` — `copytopoints::2.0`
- inputs: 0 ← `switch_UE_Attributes1`; 1 ← `foreach_begin3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateRoad/CreateSideRails/subnet4` — `subnet`
- inputs: 0 ← `copytopoints2`

#### `/CreateRoad/CreateSideRails/subnet8` — `subnet`
- inputs: 0 ← `copytopoints7`

#### `/CreateRoad/CreateSideRails/foreach_end2` — `block_end`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity2/attribname")` · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateRoad/CreateSideRails/SIDE_RAIL_01_01` — `null`
- inputs: 0 ← `foreach_end2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSideRails/measure1` — `measure::2.0`
- inputs: 0 ← `SIDE_RAIL_01_01`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/CreateRoad/CreateSideRails/groupexpression1` — `groupexpression`
- inputs: 0 ← `measure1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@area < .1" · `mergeop1` = "replace"

#### `/CreateRoad/CreateSideRails/delete1` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateSideRails/convert1_` — `convert`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 10 · `orderu` = 4

#### `/CreateRoad/CreateSideRails/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert1_`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoad/CreateSideRails/transform7` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../side_rails_adjy")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateSideRails/reverse1` — `reverse`
- inputs: 0 ← `transform7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateSideRails/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateRoad/CreateSideRails/SIDE_RAIL_01` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSideRails/foreach_end3` — `block_end`
- inputs: 0 ← `subnet8`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity3/attribname")` · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/CreateRoad/CreateSideRails/SIDE_RAIL_02_01` — `null`
- inputs: 0 ← `foreach_end3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSideRails/measure2` — `measure::2.0`
- inputs: 0 ← `SIDE_RAIL_02_01`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/CreateRoad/CreateSideRails/groupexpression2` — `groupexpression`
- inputs: 0 ← `measure2`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@area < .1" · `mergeop1` = "replace"

#### `/CreateRoad/CreateSideRails/delete4` — `delete`
- inputs: 0 ← `groupexpression2`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateSideRails/convert1_1` — `convert`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 10 · `orderu` = 4

#### `/CreateRoad/CreateSideRails/fuse2` — `fuse::2.0`
- inputs: 0 ← `convert1_1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoad/CreateSideRails/transform9` — `xform`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../side_rails_adjy")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateSideRails/reverse2` — `reverse`
- inputs: 0 ← `transform9`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateSideRails/normal3` — `normal`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateRoad/CreateSideRails/SIDE_RAIL_02` — `null`
- inputs: 0 ← `normal3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSideRails/OUT` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSideRails/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SideRailMetal

#### `/CreateRoad/CreateSideRails/connectivity1` — `connectivity`
- inputs: 0 ← `attribcreate1`

#### `/CreateRoad/CreateSideRails/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRoad/CreateSideRails/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateRoad/CreateSideRails/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_begin1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateSideRails/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity1/attribname")` · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateRoad/CreateSideRails/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/CreateRoad/CreateSideRails/attribdelete3` — `attribdelete`
- inputs: 0 ← `attribwrangle2`
- parms: `ptdel` = "curvature curveu right id" · `primdel` = class

#### `/CreateRoad/CreateSideRails/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateRoad/CreateSideRails/normal4` — `normal`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateRoad/CreateSideRails/output0` — `output` [display, render]
- inputs: 0 ← `normal4`
- parms: `outputidx` = 0

#### `/CreateRoad/CreateSideRails/UE_Materials` — `subnet`
- inputs: 0 ← `normal4`

#### `/CreateRoad/CreateSideRails/PrincipledMaterial` — `subnet`
- inputs: 0 ← `normal4`

#### `/CreateRoad/CreateSideRails/switch_MaterialStyle` — `switch`
- inputs: 0 ← `PrincipledMaterial`; 1 ← `UE_Materials`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

### Network `/CreateRoad/CreateSideRails/subnet4` (7 nodes, context Sop)


#### `/CreateRoad/CreateSideRails/subnet4/skin1` — `skin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `inc` = 12 · `polys` = "off"

#### `/CreateRoad/CreateSideRails/subnet4/reverse1` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateSideRails/subnet4/uvtexture1` — `texture`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateRoad/CreateSideRails/subnet4/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 10 1

#### `/CreateRoad/CreateSideRails/subnet4/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `r` = 0 0 -90 · `s` = -1 1 1

#### `/CreateRoad/CreateSideRails/subnet4/reverse2` — `reverse` [display, render]
- inputs: 0 ← `uvtransform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateSideRails/subnet4/output0` — `output`
- inputs: 0 ← `reverse2`
- parms: `outputidx` = 0

### Network `/CreateRoad/CreateSideRails/subnet8` (8 nodes, context Sop)


#### `/CreateRoad/CreateSideRails/subnet8/skin4` — `skin` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `inc` = ƒ`ch("../../subnet4/skin1/inc")` · `polys` = "off"

#### `/CreateRoad/CreateSideRails/subnet8/reverse4` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateSideRails/subnet8/uvtexture4` — `texture`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateRoad/CreateSideRails/subnet8/uvtransform7` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture4`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 10 1

#### `/CreateRoad/CreateSideRails/subnet8/uvtransform8` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform7`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `r` = 0 0 -90 · `s` = -1 1 1

#### `/CreateRoad/CreateSideRails/subnet8/reverse1` — `reverse`
- inputs: 0 ← `uvtransform8`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateSideRails/subnet8/reverse2` — `reverse`
- inputs: 0 ← `reverse1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateSideRails/subnet8/output0` — `output`
- inputs: 0 ← `reverse2`
- parms: `outputidx` = 0

### Network `/CreateRoad/CreateSideRails/UE_Materials` (2 nodes, context Sop)


#### `/CreateRoad/CreateSideRails/UE_Materials/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = relative/path/to/shader/inside/Unreal/project

#### `/CreateRoad/CreateSideRails/UE_Materials/output0` — `output` [display, render]
- inputs: 0 ← `unreal_material`
- parms: `outputidx` = 0

### Network `/CreateRoad/CreateSideRails/PrincipledMaterial` (3 nodes, context Sop)


#### `/CreateRoad/CreateSideRails/PrincipledMaterial/mats` — `matnet`

#### `/CreateRoad/CreateSideRails/PrincipledMaterial/material1` — `material` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = @name=SideRailMetal · `shop_materialpath1` = ../mats/GuardRails_Metal

#### `/CreateRoad/CreateSideRails/PrincipledMaterial/output0` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

### Network `/CreateRoad/CreateSideRails/PrincipledMaterial/mats` (1 nodes, context Vop)


#### `/CreateRoad/CreateSideRails/PrincipledMaterial/mats/GuardRails_Metal` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateRoad/CreateSidePosts` (43 nodes, context Sop)


#### `/CreateRoad/CreateSidePosts/object_merge17` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SUPPORT_CURVE_OUT_01

#### `/CreateRoad/CreateSidePosts/subnet17` — `subnet`
- inputs: 0 ← `object_merge17`

#### `/CreateRoad/CreateSidePosts/object_merge19` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SUPPORT_CURVE_OUT_02

#### `/CreateRoad/CreateSidePosts/subnet18` — `subnet`
- inputs: 0 ← `object_merge19`

#### `/CreateRoad/CreateSidePosts/polyframe5` — `polyframe`
- inputs: 0 ← `subnet18`

#### `/CreateRoad/CreateSidePosts/attribdelete4` — `attribdelete`
- inputs: 0 ← `polyframe5`
- parms: `ptdel` = "Cd tangentu uv"

#### `/CreateRoad/CreateSidePosts/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `attribdelete4`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateSidePosts/polyframe1` — `polyframe`
- inputs: 0 ← `subnet17`

#### `/CreateRoad/CreateSidePosts/attribdelete7` — `attribdelete`
- inputs: 0 ← `polyframe1`
- parms: `ptdel` = "Cd tangentu uv"

#### `/CreateRoad/CreateSidePosts/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `attribdelete7`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateSidePosts/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../RailSupportOut_01

#### `/CreateRoad/CreateSidePosts/transform6` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../post_adj1")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateSidePosts/IN1` — `null`
- inputs: 0 ← `transform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSidePosts/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateSidePosts/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateRoad/CreateSidePosts/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch_UE_Attributes`; 1 ← `attribwrangle6`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateRoad/CreateSidePosts/object_merge28` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../RAIL_SUPPORT_01

#### `/CreateRoad/CreateSidePosts/object_merge29` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../RAIL_SUPPORT_02

#### `/CreateRoad/CreateSidePosts/merge2` — `merge`
- inputs: 0 ← `object_merge28`; 1 ← `object_merge29`

#### `/CreateRoad/CreateSidePosts/connectivity1` — `connectivity`
- inputs: 0 ← `merge2`

#### `/CreateRoad/CreateSidePosts/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRoad/CreateSidePosts/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateRoad/CreateSidePosts/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_begin1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateSidePosts/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity1/attribname")` · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateRoad/CreateSidePosts/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.04800000041723251 0.02991887927055359 0.021983999758958817 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.07699999958276749 0.04799487069249153 0.035266000777482986 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/CreateRoad/CreateSidePosts/attribdelete3` — `attribdelete`
- inputs: 0 ← `attribwrangle2`
- parms: `ptdel` = "tangentu class id dist curvature curveu right" · `primdel` = class · `dtldel` = *

#### `/CreateRoad/CreateSidePosts/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateRoad/CreateSidePosts/SIDE_RAIL_OUT_01` — `null`
- inputs: 0 ← `attribpromote1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSidePosts/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../RailSupportOut_01

#### `/CreateRoad/CreateSidePosts/transform11` — `xform`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0.35 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateSidePosts/IN2` — `null`
- inputs: 0 ← `transform11`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSidePosts/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `IN2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateSidePosts/switch_UE_Attributes1` — `switch`
- inputs: 0 ← `IN2`; 1 ← `attribwrangle8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateRoad/CreateSidePosts/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `switch_UE_Attributes1`; 1 ← `attribwrangle5`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateRoad/CreateSidePosts/object_merge16` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateSideRails/SIDE_RAIL_01_01

#### `/CreateRoad/CreateSidePosts/subnet13` — `subnet`
- inputs: 0 ← `object_merge16`

#### `/CreateRoad/CreateSidePosts/SUPPORT_CURVE_OUT_01` — `null`
- inputs: 0 ← `subnet13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSidePosts/object_merge18` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateSideRails/SIDE_RAIL_02_01

#### `/CreateRoad/CreateSidePosts/subnet14` — `subnet`
- inputs: 0 ← `object_merge18`

#### `/CreateRoad/CreateSidePosts/SUPPORT_CURVE_OUT_02` — `null`
- inputs: 0 ← `subnet14`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSidePosts/RAIL_SUPPORT_01` — `null`
- inputs: 0 ← `copytopoints1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSidePosts/RAIL_SUPPORT_02` — `null`
- inputs: 0 ← `copytopoints5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateSidePosts/output0` — `output` [display, render]
- inputs: 0 ← `attribpromote1`
- parms: `outputidx` = 0

### Network `/CreateRoad/CreateSidePosts/subnet17` (5 nodes, context Sop)


#### `/CreateRoad/CreateSidePosts/subnet17/attribwrangle1` — `attribwrangle` [display, render]
- inputs: 0 ← `(0)`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateSidePosts/subnet17/object_merge32` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../MainRoadOut

#### `/CreateRoad/CreateSidePosts/subnet17/delete3` — `delete`
- inputs: 0 ← `object_merge32`
- parms [defaults: consensus(n=3347)]: `group` = road_top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateSidePosts/subnet17/ray1` — `ray`
- inputs: 0 ← `attribwrangle1`; 1 ← `delete3`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/CreateRoad/CreateSidePosts/subnet17/attribdelete1` — `attribdelete`
- inputs: 0 ← `ray1`
- parms: `ptdel` = N

### Network `/CreateRoad/CreateSidePosts/subnet18` (2 nodes, context Sop)


#### `/CreateRoad/CreateSidePosts/subnet18/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `(0)`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateSidePosts/subnet18/attribdelete1` — `attribdelete` [display, render]
- inputs: 0 ← `attribwrangle1`
- parms: `ptdel` = N

### Network `/CreateRoad/CreateSidePosts/subnet13` (9 nodes, context Sop)


#### `/CreateRoad/CreateSidePosts/subnet13/carve7` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/CreateSidePosts/subnet13/delete4` — `delete`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `groupop` = "range" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateSidePosts/subnet13/resample1` — `resample`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.5 · `dosegs` = "off" · `segs` = 10

#### `/CreateRoad/CreateSidePosts/subnet13/foreach_begin1` — `block_begin`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRoad/CreateSidePosts/subnet13/grouprange5` — `grouprange`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 3 · `end1` = 3 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateRoad/CreateSidePosts/subnet13/delete6` — `delete`
- inputs: 0 ← `grouprange5`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateSidePosts/subnet13/resample2` — `resample`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 4 · `dosegs` = "off" · `segs` = 10

#### `/CreateRoad/CreateSidePosts/subnet13/fuse1` — `fuse::2.0`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoad/CreateSidePosts/subnet13/foreach_end1` — `block_end` [display, render]
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

### Network `/CreateRoad/CreateSidePosts/subnet14` (9 nodes, context Sop)


#### `/CreateRoad/CreateSidePosts/subnet14/carve8` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/CreateSidePosts/subnet14/delete8` — `delete`
- inputs: 0 ← `carve8`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `groupop` = "range" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateSidePosts/subnet14/resample3` — `resample`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.5 · `dosegs` = "off" · `segs` = 10

#### `/CreateRoad/CreateSidePosts/subnet14/foreach_begin2` — `block_begin`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateRoad/CreateSidePosts/subnet14/grouprange6` — `grouprange`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 3 · `end1` = 3 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateRoad/CreateSidePosts/subnet14/delete9` — `delete`
- inputs: 0 ← `grouprange6`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateSidePosts/subnet14/resample4` — `resample`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 4 · `dosegs` = "off" · `segs` = 10

#### `/CreateRoad/CreateSidePosts/subnet14/fuse2` — `fuse::2.0`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoad/CreateSidePosts/subnet14/foreach_end2` — `block_end` [display, render]
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

### Network `/CreateRoad/CreateMainRoad` (53 nodes, context Sop)


#### `/CreateRoad/CreateMainRoad/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../../../RoadWdth")` · `points` = 2 · `order` = 2

#### `/CreateRoad/CreateMainRoad/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../MasterCurveIn

#### `/CreateRoad/CreateMainRoad/resample3` — `resample`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 400

#### `/CreateRoad/CreateMainRoad/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROAD_PROJECT_OUT1

#### `/CreateRoad/CreateMainRoad/fuse1` — `fuse::2.0`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoad/CreateMainRoad/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -1 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = RoadBottom · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = RoadTop · `outputsidegrp` = "on" · `sidegrp` = RoadSides

#### `/CreateRoad/CreateMainRoad/reverse4` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateMainRoad/MainCurveIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainCurveOut

#### `/CreateRoad/CreateMainRoad/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateMainRoad/sweep1` — `sweep::2.0`
- inputs: 0 ← `MainCurveIn1`; 1 ← `transform1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/CreateRoad/CreateMainRoad/OUT_NURBS_ROAD` — `null`
- inputs: 0 ← `sweep1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateMainRoad/convert1` — `convert`
- inputs: 0 ← `OUT_NURBS_ROAD`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateRoad/CreateMainRoad/ROAD_PROJECT_OUT` — `null`
- inputs: 0 ← `convert1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateMainRoad/OUT` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateMainRoad/normal1` — `normal`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/CreateRoad/CreateMainRoad/polydoctor1` — `polydoctor`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "off" · `deletesmallmanifolds` = "off"

#### `/CreateRoad/CreateMainRoad/attribdelete2` — `attribdelete`
- inputs: 0 ← `polydoctor1`
- parms: `ptdel` = "* ^P" · `primdel` = "repaired_poly valid_poly" · `dtldel` = max_slope

#### `/CreateRoad/CreateMainRoad/attribdelete3` — `attribdelete`
- inputs: 0 ← `resample3`
- parms: `ptdel` = "N curveu"

#### `/CreateRoad/CreateMainRoad/MainCurveIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainCurveOut

#### `/CreateRoad/CreateMainRoad/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../line1/dist")+3` · `points` = 2 · `order` = 2

#### `/CreateRoad/CreateMainRoad/transform2` — `xform`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateMainRoad/sweep2` — `sweep::2.0`
- inputs: 0 ← `MainCurveIn2`; 1 ← `transform2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/CreateRoad/CreateMainRoad/carve1` — `carve`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/CreateMainRoad/EdgeCurvesOut_01` — `null`
- inputs: 0 ← `carve1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateMainRoad/convert2` — `convert`
- inputs: 0 ← `OUT_NURBS_ROAD`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateRoad/CreateMainRoad/attribpromote1` — `attribpromote`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "last"

#### `/CreateRoad/CreateMainRoad/color1` — `color`
- inputs: 0 ← `fuse1`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateMainRoad/attribdelete4` — `attribdelete`
- inputs: 0 ← `attribdelete3`
- parms: `primdel` = Cd

#### `/CreateRoad/CreateMainRoad/attribdelete5` — `attribdelete`
- inputs: 0 ← `color1`
- parms: `ptdel` = "dist id" · `primdel` = Cd

#### `/CreateRoad/CreateMainRoad/ROAD_PROJECT_OUT1` — `null`
- inputs: 0 ← `attribpromote1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateMainRoad/name1` — `name`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = RoadBottom · `name1` = RoadBottom

#### `/CreateRoad/CreateMainRoad/groupdelete1` — `groupdelete`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoad/CreateMainRoad/color2` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `group` = @name=RoadTop · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateMainRoad/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = "@name=RoadBottom @name=RoadSides" · `class` = 3 · `color` = 0.05000000074505806 0.05000000074505806 0.05000000074505806 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateMainRoad/null1` — `null`
- inputs: 0 ← `color3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateMainRoad/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `null1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateMainRoad/switch_UE_Attributes` — `switch`
- inputs: 0 ← `null1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateRoad/CreateMainRoad/output0` — `output` [display, render]
- inputs: 0 ← `switch_UE_Attributes`
- parms: `outputidx` = 0

#### `/CreateRoad/CreateMainRoad/MainCurveIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainCurveOut

#### `/CreateRoad/CreateMainRoad/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../line1/dist")+30` · `points` = 2 · `order` = 2

#### `/CreateRoad/CreateMainRoad/transform3` — `xform`
- inputs: 0 ← `line3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateMainRoad/sweep3` — `sweep::2.0`
- inputs: 0 ← `MainCurveIn3`; 1 ← `transform3`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/CreateRoad/CreateMainRoad/carve2` — `carve`
- inputs: 0 ← `sweep3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/CreateMainRoad/EdgeCurvesOut_02` — `null`
- inputs: 0 ← `carve2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateMainRoad/MainCurveOut` — `null`
- inputs: 0 ← `attribdelete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01` — `subnet`

#### `/CreateRoad/CreateMainRoad/transform4` — `xform`
- inputs: 0 ← `CreateFreewayProfile_01`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateMainRoad/sweep4` — `sweep::2.0`
- inputs: 0 ← `MainCurveIn1`; 1 ← `transform4`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/CreateRoad/CreateMainRoad/add4` — `add`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/CreateRoad/CreateMainRoad/FreewayShape_01_Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"
- spare parms: `copyinput`, `cacheinput`, `SideHeight`, `SideRailThickness`

#### `/CreateRoad/CreateMainRoad/PrincipleMaterials` — `subnet`
- inputs: 0 ← `color3`

#### `/CreateRoad/CreateMainRoad/UE_Materials` — `subnet`
- inputs: 0 ← `color3`

#### `/CreateRoad/CreateMainRoad/switch_MaterialStyle` — `switch`
- inputs: 0 ← `PrincipleMaterials`; 1 ← `UE_Materials`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

### Network `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01` (39 nodes, context Sop)


#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../../FreewayShape_01_Control/SideHeight")` 0

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 ƒ`ch("../add1/pt1y")` 0 · `pt1` = ƒ`ch("../../FreewayShape_01_Control/SideRailThickness")` ƒ`ch("pt0y")` 0

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/convert5` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/color4` — `color`
- inputs: 0 ← `convert5`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/SideOutside1` — `groupcreate`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/convert6` — `convert`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/color5` — `color`
- inputs: 0 ← `convert6`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/SideTop1` — `groupcreate`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt1x")` ƒ`ch("../add2/pt1y")` 0 · `pt1` = ƒ`ch("pt0x")` ƒ`ch("../add2/pt1y") * 0.5` 0

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/convert7` — `convert`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/color6` — `color`
- inputs: 0 ← `convert7`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/SideInside1` — `groupcreate`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt1x")` ƒ`ch("../add2/pt1y") * 0.5` 0 · `weight0` = 0.5853853648181818 · `pt1` = ƒ`ch("../../line1/dist")-(ch("../add3/pt1x")*2)` ƒ`ch("pt0y")` 0

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/resample1` — `resample`
- inputs: 0 ← `add5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/transform5` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/convert4` — `convert`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 4 · `orderu` = 4

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/resample4` — `resample`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 20

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/convert12` — `convert`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `convert12`
- parms: `ptdel` = Pw

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/color7` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/Road` — `groupcreate`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt1x")` ƒ`ch("../add5/pt1y")` 0 · `pt1` = ƒ`ch("pt0x")` ƒ`ch("../add3/pt0y")` 0

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/convert8` — `convert`
- inputs: 0 ← `add6`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/color8` — `color`
- inputs: 0 ← `convert8`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/SideInside2` — `groupcreate`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt1x")` ƒ`ch("../add6/pt1y")` 0 · `pt1` = ƒ`ch("pt0x") + ch("../add2/pt1x")` ƒ`ch("pt0y")` 0

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/convert9` — `convert`
- inputs: 0 ← `add7`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/color9` — `color`
- inputs: 0 ← `convert9`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/SideTop2` — `groupcreate`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/add8` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add7/pt1x")` ƒ`ch("../add7/pt1y")` ƒ`ch("../add7/pt1z")` · `pt1` = ƒ`ch("../add7/pt1x")` 0 ƒ`ch("../add7/pt1z")`

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/convert10` — `convert`
- inputs: 0 ← `add8`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/color10` — `color`
- inputs: 0 ← `convert10`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/SideOutside2` — `groupcreate`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/add9` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add8/pt1x")` ƒ`ch("../add8/pt1y")` ƒ`ch("../add8/pt1z")` · `pt1` = ƒ`ch("../add8/pt1x") - (ch("../add8/pt1x")*.25)` -1 0 · `pt2` = ƒ`(ch("../add8/pt1x")*.25)` ƒ`ch("pt1y")` 0 · `pt3` = 0 0 0

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/convert11` — `convert`
- inputs: 0 ← `add9`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/color11` — `color`
- inputs: 0 ← `convert11`
- parms: `class` = 1 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/Underside` — `groupcreate`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/merge1` — `merge` [display, render]
- inputs: 0 ← `SideOutside1`; 1 ← `SideTop1`; 2 ← `SideInside1`; 3 ← `Road`; 4 ← `SideInside2`; 5 ← `SideTop2`; 6 ← `SideOutside2`; 7 ← `Underside`

#### `/CreateRoad/CreateMainRoad/CreateFreewayProfile_01/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateRoad/CreateMainRoad/PrincipleMaterials` (3 nodes, context Sop)


#### `/CreateRoad/CreateMainRoad/PrincipleMaterials/mats` — `matnet`

#### `/CreateRoad/CreateMainRoad/PrincipleMaterials/material1` — `material` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = "@name=RoadBottom @name=RoadSides" · `shop_materialpath1` = ../mats/Road_Concrete · `group2` = @name=RoadTop · `shop_materialpath2` = ../mats/Road_Asphalt

#### `/CreateRoad/CreateMainRoad/PrincipleMaterials/output0` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

### Network `/CreateRoad/CreateMainRoad/PrincipleMaterials/mats` (2 nodes, context Vop)


#### `/CreateRoad/CreateMainRoad/PrincipleMaterials/mats/Road_Concrete` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateRoad/CreateMainRoad/PrincipleMaterials/mats/Road_Asphalt` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateRoad/CreateMainRoad/UE_Materials` (2 nodes, context Sop)


#### `/CreateRoad/CreateMainRoad/UE_Materials/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = unreal_material · `type1` = "index" · `string1` = relative/path/to/shader/inside/Unreal/project

#### `/CreateRoad/CreateMainRoad/UE_Materials/output0` — `output` [display, render]
- inputs: 0 ← `unreal_material`
- parms: `outputidx` = 0

### Network `/CreateRoad/CreateRoadDetails` (167 nodes, context Sop)

- dots: __dot1 ← attribdelete4 0 1; __dot2 ← attribdelete3 0 1

#### `/CreateRoad/CreateRoadDetails/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateMainRoad/OUT_NURBS_ROAD

#### `/CreateRoad/CreateRoadDetails/carve1` — `carve`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/CreateRoadDetails/resample2` — `resample`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 10 · `dosegs` = "off" · `segs` = 10

#### `/CreateRoad/CreateRoadDetails/CenterLinesIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CenterLinesOut

#### `/CreateRoad/CreateRoadDetails/ReflectorsIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ReflectorsOut

#### `/CreateRoad/CreateRoadDetails/merge10` — `merge`
- inputs: 0 ← `CenterLinesIn`; 1 ← `ReflectorsIn`

#### `/CreateRoad/CreateRoadDetails/attribdelete5` — `attribdelete`
- inputs: 0 ← `merge10`
- parms: `ptdel` = right · `dtldel` = *

#### `/CreateRoad/CreateRoadDetails/groupdelete2` — `groupdelete`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoad/CreateRoadDetails/attribpromote1` — `attribpromote`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateRoad/CreateRoadDetails/normal2` — `normal` [display, render]
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 12 · `origifzero` = "on"

#### `/CreateRoad/CreateRoadDetails/output0` — `output`
- inputs: 0 ← `normal2`
- parms: `outputidx` = 0

#### `/CreateRoad/CreateRoadDetails/facet1` — `facet`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateRoad/CreateRoadDetails/delete1` — `delete`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=3347)]: `group` = " 0 1" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateRoadDetails/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateRoadDetails/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 2 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRoadDetails/transform2` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateRoad/CreateRoadDetails/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../BBOXIN", D_XSIZE)` ƒ`bbox("../BBOXIN", D_YSIZE)` · `t` = ƒ`centroid("../BBOXIN", D_X)` ƒ`centroid("../BBOXIN", D_Y)` ƒ`centroid("../BBOXIN", D_Z)` · `r` = 0 180 0 · `rows` = 2 · `cols` = 50

#### `/CreateRoad/CreateRoadDetails/knife3` — `clip::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 0.2 0 · `dir` = 0 1 0

#### `/CreateRoad/CreateRoadDetails/knife1` — `clip::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 0.2 0 · `dir` = 0 1 0

#### `/CreateRoad/CreateRoadDetails/knife2` — `clip::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`bbox("../BBOXIN", D_YSIZE) - ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/CreateRoad/CreateRoadDetails/grouprange1` — `grouprange`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateRoad/CreateRoadDetails/delete2` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateRoadDetails/knife4` — `clip::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`bbox("../BBOXIN", D_YSIZE) - ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/CreateRoad/CreateRoadDetails/merge1` — `merge`
- inputs: 0 ← `knife3`; 1 ← `delete2`; 2 ← `knife4`

#### `/CreateRoad/CreateRoadDetails/fuse2` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoad/CreateRoadDetails/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRoadDetails/polyframe1` — `polyframe`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=48)]: `N` = N

#### `/CreateRoad/CreateRoadDetails/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 2 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRoadDetails/facet2` — `facet`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateRoad/CreateRoadDetails/foreach_begin2` — `block_begin`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateRoad/CreateRoadDetails/normal1` — `normal`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateRoad/CreateRoadDetails/transform15` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateRoad/CreateRoadDetails/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform15`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/CreateRoad/CreateRoadDetails/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoad/CreateRoadDetails/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateRoad/CreateRoadDetails/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/CreateRoad/CreateRoadDetails/clean1` — `clean`
- inputs: 0 ← `polybevel1`
- parms: `fusepts` = "on" · `orientpoly` = "on" · `fixoverlap` = "on" · `make_manifold` = "on"

#### `/CreateRoad/CreateRoadDetails/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRoad/CreateRoadDetails/transform7` — `xform`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateRoad/CreateRoadDetails/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.3 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRoadDetails/transform5` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateRoad/CreateRoadDetails/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude2/dist")*2` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRoadDetails/transform6` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateRoad/CreateRoadDetails/group1` — `groupcreate`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateRoad/CreateRoadDetails/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2149)]: `group` = group1 · `dist` = 0.2 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0.8 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRoadDetails/transform8` — `xform`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateRoad/CreateRoadDetails/clean2` — `clean`
- inputs: 0 ← `transform8`
- parms: `fusepts` = "on" · `orientpoly` = "on" · `fixoverlap` = "on" · `make_manifold` = "on"

#### `/CreateRoad/CreateRoadDetails/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `clean2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRoad/CreateRoadDetails/transform10` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude3/translatey")+ch("../polyextrude5/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateRoadDetails/merge2` — `merge`
- inputs: 0 ← `uvunwrap2`; 1 ← `transform10`

#### `/CreateRoad/CreateRoadDetails/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateRoad/CreateRoadDetails/switch1` — `switch`
- inputs: 0 ← `transform7`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateRoad/CreateRoadDetails/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoad/CreateRoadDetails/transform4` — `xform`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateRoadDetails/attribdelete1` — `attribdelete`
- inputs: 0 ← `transform4`
- parms: `ptdel` = right · `dtldel` = "coverage numnonpacked"

#### `/CreateRoad/CreateRoadDetails/divide1` — `divide`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreateRoad/CreateRoadDetails/RoadDivider` — `attribcreate::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRoad/CreateRoadDetails/color1` — `color`
- inputs: 0 ← `RoadDivider`
- parms: `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateRoadDetails/IN4` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateRoadDetails/attribwrangle11` — `attribwrangle`
- inputs: 0 ← `IN4`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateRoadDetails/switch_UE_Attributes5` — `switch`
- inputs: 0 ← `IN4`; 1 ← `attribwrangle11`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateRoad/CreateRoadDetails/foreach_end2` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateRoad/CreateRoadDetails/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_end2`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateRoadDetails/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch_UE_Attributes5`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateRoad/CreateRoadDetails/BBOXIN` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateRoadDetails/carve8` — `carve`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/CreateRoadDetails/carve3` — `carve`
- inputs: 0 ← `carve8`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`ch("../carve6/domainu1")` · `secondu` = "on" · `domainu2` = ƒ`ch("../carve6/domainu2")` · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../carve6/divsu")` · `allubreakpoints` = "off"

#### `/CreateRoad/CreateRoadDetails/foreach_begin1` — `block_begin`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateRoad/CreateRoadDetails/resample3` — `resample`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 10 · `dosegs` = "off" · `segs` = 10

#### `/CreateRoad/CreateRoadDetails/carve4` — `carve`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/CreateRoad/CreateRoadDetails/primitive2` — `primitive`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=73)]: `s` = 0.7 0 0.7 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateRoad/CreateRoadDetails/foreach_begin5` — `block_begin`
- inputs: 0 ← `primitive2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/CreateRoad/CreateRoadDetails/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.0762 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRoadDetails/convert4` — `convert`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreateRoad/CreateRoadDetails/uvtexture2` — `texture`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 0.02 1 1

#### `/CreateRoad/CreateRoadDetails/convert3` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 5 · `orderu` = 4

#### `/CreateRoad/CreateRoadDetails/foreach_end5` — `block_end`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/CreateRoad/CreateRoadDetails/transform11` — `xform`
- inputs: 0 ← `foreach_end5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../polyextrude6/translatex")*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateRoadDetails/reverse3` — `reverse`
- inputs: 0 ← `transform11`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateRoadDetails/RoadLines` — `attribcreate::2.0`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRoad/CreateRoadDetails/transform14` — `xform`
- inputs: 0 ← `RoadLines`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateRoadDetails/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateRoad/CreateRoadDetails/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.05 0.000497773289680481 0.05 · `t` = 0 -0.004751113243401051 0 · `divrate` = 2 2 2

#### `/CreateRoad/CreateRoadDetails/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = 0 · `inset` = 0.001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRoadDetails/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.0011199953258037567 · `inset` = ƒ`ch("dist")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreateRoad/CreateRoadDetails/delete3` — `delete`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeFront2 extrudeSide" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateRoadDetails/reverse2` — `reverse`
- inputs: 0 ← `delete3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateRoadDetails/ReflectorBase` — `attribcreate::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRoad/CreateRoadDetails/delete4` — `delete`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeFront2 extrudeSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateRoadDetails/Reflector` — `attribcreate::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRoad/CreateRoadDetails/merge4` — `merge`
- inputs: 0 ← `ReflectorBase`; 1 ← `Reflector`

#### `/CreateRoad/CreateRoadDetails/transform12` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateRoadDetails/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2

#### `/CreateRoad/CreateRoadDetails/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRoad/CreateRoadDetails/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `uvunwrap4`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateRoad/CreateRoadDetails/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateRoad/CreateRoadDetails/merge3` — `merge`
- inputs: 0 ← `uvlayout3`; 1 ← `uvlayout4`

#### `/CreateRoad/CreateRoadDetails/foreach_end1` — `block_end`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateRoad/CreateRoadDetails/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `resample3`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateRoadDetails/transform20` — `xform`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateRoadDetails/merge5` — `merge`
- inputs: 0 ← `ReflectorsIn`; 1 ← `transform20`

#### `/CreateRoad/CreateRoadDetails/carve7` — `carve`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.05 · `secondu` = "on" · `domainu2` = 0.5 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/CreateRoadDetails/carve6` — `carve`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.15 · `secondu` = "on" · `domainu2` = 0.85 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/CreateRoadDetails/foreach_begin3` — `block_begin`
- inputs: 0 ← `carve6`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateRoad/CreateRoadDetails/resample4` — `resample`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 10 · `dosegs` = "off" · `segs` = 10

#### `/CreateRoad/CreateRoadDetails/carve5` — `carve`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/CreateRoad/CreateRoadDetails/primitive3` — `primitive`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=73)]: `s` = 0.7 0 0.7 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateRoad/CreateRoadDetails/foreach_begin4` — `block_begin`
- inputs: 0 ← `primitive3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/CreateRoad/CreateRoadDetails/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.0762 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRoadDetails/convert1` — `convert`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreateRoad/CreateRoadDetails/uvtexture1` — `texture`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 0.02 1 1

#### `/CreateRoad/CreateRoadDetails/convert2` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 5 · `orderu` = 4

#### `/CreateRoad/CreateRoadDetails/foreach_end4` — `block_end`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/CreateRoad/CreateRoadDetails/transform16` — `xform`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../polyextrude10/translatex")*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateRoadDetails/RoadLines1` — `attribcreate::2.0`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRoad/CreateRoadDetails/transform17` — `xform`
- inputs: 0 ← `RoadLines1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateRoadDetails/reverse5` — `reverse`
- inputs: 0 ← `transform17`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateRoadDetails/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `reverse5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateRoad/CreateRoadDetails/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.05 0.000497773289680481 0.05 · `t` = 0 -0.004751113243401051 0 · `divrate` = 2 2 2

#### `/CreateRoad/CreateRoadDetails/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = 0 · `inset` = 0.001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRoadDetails/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.0011199953258037567 · `inset` = ƒ`ch("dist")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreateRoad/CreateRoadDetails/delete6` — `delete`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeFront2 extrudeSide" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateRoadDetails/reverse4` — `reverse`
- inputs: 0 ← `delete6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateRoadDetails/ReflectorBase1` — `attribcreate::2.0`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRoad/CreateRoadDetails/delete5` — `delete`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeFront2 extrudeSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateRoadDetails/Reflector1` — `attribcreate::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRoad/CreateRoadDetails/merge6` — `merge`
- inputs: 0 ← `ReflectorBase1`; 1 ← `Reflector1`

#### `/CreateRoad/CreateRoadDetails/transform19` — `xform`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateRoad/CreateRoadDetails/transform18` — `xform`
- inputs: 0 ← `transform19`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2

#### `/CreateRoad/CreateRoadDetails/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `transform18`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRoad/CreateRoadDetails/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `uvunwrap3`; 1 ← `(__dot2)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateRoad/CreateRoadDetails/uvlayout5` — `uvlayout::3.0`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateRoad/CreateRoadDetails/merge7` — `merge`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout5`

#### `/CreateRoad/CreateRoadDetails/foreach_end3` — `block_end`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/CreateRoad/CreateRoadDetails/merge8` — `merge`
- inputs: 0 ← `foreach_end3`; 1 ← `foreach_end1`

#### `/CreateRoad/CreateRoadDetails/CleanUpNames` — `subnet`
- inputs: 0 ← `merge8`

#### `/CreateRoad/CreateRoadDetails/IN2` — `null`
- inputs: 0 ← `CleanUpNames`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateRoadDetails/attribwrangle9` — `attribwrangle`
- inputs: 0 ← `IN2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateRoadDetails/switch_UE_Attributes3` — `switch`
- inputs: 0 ← `IN2`; 1 ← `attribwrangle9`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateRoad/CreateRoadDetails/color7` — `color`
- inputs: 0 ← `switch_UE_Attributes3`
- parms: `group` = @name=RoadLines · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateRoadDetails/color6` — `color`
- inputs: 0 ← `color7`
- parms: `group` = @name=Reflector · `color` = 1 0.608 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateRoadDetails/color5` — `color`
- inputs: 0 ← `color6`
- parms: `group` = @name=ReflectorBase · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateRoadDetails/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `resample4`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateRoadDetails/switch2` — `switch`
- inputs: 0 ← `merge10`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateRoad/CreateRoadDetails/blast3` — `blast`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "off"

#### `/CreateRoad/CreateRoadDetails/carve9` — `carve`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "on" · `domainu2` = 0.5 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateRoad/CreateRoadDetails/blast4` — `blast`
- inputs: 0 ← `carve9`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "on"

#### `/CreateRoad/CreateRoadDetails/foreach_begin6` — `block_begin`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/CreateRoad/CreateRoadDetails/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.0762 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateRoad/CreateRoadDetails/convert6` — `convert`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreateRoad/CreateRoadDetails/uvtexture3` — `texture`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 0.02 1 1

#### `/CreateRoad/CreateRoadDetails/convert5` — `convert`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 5 · `orderu` = 4

#### `/CreateRoad/CreateRoadDetails/foreach_end6` — `block_end`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/CreateRoad/CreateRoadDetails/reverse1` — `reverse`
- inputs: 0 ← `foreach_end6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateRoad/CreateRoadDetails/RoadCenterLine` — `attribcreate::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRoad/CreateRoadDetails/IN1` — `null`
- inputs: 0 ← `RoadCenterLine`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateRoadDetails/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateRoadDetails/switch_UE_Attributes2` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateRoad/CreateRoadDetails/color8` — `color`
- inputs: 0 ← `switch_UE_Attributes2`
- parms: `group` = @name=Reflector · `color` = 1 0.608 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateRoad/CreateRoadDetails/attribdelete3` — `attribdelete`
- inputs: 0 ← `attribwrangle3`
- parms: `vtxdel` = uv

#### `/CreateRoad/CreateRoadDetails/attribdelete4` — `attribdelete`
- inputs: 0 ← `attribwrangle2`
- parms: `vtxdel` = uv

#### `/CreateRoad/CreateRoadDetails/mats` — `matnet`

#### `/CreateRoad/CreateRoadDetails/IN3` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateRoadDetails/attribwrangle10` — `attribwrangle`
- inputs: 0 ← `IN3`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateRoad/CreateRoadDetails/switch_UE_Attributes4` — `switch`
- inputs: 0 ← `IN3`; 1 ← `attribwrangle10`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateRoad/CreateRoadDetails/CenterLinesOut` — `null`
- inputs: 0 ← `color8`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateRoadDetails/ReflectorsOut` — `null`
- inputs: 0 ← `color5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRoad/CreateRoadDetails/CleanUpNames` (9 nodes, context Sop)


#### `/CreateRoad/CreateRoadDetails/CleanUpNames/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateRoadDetails/CleanUpNames/delete1` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=Reflector @name=Reflector1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateRoadDetails/CleanUpNames/Reflector` — `attribcreate::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRoad/CreateRoadDetails/CleanUpNames/delete2` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=ReflectorBase @name=ReflectorBase1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateRoadDetails/CleanUpNames/ReflectorBase` — `attribcreate::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRoad/CreateRoadDetails/CleanUpNames/delete3` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = "@name=RoadLines @name=RoadLines1" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateRoadDetails/CleanUpNames/RoadLines` — `attribcreate::2.0`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateRoad/CreateRoadDetails/CleanUpNames/merge1` — `merge` [display, render]
- inputs: 0 ← `Reflector`; 1 ← `ReflectorBase`; 2 ← `RoadLines`

#### `/CreateRoad/CreateRoadDetails/CleanUpNames/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateRoad/CreateRoadDetails/mats` (3 nodes, context Vop)


#### `/CreateRoad/CreateRoadDetails/mats/Lines` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateRoad/CreateRoadDetails/mats/Reflectors` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateRoad/CreateRoadDetails/mats/Metal` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateRoad/CreateMainRoad_02` (22 nodes, context Sop)

- dots: __dot1 ← polyextrude1 0 1

#### `/CreateRoad/CreateMainRoad_02/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../MainRoadOut

#### `/CreateRoad/CreateMainRoad_02/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "quadcut"

#### `/CreateRoad/CreateMainRoad_02/unpack2` — `unpack`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=8)]: `group` = "" · `limit_iterations` = "on" · `iterations` = 1 · `detail_attributes` = "detail" · `transfer_attributes` = "" · `transfer_groups` = "" · `apply_style_sheets` = "off" · `scene_style_sheet` = "" · `obj_style_sheet` = "" · `dotransform` = "on" · `convertpolysoup` = "off"

#### `/CreateRoad/CreateMainRoad_02/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `unpack2`
- parms [defaults: consensus(n=744)]: `splitloc` = 2423e0:0.545034 · `pathtype` = "quadcut"

#### `/CreateRoad/CreateMainRoad_02/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 2423e2:0.833636 · `pathtype` = "quadcut"

#### `/CreateRoad/CreateMainRoad_02/blast1` — `blast`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=1024)]: `group` = "3231 3233 3235 3237 3239 3241 3243 3245 3247 3249 3251 3253 3255 3257 3259 3261 3263 3265 3267 3269 3271 3273 3275 3277 3279 3281 3283 3285 3287 3289 3291 3293 3295 3297 3299 3301 3303 3305 3307 3309 3311 3313 3315 3317 3319 3321 3323 3325 3327 3329 3331 3333 3335 3337 3339 3341 3343 3345 3347 3349 3351 3353 3355 3357 3359 3361 3363 3365 3367 3369 3371 3373 3375 3377 3379 3381 3383 3385 3387 3389 3391 3393 3395 3397 3399 3401 3403 3405 3407 3409 3411 3413 3415 3417 3419 3421 3423 3425 3427 3429 3431 3433 3435 3437 3439 3441 3443 3445 3447 3449 3451 3453 3455 3457 3459 3461 3463 3465 3467 3469 3471 3473 3475 3477 3479 3481 3483 3485 3487 3489 3491 3493 3495 3497 3499 3501 3503 3505 3507 3509 3511 3513 3515 3517 3519 3521 3523 3525 3527 3529 3531 3533 3535 3537 3539 3541 3543 3545 3547 3549 3551 3553 3555 3557 3559 3561 3563 3565 3567 3569 3571 3573 3575 3577 3579 3581 3583 3585 3587 3589 3591 3593 3595 3597 3599 3601 3603 3605 3607 3609 3611 3613 3615 3617 3619 3621 3623 3625 3627 3629 3631 3633 3635 3637 3639 3641 3643 3645 3647 3649 3651 3653 3655 3657 3659 3661 3663 3665 3667 3669 3671 3673 3675 3677 3679 3681 3683 3685 3687 3689 3691 3693 3695 3697 3699 3701 3703 3705 3707 3709 3711 3713 3715 3717 3719 3721 3723 3725 3727 3729 3731 3733 3735 3737 3739 3741 3743 3745 3747 3749 3751 3753 3755 3757 3759 3761 3763 3765 3767 3769 3771 3773 3775 3777 3779 3781 3783 3785 3787 3789 3791 3793 3795 3797 3799 3801 3803 3805 3807 3809 3811 3813 3815 3817 3819 3821 3823 3825 3827 3829 3831 3833 3835 3837 3839 3841 3843 3845 3847 3849 3851 3853 3855 3857 3859 3861 3863 3865 3867 3869 3871 3873 3875 3877 3879 3881 3883 3885 3887 3889 3891 3893 3895 3897 3899 3901 3903 3905 3907 3909 3911 3913 3915 3917 3919 3921 3923 3925 3927 3929 3931 3933 3935 3937 3939 3941 3943 3945 3947 3949 3951 3953 3955 3957 3959 3961 3963 3965 3967 3969 3971 3973 3975 3977 3979 3981 3983 3985 3987 3989 3991 3993 3995 3997 3999 4001 4003 4005 4007 4009 4011 4013 4015 4017 4019 4021 4023 4025 4027 4029 4031 4033 4035 4037 4039 4041 4043 4045 4047 4049 4051 4053 4055 4057 4059 4061 4063 4065 4067 4069 4071 4073 4075 4077 4079 4081 4083 4085 4087 4089 4091 4093 4095 4097 4099 4101 4103 4105 4107 4109 4111 4113 4115 4117 4119 4121 4123 4125 4127 4129 4131 4133 4135 4137 4139 4141 4143 4145 4147 4149 4151 4153 4155 4157 4159 4161 4163 4165 4167 4169 4171 4173 4175 4177 4179 4181 4183 4185 4187 4189 4191 4193 4195 4197 4199 4201 4203 4205 4207 4209 4211 4213 4215 4217 4219 4221 4223 4225 4227 4229 4231 4233 4235 4237 4239 4241 4243 4245 4247 4249 4251 4253 4255 4257 4259 4261 4263 4265 4267 4269 4271 4273 4275 4277 4279 4281 4283 4285 4287 4289 4291 4293 4295 4297 4299 4301 4303 4305 4307 4309 4311 4313 4315 4317 4319 4321 4323 4325 4327 4329 4331 4333 4335 4337 4339 4341 4343 4345 4347 4349 4351 4353 4355 4357 4359 4361 4363 4365 4367 4369 4371 4373 4375 4377 4379 4381 4383 4385 4387 4389 4391 4393 4395 4397 4399 4401 4403 4405 4407 4409 4411 4413 4415 4417 4419 4421 4423 4425 4427 4429 4431 4433 4435 4437 4439 4441 4443 4445 4447 4449 4451 4453 4455 4457 4459 4461 4463 4465 4467 4469 4471 4473 4475 4477 4479 4481 4483 4485 4487 4489 4491 4493 4495 4497 4499 4501 4503 4505 4507 4509 4511 4513 4515 4517 4519 4521 4523 4525 4527 4529 4531 4533 4535 4537 4539 4541 4543 4545 4547 4549 4551 4553 4555 4557 4559 4561 4563 4565 4567 4569 4571 4573 4575 4577 4579 4581 4583 4585 4587 4589 4591 4593 4595 4597 4599 4601 4603 4605 4607 4609 4611 4613 4615 4617 4619 4621 4623 4625 4627 4629 4631 4633 4635 4637 4639 4641 4643 4645 4647 4649 4651 4653 4655 4657 4659 4661 4663 4665 4667 4669 4671 4673 4675 4677 4679 4681 4683 4685 4687 4689 4691 4693 4695 4697 4699 4701 4703 4705 4707 4709 4711 4713 4715 4717 4719 4721 4723 4725 4727 4729 4731 4733 4735 4737 4739 4741 4743 4745 4747 4749 4751 4753 4755 4757 4759 4761 4763 4765 4767 4769 4771 4773 4775 4777 4779 4781 4783 4785 4787 4789 4791 4793 4795 4797 4799 4801 4803 4805 4807 4809 4811 4813 4815 4817 4819 4821 4823 4825 4827 4829 4831 4833 4835 4837 4839 4841 4843" · `negate` = "off"

#### `/CreateRoad/CreateMainRoad_02/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 0-807 · `negate` = "off"

#### `/CreateRoad/CreateMainRoad_02/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=160)]: `group` = "p3230-3231 p1614-1615"

#### `/CreateRoad/CreateMainRoad_02/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=2149)]: `group` = "p4846-6463-6462-6461-6460-6459-6458-6457-6456-6455-6454-6453-6452-6451-6450-6449-6448-6447-6446-6445-6444-6443-6442-6441-6440-6439-6438-6437-6436-6435-6434-6433-6432-6431-6430-6429-6428-6427-6426-6425-6424-6423-6422-6421-6420-6419-6418-6417-6416-6415-6414-6413-6412-6411-6410-6409-6408-6407-6406-6405-6404-6403-6402-6401-6400-6399-6398-6397-6396-6395-6394-6393-6392-6391-6390-6389-6388-6387-6386-6385-6384-6383-6382-6381-6380-6379-6378-6377-6376-6375-6374-6373-6372-6371-6370-6369-6368-6367-6366-6365-6364-6363-6362-6361-6360-6359-6358-6357-6356-6355-6354-6353-6352-6351-6350-6349-6348-6347-6346-6345-6344-6343-6342-6341-6340-6339-6338-6337-6336-6335-6334-6333-6332-6331-6330-6329-6328-6327-6326-6325-6324-6323-6322-6321-6320-6319-6318-6317-6316-6315-6314-6313-6312-6311-6310-6309-6308-6307-6306-6305-6304-6303-6302-6301-6300-6299-6298-6297-6296-6295-6294-6293-6292-6291-6290-6289-6288-6287-6286-6285-6284-6283-6282-6281-6280-6279-6278-6277-6276-6275-6274-6273-6272-6271-6270-6269-6268-6267-6266-6265-6264-6263-6262-6261-6260-6259-6258-6257-6256-6255-6254-6253-6252-6251-6250-6249-6248-6247-6246-6245-6244-6243-6242-6241-6240-6239-6238-6237-6236-6235-6234-6233-6232-6231-6230-6229-6228-6227-6226-6225-6224-6223-6222-6221-6220-6219-6218-6217-6216-6215-6214-6213-6212-6211-6210-6209-6208-6207-6206-6205-6204-6203-6202-6201-6200-6199-6198-6197-6196-6195-6194-6193-6192-6191-6190-6189-6188-6187-6186-6185-6184-6183-6182-6181-6180-6179-6178-6177-6176-6175-6174-6173-6172-6171-6170-6169-6168-6167-6166-6165-6164-6163-6162-6161-6160-6159-6158-6157-6156-6155-6154-6153-6152-6151-6150-6149-6148-6147-6146-6145-6144-6143-6142-6141-6140-6139-6138-6137-6136-6135-6134-6133-6132-6131-6130-6129-6128-6127-6126-6125-6124-6123-6122-6121-6120-6119-6118-6117-6116-6115-6114-6113-6112-6111-6110-6109-6108-6107-6106-6105-6104-6103-6102-6101-6100-6099-6098-6097-6096-6095-6094-6093-6092-6091-6090-6089-6088-6087-6086-6085-6084-6083-6082-6081-6080-6079-6078-6077-6076-6075-6074-6073-6072-6071-6070-6069-6068-6067-6066-6065-6064-6063-6062-6061-6060-6059-6058-6057-6056-6055-6054-6053-6052-6051-6050-6049-6048-6047-6046-6045-6044-6043-6042-6041-6040-6039-6038-6037-6036-6035-6034-6033-6032-6031-6030-6029-6028-6027-6026-6025-6024-6023-6022-6021-6020-6019-6018-6017-6016-6015-6014-6013-6012-6011-6010-6009-6008-6007-6006-6005-6004-6003-6002-6001-6000-5999-5998-5997-5996-5995-5994-5993-5992-5991-5990-5989-5988-5987-5986-5985-5984-5983-5982-5981-5980-5979-5978-5977-5976-5975-5974-5973-5972-5971-5970-5969-5968-5967-5966-5965-5964-5963-5962-5961-5960-5959-5958-5957-5956-5955-5954-5953-5952-5951-5950-5949-5948-5947-5946-5945-5944-5943-5942-5941-5940-5939-5938-5937-5936-5935-5934-5933-5932-5931-5930-5929-5928-5927-5926-5925-5924-5923-5922-5921-5920-5919-5918-5917-5916-5915-5914-5913-5912-5911-5910-5909-5908-5907-5906-5905-5904-5903-5902-5901-5900-5899-5898-5897-5896-5895-5894-5893-5892-5891-5890-5889-5888-5887-5886-5885-5884-5883-5882-5881-5880-5879-5878-5877-5876-5875-5874-5873-5872-5871-5870-5869-5868-5867-5866-5865-5864-5863-5862-5861-5860-5859-5858-5857-5856-5855-5854-5853-5852-5851-5850-5849-5848-5847-5846-5845-5844-5843-5842-5841-5840-5839-5838-5837-5836-5835-5834-5833-5832-5831-5830-5829-5828-5827-5826-5825-5824-5823-5822-5821-5820-5819-5818-5817-5816-5815-5814-5813-5812-5811-5810-5809-5808-5807-5806-5805-5804-5803-5802-5801-5800-5799-5798-5797-5796-5795-5794-5793-5792-5791-5790-5789-5788-5787-5786-5785-5784-5783-5782-5781-5780-5779-5778-5777-5776-5775-5774-5773-5772-5771-5770-5769-5768-5767-5766-5765-5764-5763-5762-5761-5760-5759-5758-5757-5756-5755-5754-5753-5752-5751-5750-5749-5748-5747-5746-5745-5744-5743-5742-5741-5740-5739-5738-5737-5736-5735-5734-5733-5732-5731-5730-5729-5728-5727-5726-5725-5724-5723-5722-5721-5720-5719-5718-5717-5716-5715-5714-5713-5712-5711-5710-5709-5708-5707-5706-5705-5704-5703-5702-5701-5700-5699-5698-5697-5696-5695-5694-5693-5692-5691-5690-5689-5688-5687-5686-5685-5684-5683-5682-5681-5680-5679-5678-5677-5676-5675-5674-5673-5672-5671-5670-5669-5668-5667-5666-5665-5664-5663-5662-5661-5660-5659-5658-5656-5657-3232 p3233-4849-4848-4850-4851-4852-4853-4854-4855-4856-4857-4858-4859-4860-4861-4862-4863-4864-4865-4866-4867-4868-4869-4870-4871-4872-4873-4874-4875-4876-4877-4878-4879-4880-4881-4882-4883-4884-4885-4886-4887-4888-4889-4890-4891-4892-4893-4894-4895-4896-4897-4898-4899-4900-4901-4902-4903-4904-4905-4906-4907-4908-4909-4910-4911-4912-4913-4914-4915-4916-4917-4918-4919-4920-4921-4922-4923-4924-4925-4926-4927-4928-4929-4930-4931-4932-4933-4934-4935-4936-4937-4938-4939-4940-4941-4942-4943-4944-4945-4946-4947-4948-4949-4950-4951-4952-4953-4954-4955-4956-4957-4958-4959-4960-4961-4962-4963-4964-4965-4966-4967-4968-4969-4970-4971-4972-4973-4974-4975-4976-4977-4978-4979-4980-4981-4982-4983-4984-4985-4986-4987-4988-4989-4990-4991-4992-4993-4994-4995-4996-4997-4998-4999-5000-5001-5002-5003-5004-5005-5006-5007-5008-5009-5010-5011-5012-5013-5014-5015-5016-5017-5018-5019-5020-5021-5022-5023-5024-5025-5026-5027-5028-5029-5030-5031-5032-5033-5034-5035-5036-5037-5038-5039-5040-5041-5042-5043-5044-5045-5046-5047-5048-5049-5050-5051-5052-5053-5054-5055-5056-5057-5058-5059-5060-5061-5062-5063-5064-5065-5066-5067-5068-5069-5070-5071-5072-5073-5074-5075-5076-5077-5078-5079-5080-5081-5082-5083-5084-5085-5086-5087-5088-5089-5090-5091-5092-5093-5094-5095-5096-5097-5098-5099-5100-5101-5102-5103-5104-5105-5106-5107-5108-5109-5110-5111-5112-5113-5114-5115-5116-5117-5118-5119-5120-5121-5122-5123-5124-5125-5126-5127-5128-5129-5130-5131-5132-5133-5134-5135-5136-5137-5138-5139-5140-5141-5142-5143-5144-5145-5146-5147-5148-5149-5150-5151-5152-5153-5154-5155-5156-5157-5158-5159-5160-5161-5162-5163-5164-5165-5166-5167-5168-5169-5170-5171-5172-5173-5174-5175-5176-5177-5178-5179-5180-5181-5182-5183-5184-5185-5186-5187-5188-5189-5190-5191-5192-5193-5194-5195-5196-5197-5198-5199-5200-5201-5202-5203-5204-5205-5206-5207-5208-5209-5210-5211-5212-5213-5214-5215-5216-5217-5218-5219-5220-5221-5222-5223-5224-5225-5226-5227-5228-5229-5230-5231-5232-5233-5234-5235-5236-5237-5238-5239-5240-5241-5242-5243-5244-5245-5246-5247-5248-5249-5250-5251-5252-5253-5254-5255-5256-5257-5258-5259-5260-5261-5262-5263-5264-5265-5266-5267-5268-5269-5270-5271-5272-5273-5274-5275-5276-5277-5278-5279-5280-5281-5282-5283-5284-5285-5286-5287-5288-5289-5290-5291-5292-5293-5294-5295-5296-5297-5298-5299-5300-5301-5302-5303-5304-5305-5306-5307-5308-5309-5310-5311-5312-5313-5314-5315-5316-5317-5318-5319-5320-5321-5322-5323-5324-5325-5326-5327-5328-5329-5330-5331-5332-5333-5334-5335-5336-5337-5338-5339-5340-5341-5342-5343-5344-5345-5346-5347-5348-5349-5350-5351-5352-5353-5354-5355-5356-5357-5358-5359-5360-5361-5362-5363-5364-5365-5366-5367-5368-5369-5370-5371-5372-5373-5374-5375-5376-5377-5378-5379-5380-5381-5382-5383-5384-5385-5386-5387-5388-5389-5390-5391-5392-5393-5394-5395-5396-5397-5398-5399-5400-5401-5402-5403-5404-5405-5406-5407-5408-5409-5410-5411-5412-5413-5414-5415-5416-5417-5418-5419-5420-5421-5422-5423-5424-5425-5426-5427-5428-5429-5430-5431-5432-5433-5434-5435-5436-5437-5438-5439-5440-5441-5442-5443-5444-5445-5446-5447-5448-5449-5450-5451-5452-5453-5454-5455-5456-5457-5458-5459-5460-5461-5462-5463-5464-5465-5466-5467-5468-5469-5470-5471-5472-5473-5474-5475-5476-5477-5478-5479-5480-5481-5482-5483-5484-5485-5486-5487-5488-5489-5490-5491-5492-5493-5494-5495-5496-5497-5498-5499-5500-5501-5502-5503-5504-5505-5506-5507-5508-5509-5510-5511-5512-5513-5514-5515-5516-5517-5518-5519-5520-5521-5522-5523-5524-5525-5526-5527-5528-5529-5530-5531-5532-5533-5534-5535-5536-5537-5538-5539-5540-5541-5542-5543-5544-5545-5546-5547-5548-5549-5550-5551-5552-5553-5554-5555-5556-5557-5558-5559-5560-5561-5562-5563-5564-5565-5566-5567-5568-5569-5570-5571-5572-5573-5574-5575-5576-5577-5578-5579-5580-5581-5582-5583-5584-5585-5586-5587-5588-5589-5590-5591-5592-5593-5594-5595-5596-5597-5598-5599-5600-5601-5602-5603-5604-5605-5606-5607-5608-5609-5610-5611-5612-5613-5614-5615-5616-5617-5618-5619-5620-5621-5622-5623-5624-5625-5626-5627-5628-5629-5630-5631-5632-5633-5634-5635-5636-5637-5638-5639-5640-5641-5642-5643-5644-5645-5646-5647-5648-5649-5650-5651-5652-5653-5654-5655-4847" · `dist` = 0 · `inset` = 0.6 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -1 0 · `pivot` = -24.272357940673828 -0.32227611541748047 1188.7551658153534 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreateRoad/CreateMainRoad_02/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateMainRoad_02/delete2` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateRoad/CreateMainRoad_02/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=385)]: `group` = !* · `grouptype` = "edges" · `offset` = 0 · `filletshape` = "round" · `divisions` = 1

#### `/CreateRoad/CreateMainRoad_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateRoad/CreateMainRoad_02/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = "RoadSides "

#### `/CreateRoad/CreateMainRoad_02/merge5` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `delete1`

#### `/CreateRoad/CreateMainRoad_02/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateRoad/CreateMainRoad_02/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateRoad/CreateMainRoad_02/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.03 · `filletshape` = "round" · `divisions` = 6

#### `/CreateRoad/CreateMainRoad_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateRoad/CreateMainRoad_02/material1` — `material` [display, render]
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = "@name=RoadBottom @name=RoadSides" · `shop_materialpath1` = ../mats/Road_Concrete · `group2` = @name=RoadTop · `shop_materialpath2` = ../mats/Road_Asphalt

#### `/CreateRoad/CreateMainRoad_02/output0` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/CreateRoad/CreateMainRoad_02/mats` — `matnet`

### Network `/CreateRoad/CreateMainRoad_02/mats` (2 nodes, context Vop)


#### `/CreateRoad/CreateMainRoad_02/mats/Road_Concrete` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateRoad/CreateMainRoad_02/mats/Road_Asphalt` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateHighway` (38 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`

#### `/CreateHighway/StreetCurves` — `subnet`

#### `/CreateHighway/CreateRailSupport` — `subnet`

#### `/CreateHighway/RailSupportOut` — `null`
- inputs: 0 ← `CreateRailSupport`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateRailCurve` — `subnet`

#### `/CreateHighway/RailCurveOut` — `null`
- inputs: 0 ← `CreateRailCurve`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/SideRailsCurves` — `subnet`

#### `/CreateHighway/SideRailsCurvesOut` — `null`
- inputs: 0 ← `SideRailsCurves`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/StreetCurvesOut` — `null`
- inputs: 0 ← `StreetCurves`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateUtilityPoles` — `subnet`

#### `/CreateHighway/CreateSideRails` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `side_rails_adjy` = 0.25
- spare parms: `label1`, `side_rails_adjy`, `label2`, `label3`, `label4`

#### `/CreateHighway/CreateSidePosts` — `subnet`
- parms [defaults: consensus(n=1877)]: `label1` = "Sub-Network Input #1" · `label2` = "Sub-Network Input #2" · `label3` = "Sub-Network Input #3" · `label4` = "Sub-Network Input #4" · `post_adj1` = 0.367 · `post_adj2` = -0.3 · `post_adj3` = 0.35 · `post_adj4` = -0.336
- spare parms: `label1`, `label2`, `label3`, `label4`, `post_adj1`, `post_adj2`, `post_adj3`, `post_adj4`

#### `/CreateHighway/CreateMainRoad` — `subnet` [display, render]

#### `/CreateHighway/CreateFreewayDetails` — `subnet`

#### `/CreateHighway/CreateMainRoad_02` — `subnet`

#### `/CreateHighway/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainRoadOut

#### `/CreateHighway/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SideRailsOut

#### `/CreateHighway/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SidePostsOut

#### `/CreateHighway/MainRoadOut` — `null`
- inputs: 0 ← `CreateMainRoad`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/SideRailsOut` — `null`
- inputs: 0 ← `CreateSideRails`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/SidePostsOut` — `null`
- inputs: 0 ← `CreateSidePosts`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/UtilityPolesOut` — `null`
- inputs: 0 ← `CreateUtilityPoles`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UtilityPolesOut

#### `/CreateHighway/merge3` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/CreateHighway/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `merge3`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateHighway/merge4` — `merge`
- inputs: 0 ← `switch1`; 1 ← `object_merge3`

#### `/CreateHighway/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `merge4`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateHighway/merge2` — `merge`
- inputs: 0 ← `switch2`; 1 ← `object_merge4`

#### `/CreateHighway/switch_ADD_UT_POLES` — `switch`
- inputs: 0 ← `switch2`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../RD_AddUtilPoles")`

#### `/CreateHighway/AddFreewayDetails` — `null`
- inputs: 0 ← `CreateFreewayDetails`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../AddFreewayDetails

#### `/CreateHighway/merge1` — `merge`
- inputs: 0 ← `switch_ADD_UT_POLES`; 1 ← `object_merge5`

#### `/CreateHighway/switch_AddFreewayDetails` — `switch`
- inputs: 0 ← `switch_ADD_UT_POLES`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateHighway/MainRoadOut_02` — `null`
- inputs: 0 ← `CreateMainRoad_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/pack1` — `pack`
- inputs: 0 ← `switch_AddFreewayDetails`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = "" · `transfer_groups` = ""

#### `/CreateHighway/switch5` — `switch`
- inputs: 0 ← `switch_AddFreewayDetails`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../Pack")`

#### `/CreateHighway/output0` — `output`
- inputs: 0 ← `switch5`
- parms: `outputidx` = 0

#### `/CreateHighway/null1` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/output1` — `output`
- inputs: 0 ← `null1`
- parms: `outputidx` = 1

### Network `/CreateHighway/StreetCurves` (15 nodes, context Sop)


#### `/CreateHighway/StreetCurves/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateMainRoad/OUT_NURBS_ROAD

#### `/CreateHighway/StreetCurves/carve1` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.05 · `secondu` = "on" · `domainu2` = 0.95 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 3 · `allubreakpoints` = "off"

#### `/CreateHighway/StreetCurves/delete1` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/StreetCurves/color1` — `color`
- inputs: 0 ← `delete1`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/StreetCurves/carve3` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "on" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateHighway/StreetCurves/carve4` — `carve`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.955 · `firstv` = "off" · `domainv1` = 0 · `secondv` = "off" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateHighway/StreetCurves/color2` — `color`
- inputs: 0 ← `carve4`
- parms: `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/StreetCurves/delete2` — `delete`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateHighway/StreetCurves/color3` — `color`
- inputs: 0 ← `delete2`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/StreetCurves/MAIN_CENTER_LINE_OUT` — `null`
- inputs: 0 ← `color1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/StreetCurves/OUTER_LINE_OUT` — `null` [display, render]
- inputs: 0 ← `color3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/StreetCurves/MAIN_CENTER_LINE_OUT1` — `null`
- inputs: 0 ← `color2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/StreetCurves/merge1` — `merge`
- inputs: 0 ← `OUTER_LINE_OUT`; 1 ← `MAIN_CENTER_LINE_OUT`; 2 ← `MAIN_CENTER_LINE_OUT1`

#### `/CreateHighway/StreetCurves/transform1` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/StreetCurves/STREET_CURVES_OUT` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateHighway/CreateRailSupport` (6 nodes, context Sop)


#### `/CreateHighway/CreateRailSupport/subnet1` — `subnet`

#### `/CreateHighway/CreateRailSupport/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=385)]: `group` = "p5-1 p6-2 p0-4 p7-3 p1-0 p2-1 p3-2 p0-3 p4-5-8 p4-9 p6-7 p11-10 p11-7 p12-11 p9-8 p12-9 p13-12 p6-10 p13-8 p10-13" · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/CreateHighway/CreateRailSupport/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateHighway/CreateRailSupport/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateHighway/CreateRailSupport/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SideSupportPost

#### `/CreateHighway/CreateRailSupport/output0` — `output` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

### Network `/CreateHighway/CreateRailSupport/subnet1` (6 nodes, context Sop)


#### `/CreateHighway/CreateRailSupport/subnet1/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 0.2 0.5 0.2 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/CreateHighway/CreateRailSupport/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2149)]: `group` = 5 · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateRailSupport/subnet1/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = 7 · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateRailSupport/subnet1/edit1` — `edit`
- inputs: 0 ← `polyextrude2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 11 · `grouptype` = "points" · `t` = 0 -0.19999998807907104 0 · `s` = 1 1 1 · `p` = -0.10000000149011612 0.44999998807907104 -0.10000000149011612 · `leadislandhint` = 11 · `distmetric` = "surface"

#### `/CreateHighway/CreateRailSupport/subnet1/transform2` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateRailSupport/subnet1/fuse1` — `fuse::2.0` [display, render]
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

### Network `/CreateHighway/CreateRailCurve` (5 nodes, context Sop)


#### `/CreateHighway/CreateRailCurve/curve1` — `curve`
- extra files (locked/stashed data?): curve1.data
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0.7,0,0 1,0,0 1,-0.3,0 1,-0.6,0 0.7,-0.8,0 0.7,-1.1,0 0.7,-1.4,0 1,-1.7,0 1,-2,0 1,-2.3,0 0.7,-2.6,0 0.7,-2.9,0 0.7,-3.3,0 1,-3.6,0 1,-3.9,0 1,-4.2,0 0.7,-4.5,0 " · `close` = "off"

#### `/CreateHighway/CreateRailCurve/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0 · `grouptype` = "points" · `t` = 0 0.30000001192092896 0 · `s` = 1 1 1 · `p` = 0.699999988079071 0 0 · `leadislandhint` = 0 · `distmetric` = "surface"

#### `/CreateHighway/CreateRailCurve/transform3` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateRailCurve/transform4` — `xform` [display, render]
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.13 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.14

#### `/CreateHighway/CreateRailCurve/output0` — `output`
- inputs: 0 ← `transform4`
- parms: `outputidx` = 0

### Network `/CreateHighway/SideRailsCurves` (22 nodes, context Sop)


#### `/CreateHighway/SideRailsCurves/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../MasterCurveIn

#### `/CreateHighway/SideRailsCurves/sweep1` — `sweep::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "ribbon" · `cols` = 1 · `width` = ƒ`ch("../../CreateMainRoad/line1/dist") - 2.0` · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateHighway/SideRailsCurves/measure1` — `measure::2.0`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=21)]: `grouptype` = "points" · `measure` = "curvature" · `curvaturetype` = "gaussian" · `width` = 1 · `attribname` = curvature · `usetotalattrib` = "on" · `totalattribname` = totalcurvature · `bakeintooutput` = "on" · `useremaprange` = "on" · `colorramp2c` = 0 0 0

#### `/CreateHighway/SideRailsCurves/add1` — `add`
- inputs: 0 ← `measure1`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 0 · `add` = "skip" · `closedall` = "off"

#### `/CreateHighway/SideRailsCurves/CurvatureBasedDeletes` — `attribwrangle`
- inputs: 0 ← `add1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/SideRailsCurves/switch1` — `switch`
- inputs: 0 ← `add1`; 1 ← `CurvatureBasedDeletes`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateHighway/SideRailsCurves/delete3` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateHighway/SideRailsCurves/Curve0` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/SideRailsCurves/delete4` — `delete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/SideRailsCurves/Curve1` — `groupcreate`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/SideRailsCurves/merge2` — `merge`
- inputs: 0 ← `Curve0`; 1 ← `Curve1`

#### `/CreateHighway/SideRailsCurves/convertline1` — `convertline`
- inputs: 0 ← `merge2`
- parms: `sepparm2` =  · `remove` = "on" · `sepparm` =  · `computelength` = "off"

#### `/CreateHighway/SideRailsCurves/attribpromote1` — `attribpromote`
- inputs: 0 ← `convertline1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "mean"

#### `/CreateHighway/SideRailsCurves/groupexpression1` — `groupexpression`
- inputs: 0 ← `attribpromote1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = Green · `snippet1` = "@Cd.g > .3" · `mergeop1` = "replace"

#### `/CreateHighway/SideRailsCurves/groupexpression2` — `groupexpression`
- inputs: 0 ← `groupexpression1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = Red · `snippet1` = "@Cd.r > .3" · `mergeop1` = "replace"

#### `/CreateHighway/SideRailsCurves/delete1` — `delete`
- inputs: 0 ← `groupexpression2`
- parms [defaults: consensus(n=3347)]: `group` = Green · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/SideRailsCurves/delete2` — `delete`
- inputs: 0 ← `groupexpression2`
- parms [defaults: consensus(n=3347)]: `group` = Red · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/SideRailsCurves/merge1` — `merge`
- inputs: 0 ← `delete1`; 1 ← `delete2`

#### `/CreateHighway/SideRailsCurves/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `primdel` = Cd

#### `/CreateHighway/SideRailsCurves/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = "Green Red"

#### `/CreateHighway/SideRailsCurves/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

#### `/CreateHighway/SideRailsCurves/OUT` — `null`
- inputs: 0 ← `output0`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateHighway/CreateUtilityPoles` (8 nodes, context Sop)


#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires` — `subnet`

#### `/CreateHighway/CreateUtilityPoles/output0` — `output`
- inputs: 0 ← `AssemblePolesAndWires`
- parms: `outputidx` = 0

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles` — `subnet` [display, render]

#### `/CreateHighway/CreateUtilityPoles/UtilityPoleOut` — `null`
- inputs: 0 ← `CreateUtilityPoles`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateUtilityPoles/CreateWires` — `subnet`

#### `/CreateHighway/CreateUtilityPoles/WiresOut` — `null`
- inputs: 0 ← `CreateWires`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateUtilityPoles/WirePointsLeftOut` — `null`
- inputs: 0 ← `CreateUtilityPoles` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateUtilityPoles/WirePointsRightOut` — `null`
- inputs: 0 ← `CreateUtilityPoles` (out 2)
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires` (22 nodes, context Sop)

- network boxes: `__netbox1`

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/mats` — `matnet`

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WiresOut

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `object_merge2`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `Wires` = ƒ`ch("../../../Wires")` · `Wires1pos` = ƒ`ch("../../../Wires1pos")` · `Wires1c` = ƒ`ch("../../../Wires1cr")` ƒ`ch("../../../Wires1cg")` ƒ`ch("../../../Wires1cb")` · `Wires1interp` = ƒ`ch("../../../Wires1interp")`
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `seed_Wires`, `Wires`, `vex_strictvariables`

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribwrangle5`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/attribdelete2` — `attribdelete`
- inputs: 0 ← `attribpromote1`
- parms: `ptdel` = "N bld_id dist id tangentu colorid" · `vtxdel` = uv1 · `dtldel` = *

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/divide1` — `divide`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/switch1` — `switch`
- inputs: 0 ← `attribdelete2`; 1 ← `divide1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/pack1` — `pack`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = ""

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../UtilityPoleOut

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/delete2` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = wire_pt · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete2`
- parms: `ptdel` = "N bld_id dist id tangentu colorid AddLight"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/attribpromote2` — `attribpromote`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/normal2` — `normal`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/groupdelete2` — `groupdelete`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/fuse1` — `fuse::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on" · `delunusedpoints` = "on"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/divide2` — `divide`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/switch2` — `switch`
- inputs: 0 ← `fuse1`; 1 ← `divide2`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/pack2` — `pack`
- inputs: 0 ← `switch2`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = ""

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/merge1` — `merge`
- inputs: 0 ← `pack1`; 1 ← `pack2`

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/attribdelete3` — `attribdelete` [display, render]
- inputs: 0 ← `merge1`
- parms: `ptdel` = "AddLight right"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/material1` — `material`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=77)]: `num_materials` = 8 · `group1` = "@name=StreetLightArm @name=StreetLightCase" · `shop_materialpath1` = ../mats/UtilityPole_Metal · `group2` = @name=StreetLightEmit · `shop_materialpath2` = ../mats/UtilityPole_Emits · `group3` = @name=Transformer_001 · `shop_materialpath3` = ../mats/UtilityPole_Plastic · `group4` = @name=UtilityPole_HorizPoleWood · `shop_materialpath4` = ../mats/UtilityPole_HorizWood · `group5` = @name=UtilityPole_HorizPoleWood · `shop_materialpath5` = ../mats/UtilityPole_Wood · `group6` = "@name=UtilityPole_StrapMetal @name=VertConnector_001_MetalBottom" · `shop_materialpath6` = ../mats/UtilityPole_Metal · `group7` = "@name=VertConnector_001_PorclainMiddle @name=VertConnector_001_PorclainTop" · `shop_materialpath7` = ../mats/UtilityPole_Porclain · `group8` = @name=Wires · `shop_materialpath8` = ../mats/UtilityPole_Wires

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/output0` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

### Network `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/mats` (7 nodes, context Vop)


#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_Wood` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_HorizWood` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_Metal` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_Porclain` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_Wires` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_Emits` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/mats/UtilityPole_Plastic` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles` (46 nodes, context Sop)


#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/object_merge4` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../CreateMainRoad/EdgeCurvesOut_01

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/resample1` — `resample`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../../../../UP_length")*0.5` · `dosegs` = "off" · `segs` = 10

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/transform3` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../../../CreateMainRoad/polyextrude2/translatey")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/null1` — `null`
- inputs: 0 ← `transform3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/delete1` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/RangeGroup1` — `grouprange`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/delete3` — `delete`
- inputs: 0 ← `RangeGroup1`
- parms [defaults: consensus(n=3347)]: `group` = RangeGroup* · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `delete3`
- parms: `snippet` = "@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/UtilityPoleGenerator2` — `AB::UtilityPoleGenerator::3.0`
- nested HDA instance, locked (matches definition)
- parms: `WorkMode` = "1" · `AddAttatchPoints` = "off" · `sepparm` =  · `h_wood_number` = ƒ`rand(detail("../foreach_begin1_metadata1", "iteration", 0))*5` · `sepparm2` =  · `AddLightScript` = ƒ`point("../foreach_UtilityPoles", 0, "AddLight", 0)` · `rot_porclain` = 0 · `sepparm3` = 

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/transform1` — `xform`
- inputs: 0 ← `UtilityPoleGenerator2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/polyframe1` — `polyframe`
- inputs: 0 ← `attribwrangle1`

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/add1` — `add`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribdelete1` — `attribdelete`
- inputs: 0 ← `add1`
- parms: `ptdel` = Cd

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = AddLight · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(rand($PT)*2)` 0 0 0 · `string1` = ""

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/foreach_UtilityPoles` — `block_begin`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `foreach_UtilityPoles`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/group1` — `groupcreate`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = "RD_utilityPole_`detail("../foreach_begin1_metadata1", "iteration", 0)`" · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `group1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `attribwrangle3`; 1 ← `foreach_begin1_metadata1`
- parms: `group` = "A B" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/sort1` — `sort`
- inputs: 0 ← `attribwrangle6`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "byy" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "on" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/foreach_end1` — `block_end`
- inputs: 0 ← `sort1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_UtilityPoles · `templatepath` = ../foreach_UtilityPoles

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/UtilityPoleGenerator1` — `AB::UtilityPoleGenerator::3.0`
- nested HDA instance, locked (matches definition)
- parms: `WorkMode` = "1" · `AddAttatchPoints` = "off" · `sepparm` =  · `h_wood_number` = ƒ`rand(detail("../foreach_begin1_metadata2", "iteration", 0))*5` · `sepparm2` =  · `AddLightScript` = ƒ`point("../foreach_UtilityPoles1", 0, "AddLight", 0)` · `rot_porclain` = 0 · `sepparm3` = 

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/transform2` — `xform`
- inputs: 0 ← `UtilityPoleGenerator1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/delete5` — `delete`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/RangeGroup2` — `grouprange`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/delete4` — `delete`
- inputs: 0 ← `RangeGroup2`
- parms [defaults: consensus(n=3347)]: `group` = RangeGroup* · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `delete4`
- parms: `snippet` = "@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/polyframe2` — `polyframe`
- inputs: 0 ← `attribwrangle4`

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/add2` — `add`
- inputs: 0 ← `polyframe2`
- parms [defaults: consensus(n=450)]: `keep` = "on" · `points` = 1 · `closedall` = "off" · `usept0` = "off"

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribdelete2` — `attribdelete`
- inputs: 0 ← `add2`
- parms: `ptdel` = Cd

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = AddLight · `class1` = "point" · `type1` = "float" · `value1v` = ƒ`int(rand($PT)*2)` 0 0 0 · `string1` = ""

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/foreach_UtilityPoles1` — `block_begin`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform2`; 1 ← `foreach_UtilityPoles1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/group2` — `groupcreate`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=2338)]: `groupname` = "RD_utilityPole_Right`detail("../foreach_begin1_metadata2", "iteration", 0)`" · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/foreach_begin1_metadata2` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `group2`; 1 ← `foreach_begin1_metadata2`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribwrangle9` — `attribwrangle`
- inputs: 0 ← `attribwrangle8`; 1 ← `foreach_begin1_metadata2`
- parms: `group` = "A B" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/sort2` — `sort`
- inputs: 0 ← `attribwrangle9`
- parms: `pointsfolder` = 0 · `ptgroup` = "" · `ptsort` = "byy" · `pointseed` = 0 · `pointoffset` = 0 · `pointprox` = 0 0 0 · `pointobjpath` = "" · `pointdir` = 0 1 0 · `pointexpr` = 0 · `pointattrib` = "" · `pointattribcomp` = 0 · `pointorder` = indices · `pointreverse` = "on" · `sepparm` =  · `usepointindices` = "off" · `pointindices` = indices · `combinepointindices` = "off" · `primitivesfolder` = 0 · `primgroup` = "" · `primsort` = "none" · `primseed` = 0 · `primoffset` = 0 · `primprox` = 0 0 0 · `primobjpath` = "" · `primdir` = 0 1 0 · `primexpr` = 0 · `primattrib` = "" · `primattribcomp` = 0 · `primorder` = indices · `primreverse` = "off" · `sepparm2` =  · `useprimindices` = "off" · `primindices` = indices · `combineprimindices` = "off" · `vertexprimorder` = "on"

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/foreach_end2` — `block_end`
- inputs: 0 ← `sort2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_UtilityPoles1 · `templatepath` = ../foreach_UtilityPoles1

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/merge1` — `merge`
- inputs: 0 ← `foreach_end1`; 1 ← `foreach_end2`

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/delete6` — `delete`
- inputs: 0 ← `foreach_end1`
- parms [defaults: consensus(n=3347)]: `group` = curvePoint* · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/output1` — `output`
- inputs: 0 ← `delete6`
- parms: `outputidx` = 1

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/delete7` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = curvePoint* · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/output2` — `output`
- inputs: 0 ← `delete7`
- parms: `outputidx` = 2

### Network `/CreateHighway/CreateUtilityPoles/CreateWires` (49 nodes, context Sop)

- network boxes: `__netbox2`, `__netbox3`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WirePointsLeftOut

#### `/CreateHighway/CreateUtilityPoles/CreateWires/groupdelete1` — `groupdelete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=1061)]: `group1` = curvePoint_*

#### `/CreateHighway/CreateUtilityPoles/CreateWires/A_side` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = A · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/B_side` — `delete`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3347)]: `group` = B · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/number_of_instances` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateUtilityPoles/add1

#### `/CreateHighway/CreateUtilityPoles/CreateWires/conditional_wire_creation` — `attribwrangle`
- inputs: 0 ← `A_side`; 1 ← `B_side`; 2 ← `number_of_instances`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateUtilityPoles/CreateWires/delete_only_keep_the_wires` — `delete`
- inputs: 0 ← `conditional_wire_creation`
- parms [defaults: consensus(n=3347)]: `group` = Wire · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/convert1` — `convert`
- inputs: 0 ← `delete_only_keep_the_wires`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateHighway/CreateUtilityPoles/CreateWires/carve1` — `carve`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/CreateHighway/CreateUtilityPoles/CreateWires/foreach_begin2` — `block_begin`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateHighway/CreateUtilityPoles/CreateWires/resample2` — `resample`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/CreateHighway/CreateUtilityPoles/CreateWires/transform1` — `xform`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 -2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateUtilityPoles/CreateWires/convert2` — `convert`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 3

#### `/CreateHighway/CreateUtilityPoles/CreateWires/resample1` — `resample`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../../../../UP_segs2")`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/polywire1` — `polywire`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../../../radius")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../div")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/group2` — `groupcreate`
- inputs: 0 ← `polywire1`
- parms [defaults: consensus(n=2338)]: `groupname` = "RD_utilityWire_`detail("../foreach_begin2_metadata1", "iteration", 0)`" · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/CreateUtilityPoles/CreateWires/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 0.01

#### `/CreateHighway/CreateUtilityPoles/CreateWires/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateHighway/CreateUtilityPoles/CreateWires/foreach_end2` — `block_end`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateHighway/CreateUtilityPoles/CreateWires/foreach_begin2_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end2

#### `/CreateHighway/CreateUtilityPoles/CreateWires/delete3` — `delete`
- inputs: 0 ← `foreach_end2`
- parms [defaults: consensus(n=3347)]: `group` = wire_pt · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/attribdelete1` — `attribdelete`
- inputs: 0 ← `delete3`
- parms: `ptdel` = "bld_id dist id tangentu" · `dtldel` = *

#### `/CreateHighway/CreateUtilityPoles/CreateWires/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../WirePointsRightOut

#### `/CreateHighway/CreateUtilityPoles/CreateWires/groupdelete2` — `groupdelete`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=1061)]: `group1` = curvePoint_*

#### `/CreateHighway/CreateUtilityPoles/CreateWires/A_side1` — `delete`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=3347)]: `group` = A · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/B_side1` — `delete`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=3347)]: `group` = B · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/number_of_instances1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateUtilityPoles/add1

#### `/CreateHighway/CreateUtilityPoles/CreateWires/conditional_wire_creation1` — `attribwrangle`
- inputs: 0 ← `A_side1`; 1 ← `B_side1`; 2 ← `number_of_instances1`
- parms: `class` = "detail" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateUtilityPoles/CreateWires/delete_only_keep_the_wires1` — `delete`
- inputs: 0 ← `conditional_wire_creation1`
- parms [defaults: consensus(n=3347)]: `group` = Wire · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/convert4` — `convert`
- inputs: 0 ← `delete_only_keep_the_wires1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateHighway/CreateUtilityPoles/CreateWires/carve2` — `carve`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/CreateHighway/CreateUtilityPoles/CreateWires/foreach_begin3` — `block_begin`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateHighway/CreateUtilityPoles/CreateWires/resample4` — `resample`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/CreateHighway/CreateUtilityPoles/CreateWires/transform2` — `xform`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 -2 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateUtilityPoles/CreateWires/convert3` — `convert`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 3

#### `/CreateHighway/CreateUtilityPoles/CreateWires/resample3` — `resample`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = ƒ`ch("../../../../UP_segs2")`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/polywire2` — `polywire`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=68)]: `radius` = ƒ`ch("../../../../radius")` · `jointcorrect` = "on" · `maxscale` = 100 · `div` = ƒ`ch("../../../../div")` · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/group3` — `groupcreate`
- inputs: 0 ← `polywire2`
- parms [defaults: consensus(n=2338)]: `groupname` = "RD_utilityWire_`detail("../foreach_begin2_metadata2", "iteration", 0)`" · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/CreateUtilityPoles/CreateWires/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=702)]: `uvattrib` = uv1 · `spacing` = 0.01

#### `/CreateHighway/CreateUtilityPoles/CreateWires/normal2` — `normal`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateHighway/CreateUtilityPoles/CreateWires/foreach_end3` — `block_end`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/CreateHighway/CreateUtilityPoles/CreateWires/delete4` — `delete`
- inputs: 0 ← `foreach_end3`
- parms [defaults: consensus(n=3347)]: `group` = wire_pt · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete4`
- parms: `ptdel` = "bld_id dist id tangentu" · `dtldel` = *

#### `/CreateHighway/CreateUtilityPoles/CreateWires/merge1` — `merge`
- inputs: 0 ← `attribdelete1`; 1 ← `attribdelete2`

#### `/CreateHighway/CreateUtilityPoles/CreateWires/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Wires

#### `/CreateHighway/CreateUtilityPoles/CreateWires/groupdelete3` — `groupdelete`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateHighway/CreateUtilityPoles/CreateWires/attribdelete3` — `attribdelete`
- inputs: 0 ← `groupdelete3`
- parms: `ptdel` = "AddLight colorid right" · `vtxdel` = uv1

#### `/CreateHighway/CreateUtilityPoles/CreateWires/outuput0` — `output` [display, render]
- inputs: 0 ← `attribdelete3`
- parms: `outputidx` = 0

#### `/CreateHighway/CreateUtilityPoles/CreateWires/foreach_begin2_metadata2` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end3

### Network `/CreateHighway/CreateSideRails` (58 nodes, context Sop)


#### `/CreateHighway/CreateSideRails/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../RailCurveOut

#### `/CreateHighway/CreateSideRails/transform8` — `xform`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateSideRails/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SideRailsCurvesOut

#### `/CreateHighway/CreateSideRails/delete2` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = Curve0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateSideRails/connectivity2` — `connectivity`
- inputs: 0 ← `delete2`

#### `/CreateHighway/CreateSideRails/foreach_begin2` — `block_begin`
- inputs: 0 ← `connectivity2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateHighway/CreateSideRails/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform8`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateHighway/CreateSideRails/normal2` — `normal`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateHighway/CreateSideRails/object_merge24` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SIDE_RAIL_01

#### `/CreateHighway/CreateSideRails/object_merge25` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SIDE_RAIL_02

#### `/CreateHighway/CreateSideRails/merge4` — `merge`
- inputs: 0 ← `object_merge24`; 1 ← `object_merge25`

#### `/CreateHighway/CreateSideRails/attribdelete2` — `attribdelete`
- inputs: 0 ← `merge4`
- parms: `ptdel` = "tangentu class dist id Cd" · `primdel` = area

#### `/CreateHighway/CreateSideRails/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../RailCurveOut

#### `/CreateHighway/CreateSideRails/transform3` — `xform`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateSideRails/delete3` — `delete`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3347)]: `group` = Curve1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateSideRails/connectivity3` — `connectivity`
- inputs: 0 ← `delete3`

#### `/CreateHighway/CreateSideRails/foreach_begin3` — `block_begin`
- inputs: 0 ← `connectivity3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateHighway/CreateSideRails/copytopoints7` — `copytopoints::2.0`
- inputs: 0 ← `transform3`; 1 ← `foreach_begin3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateHighway/CreateSideRails/subnet4` — `subnet`
- inputs: 0 ← `copytopoints2`

#### `/CreateHighway/CreateSideRails/subnet8` — `subnet`
- inputs: 0 ← `copytopoints7`

#### `/CreateHighway/CreateSideRails/foreach_end2` — `block_end`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity2/attribname")` · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateHighway/CreateSideRails/SIDE_RAIL_01_01` — `null`
- inputs: 0 ← `foreach_end2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateSideRails/measure1` — `measure::2.0`
- inputs: 0 ← `SIDE_RAIL_01_01`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/CreateHighway/CreateSideRails/groupexpression1` — `groupexpression`
- inputs: 0 ← `measure1`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@area < .1" · `mergeop1` = "replace"

#### `/CreateHighway/CreateSideRails/delete1` — `delete`
- inputs: 0 ← `groupexpression1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateSideRails/convert1_` — `convert`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 10 · `orderu` = 4

#### `/CreateHighway/CreateSideRails/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert1_`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateHighway/CreateSideRails/transform7` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../side_rails_adjy")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateSideRails/reverse1` — `reverse`
- inputs: 0 ← `transform7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateSideRails/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateHighway/CreateSideRails/SIDE_RAIL_01` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateSideRails/foreach_end3` — `block_end`
- inputs: 0 ← `subnet8`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity3/attribname")` · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/CreateHighway/CreateSideRails/SIDE_RAIL_02_01` — `null`
- inputs: 0 ← `foreach_end3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateSideRails/measure2` — `measure::2.0`
- inputs: 0 ← `SIDE_RAIL_02_01`
- parms [defaults: consensus(n=21)]: `measure` = "area" · `attribname` = area · `totalattribname` = totalarea · `colorramp2c` = 1 1 1

#### `/CreateHighway/CreateSideRails/groupexpression2` — `groupexpression`
- inputs: 0 ← `measure2`
- parms: `grouptype` = "primitive" · `expressions` = 1 · `enable1` = "on" · `groupname1` = group1 · `snippet1` = "@area < .1" · `mergeop1` = "replace"

#### `/CreateHighway/CreateSideRails/delete4` — `delete`
- inputs: 0 ← `groupexpression2`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateSideRails/convert1_1` — `convert`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 10 · `orderu` = 4

#### `/CreateHighway/CreateSideRails/fuse2` — `fuse::2.0`
- inputs: 0 ← `convert1_1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateHighway/CreateSideRails/transform9` — `xform`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../side_rails_adjy")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateSideRails/reverse2` — `reverse`
- inputs: 0 ← `transform9`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateSideRails/normal3` — `normal`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateHighway/CreateSideRails/SIDE_RAIL_02` — `null`
- inputs: 0 ← `normal3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateSideRails/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SideRailMetal

#### `/CreateHighway/CreateSideRails/connectivity1` — `connectivity`
- inputs: 0 ← `attribcreate1`

#### `/CreateHighway/CreateSideRails/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateHighway/CreateSideRails/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateHighway/CreateSideRails/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_begin1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateSideRails/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity1/attribname")` · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateHighway/CreateSideRails/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 4 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/CreateHighway/CreateSideRails/attribdelete3` — `attribdelete`
- inputs: 0 ← `attribwrangle2`
- parms: `ptdel` = "curvature curveu right id" · `primdel` = class

#### `/CreateHighway/CreateSideRails/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateHighway/CreateSideRails/normal4` — `normal`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateHighway/CreateSideRails/material1` — `material`
- inputs: 0 ← `normal4`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = @name=SideRailMetal · `shop_materialpath1` = ../mats/GuardRails_Metal

#### `/CreateHighway/CreateSideRails/pack1` — `pack`
- inputs: 0 ← `material1`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = ""

#### `/CreateHighway/CreateSideRails/OUT` — `null` [display, render]
- inputs: 0 ← `pack1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateSideRails/output0` — `output`
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

#### `/CreateHighway/CreateSideRails/attribdelete1` — `attribdelete`
- parms: `primdel` = area

#### `/CreateHighway/CreateSideRails/mats` — `matnet`

### Network `/CreateHighway/CreateSideRails/subnet4` (7 nodes, context Sop)


#### `/CreateHighway/CreateSideRails/subnet4/skin1` — `skin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `inc` = 12 · `polys` = "off"

#### `/CreateHighway/CreateSideRails/subnet4/reverse1` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateSideRails/subnet4/uvtexture1` — `texture`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateHighway/CreateSideRails/subnet4/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 10 1

#### `/CreateHighway/CreateSideRails/subnet4/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `r` = 0 0 -90 · `s` = -1 1 1

#### `/CreateHighway/CreateSideRails/subnet4/reverse2` — `reverse` [display, render]
- inputs: 0 ← `uvtransform2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateSideRails/subnet4/output0` — `output`
- inputs: 0 ← `reverse2`
- parms: `outputidx` = 0

### Network `/CreateHighway/CreateSideRails/subnet8` (8 nodes, context Sop)


#### `/CreateHighway/CreateSideRails/subnet8/skin4` — `skin` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `skinops` = "group" · `inc` = ƒ`ch("../../subnet4/skin1/inc")` · `polys` = "off"

#### `/CreateHighway/CreateSideRails/subnet8/reverse4` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateSideRails/subnet8/uvtexture4` — `texture`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateHighway/CreateSideRails/subnet8/uvtransform7` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture4`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = 1 10 1

#### `/CreateHighway/CreateSideRails/subnet8/uvtransform8` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform7`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `r` = 0 0 -90 · `s` = -1 1 1

#### `/CreateHighway/CreateSideRails/subnet8/reverse1` — `reverse`
- inputs: 0 ← `uvtransform8`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateSideRails/subnet8/reverse2` — `reverse`
- inputs: 0 ← `reverse1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateSideRails/subnet8/output0` — `output`
- inputs: 0 ← `reverse2`
- parms: `outputidx` = 0

### Network `/CreateHighway/CreateSideRails/mats` (1 nodes, context Vop)


#### `/CreateHighway/CreateSideRails/mats/GuardRails_Metal` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateHighway/CreateSidePosts` (40 nodes, context Sop)


#### `/CreateHighway/CreateSidePosts/object_merge17` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SUPPORT_CURVE_OUT_01

#### `/CreateHighway/CreateSidePosts/subnet17` — `subnet`
- inputs: 0 ← `object_merge17`

#### `/CreateHighway/CreateSidePosts/object_merge19` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../SUPPORT_CURVE_OUT_02

#### `/CreateHighway/CreateSidePosts/subnet18` — `subnet`
- inputs: 0 ← `object_merge19`

#### `/CreateHighway/CreateSidePosts/polyframe5` — `polyframe`
- inputs: 0 ← `subnet18`

#### `/CreateHighway/CreateSidePosts/attribdelete4` — `attribdelete`
- inputs: 0 ← `polyframe5`
- parms: `ptdel` = "Cd tangentu uv"

#### `/CreateHighway/CreateSidePosts/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `attribdelete4`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateSidePosts/polyframe1` — `polyframe`
- inputs: 0 ← `subnet17`

#### `/CreateHighway/CreateSidePosts/attribdelete7` — `attribdelete`
- inputs: 0 ← `polyframe1`
- parms: `ptdel` = "Cd tangentu uv"

#### `/CreateHighway/CreateSidePosts/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `attribdelete7`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateSidePosts/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../RailSupportOut

#### `/CreateHighway/CreateSidePosts/transform6` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../post_adj1")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateSidePosts/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform6`; 1 ← `attribwrangle6`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateHighway/CreateSidePosts/object_merge28` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../RAIL_SUPPORT_01

#### `/CreateHighway/CreateSidePosts/object_merge29` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../RAIL_SUPPORT_02

#### `/CreateHighway/CreateSidePosts/merge2` — `merge`
- inputs: 0 ← `object_merge28`; 1 ← `object_merge29`

#### `/CreateHighway/CreateSidePosts/connectivity1` — `connectivity`
- inputs: 0 ← `merge2`

#### `/CreateHighway/CreateSidePosts/foreach_begin1` — `block_begin`
- inputs: 0 ← `connectivity1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateHighway/CreateSidePosts/foreach_begin1_metadata1` — `block_begin`
- parms [defaults: consensus(n=646)]: `method` = "metadata" · `blockpath` = ../foreach_end1

#### `/CreateHighway/CreateSidePosts/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_begin1`; 1 ← `foreach_begin1_metadata1`
- parms: `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateSidePosts/foreach_end1` — `block_end`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "on" · `attrib` = ƒ`chs("../connectivity1/attribname")` · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateHighway/CreateSidePosts/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `foreach_end1`
- parms: `group` = "" · `grouptype` = "guess" · `class` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `snippet` = <code below> · `exportlist` = * · `vex_strict` = "off" · `vex_strictvariables` = "on" · `autobind` = "on" · `bindings` = 0 · `groupautobind` = "on" · `groupbindings` = 0 · `vex_cwdpath` = . · `vex_outputmask` = * · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = "" · `vex_precision` = auto · `folder_generatedparms_snippet` = 0 · `Seed_RampColor` = 1 · `Ramp_Color1pos` = 0 · `Ramp_Color1c` = 0.04800000041723251 0.02991887927055359 0.021983999758958817 · `Ramp_Color1interp` = "linear" · `Ramp_Color2pos` = 1 · `Ramp_Color2c` = 0.07699999958276749 0.04799487069249153 0.035266000777482986 · `Ramp_Color2interp` = "linear"
- spare parms: `group`, `grouptype`, `class`, `vex_numcount`, `vex_threadjobsize`, `Seed_RampColor`, `Ramp_Color`, `snippet`, `exportlist`, `vex_strict`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_cwdpath`, `vex_outputmask`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `vex_precision`, `vex_strictvariables`

#### `/CreateHighway/CreateSidePosts/attribdelete3` — `attribdelete`
- inputs: 0 ← `attribwrangle2`
- parms: `ptdel` = "tangentu class id dist curvature curveu right" · `primdel` = class · `dtldel` = *

#### `/CreateHighway/CreateSidePosts/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateHighway/CreateSidePosts/material1` — `material`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = @name=SideSupportPost · `shop_materialpath1` = ../mats/SideSupports_Wood

#### `/CreateHighway/CreateSidePosts/pack1` — `pack`
- inputs: 0 ← `material1`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = ""

#### `/CreateHighway/CreateSidePosts/SIDE_RAIL_OUT_01` — `null`
- inputs: 0 ← `pack1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateSidePosts/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../RailSupportOut

#### `/CreateHighway/CreateSidePosts/transform11` — `xform`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0.35 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateSidePosts/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `transform11`; 1 ← `attribwrangle5`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateHighway/CreateSidePosts/object_merge16` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateSideRails/SIDE_RAIL_01_01

#### `/CreateHighway/CreateSidePosts/subnet13` — `subnet`
- inputs: 0 ← `object_merge16`

#### `/CreateHighway/CreateSidePosts/SUPPORT_CURVE_OUT_01` — `null`
- inputs: 0 ← `subnet13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateSidePosts/object_merge18` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../CreateSideRails/SIDE_RAIL_02_01

#### `/CreateHighway/CreateSidePosts/subnet14` — `subnet`
- inputs: 0 ← `object_merge18`

#### `/CreateHighway/CreateSidePosts/SUPPORT_CURVE_OUT_02` — `null`
- inputs: 0 ← `subnet14`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateSidePosts/RAIL_SUPPORT_01` — `null`
- inputs: 0 ← `copytopoints1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateSidePosts/RAIL_SUPPORT_02` — `null` [display, render]
- inputs: 0 ← `copytopoints5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateSidePosts/output0` — `output`
- inputs: 0 ← `SIDE_RAIL_OUT_01`
- parms: `outputidx` = 0

#### `/CreateHighway/CreateSidePosts/mats` — `matnet`

### Network `/CreateHighway/CreateSidePosts/subnet17` (5 nodes, context Sop)


#### `/CreateHighway/CreateSidePosts/subnet17/attribwrangle1` — `attribwrangle` [display, render]
- inputs: 0 ← `(0)`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateSidePosts/subnet17/object_merge32` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../MainRoadOut

#### `/CreateHighway/CreateSidePosts/subnet17/delete3` — `delete`
- inputs: 0 ← `object_merge32`
- parms [defaults: consensus(n=3347)]: `group` = road_top · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateSidePosts/subnet17/ray1` — `ray`
- inputs: 0 ← `attribwrangle1`; 1 ← `delete3`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/CreateHighway/CreateSidePosts/subnet17/attribdelete1` — `attribdelete`
- inputs: 0 ← `ray1`
- parms: `ptdel` = N

### Network `/CreateHighway/CreateSidePosts/subnet18` (2 nodes, context Sop)


#### `/CreateHighway/CreateSidePosts/subnet18/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `(0)`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateSidePosts/subnet18/attribdelete1` — `attribdelete` [display, render]
- inputs: 0 ← `attribwrangle1`
- parms: `ptdel` = N

### Network `/CreateHighway/CreateSidePosts/subnet13` (9 nodes, context Sop)


#### `/CreateHighway/CreateSidePosts/subnet13/carve7` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateHighway/CreateSidePosts/subnet13/delete4` — `delete`
- inputs: 0 ← `carve7`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "dele" · `groupop` = "range" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateSidePosts/subnet13/resample1` — `resample`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.5 · `dosegs` = "off" · `segs` = 10

#### `/CreateHighway/CreateSidePosts/subnet13/foreach_begin1` — `block_begin`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateHighway/CreateSidePosts/subnet13/grouprange5` — `grouprange`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 3 · `end1` = 3 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateHighway/CreateSidePosts/subnet13/delete6` — `delete`
- inputs: 0 ← `grouprange5`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateSidePosts/subnet13/resample2` — `resample`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 4 · `dosegs` = "off" · `segs` = 10

#### `/CreateHighway/CreateSidePosts/subnet13/fuse1` — `fuse::2.0`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateHighway/CreateSidePosts/subnet13/foreach_end1` — `block_end` [display, render]
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

### Network `/CreateHighway/CreateSidePosts/subnet14` (9 nodes, context Sop)


#### `/CreateHighway/CreateSidePosts/subnet14/carve8` — `carve`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateHighway/CreateSidePosts/subnet14/delete8` — `delete`
- inputs: 0 ← `carve8`
- parms [defaults: consensus(n=3347)]: `group` = "" · `negate` = "keep" · `groupop` = "range" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateSidePosts/subnet14/resample3` — `resample`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.5 · `dosegs` = "off" · `segs` = 10

#### `/CreateHighway/CreateSidePosts/subnet14/foreach_begin2` — `block_begin`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateHighway/CreateSidePosts/subnet14/grouprange6` — `grouprange`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=378)]: `groupname1` = group1 · `grouptype1` = "points" · `start1` = 3 · `end1` = 3 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateHighway/CreateSidePosts/subnet14/delete9` — `delete`
- inputs: 0 ← `grouprange6`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateSidePosts/subnet14/resample4` — `resample`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 4 · `dosegs` = "off" · `segs` = 10

#### `/CreateHighway/CreateSidePosts/subnet14/fuse2` — `fuse::2.0`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateHighway/CreateSidePosts/subnet14/foreach_end2` — `block_end` [display, render]
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

### Network `/CreateHighway/CreateSidePosts/mats` (1 nodes, context Vop)


#### `/CreateHighway/CreateSidePosts/mats/SideSupports_Wood` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateHighway/CreateMainRoad` (50 nodes, context Sop)


#### `/CreateHighway/CreateMainRoad/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../../../RoadWdth")` · `points` = 2 · `order` = 2

#### `/CreateHighway/CreateMainRoad/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../MasterCurveIn

#### `/CreateHighway/CreateMainRoad/resample3` — `resample`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 400

#### `/CreateHighway/CreateMainRoad/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ROAD_PROJECT_OUT1

#### `/CreateHighway/CreateMainRoad/fuse1` — `fuse::2.0`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateHighway/CreateMainRoad/color1` — `color`
- inputs: 0 ← `fuse1`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateMainRoad/attribdelete5` — `attribdelete`
- inputs: 0 ← `color1`
- parms: `ptdel` = "dist id" · `primdel` = Cd

#### `/CreateHighway/CreateMainRoad/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -1 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = RoadBottom · `outputback` = "on" · `outputbackgrp` = "on" · `backgrp` = RoadTop · `outputsidegrp` = "on" · `sidegrp` = RoadSides

#### `/CreateHighway/CreateMainRoad/reverse4` — `reverse`
- inputs: 0 ← `polyextrude2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateMainRoad/MainCurveIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainCurveOut

#### `/CreateHighway/CreateMainRoad/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateMainRoad/sweep1` — `sweep::2.0` [display, render]
- inputs: 0 ← `MainCurveIn1`; 1 ← `transform1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/CreateHighway/CreateMainRoad/OUT_NURBS_ROAD` — `null`
- inputs: 0 ← `sweep1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateMainRoad/convert1` — `convert`
- inputs: 0 ← `OUT_NURBS_ROAD`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateHighway/CreateMainRoad/ROAD_PROJECT_OUT` — `null`
- inputs: 0 ← `convert1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateMainRoad/normal1` — `normal`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/CreateHighway/CreateMainRoad/polydoctor1` — `polydoctor`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=23)]: `intersect` = "mark" · `fixwindings` = "off" · `deletesmallmanifolds` = "off"

#### `/CreateHighway/CreateMainRoad/attribdelete2` — `attribdelete`
- inputs: 0 ← `polydoctor1`
- parms: `ptdel` = "* ^P" · `primdel` = "repaired_poly valid_poly" · `dtldel` = max_slope

#### `/CreateHighway/CreateMainRoad/name1` — `name`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = RoadBottom · `name1` = RoadBottom

#### `/CreateHighway/CreateMainRoad/groupdelete1` — `groupdelete`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateHighway/CreateMainRoad/color2` — `color`
- inputs: 0 ← `groupdelete1`
- parms: `group` = @name=RoadTop · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateMainRoad/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = "@name=RoadBottom @name=RoadSides" · `class` = 3 · `color` = 0.05000000074505806 0.05000000074505806 0.05000000074505806 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateMainRoad/material1` — `material`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = "@name=RoadBottom @name=RoadSides" · `shop_materialpath1` = ../mats/Road_Concrete · `group2` = @name=RoadTop · `shop_materialpath2` = ../mats/Road_Asphalt

#### `/CreateHighway/CreateMainRoad/pack1` — `pack`
- inputs: 0 ← `material1`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = ""

#### `/CreateHighway/CreateMainRoad/OUT` — `null`
- inputs: 0 ← `pack1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateMainRoad/attribdelete3` — `attribdelete`
- inputs: 0 ← `resample3`
- parms: `ptdel` = "N curveu"

#### `/CreateHighway/CreateMainRoad/MainCurveIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainCurveOut

#### `/CreateHighway/CreateMainRoad/line2` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../line1/dist")+3` · `points` = 2 · `order` = 2

#### `/CreateHighway/CreateMainRoad/transform2` — `xform`
- inputs: 0 ← `line2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateMainRoad/sweep2` — `sweep::2.0`
- inputs: 0 ← `MainCurveIn2`; 1 ← `transform2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/CreateHighway/CreateMainRoad/carve1` — `carve`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateHighway/CreateMainRoad/EdgeCurvesOut_01` — `null`
- inputs: 0 ← `carve1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateMainRoad/convert2` — `convert`
- inputs: 0 ← `OUT_NURBS_ROAD`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateHighway/CreateMainRoad/attribpromote1` — `attribpromote`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "last"

#### `/CreateHighway/CreateMainRoad/attribdelete4` — `attribdelete`
- inputs: 0 ← `attribdelete3`
- parms: `primdel` = Cd

#### `/CreateHighway/CreateMainRoad/ROAD_PROJECT_OUT1` — `null`
- inputs: 0 ← `attribpromote1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateMainRoad/output0` — `output`
- inputs: 0 ← `OUT`
- parms: `outputidx` = 0

#### `/CreateHighway/CreateMainRoad/MainCurveIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MainCurveOut

#### `/CreateHighway/CreateMainRoad/line3` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../line1/dist")+30` · `points` = 2 · `order` = 2

#### `/CreateHighway/CreateMainRoad/transform3` — `xform`
- inputs: 0 ← `line3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateMainRoad/sweep3` — `sweep::2.0`
- inputs: 0 ← `MainCurveIn3`; 1 ← `transform3`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/CreateHighway/CreateMainRoad/carve2` — `carve`
- inputs: 0 ← `sweep3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateHighway/CreateMainRoad/EdgeCurvesOut_02` — `null`
- inputs: 0 ← `carve2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateMainRoad/MainCurveOut` — `null`
- inputs: 0 ← `attribdelete4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateMainRoad/mats` — `matnet`

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01` — `subnet`

#### `/CreateHighway/CreateMainRoad/transform4` — `xform`
- inputs: 0 ← `CreateFreewayProfile_01`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateMainRoad/sweep4` — `sweep::2.0`
- inputs: 0 ← `MainCurveIn1`; 1 ← `transform4`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/CreateHighway/CreateMainRoad/add4` — `add`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/CreateHighway/CreateMainRoad/FreewayShape_01_Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"
- spare parms: `copyinput`, `cacheinput`, `SideHeight`, `SideRailThickness`

### Network `/CreateHighway/CreateMainRoad/mats` (2 nodes, context Vop)


#### `/CreateHighway/CreateMainRoad/mats/Road_Concrete` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateHighway/CreateMainRoad/mats/Road_Asphalt` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01` (39 nodes, context Sop)


#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../../FreewayShape_01_Control/SideHeight")` 0

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 ƒ`ch("../add1/pt1y")` 0 · `pt1` = ƒ`ch("../../FreewayShape_01_Control/SideRailThickness")` ƒ`ch("pt0y")` 0

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/convert5` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/color4` — `color`
- inputs: 0 ← `convert5`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/SideOutside1` — `groupcreate`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/convert6` — `convert`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/color5` — `color`
- inputs: 0 ← `convert6`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/SideTop1` — `groupcreate`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt1x")` ƒ`ch("../add2/pt1y")` 0 · `pt1` = ƒ`ch("pt0x")` ƒ`ch("../add2/pt1y") * 0.5` 0

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/convert7` — `convert`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/color6` — `color`
- inputs: 0 ← `convert7`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/SideInside1` — `groupcreate`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt1x")` ƒ`ch("../add2/pt1y") * 0.5` 0 · `weight0` = 0.5853853648181818 · `pt1` = ƒ`ch("../../line1/dist")-(ch("../add3/pt1x")*2)` ƒ`ch("pt0y")` 0

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/resample1` — `resample`
- inputs: 0 ← `add5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/transform5` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/convert4` — `convert`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 4 · `orderu` = 4

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/resample4` — `resample`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 20

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/convert12` — `convert`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `convert12`
- parms: `ptdel` = Pw

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/color7` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/Road` — `groupcreate`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt1x")` ƒ`ch("../add5/pt1y")` 0 · `pt1` = ƒ`ch("pt0x")` ƒ`ch("../add3/pt0y")` 0

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/convert8` — `convert`
- inputs: 0 ← `add6`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/color8` — `color`
- inputs: 0 ← `convert8`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/SideInside2` — `groupcreate`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt1x")` ƒ`ch("../add6/pt1y")` 0 · `pt1` = ƒ`ch("pt0x") + ch("../add2/pt1x")` ƒ`ch("pt0y")` 0

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/convert9` — `convert`
- inputs: 0 ← `add7`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/color9` — `color`
- inputs: 0 ← `convert9`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/SideTop2` — `groupcreate`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/add8` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add7/pt1x")` ƒ`ch("../add7/pt1y")` ƒ`ch("../add7/pt1z")` · `pt1` = ƒ`ch("../add7/pt1x")` 0 ƒ`ch("../add7/pt1z")`

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/convert10` — `convert`
- inputs: 0 ← `add8`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/color10` — `color`
- inputs: 0 ← `convert10`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/SideOutside2` — `groupcreate`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/add9` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add8/pt1x")` ƒ`ch("../add8/pt1y")` ƒ`ch("../add8/pt1z")` · `pt1` = ƒ`ch("../add8/pt1x") - (ch("../add8/pt1x")*.25)` -1 0 · `pt2` = ƒ`(ch("../add8/pt1x")*.25)` ƒ`ch("pt1y")` 0 · `pt3` = 0 0 0

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/convert11` — `convert`
- inputs: 0 ← `add9`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/color11` — `color`
- inputs: 0 ← `convert11`
- parms: `class` = 1 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/Underside` — `groupcreate`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/merge1` — `merge` [display, render]
- inputs: 0 ← `SideOutside1`; 1 ← `SideTop1`; 2 ← `SideInside1`; 3 ← `Road`; 4 ← `SideInside2`; 5 ← `SideTop2`; 6 ← `SideOutside2`; 7 ← `Underside`

#### `/CreateHighway/CreateMainRoad/CreateFreewayProfile_01/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/CreateHighway/CreateFreewayDetails` (153 nodes, context Sop)

- dots: __dot1 ← attribdelete4 0 1; __dot2 ← attribdelete3 0 1

#### `/CreateHighway/CreateFreewayDetails/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateMainRoad/OUT_NURBS_ROAD

#### `/CreateHighway/CreateFreewayDetails/carve1` — `carve`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateHighway/CreateFreewayDetails/resample2` — `resample`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 10 · `dosegs` = "off" · `segs` = 10

#### `/CreateHighway/CreateFreewayDetails/carve3` — `carve`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.6 · `secondu` = "on" · `domainu2` = 0.95 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = ƒ`ch("../carve6/divsu")` · `allubreakpoints` = "off"

#### `/CreateHighway/CreateFreewayDetails/blast4` — `blast`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "on"

#### `/CreateHighway/CreateFreewayDetails/foreach_begin6` — `block_begin`
- inputs: 0 ← `blast4`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/CreateHighway/CreateFreewayDetails/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.0762 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateFreewayDetails/convert6` — `convert`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreateHighway/CreateFreewayDetails/uvtexture3` — `texture`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 0.02 1 1

#### `/CreateHighway/CreateFreewayDetails/convert5` — `convert`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 5 · `orderu` = 4

#### `/CreateHighway/CreateFreewayDetails/foreach_end6` — `block_end`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/CreateHighway/CreateFreewayDetails/reverse1` — `reverse`
- inputs: 0 ← `foreach_end6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateFreewayDetails/RoadLinesYellow` — `attribcreate::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateHighway/CreateFreewayDetails/color8` — `color`
- inputs: 0 ← `RoadLinesYellow`
- parms: `group` = @name=Reflector · `color` = 1 0.608 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateFreewayDetails/carve6` — `carve`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.05 · `secondu` = "on" · `domainu2` = 0.4 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `divsu` = 3 · `allubreakpoints` = "off"

#### `/CreateHighway/CreateFreewayDetails/blast1` — `blast`
- inputs: 0 ← `carve6`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "off"

#### `/CreateHighway/CreateFreewayDetails/foreach_begin3` — `block_begin`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/CreateHighway/CreateFreewayDetails/resample4` — `resample`
- inputs: 0 ← `foreach_begin3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 10 · `dosegs` = "off" · `segs` = 10

#### `/CreateHighway/CreateFreewayDetails/carve5` — `carve`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/CreateHighway/CreateFreewayDetails/primitive3` — `primitive`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=73)]: `s` = 0.7 0 0.7 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateHighway/CreateFreewayDetails/foreach_begin4` — `block_begin`
- inputs: 0 ← `primitive3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/CreateHighway/CreateFreewayDetails/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.0762 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateFreewayDetails/convert1` — `convert`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreateHighway/CreateFreewayDetails/uvtexture1` — `texture`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 0.02 1 1

#### `/CreateHighway/CreateFreewayDetails/convert2` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 5 · `orderu` = 4

#### `/CreateHighway/CreateFreewayDetails/foreach_end4` — `block_end`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/CreateHighway/CreateFreewayDetails/transform16` — `xform`
- inputs: 0 ← `foreach_end4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../polyextrude10/translatex")*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateFreewayDetails/RoadLines1` — `attribcreate::2.0`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateHighway/CreateFreewayDetails/transform17` — `xform`
- inputs: 0 ← `RoadLines1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateFreewayDetails/reverse5` — `reverse`
- inputs: 0 ← `transform17`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateFreewayDetails/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `reverse5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateHighway/CreateFreewayDetails/box2` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.05 0.000497773289680481 0.05 · `t` = 0 -0.004751113243401051 0 · `divrate` = 2 2 2

#### `/CreateHighway/CreateFreewayDetails/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `box2`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = 0 · `inset` = 0.001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateFreewayDetails/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.0011199953258037567 · `inset` = ƒ`ch("dist")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreateHighway/CreateFreewayDetails/delete6` — `delete`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeFront2 extrudeSide" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateFreewayDetails/reverse4` — `reverse`
- inputs: 0 ← `delete6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateFreewayDetails/ReflectorBase1` — `attribcreate::2.0`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateHighway/CreateFreewayDetails/delete5` — `delete`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeFront2 extrudeSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateFreewayDetails/Reflector1` — `attribcreate::2.0`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateHighway/CreateFreewayDetails/merge6` — `merge`
- inputs: 0 ← `ReflectorBase1`; 1 ← `Reflector1`

#### `/CreateHighway/CreateFreewayDetails/transform19` — `xform`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateFreewayDetails/transform18` — `xform`
- inputs: 0 ← `transform19`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2

#### `/CreateHighway/CreateFreewayDetails/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `transform18`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateHighway/CreateFreewayDetails/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `uvunwrap3`; 1 ← `(__dot2)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateHighway/CreateFreewayDetails/uvlayout5` — `uvlayout::3.0`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateHighway/CreateFreewayDetails/merge7` — `merge`
- inputs: 0 ← `uvlayout2`; 1 ← `uvlayout5`

#### `/CreateHighway/CreateFreewayDetails/foreach_end3` — `block_end`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/CreateHighway/CreateFreewayDetails/blast3` — `blast`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "off"

#### `/CreateHighway/CreateFreewayDetails/foreach_begin1` — `block_begin`
- inputs: 0 ← `blast3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateHighway/CreateFreewayDetails/resample3` — `resample`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 10 · `dosegs` = "off" · `segs` = 10

#### `/CreateHighway/CreateFreewayDetails/carve4` — `carve`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "on" "on" · `allubreakpoints` = "on"

#### `/CreateHighway/CreateFreewayDetails/primitive2` — `primitive`
- inputs: 0 ← `carve4`
- parms [defaults: consensus(n=73)]: `s` = 0.7 0 0.7 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `upvector` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `xformattribs` = N · `diff` = ƒ`@Cd.r` ƒ`@Cd.g` ƒ`@Cd.b` · `alpha` = ƒ`@Alpha` · `crease` = ƒ`@creaseweight` · `metaweight` = ƒ`$WEIGHT` · `prblur` = ƒ`1/$FPS`

#### `/CreateHighway/CreateFreewayDetails/foreach_begin5` — `block_begin`
- inputs: 0 ← `primitive2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/CreateHighway/CreateFreewayDetails/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `foreach_begin5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.0762 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateFreewayDetails/convert4` — `convert`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=785)]: `totype` = "nurbSurf" · `divu` = 0 · `divv` = 0 · `orderu` = 2 · `orderv` = 2

#### `/CreateHighway/CreateFreewayDetails/uvtexture2` — `texture`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 0.02 1 1

#### `/CreateHighway/CreateFreewayDetails/convert3` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 5 · `orderu` = 4

#### `/CreateHighway/CreateFreewayDetails/foreach_end5` — `block_end`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/CreateHighway/CreateFreewayDetails/transform11` — `xform`
- inputs: 0 ← `foreach_end5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../polyextrude6/translatex")*0.5` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateFreewayDetails/reverse3` — `reverse`
- inputs: 0 ← `transform11`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateFreewayDetails/RoadLines` — `attribcreate::2.0`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateHighway/CreateFreewayDetails/transform14` — `xform`
- inputs: 0 ← `RoadLines`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.001 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateFreewayDetails/uvlayout3` — `uvlayout::3.0`
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateHighway/CreateFreewayDetails/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.05 0.000497773289680481 0.05 · `t` = 0 -0.004751113243401051 0 · `divrate` = 2 2 2

#### `/CreateHighway/CreateFreewayDetails/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2149)]: `group` = 2 · `dist` = 0 · `inset` = 0.001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateFreewayDetails/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.0011199953258037567 · `inset` = ƒ`ch("dist")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront2 · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreateHighway/CreateFreewayDetails/delete3` — `delete`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeFront2 extrudeSide" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateFreewayDetails/reverse2` — `reverse`
- inputs: 0 ← `delete3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateHighway/CreateFreewayDetails/ReflectorBase` — `attribcreate::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateHighway/CreateFreewayDetails/delete4` — `delete`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=3347)]: `group` = "extrudeFront1 extrudeFront2 extrudeSide" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateFreewayDetails/Reflector` — `attribcreate::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateHighway/CreateFreewayDetails/merge4` — `merge`
- inputs: 0 ← `ReflectorBase`; 1 ← `Reflector`

#### `/CreateHighway/CreateFreewayDetails/transform12` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = -90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateFreewayDetails/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2

#### `/CreateHighway/CreateFreewayDetails/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `transform13`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateHighway/CreateFreewayDetails/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `uvunwrap4`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateHighway/CreateFreewayDetails/uvlayout4` — `uvlayout::3.0`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateHighway/CreateFreewayDetails/merge3` — `merge`
- inputs: 0 ← `uvlayout3`; 1 ← `uvlayout4`

#### `/CreateHighway/CreateFreewayDetails/foreach_end1` — `block_end`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateHighway/CreateFreewayDetails/merge8` — `merge`
- inputs: 0 ← `foreach_end3`; 1 ← `foreach_end1`

#### `/CreateHighway/CreateFreewayDetails/color7` — `color`
- inputs: 0 ← `merge8`
- parms: `group` = @name=RoadLines · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateFreewayDetails/color6` — `color`
- inputs: 0 ← `color7`
- parms: `group` = @name=Reflector · `color` = 1 0.608 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateFreewayDetails/color5` — `color`
- inputs: 0 ← `color6`
- parms: `group` = @name=ReflectorBase · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateFreewayDetails/merge10` — `merge`
- inputs: 0 ← `color8`; 1 ← `color5`

#### `/CreateHighway/CreateFreewayDetails/subnet1` — `subnet`
- inputs: 0 ← `merge10`

#### `/CreateHighway/CreateFreewayDetails/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../BBOXIN", D_XSIZE)` ƒ`bbox("../BBOXIN", D_YSIZE)` · `t` = ƒ`centroid("../BBOXIN", D_X)` ƒ`centroid("../BBOXIN", D_Y)` ƒ`centroid("../BBOXIN", D_Z)` · `r` = 0 180 0 · `rows` = 2 · `cols` = 50

#### `/CreateHighway/CreateFreewayDetails/knife3` — `clip::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 0.2 0 · `dir` = 0 1 0

#### `/CreateHighway/CreateFreewayDetails/knife1` — `clip::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 0.2 0 · `dir` = 0 1 0

#### `/CreateHighway/CreateFreewayDetails/knife2` — `clip::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=114)]: `clipop` = "below" · `origin` = 0 ƒ`bbox("../BBOXIN", D_YSIZE) - ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/CreateHighway/CreateFreewayDetails/grouprange1` — `grouprange`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "prims" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selecttotal1` = 2

#### `/CreateHighway/CreateFreewayDetails/delete2` — `delete`
- inputs: 0 ← `grouprange1`
- parms [defaults: consensus(n=3347)]: `group` = grouprange1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateFreewayDetails/knife4` — `clip::2.0`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=114)]: `clipop` = "above" · `origin` = 0 ƒ`bbox("../BBOXIN", D_YSIZE) - ch("../knife1/originy")` 0 · `dir` = 0 1 0

#### `/CreateHighway/CreateFreewayDetails/merge1` — `merge`
- inputs: 0 ← `knife3`; 1 ← `delete2`; 2 ← `knife4`

#### `/CreateHighway/CreateFreewayDetails/fuse2` — `fuse::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateHighway/CreateFreewayDetails/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.2 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateFreewayDetails/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateHighway/CreateFreewayDetails/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateHighway/CreateFreewayDetails/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/CreateHighway/CreateFreewayDetails/clean1` — `clean`
- inputs: 0 ← `polybevel1`
- parms: `fusepts` = "on" · `orientpoly` = "on" · `fixoverlap` = "on" · `make_manifold` = "on"

#### `/CreateHighway/CreateFreewayDetails/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateHighway/CreateFreewayDetails/transform7` — `xform`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateHighway/CreateFreewayDetails/facet1` — `facet`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateHighway/CreateFreewayDetails/delete1` — `delete`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=3347)]: `group` = " 0 1" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateFreewayDetails/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateFreewayDetails/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.3 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateFreewayDetails/transform5` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateHighway/CreateFreewayDetails/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude2/dist")*2` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateFreewayDetails/transform6` — `xform`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateHighway/CreateFreewayDetails/group1` — `groupcreate`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateHighway/CreateFreewayDetails/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=2149)]: `group` = group1 · `dist` = 0.2 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0 · `scale` = 1 1 0.8 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateFreewayDetails/transform8` — `xform`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateHighway/CreateFreewayDetails/clean2` — `clean`
- inputs: 0 ← `transform8`
- parms: `fusepts` = "on" · `orientpoly` = "on" · `fixoverlap` = "on" · `make_manifold` = "on"

#### `/CreateHighway/CreateFreewayDetails/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `clean2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateHighway/CreateFreewayDetails/transform10` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../polyextrude3/translatey")+ch("../polyextrude5/dist")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateFreewayDetails/merge2` — `merge`
- inputs: 0 ← `uvunwrap2`; 1 ← `transform10`

#### `/CreateHighway/CreateFreewayDetails/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/CreateHighway/CreateFreewayDetails/switch1` — `switch`
- inputs: 0 ← `transform7`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/CreateHighway/CreateFreewayDetails/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateHighway/CreateFreewayDetails/transform4` — `xform`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateFreewayDetails/attribdelete1` — `attribdelete`
- inputs: 0 ← `transform4`
- parms: `ptdel` = right · `dtldel` = "coverage numnonpacked"

#### `/CreateHighway/CreateFreewayDetails/divide1` — `divide`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreateHighway/CreateFreewayDetails/RoadDivider` — `attribcreate::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateHighway/CreateFreewayDetails/color1` — `color`
- inputs: 0 ← `RoadDivider`
- parms: `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateFreewayDetails/polyframe1` — `polyframe`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=48)]: `N` = N

#### `/CreateHighway/CreateFreewayDetails/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyframe1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 2 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateFreewayDetails/facet2` — `facet`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/CreateHighway/CreateFreewayDetails/foreach_begin2` — `block_begin`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/CreateHighway/CreateFreewayDetails/normal1` — `normal`
- inputs: 0 ← `foreach_begin2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateHighway/CreateFreewayDetails/transform15` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/CreateHighway/CreateFreewayDetails/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform15`
- parms [defaults: consensus(n=879)]: `deldegen` = "off" · `deldegenpoints` = "on" · `recomputenml` = "off"

#### `/CreateHighway/CreateFreewayDetails/foreach_end2` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/CreateHighway/CreateFreewayDetails/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `foreach_end2`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateFreewayDetails/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `color1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateHighway/CreateFreewayDetails/transform20` — `xform`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -1 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateHighway/CreateFreewayDetails/merge5` — `merge`
- inputs: 0 ← `color5`; 1 ← `transform20`

#### `/CreateHighway/CreateFreewayDetails/switch2` — `switch` [template]
- inputs: 0 ← `subnet1`; 1 ← `merge5`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/CreateHighway/CreateFreewayDetails/attribdelete2` — `attribdelete`
- inputs: 0 ← `switch2`
- parms: `ptdel` = right

#### `/CreateHighway/CreateFreewayDetails/attribpromote1` — `attribpromote`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/CreateHighway/CreateFreewayDetails/normal2` — `normal`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 12 · `origifzero` = "on"

#### `/CreateHighway/CreateFreewayDetails/pack1` — `pack` [display, render]
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=42)]: `createpath` = "off" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = * · `transfer_groups` = ""

#### `/CreateHighway/CreateFreewayDetails/output0` — `output`
- inputs: 0 ← `pack1`
- parms: `outputidx` = 0

#### `/CreateHighway/CreateFreewayDetails/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 2 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateHighway/CreateFreewayDetails/transform2` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 90 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateHighway/CreateFreewayDetails/BBOXIN` — `null`
- inputs: 0 ← `transform2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateHighway/CreateFreewayDetails/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `resample3`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateFreewayDetails/color2` — `color`
- inputs: 0 ← `foreach_end1`
- parms: `group` = @name=RoadLines · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateFreewayDetails/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = @name=Reflector · `color` = 1 0.608 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateFreewayDetails/color4` — `color`
- inputs: 0 ← `color3`
- parms: `group` = @name=ReflectorBase · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateHighway/CreateFreewayDetails/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `resample4`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateHighway/CreateFreewayDetails/blast2` — `blast`
- inputs: 0 ← `carve6`
- parms [defaults: consensus(n=1024)]: `group` = o · `negate` = "on"

#### `/CreateHighway/CreateFreewayDetails/merge9` — `merge`
- inputs: 0 ← `blast2`; 1 ← `blast4`

#### `/CreateHighway/CreateFreewayDetails/attribdelete3` — `attribdelete`
- inputs: 0 ← `attribwrangle3`
- parms: `vtxdel` = uv

#### `/CreateHighway/CreateFreewayDetails/attribdelete4` — `attribdelete`
- inputs: 0 ← `attribwrangle2`
- parms: `vtxdel` = uv

### Network `/CreateHighway/CreateFreewayDetails/subnet1` (4 nodes, context Sop)


#### `/CreateHighway/CreateFreewayDetails/subnet1/groupdelete2` — `groupdelete`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateHighway/CreateFreewayDetails/subnet1/material1` — `material` [display, render]
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=77)]: `num_materials` = 3 · `group1` = "@name=Reflector @name=Reflector1" · `shop_materialpath1` = ../mats/RoadDetails_Reflectors · `group2` = "@name=ReflectorBase @name=ReflectorBase1" · `shop_materialpath2` = ../mats/RoadDetails_Metal · `group3` = "@name=RoadLines @name=RoadLines1 @name=RoadLinesYellow" · `shop_materialpath3` = ../mats/RoadDetails_Lines

#### `/CreateHighway/CreateFreewayDetails/subnet1/output0` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/CreateHighway/CreateFreewayDetails/subnet1/mats` — `matnet`

### Network `/CreateHighway/CreateFreewayDetails/subnet1/mats` (3 nodes, context Vop)


#### `/CreateHighway/CreateFreewayDetails/subnet1/mats/RoadDetails_Reflectors` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateHighway/CreateFreewayDetails/subnet1/mats/RoadDetails_Metal` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateHighway/CreateFreewayDetails/subnet1/mats/RoadDetails_Lines` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateHighway/CreateMainRoad_02` (22 nodes, context Sop)

- dots: __dot1 ← polyextrude1 0 1

#### `/CreateHighway/CreateMainRoad_02/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../MainRoadOut

#### `/CreateHighway/CreateMainRoad_02/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "quadcut"

#### `/CreateHighway/CreateMainRoad_02/unpack2` — `unpack`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=8)]: `group` = "" · `limit_iterations` = "on" · `iterations` = 1 · `detail_attributes` = "detail" · `transfer_attributes` = "" · `transfer_groups` = "" · `apply_style_sheets` = "off" · `scene_style_sheet` = "" · `obj_style_sheet` = "" · `dotransform` = "on" · `convertpolysoup` = "off"

#### `/CreateHighway/CreateMainRoad_02/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `unpack2`
- parms [defaults: consensus(n=744)]: `splitloc` = 2423e0:0.545034 · `pathtype` = "quadcut"

#### `/CreateHighway/CreateMainRoad_02/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 2423e2:0.833636 · `pathtype` = "quadcut"

#### `/CreateHighway/CreateMainRoad_02/blast1` — `blast`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=1024)]: `group` = "3231 3233 3235 3237 3239 3241 3243 3245 3247 3249 3251 3253 3255 3257 3259 3261 3263 3265 3267 3269 3271 3273 3275 3277 3279 3281 3283 3285 3287 3289 3291 3293 3295 3297 3299 3301 3303 3305 3307 3309 3311 3313 3315 3317 3319 3321 3323 3325 3327 3329 3331 3333 3335 3337 3339 3341 3343 3345 3347 3349 3351 3353 3355 3357 3359 3361 3363 3365 3367 3369 3371 3373 3375 3377 3379 3381 3383 3385 3387 3389 3391 3393 3395 3397 3399 3401 3403 3405 3407 3409 3411 3413 3415 3417 3419 3421 3423 3425 3427 3429 3431 3433 3435 3437 3439 3441 3443 3445 3447 3449 3451 3453 3455 3457 3459 3461 3463 3465 3467 3469 3471 3473 3475 3477 3479 3481 3483 3485 3487 3489 3491 3493 3495 3497 3499 3501 3503 3505 3507 3509 3511 3513 3515 3517 3519 3521 3523 3525 3527 3529 3531 3533 3535 3537 3539 3541 3543 3545 3547 3549 3551 3553 3555 3557 3559 3561 3563 3565 3567 3569 3571 3573 3575 3577 3579 3581 3583 3585 3587 3589 3591 3593 3595 3597 3599 3601 3603 3605 3607 3609 3611 3613 3615 3617 3619 3621 3623 3625 3627 3629 3631 3633 3635 3637 3639 3641 3643 3645 3647 3649 3651 3653 3655 3657 3659 3661 3663 3665 3667 3669 3671 3673 3675 3677 3679 3681 3683 3685 3687 3689 3691 3693 3695 3697 3699 3701 3703 3705 3707 3709 3711 3713 3715 3717 3719 3721 3723 3725 3727 3729 3731 3733 3735 3737 3739 3741 3743 3745 3747 3749 3751 3753 3755 3757 3759 3761 3763 3765 3767 3769 3771 3773 3775 3777 3779 3781 3783 3785 3787 3789 3791 3793 3795 3797 3799 3801 3803 3805 3807 3809 3811 3813 3815 3817 3819 3821 3823 3825 3827 3829 3831 3833 3835 3837 3839 3841 3843 3845 3847 3849 3851 3853 3855 3857 3859 3861 3863 3865 3867 3869 3871 3873 3875 3877 3879 3881 3883 3885 3887 3889 3891 3893 3895 3897 3899 3901 3903 3905 3907 3909 3911 3913 3915 3917 3919 3921 3923 3925 3927 3929 3931 3933 3935 3937 3939 3941 3943 3945 3947 3949 3951 3953 3955 3957 3959 3961 3963 3965 3967 3969 3971 3973 3975 3977 3979 3981 3983 3985 3987 3989 3991 3993 3995 3997 3999 4001 4003 4005 4007 4009 4011 4013 4015 4017 4019 4021 4023 4025 4027 4029 4031 4033 4035 4037 4039 4041 4043 4045 4047 4049 4051 4053 4055 4057 4059 4061 4063 4065 4067 4069 4071 4073 4075 4077 4079 4081 4083 4085 4087 4089 4091 4093 4095 4097 4099 4101 4103 4105 4107 4109 4111 4113 4115 4117 4119 4121 4123 4125 4127 4129 4131 4133 4135 4137 4139 4141 4143 4145 4147 4149 4151 4153 4155 4157 4159 4161 4163 4165 4167 4169 4171 4173 4175 4177 4179 4181 4183 4185 4187 4189 4191 4193 4195 4197 4199 4201 4203 4205 4207 4209 4211 4213 4215 4217 4219 4221 4223 4225 4227 4229 4231 4233 4235 4237 4239 4241 4243 4245 4247 4249 4251 4253 4255 4257 4259 4261 4263 4265 4267 4269 4271 4273 4275 4277 4279 4281 4283 4285 4287 4289 4291 4293 4295 4297 4299 4301 4303 4305 4307 4309 4311 4313 4315 4317 4319 4321 4323 4325 4327 4329 4331 4333 4335 4337 4339 4341 4343 4345 4347 4349 4351 4353 4355 4357 4359 4361 4363 4365 4367 4369 4371 4373 4375 4377 4379 4381 4383 4385 4387 4389 4391 4393 4395 4397 4399 4401 4403 4405 4407 4409 4411 4413 4415 4417 4419 4421 4423 4425 4427 4429 4431 4433 4435 4437 4439 4441 4443 4445 4447 4449 4451 4453 4455 4457 4459 4461 4463 4465 4467 4469 4471 4473 4475 4477 4479 4481 4483 4485 4487 4489 4491 4493 4495 4497 4499 4501 4503 4505 4507 4509 4511 4513 4515 4517 4519 4521 4523 4525 4527 4529 4531 4533 4535 4537 4539 4541 4543 4545 4547 4549 4551 4553 4555 4557 4559 4561 4563 4565 4567 4569 4571 4573 4575 4577 4579 4581 4583 4585 4587 4589 4591 4593 4595 4597 4599 4601 4603 4605 4607 4609 4611 4613 4615 4617 4619 4621 4623 4625 4627 4629 4631 4633 4635 4637 4639 4641 4643 4645 4647 4649 4651 4653 4655 4657 4659 4661 4663 4665 4667 4669 4671 4673 4675 4677 4679 4681 4683 4685 4687 4689 4691 4693 4695 4697 4699 4701 4703 4705 4707 4709 4711 4713 4715 4717 4719 4721 4723 4725 4727 4729 4731 4733 4735 4737 4739 4741 4743 4745 4747 4749 4751 4753 4755 4757 4759 4761 4763 4765 4767 4769 4771 4773 4775 4777 4779 4781 4783 4785 4787 4789 4791 4793 4795 4797 4799 4801 4803 4805 4807 4809 4811 4813 4815 4817 4819 4821 4823 4825 4827 4829 4831 4833 4835 4837 4839 4841 4843" · `negate` = "off"

#### `/CreateHighway/CreateMainRoad_02/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 0-807 · `negate` = "off"

#### `/CreateHighway/CreateMainRoad_02/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=160)]: `group` = "p3230-3231 p1614-1615"

#### `/CreateHighway/CreateMainRoad_02/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=2149)]: `group` = "p4846-6463-6462-6461-6460-6459-6458-6457-6456-6455-6454-6453-6452-6451-6450-6449-6448-6447-6446-6445-6444-6443-6442-6441-6440-6439-6438-6437-6436-6435-6434-6433-6432-6431-6430-6429-6428-6427-6426-6425-6424-6423-6422-6421-6420-6419-6418-6417-6416-6415-6414-6413-6412-6411-6410-6409-6408-6407-6406-6405-6404-6403-6402-6401-6400-6399-6398-6397-6396-6395-6394-6393-6392-6391-6390-6389-6388-6387-6386-6385-6384-6383-6382-6381-6380-6379-6378-6377-6376-6375-6374-6373-6372-6371-6370-6369-6368-6367-6366-6365-6364-6363-6362-6361-6360-6359-6358-6357-6356-6355-6354-6353-6352-6351-6350-6349-6348-6347-6346-6345-6344-6343-6342-6341-6340-6339-6338-6337-6336-6335-6334-6333-6332-6331-6330-6329-6328-6327-6326-6325-6324-6323-6322-6321-6320-6319-6318-6317-6316-6315-6314-6313-6312-6311-6310-6309-6308-6307-6306-6305-6304-6303-6302-6301-6300-6299-6298-6297-6296-6295-6294-6293-6292-6291-6290-6289-6288-6287-6286-6285-6284-6283-6282-6281-6280-6279-6278-6277-6276-6275-6274-6273-6272-6271-6270-6269-6268-6267-6266-6265-6264-6263-6262-6261-6260-6259-6258-6257-6256-6255-6254-6253-6252-6251-6250-6249-6248-6247-6246-6245-6244-6243-6242-6241-6240-6239-6238-6237-6236-6235-6234-6233-6232-6231-6230-6229-6228-6227-6226-6225-6224-6223-6222-6221-6220-6219-6218-6217-6216-6215-6214-6213-6212-6211-6210-6209-6208-6207-6206-6205-6204-6203-6202-6201-6200-6199-6198-6197-6196-6195-6194-6193-6192-6191-6190-6189-6188-6187-6186-6185-6184-6183-6182-6181-6180-6179-6178-6177-6176-6175-6174-6173-6172-6171-6170-6169-6168-6167-6166-6165-6164-6163-6162-6161-6160-6159-6158-6157-6156-6155-6154-6153-6152-6151-6150-6149-6148-6147-6146-6145-6144-6143-6142-6141-6140-6139-6138-6137-6136-6135-6134-6133-6132-6131-6130-6129-6128-6127-6126-6125-6124-6123-6122-6121-6120-6119-6118-6117-6116-6115-6114-6113-6112-6111-6110-6109-6108-6107-6106-6105-6104-6103-6102-6101-6100-6099-6098-6097-6096-6095-6094-6093-6092-6091-6090-6089-6088-6087-6086-6085-6084-6083-6082-6081-6080-6079-6078-6077-6076-6075-6074-6073-6072-6071-6070-6069-6068-6067-6066-6065-6064-6063-6062-6061-6060-6059-6058-6057-6056-6055-6054-6053-6052-6051-6050-6049-6048-6047-6046-6045-6044-6043-6042-6041-6040-6039-6038-6037-6036-6035-6034-6033-6032-6031-6030-6029-6028-6027-6026-6025-6024-6023-6022-6021-6020-6019-6018-6017-6016-6015-6014-6013-6012-6011-6010-6009-6008-6007-6006-6005-6004-6003-6002-6001-6000-5999-5998-5997-5996-5995-5994-5993-5992-5991-5990-5989-5988-5987-5986-5985-5984-5983-5982-5981-5980-5979-5978-5977-5976-5975-5974-5973-5972-5971-5970-5969-5968-5967-5966-5965-5964-5963-5962-5961-5960-5959-5958-5957-5956-5955-5954-5953-5952-5951-5950-5949-5948-5947-5946-5945-5944-5943-5942-5941-5940-5939-5938-5937-5936-5935-5934-5933-5932-5931-5930-5929-5928-5927-5926-5925-5924-5923-5922-5921-5920-5919-5918-5917-5916-5915-5914-5913-5912-5911-5910-5909-5908-5907-5906-5905-5904-5903-5902-5901-5900-5899-5898-5897-5896-5895-5894-5893-5892-5891-5890-5889-5888-5887-5886-5885-5884-5883-5882-5881-5880-5879-5878-5877-5876-5875-5874-5873-5872-5871-5870-5869-5868-5867-5866-5865-5864-5863-5862-5861-5860-5859-5858-5857-5856-5855-5854-5853-5852-5851-5850-5849-5848-5847-5846-5845-5844-5843-5842-5841-5840-5839-5838-5837-5836-5835-5834-5833-5832-5831-5830-5829-5828-5827-5826-5825-5824-5823-5822-5821-5820-5819-5818-5817-5816-5815-5814-5813-5812-5811-5810-5809-5808-5807-5806-5805-5804-5803-5802-5801-5800-5799-5798-5797-5796-5795-5794-5793-5792-5791-5790-5789-5788-5787-5786-5785-5784-5783-5782-5781-5780-5779-5778-5777-5776-5775-5774-5773-5772-5771-5770-5769-5768-5767-5766-5765-5764-5763-5762-5761-5760-5759-5758-5757-5756-5755-5754-5753-5752-5751-5750-5749-5748-5747-5746-5745-5744-5743-5742-5741-5740-5739-5738-5737-5736-5735-5734-5733-5732-5731-5730-5729-5728-5727-5726-5725-5724-5723-5722-5721-5720-5719-5718-5717-5716-5715-5714-5713-5712-5711-5710-5709-5708-5707-5706-5705-5704-5703-5702-5701-5700-5699-5698-5697-5696-5695-5694-5693-5692-5691-5690-5689-5688-5687-5686-5685-5684-5683-5682-5681-5680-5679-5678-5677-5676-5675-5674-5673-5672-5671-5670-5669-5668-5667-5666-5665-5664-5663-5662-5661-5660-5659-5658-5656-5657-3232 p3233-4849-4848-4850-4851-4852-4853-4854-4855-4856-4857-4858-4859-4860-4861-4862-4863-4864-4865-4866-4867-4868-4869-4870-4871-4872-4873-4874-4875-4876-4877-4878-4879-4880-4881-4882-4883-4884-4885-4886-4887-4888-4889-4890-4891-4892-4893-4894-4895-4896-4897-4898-4899-4900-4901-4902-4903-4904-4905-4906-4907-4908-4909-4910-4911-4912-4913-4914-4915-4916-4917-4918-4919-4920-4921-4922-4923-4924-4925-4926-4927-4928-4929-4930-4931-4932-4933-4934-4935-4936-4937-4938-4939-4940-4941-4942-4943-4944-4945-4946-4947-4948-4949-4950-4951-4952-4953-4954-4955-4956-4957-4958-4959-4960-4961-4962-4963-4964-4965-4966-4967-4968-4969-4970-4971-4972-4973-4974-4975-4976-4977-4978-4979-4980-4981-4982-4983-4984-4985-4986-4987-4988-4989-4990-4991-4992-4993-4994-4995-4996-4997-4998-4999-5000-5001-5002-5003-5004-5005-5006-5007-5008-5009-5010-5011-5012-5013-5014-5015-5016-5017-5018-5019-5020-5021-5022-5023-5024-5025-5026-5027-5028-5029-5030-5031-5032-5033-5034-5035-5036-5037-5038-5039-5040-5041-5042-5043-5044-5045-5046-5047-5048-5049-5050-5051-5052-5053-5054-5055-5056-5057-5058-5059-5060-5061-5062-5063-5064-5065-5066-5067-5068-5069-5070-5071-5072-5073-5074-5075-5076-5077-5078-5079-5080-5081-5082-5083-5084-5085-5086-5087-5088-5089-5090-5091-5092-5093-5094-5095-5096-5097-5098-5099-5100-5101-5102-5103-5104-5105-5106-5107-5108-5109-5110-5111-5112-5113-5114-5115-5116-5117-5118-5119-5120-5121-5122-5123-5124-5125-5126-5127-5128-5129-5130-5131-5132-5133-5134-5135-5136-5137-5138-5139-5140-5141-5142-5143-5144-5145-5146-5147-5148-5149-5150-5151-5152-5153-5154-5155-5156-5157-5158-5159-5160-5161-5162-5163-5164-5165-5166-5167-5168-5169-5170-5171-5172-5173-5174-5175-5176-5177-5178-5179-5180-5181-5182-5183-5184-5185-5186-5187-5188-5189-5190-5191-5192-5193-5194-5195-5196-5197-5198-5199-5200-5201-5202-5203-5204-5205-5206-5207-5208-5209-5210-5211-5212-5213-5214-5215-5216-5217-5218-5219-5220-5221-5222-5223-5224-5225-5226-5227-5228-5229-5230-5231-5232-5233-5234-5235-5236-5237-5238-5239-5240-5241-5242-5243-5244-5245-5246-5247-5248-5249-5250-5251-5252-5253-5254-5255-5256-5257-5258-5259-5260-5261-5262-5263-5264-5265-5266-5267-5268-5269-5270-5271-5272-5273-5274-5275-5276-5277-5278-5279-5280-5281-5282-5283-5284-5285-5286-5287-5288-5289-5290-5291-5292-5293-5294-5295-5296-5297-5298-5299-5300-5301-5302-5303-5304-5305-5306-5307-5308-5309-5310-5311-5312-5313-5314-5315-5316-5317-5318-5319-5320-5321-5322-5323-5324-5325-5326-5327-5328-5329-5330-5331-5332-5333-5334-5335-5336-5337-5338-5339-5340-5341-5342-5343-5344-5345-5346-5347-5348-5349-5350-5351-5352-5353-5354-5355-5356-5357-5358-5359-5360-5361-5362-5363-5364-5365-5366-5367-5368-5369-5370-5371-5372-5373-5374-5375-5376-5377-5378-5379-5380-5381-5382-5383-5384-5385-5386-5387-5388-5389-5390-5391-5392-5393-5394-5395-5396-5397-5398-5399-5400-5401-5402-5403-5404-5405-5406-5407-5408-5409-5410-5411-5412-5413-5414-5415-5416-5417-5418-5419-5420-5421-5422-5423-5424-5425-5426-5427-5428-5429-5430-5431-5432-5433-5434-5435-5436-5437-5438-5439-5440-5441-5442-5443-5444-5445-5446-5447-5448-5449-5450-5451-5452-5453-5454-5455-5456-5457-5458-5459-5460-5461-5462-5463-5464-5465-5466-5467-5468-5469-5470-5471-5472-5473-5474-5475-5476-5477-5478-5479-5480-5481-5482-5483-5484-5485-5486-5487-5488-5489-5490-5491-5492-5493-5494-5495-5496-5497-5498-5499-5500-5501-5502-5503-5504-5505-5506-5507-5508-5509-5510-5511-5512-5513-5514-5515-5516-5517-5518-5519-5520-5521-5522-5523-5524-5525-5526-5527-5528-5529-5530-5531-5532-5533-5534-5535-5536-5537-5538-5539-5540-5541-5542-5543-5544-5545-5546-5547-5548-5549-5550-5551-5552-5553-5554-5555-5556-5557-5558-5559-5560-5561-5562-5563-5564-5565-5566-5567-5568-5569-5570-5571-5572-5573-5574-5575-5576-5577-5578-5579-5580-5581-5582-5583-5584-5585-5586-5587-5588-5589-5590-5591-5592-5593-5594-5595-5596-5597-5598-5599-5600-5601-5602-5603-5604-5605-5606-5607-5608-5609-5610-5611-5612-5613-5614-5615-5616-5617-5618-5619-5620-5621-5622-5623-5624-5625-5626-5627-5628-5629-5630-5631-5632-5633-5634-5635-5636-5637-5638-5639-5640-5641-5642-5643-5644-5645-5646-5647-5648-5649-5650-5651-5652-5653-5654-5655-4847" · `dist` = 0 · `inset` = 0.6 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 -1 0 · `pivot` = -24.272357940673828 -0.32227611541748047 1188.7551658153534 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on"

#### `/CreateHighway/CreateMainRoad_02/delete1` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateMainRoad_02/delete2` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeSide · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateHighway/CreateMainRoad_02/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=385)]: `group` = !* · `grouptype` = "edges" · `offset` = 0 · `filletshape` = "round" · `divisions` = 1

#### `/CreateHighway/CreateMainRoad_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateHighway/CreateMainRoad_02/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = "RoadSides "

#### `/CreateHighway/CreateMainRoad_02/merge5` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `delete1`

#### `/CreateHighway/CreateMainRoad_02/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateHighway/CreateMainRoad_02/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateHighway/CreateMainRoad_02/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.03 · `filletshape` = "round" · `divisions` = 6

#### `/CreateHighway/CreateMainRoad_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateHighway/CreateMainRoad_02/material1` — `material` [display, render]
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = "@name=RoadBottom @name=RoadSides" · `shop_materialpath1` = ../mats/Road_Concrete · `group2` = @name=RoadTop · `shop_materialpath2` = ../mats/Road_Asphalt

#### `/CreateHighway/CreateMainRoad_02/output0` — `output`
- inputs: 0 ← `material1`
- parms: `outputidx` = 0

#### `/CreateHighway/CreateMainRoad_02/mats` — `matnet`

### Network `/CreateHighway/CreateMainRoad_02/mats` (2 nodes, context Vop)


#### `/CreateHighway/CreateMainRoad_02/mats/Road_Concrete` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateHighway/CreateMainRoad_02/mats/Road_Asphalt` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateCityRail` (54 nodes, context Sop)

- sticky note `__stickynote1`: type = postitnote
matchesdef = 0

- sticky note `__stickynote2`: type = postitnote
matchesdef = 0

- sticky note `__stickynote3`: type = postitnote
matchesdef = 0

- sticky note `__stickynote4`: type = postitnote
matchesdef = 0

- network boxes: `__netbox1`, `__netbox2`, `__netbox3`, `__netbox4`

#### `/CreateCityRail/InjestCurve` — `subnet`

#### `/CreateCityRail/MainCurveOut` — `null`
- inputs: 0 ← `InjestCurve`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/FreewayShape_01_Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `SideHeight` = ƒ`ch("../../FWY_SideHeight")` · `SideRailThickness` = ƒ`ch("../../FWY_SideRailThickness")`
- spare parms: `copyinput`, `cacheinput`, `SideHeight`, `SideRailThickness`

#### `/CreateCityRail/material_assignments` — `AB::MaterialAssignments::1.0`
- nested HDA instance, **UNLOCKED / edited (matchesdef=0)**

#### `/CreateCityRail/FreewayMasterIn` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../FreewayMasterOut

#### `/CreateCityRail/FreewayMasterIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../SideSupportsOut

#### `/CreateCityRail/merge1` — `merge`
- inputs: 0 ← `FreewayMasterIn`; 1 ← `FreewayMasterIn1`

#### `/CreateCityRail/FreewayMasterIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UnderSupportsOut

#### `/CreateCityRail/merge2` — `merge`
- inputs: 0 ← `merge1`; 1 ← `FreewayMasterIn2`

#### `/CreateCityRail/FreewayMasterIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrackOut

#### `/CreateCityRail/merge3` — `merge`
- inputs: 0 ← `merge2`; 1 ← `FreewayMasterIn3`

#### `/CreateCityRail/color1` — `color`
- inputs: 0 ← `merge3`
- parms: `group` = "@name=FreewaySupportRail @name=SideSupportPost" · `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = "@name=RoadConcrete @name=RoadSides" · `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/color3` — `color`
- inputs: 0 ← `color2`
- parms: `group` = @name=RoadMain · `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/pack1` — `pack`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = "" · `transfer_groups` = ""

#### `/CreateCityRail/switch1` — `switch`
- inputs: 0 ← `color3`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../Pack")`

#### `/CreateCityRail/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/CreateCityRail/InjetCurve` — `subnet`

#### `/CreateCityRail/CreateFreewayProfile_01` — `subnet`

#### `/CreateCityRail/sweep1` — `sweep::2.0` [display, render]
- inputs: 0 ← `InjetCurve`; 1 ← `CreateFreewayProfile_01`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/CreateCityRail/OUT_NURBS_ROAD` — `null`
- inputs: 0 ← `sweep1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CleanUp_01` — `subnet`
- inputs: 0 ← `OUT_NURBS_ROAD`

#### `/CreateCityRail/FreewayMasterOut` — `null`
- inputs: 0 ← `CleanUp_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_NURBS_ROAD

#### `/CreateCityRail/delete1` — `delete`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3347)]: `group` = Road · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/carve1` — `carve`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.3 · `secondu` = "on" · `domainu2` = 0.7 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/RoadEdgeCurvesOut` — `null`
- inputs: 0 ← `carve1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_NURBS_ROAD

#### `/CreateCityRail/delete4` — `delete`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=3347)]: `group` = SideOutside* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/carve2` — `carve`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.2 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/EdgeCurvesOut_02` — `null`
- inputs: 0 ← `carve2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_NURBS_ROAD

#### `/CreateCityRail/delete2` — `delete`
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=3347)]: `group` = Road · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/carve4` — `carve`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/RoadCenterLineOut` — `null`
- inputs: 0 ← `carve4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_NURBS_ROAD

#### `/CreateCityRail/delete3` — `delete`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3347)]: `group` = SideTop* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/carve5` — `carve`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/SideSupportCenterlinesOut` — `null`
- inputs: 0 ← `carve5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../OUT_NURBS_ROAD

#### `/CreateCityRail/delete5` — `delete`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=3347)]: `group` = Underside · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/carve6` — `carve`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/UnderSideOut` — `null`
- inputs: 0 ← `carve6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CreateSideSupports` — `subnet`

#### `/CreateCityRail/SideSupportsOut` — `null`
- inputs: 0 ← `CreateSideSupports`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/FreewayUndersideCurve` — `null`
- inputs: 0 ← `CreateFreewayProfile_01` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CreateUnderSupports` — `subnet`

#### `/CreateCityRail/UnderSupportsOut` — `null`
- inputs: 0 ← `CreateUnderSupports`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CreateTrack` — `subnet`

#### `/CreateCityRail/TrackOut` — `null`
- inputs: 0 ← `CreateTrack`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CreateTunnel` — `subnet`

#### `/CreateCityRail/TunnelOut` — `null`
- inputs: 0 ← `CreateTunnel`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/null1` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/output1` — `output`
- inputs: 0 ← `null1`
- parms: `outputidx` = 1

### Network `/CreateCityRail/InjestCurve` (5 nodes, context Sop)


#### `/CreateCityRail/InjestCurve/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../MasterCurveIn

#### `/CreateCityRail/InjestCurve/resample3` — `resample`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 400

#### `/CreateCityRail/InjestCurve/attribdelete3` — `attribdelete`
- inputs: 0 ← `resample3`
- parms: `ptdel` = "N curveu"

#### `/CreateCityRail/InjestCurve/attribdelete4` — `attribdelete` [display, render]
- inputs: 0 ← `attribdelete3`
- parms: `primdel` = Cd

#### `/CreateCityRail/InjestCurve/output0` — `output`
- inputs: 0 ← `attribdelete4`
- parms: `outputidx` = 0

### Network `/CreateCityRail/material_assignments` (9 nodes, context Sop)


#### `/CreateCityRail/material_assignments/mats` — `matnet`

#### `/CreateCityRail/material_assignments/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/material_assignments/material1` — `material`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = "@name=RoadBottom @name=RoadSides" · `shop_materialpath1` = ../mats/Road_Concrete · `group2` = @name=RoadTop · `shop_materialpath2` = ../mats/Road_Asphalt

#### `/CreateCityRail/material_assignments/UE_MAT_RoadMain` — `attribcreate::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1005)]: `group` = @name=RoadMain · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayAsphalt_Road.MI_FreewayAsphalt_Road'

#### `/CreateCityRail/material_assignments/UE_MAT_Concrete` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_RoadMain`
- parms [defaults: consensus(n=1005)]: `group` = "@name=RoadConcrete @name=RoadMainEnds @name=SideSupportPost @name=SupportBeam @name=SupportColumn" · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayConcrete_Under.MI_FreewayConcrete_Under'

#### `/CreateCityRail/material_assignments/UE_MAT_Concrete1` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Concrete`
- parms [defaults: consensus(n=1005)]: `group` = @name=RoadSides · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayAsphalt_Shoulder.MI_FreewayAsphalt_Shoulder'

#### `/CreateCityRail/material_assignments/switch1` — `switch`
- inputs: 0 ← `material1`; 1 ← `UE_MAT_Concrete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

#### `/CreateCityRail/material_assignments/null2` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/material_assignments/output0` — `output` [display, render]
- inputs: 0 ← `null2`
- parms: `outputidx` = 0

### Network `/CreateCityRail/material_assignments/mats` (2 nodes, context Vop)


#### `/CreateCityRail/material_assignments/mats/Road_Concrete` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/CreateCityRail/material_assignments/mats/Road_Asphalt` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/CreateCityRail/InjetCurve` (2 nodes, context Sop)


#### `/CreateCityRail/InjetCurve/MainCurveIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../MainCurveOut

#### `/CreateCityRail/InjetCurve/output0` — `output` [display, render]
- inputs: 0 ← `MainCurveIn1`
- parms: `outputidx` = 0

### Network `/CreateCityRail/CreateFreewayProfile_01` (55 nodes, context Sop)


#### `/CreateCityRail/CreateFreewayProfile_01/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 ƒ`ch("../../FreewayShape_01_Control/SideHeight")` 0

#### `/CreateCityRail/CreateFreewayProfile_01/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0 ƒ`ch("../add1/pt1y")` 0 · `pt1` = ƒ`ch("../../FreewayShape_01_Control/SideRailThickness")` ƒ`ch("pt0y")` 0

#### `/CreateCityRail/CreateFreewayProfile_01/convert5` — `convert`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateCityRail/CreateFreewayProfile_01/color4` — `color`
- inputs: 0 ← `convert5`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/CreateFreewayProfile_01/SideOutside1` — `groupcreate`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCityRail/CreateFreewayProfile_01/convert6` — `convert`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateCityRail/CreateFreewayProfile_01/color5` — `color`
- inputs: 0 ← `convert6`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/CreateFreewayProfile_01/SideTop1` — `groupcreate`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCityRail/CreateFreewayProfile_01/add3` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add2/pt1x")` ƒ`ch("../add2/pt1y")` 0 · `pt1` = ƒ`ch("pt0x")` ƒ`ch("../add2/pt1y") * ch("../../../FWY_InteriorWallHeight")` 0

#### `/CreateCityRail/CreateFreewayProfile_01/convert7` — `convert`
- inputs: 0 ← `add3`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateCityRail/CreateFreewayProfile_01/color6` — `color`
- inputs: 0 ← `convert7`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/CreateFreewayProfile_01/SideInside1` — `groupcreate`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCityRail/CreateFreewayProfile_01/add5` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add3/pt1x")` ƒ`ch("../add2/pt1y") * ch("../../../FWY_InteriorWallHeight")` 0 · `pt1` = ƒ`ch("../../../FWY_FreewayWdth") - (ch("../add3/pt1x")*2)` ƒ`ch("pt0y")` 0

#### `/CreateCityRail/CreateFreewayProfile_01/resample1` — `resample`
- inputs: 0 ← `add5`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2

#### `/CreateCityRail/CreateFreewayProfile_01/transform5` — `xform`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=3618)]: `group` = 1 · `grouptype` = "points" · `t` = 0 ƒ`-ch("../../../FWY_MainRoadArcHeight")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` 0 · `invertxform` = "on"

#### `/CreateCityRail/CreateFreewayProfile_01/convert4` — `convert`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 4 · `orderu` = 4

#### `/CreateCityRail/CreateFreewayProfile_01/resample4` — `resample`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 20

#### `/CreateCityRail/CreateFreewayProfile_01/convert12` — `convert`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateCityRail/CreateFreewayProfile_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `convert12`
- parms: `ptdel` = Pw

#### `/CreateCityRail/CreateFreewayProfile_01/carve1` — `carve`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/CreateFreewayProfile_01/color12` — `color`
- inputs: 0 ← `carve1`
- parms: `class` = 1 · `color` = 1 0 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/CreateFreewayProfile_01/RoadEdge1` — `groupcreate`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCityRail/CreateFreewayProfile_01/carve3` — `carve`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`ch("../carve1/domainu2")` · `secondu` = "on" · `domainu2` = ƒ`1 -ch("../carve1/domainu2")` · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/CreateFreewayProfile_01/color7` — `color`
- inputs: 0 ← `carve3`
- parms: `class` = 1 · `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/CreateFreewayProfile_01/Road` — `groupcreate`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCityRail/CreateFreewayProfile_01/carve2` — `carve`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = ƒ`ch("../carve3/domainu2")` · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/CreateFreewayProfile_01/color13` — `color`
- inputs: 0 ← `carve2`
- parms: `class` = 1 · `color` = 1 0 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/CreateFreewayProfile_01/RoadEdge2` — `groupcreate`
- inputs: 0 ← `color13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCityRail/CreateFreewayProfile_01/merge2` — `merge`
- inputs: 0 ← `RoadEdge1`; 1 ← `Road`; 2 ← `RoadEdge2`

#### `/CreateCityRail/CreateFreewayProfile_01/add6` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt1x")` ƒ`ch("../add5/pt1y")` 0 · `pt1` = ƒ`ch("pt0x")` ƒ`ch("../add3/pt0y")` 0

#### `/CreateCityRail/CreateFreewayProfile_01/convert8` — `convert`
- inputs: 0 ← `add6`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateCityRail/CreateFreewayProfile_01/color8` — `color`
- inputs: 0 ← `convert8`
- parms: `class` = 1 · `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/CreateFreewayProfile_01/SideInside2` — `groupcreate`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCityRail/CreateFreewayProfile_01/add7` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add5/pt1x")` ƒ`ch("../add6/pt1y")` 0 · `pt1` = ƒ`ch("pt0x") + ch("../add2/pt1x")` ƒ`ch("pt0y")` 0

#### `/CreateCityRail/CreateFreewayProfile_01/convert9` — `convert`
- inputs: 0 ← `add7`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateCityRail/CreateFreewayProfile_01/color9` — `color`
- inputs: 0 ← `convert9`
- parms: `class` = 1 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/CreateFreewayProfile_01/SideTop2` — `groupcreate`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCityRail/CreateFreewayProfile_01/add8` — `add`
- parms [defaults: consensus(n=450)]: `points` = 2 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add7/pt1x")` ƒ`ch("../add7/pt1y")` ƒ`ch("../add7/pt1z")` · `pt1` = ƒ`ch("../add7/pt1x")` 0 ƒ`ch("../add7/pt1z")`

#### `/CreateCityRail/CreateFreewayProfile_01/convert10` — `convert`
- inputs: 0 ← `add8`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateCityRail/CreateFreewayProfile_01/color10` — `color`
- inputs: 0 ← `convert10`
- parms: `class` = 1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/CreateFreewayProfile_01/SideOutside2` — `groupcreate`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCityRail/CreateFreewayProfile_01/add9` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../add8/pt1x")` ƒ`ch("../add8/pt1y")` ƒ`ch("../add8/pt1z")` · `pt1` = ƒ`ch("../add8/pt1x") - (ch("../add8/pt1x")*ch("../../../FWY_UndersideInset"))` ƒ`-ch("../../../FWY_UndersideHeightOffset")` 0 · `pt2` = ƒ`(ch("../add8/pt1x")*ch("../../../FWY_UndersideInset"))` ƒ`ch("pt1y")` 0 · `pt3` = 0 0 0

#### `/CreateCityRail/CreateFreewayProfile_01/convert11` — `convert`
- inputs: 0 ← `add9`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/CreateCityRail/CreateFreewayProfile_01/Underside` — `groupcreate`
- inputs: 0 ← `convert11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCityRail/CreateFreewayProfile_01/delete1` — `delete`
- inputs: 0 ← `convert11`
- parms [defaults: consensus(n=3347)]: `group` = "1 2" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateFreewayProfile_01/UndersideForSupports` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateCityRail/CreateFreewayProfile_01/merge3` — `merge`
- inputs: 0 ← `Underside`; 1 ← `UndersideForSupports`

#### `/CreateCityRail/CreateFreewayProfile_01/color11` — `color`
- inputs: 0 ← `merge3`
- parms: `class` = 1 · `color` = 0 1 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateCityRail/CreateFreewayProfile_01/merge1` — `merge`
- inputs: 0 ← `SideOutside1`; 1 ← `SideTop1`; 2 ← `SideInside1`; 3 ← `merge2`; 4 ← `SideInside2`; 5 ← `SideTop2`; 6 ← `SideOutside2`; 7 ← `color11`

#### `/CreateCityRail/CreateFreewayProfile_01/transform4` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCityRail/CreateFreewayProfile_01/delete3` — `delete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3347)]: `group` = UndersideForSupports · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateFreewayProfile_01/output0` — `output` [display, render]
- inputs: 0 ← `delete3`
- parms: `outputidx` = 0

#### `/CreateCityRail/CreateFreewayProfile_01/delete2` — `delete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3347)]: `group` = UndersideForSupports · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateFreewayProfile_01/output1` — `output`
- inputs: 0 ← `delete2`
- parms: `outputidx` = 1

#### `/CreateCityRail/CreateFreewayProfile_01/transform1` — `xform`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../../../FWY_FreewayWdth")` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

### Network `/CreateCityRail/CleanUp_01` (32 nodes, context Sop)

- dots: __dot1 ← attribdelete1 0 1

#### `/CreateCityRail/CleanUp_01/convert1` — `convert`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateCityRail/CleanUp_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `convert1`
- parms: `ptdel` = right · `primdel` = Cd

#### `/CreateCityRail/CleanUp_01/delete1` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = Road · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CleanUp_01/RoadMain` — `attribcreate::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateCityRail/CleanUp_01/delete2` — `delete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3347)]: `group` = RoadEdge* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CleanUp_01/RoadSides` — `attribcreate::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateCityRail/CleanUp_01/edgeBev1` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateCityRail/CleanUp_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `edgeBev1`
- parms [defaults: consensus(n=385)]: `group` = edgeBev1 · `grouptype` = "guess" · `offset` = 0.05 · `filletshape` = "round" · `divisions` = 1

#### `/CreateCityRail/CleanUp_01/RoadConcrete` — `attribcreate::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateCityRail/CleanUp_01/merge1` — `merge`
- inputs: 0 ← `RoadMain`; 1 ← `RoadSides`; 2 ← `RoadConcrete`

#### `/CreateCityRail/CleanUp_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCityRail/CleanUp_01/fuse2` — `fuse::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateCityRail/CleanUp_01/polyfill1` — `polyfill`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/CreateCityRail/CleanUp_01/delete7` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CleanUp_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/CreateCityRail/CleanUp_01/RoadMainEnds` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateCityRail/CleanUp_01/merge3` — `merge`
- inputs: 0 ← `groupdelete1`; 1 ← `RoadMainEnds`

#### `/CreateCityRail/CleanUp_01/fuse3` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateCityRail/CleanUp_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateCityRail/CleanUp_01/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 3

#### `/CreateCityRail/CleanUp_01/groupdelete2` — `groupdelete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCityRail/CleanUp_01/normal1` — `normal`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateCityRail/CleanUp_01/IN1` — `null`
- inputs: 0 ← `normal1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CleanUp_01/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CleanUp_01/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateCityRail/CleanUp_01/output0` — `output` [display, render]
- inputs: 0 ← `switch_UE_Attributes`
- parms: `outputidx` = 0

#### `/CreateCityRail/CleanUp_01/delete3` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = SideInside* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CleanUp_01/delete4` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = SideOutside* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CleanUp_01/delete5` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = SideTop* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CleanUp_01/delete6` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = Underside · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CleanUp_01/merge2` — `merge`
- inputs: 0 ← `delete3`; 1 ← `delete4`; 2 ← `delete5`; 3 ← `delete6`

#### `/CreateCityRail/CleanUp_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

### Network `/CreateCityRail/CreateSideSupports` (37 nodes, context Sop)

- dots: __dot1 ← attribwrangle1 0 1; __dot2 ← attribwrangle2 0 1

#### `/CreateCityRail/CreateSideSupports/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../SideSupportCenterlinesOut

#### `/CreateCityRail/CreateSideSupports/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../RailSupportOut_02

#### `/CreateCityRail/CreateSideSupports/transform6` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCityRail/CreateSideSupports/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = FreewaySupportRail

#### `/CreateCityRail/CreateSideSupports/IN1` — `null`
- inputs: 0 ← `attribcreate1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CreateSideSupports/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CreateSideSupports/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateCityRail/CreateSideSupports/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch_UE_Attributes`; 1 ← `(__dot1)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateCityRail/CreateSideSupports/delete6` — `delete`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateSideSupports/delete7` — `delete`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateSideSupports/object_merge10` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "local" · `objpath1` = ../../../RailSupportOut_02

#### `/CreateCityRail/CreateSideSupports/transform7` — `xform`
- inputs: 0 ← `object_merge10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCityRail/CreateSideSupports/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = FreewaySupportRail

#### `/CreateCityRail/CreateSideSupports/IN2` — `null`
- inputs: 0 ← `attribcreate2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CreateSideSupports/attribwrangle8` — `attribwrangle`
- inputs: 0 ← `IN2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CreateSideSupports/switch_UE_Attributes1` — `switch`
- inputs: 0 ← `IN2`; 1 ← `attribwrangle8`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateCityRail/CreateSideSupports/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `switch_UE_Attributes1`; 1 ← `(__dot2)`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = variant

#### `/CreateCityRail/CreateSideSupports/merge1` — `merge`
- inputs: 0 ← `copytopoints1`; 1 ← `copytopoints2`

#### `/CreateCityRail/CreateSideSupports/delete8` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = CenterPoint · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateSideSupports/add1` — `add`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/CreateCityRail/CreateSideSupports/delete9` — `delete`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=3347)]: `group` = CenterPoint · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateSideSupports/add2` — `add`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/CreateCityRail/CreateSideSupports/sweep2` — `sweep::2.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "tube" · `cols` = 24 · `radius` = ƒ`point("../add1",0, "TubeRadius", 0)* 0.5` · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/CreateCityRail/CreateSideSupports/sweep3` — `sweep::2.0`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "tube" · `cols` = ƒ`ch("../sweep2/cols")` · `radius` = ƒ`ch("../sweep2/radius")` · `endcaptype` = ƒ`ch("../sweep2/endcaptype")` · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "on" · `attributes_folder` = 0

#### `/CreateCityRail/CreateSideSupports/normal1` — `normal`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateCityRail/CreateSideSupports/delete10` — `delete`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3347)]: `group` = CenterPoint · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateSideSupports/normal2` — `normal`
- inputs: 0 ← `sweep3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/CreateCityRail/CreateSideSupports/merge2` — `merge` [display, render]
- inputs: 0 ← `normal1`; 1 ← `delete10`; 2 ← `normal2`

#### `/CreateCityRail/CreateSideSupports/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = "TubeRadius right"

#### `/CreateCityRail/CreateSideSupports/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = CenterPoint

#### `/CreateCityRail/CreateSideSupports/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

#### `/CreateCityRail/CreateSideSupports/resample1` — `resample`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 20 · `dosegs` = "off" · `segs` = 10

#### `/CreateCityRail/CreateSideSupports/resample2` — `resample`
- inputs: 0 ← `delete7`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = ƒ`ch("../resample1/length")` · `dosegs` = "off" · `segs` = 10

#### `/CreateCityRail/CreateSideSupports/orientalongcurve1` — `orientalongcurve`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/CreateCityRail/CreateSideSupports/orientalongcurve2` — `orientalongcurve`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/CreateCityRail/CreateSideSupports/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `orientalongcurve2`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CreateSideSupports/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `orientalongcurve1`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

### Network `/CreateCityRail/CreateUnderSupports` (51 nodes, context Sop)


#### `/CreateCityRail/CreateUnderSupports/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../FreewayUndersideCurve

#### `/CreateCityRail/CreateUnderSupports/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../UnderSideOut

#### `/CreateCityRail/CreateUnderSupports/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 6 · `closedall` = "on" · `usept0` = "on" · `pt1` = ƒ`ch("../Control/TotalLength")` 0 0 · `pt2` = ƒ`ch("pt1x")` ƒ`-ch("../Control/TotalHeight")` 0 · `pt3` = ƒ`ch("pt1x") - ch("../Control/LowerChamferLength")` ƒ`ch("pt2y")-ch("../Control/LowerChamferDepth")` 0 · `pt4` = ƒ`ch("../Control/LowerChamferLength")` ƒ`ch("pt3y")` 0 · `pt5` = 0 ƒ`-ch("../Control/LowerChamferDepth")` 0

#### `/CreateCityRail/CreateUnderSupports/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 3 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateCityRail/CreateUnderSupports/polybevel_Chamfer` — `polybevel::3.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "guess" · `offset` = 0.06 · `filletshape` = "round" · `divisions` = 1

#### `/CreateCityRail/CreateUnderSupports/polybevel_Bevel` — `polybevel::3.0`
- inputs: 0 ← `polybevel_Chamfer`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "guess" · `offset` = 0.006 · `filletshape` = "round" · `divisions` = 2

#### `/CreateCityRail/CreateUnderSupports/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel_Bevel`
- parms [defaults: consensus(n=702)]: `spacing` = 0.01

#### `/CreateCityRail/CreateUnderSupports/SupportBeam` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateCityRail/CreateUnderSupports/normal1` — `normal`
- inputs: 0 ← `SupportBeam`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/CreateCityRail/CreateUnderSupports/transform2` — `xform`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMAX` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateCityRail/CreateUnderSupports/Underside` — `groupcreate`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/CreateCityRail/CreateUnderSupports/IN2` — `null`
- inputs: 0 ← `Underside`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CreateUnderSupports/attribwrangle5` — `attribwrangle`
- inputs: 0 ← `IN2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CreateUnderSupports/switch_UE_Attributes` — `switch`
- inputs: 0 ← `IN2`; 1 ← `attribwrangle5`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateCityRail/CreateUnderSupports/carve1` — `carve`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.02 · `secondu` = "on" · `domainu2` = 0.98 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/CreateUnderSupports/convert1` — `convert`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/CreateCityRail/CreateUnderSupports/resample1` — `resample`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 40 · `dosegs` = "off" · `segs` = 10

#### `/CreateCityRail/CreateUnderSupports/CopyGroup` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".")` · `grouptype1` = "points" · `start1` = 0 · `end1` = 0 · `invert1` = "off" · `selectamount1` = 2 · `selecttotal1` = 4

#### `/CreateCityRail/CreateUnderSupports/orientalongcurve1` — `orientalongcurve`
- inputs: 0 ← `CopyGroup`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/CreateCityRail/CreateUnderSupports/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `orientalongcurve1`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CreateUnderSupports/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `switch_UE_Attributes`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = CopyGroup · `idattrib` = name

#### `/CreateCityRail/CreateUnderSupports/delete1` — `delete`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=3347)]: `group` = Underside · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateUnderSupports/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/CreateCityRail/CreateUnderSupports/IN1` — `null`
- inputs: 0 ← `foreach_begin1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CreateUnderSupports/transform5` — `xform`
- inputs: 0 ← `IN1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCityRail/CreateUnderSupports/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off"

#### `/CreateCityRail/CreateUnderSupports/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `fuse1`
- parms: `snippet` = "@N = {0.0, -1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CreateUnderSupports/bound1` — `bound`
- inputs: 0 ← `copytopoints1`
- parms [defaults: consensus(n=101)]: `minpad` = 10 0 10 · `maxpad` = 10 0 10

#### `/CreateCityRail/CreateUnderSupports/RayPlane` — `groupcreate`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 1 0 · `angle` = 0

#### `/CreateCityRail/CreateUnderSupports/delete2` — `delete`
- inputs: 0 ← `RayPlane`
- parms [defaults: consensus(n=3347)]: `group` = RayPlane · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateUnderSupports/transform6` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$CEY` 0

#### `/CreateCityRail/CreateUnderSupports/ray1` — `ray`
- inputs: 0 ← `attribwrangle2`; 1 ← `transform6`
- parms [defaults: consensus(n=28)]: `method` = "project" · `dir` = ƒ`@N.x` ƒ`@N.y` ƒ`@N.z` · `getptattribs` = "off"

#### `/CreateCityRail/CreateUnderSupports/merge1` — `merge`
- inputs: 0 ← `attribwrangle2`; 1 ← `ray1`

#### `/CreateCityRail/CreateUnderSupports/add2` — `add`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=450)]: `points` = 0 · `closedall` = "off"

#### `/CreateCityRail/CreateUnderSupports/sweep1` — `sweep::2.0`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "tube" · `cols` = 24 · `radius` = ƒ`ch("../polyextrude1/dist") * 0.2` · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateCityRail/CreateUnderSupports/SupportColumn` — `attribcreate::2.0`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateCityRail/CreateUnderSupports/transform7` — `xform`
- inputs: 0 ← `SupportColumn`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`bbox("../IN1", D_ZSIZE) * 0.25` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCityRail/CreateUnderSupports/transform8` — `xform`
- inputs: 0 ← `SupportColumn`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-bbox("../IN1", D_ZSIZE) * 0.25` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCityRail/CreateUnderSupports/merge3` — `merge`
- inputs: 0 ← `transform7`; 1 ← `transform8`

#### `/CreateCityRail/CreateUnderSupports/normal2` — `normal`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "on"

#### `/CreateCityRail/CreateUnderSupports/IN3` — `null`
- inputs: 0 ← `normal2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CreateUnderSupports/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `IN3`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CreateUnderSupports/switch_UE_Attributes1` — `switch`
- inputs: 0 ← `IN3`; 1 ← `attribwrangle6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/CreateCityRail/CreateUnderSupports/foreach_end1` — `block_end`
- inputs: 0 ← `switch_UE_Attributes1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/CreateCityRail/CreateUnderSupports/merge2` — `merge`
- inputs: 0 ← `copytopoints1`; 1 ← `foreach_end1`

#### `/CreateCityRail/CreateUnderSupports/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge2`
- parms: `ptdel` = right

#### `/CreateCityRail/CreateUnderSupports/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateCityRail/CreateUnderSupports/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

#### `/CreateCityRail/CreateUnderSupports/transform1` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCityRail/CreateUnderSupports/SupportCurveIn` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CreateUnderSupports/Control` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off" · `TotalLength` = ƒ`bbox("../SupportCurveIn", D_XSIZE)` · `LowerChamferLength` = 1 · `LowerChamferDepth` = 1
- spare parms: `copyinput`, `cacheinput`, `TotalLength`, `TotalHeight`, `LowerChamferLength`, `LowerChamferDepth`

### Network `/CreateCityRail/CreateTrack` (43 nodes, context Sop)


#### `/CreateCityRail/CreateTrack/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../RoadCenterLineOut

#### `/CreateCityRail/CreateTrack/attribdelete1` — `attribdelete`
- inputs: 0 ← `object_merge1`
- parms: `ptdel` = right · `primdel` = Cd

#### `/CreateCityRail/CreateTrack/resample1` — `resample`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 2 · `dosegs` = "off" · `segs` = 10

#### `/CreateCityRail/CreateTrack/DelPts1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateCityRail/CreateTrack/delete6` — `delete`
- inputs: 0 ← `DelPts1`
- parms [defaults: consensus(n=3347)]: `group` = DelPts* · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateTrack/orientalongcurve1` — `orientalongcurve`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=24)]: `upvectortype` = "y" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/CreateCityRail/CreateTrack/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 4 0.14 0.4 · `t` = 0 0 0 · `divrate` = 2 2 2

#### `/CreateCityRail/CreateTrack/transform1` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateCityRail/CreateTrack/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `orientalongcurve1`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CreateTrack/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateCityRail/CreateTrack/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../RoadEdgeCurvesOut

#### `/CreateCityRail/CreateTrack/transform2` — `xform`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../box1/sizey")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCityRail/CreateTrack/curve2` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "bezier" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm6` =  · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxFLKwQLdmVydGV4Y291bnQmBBFLKwUOcHJpbWl0aXZlY291bnQmBREBKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMTEtMzAgMTE6MzA6NDcmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBvjCyL8N4Km/vw6cPd3Jmz7godqeAEwoHisQEXByaW1jb3VudF9zdW1tYXJ5JhAnGSAgICAgICAgICAxIEJlemllciBDdXJ2ZQorERFhdHRyaWJ1dGVfc3VtbWFyeSYRJ/IqASAgICAgNSBwb2ludCBhdHRyaWJ1dGVzOglfX2ludGVybmFsX3B0bnVtLCBQLCBfX2Z1c2VfcHRudW0sIF9fcm91bmRlZF9jb3JuZXJfcGFydCwgX19yb3VuZGVkX2Nvcm5lcl9yYWRpdXMKICAgICAzIHByaW1pdGl2ZSBhdHRyaWJ1dGVzOglfX29yZGVyLCBfX2ludGVybmFsX3ByaW1udW0sIF9fdHlwZW5hbWUKICAgICA0IGdsb2JhbCBhdHRyaWJ1dGVzOglfX3NvZnR0cmFuc2Zvcm1fc2NhbGUsIF9fc29mdHRyYW5zZm9ybV90cmFuc2xhdGUsIF9fdHJhbnNmb3JtaW5nX2hhbmRsZSwgX19zb2Z0dHJhbnNmb3JtX3JvdGF0ZQorEg1ncm91cF9zdW1tYXJ5JhInhSAgICAgNSBwb2ludCBncm91cHM6CQlfX2F1dG9fcHRzCglfX2FjdGl2ZV9wdHMKCV9fc21vb3RoX3B0cwoJX19zb2Z0eGZvcm1fcHRzCglfX2Nvcm5lcl9wdHMKICAgICAxIHByaW1pdGl2ZSBncm91cHM6CV9fY29udmVydF9wcmltcwp9KxMIdG9wb2xvZ3kmE1srFAhwb2ludHJlZiYUWysVB2luZGljZXMmFUASSwAAAQACAAMABAAFAAYABwAIAAkACgALAAwADQAOAA8AEAARABIAEwAUABUAFgAXABgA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 · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEdKwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMTEtMzAgMTE6MzA6NDcmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8q0BICAgIDMyIHBvaW50IGF0dHJpYnV0ZXM6CWFjdGl2ZXBvaW50cywgc2NhbGUsIGFwcHJveGVuZHRhbmdlbnRzLCBtYWludGFpbnBvaW50LCBjb25zdHJhaW5zdHJhaWdodGVuLCBwbGFuZW9yaWcsIHNtb290aHB0cywgaGFuZGxlcDBwb3MsIHNlZ21lbnRiZXppZXJjbG9zZSwgY29ybmVycHRzLCByb3VuZGNvcm5lcnJhZGl1cywgYXV0b3B0cywgaGFuZGxlcDFwb3MsIGhhbmRsZXB0cywgcGxhbmVubWwsIHBpdm90dHJhbnNsYXRlLCByb3VuZGNvcm5lcnB0cywgaGFuZGxlcDJwb3MsIG9yZGVyLCBzb2Z0dHJhbnNmb3JtLCBwaXZvdHJvdGF0ZSwgb3B0eXBlLCBzb2Z0dHJhbnNmb3JtcmFkLCBhdXRvYmV6aWVyLCBpbnRlcnBtZXRob2QsIGFkZHB0cywgb3V0cHV0dHlwZSwgdHJhbnNsYXRlLCBQLCBhY3RpdmVwcmltLCByb3RhdGUsIGNvbnZlcnRjdXJ2ZXMKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5hbWUmGisbAVAmGyscB29wdGlvbnMmHHsmGHsmGCsdBnN0cmluZyYdKx4FdmFsdWUmHisfBXBvaW50Jh99fV1bKyAEc2l6ZSYgEQMrIQdzdG9yYWdlJiErIghmcHJlYWwzMiYiKyMIZGVmYXVsdHMmI1smIBEBJiErJAhmcHJlYWw2NCYkKyUGdmFsdWVzJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIismCHBhZ2VzaXplJiYSAAQrJxFjb25zdGFudHBhZ2VmbGFncyYnW0AQAQEAAABdKygLcmF3cGFnZWRhdGEmKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJh0mGispDGFjdGl2ZXBvaW50cyYpJhx7fV1bJiARASYhKyoFaW50MzImKisrB3N0cmluZ3MmK1srLAQwIDc1JiwrLQs2MyA2NiA2OSA3MiYtKy4IMyA2IDkgMTImLisvOjkgMTIgMTUgMTggMjEgMjQgMjcgMzAgMzMgMzYgMzkgNDIgNDUgNDggNTEgNTQgNTcgNjAgNjMgNjYmL10mE1smIBEBJiEmKiYmEgAEJihAEx3/////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////AAAAAAEAAAACAAAAAwAAAF1dXVtbJhYmFyYYJhkmGiswCmFjdGl2ZXByaW0mMCYceyYYeyYYJh0mHisxFW5vbmFyaXRobWV0aWNfaW50ZWdlciYxfX1dWyYgEQEmISYqJiNbJiARASYhKzIFaW50NjQmMiYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmHSYaKzMGYWRkcHRzJjMmHHt9XVsmIBEBJiEmKiYrWys01i0xLjQ0NzgwMDA0MDI0NTA1NjIsMC4wNzYyMDAwMDA5NDE3NTMzOSwwLjAgLTEuNDQ3ODAwMDQwMjQ1MDU2MiwwLjA3NjIwMDAwMDk0MTc1MzM5LDAuMCAtMS40OTg2MDAwMDYxMDM1MTU2LDAuMDc2MjAwMDAwOTQxNzUzMzksLTEuNDE0MTUzMTQ1MDk5NDg0NmUtMjAgLTEuNTExMjk5OTY3NzY1ODA4LDAuMDc2MjAwMDAwOTQxNzUzMzksLTkuNTI3OTMxNTg0NDgwMzM0ZS0yMSAmNCs1vS0xLjUyMzk5OTkyOTQyODEwMDYsMC4wNzYyMDAwMDA5NDE3NTMzOSwtNC45MTQzMzE3MTc5NjU4MjJlLTIxIC0xLjUyMzk5OTkyOTQyODEwMDYsMC4wODg4OTk5OTk4NTY5NDg4NSwtOS4yOTkzNzEyNDE0NzQyNzVlLTIxIC0xLjUyMzk5OTkyOTQyODEwMDYsMC4wODg4OTk5OTk4NTY5NDg4NSwtOS4yOTkzNzEyNDE0NzQyNzVlLTIxICY1Kza+LTEuNTIzOTk5OTI5NDI4MTAwNiwwLjA4ODg5OTk5OTg1Njk0ODg1LC05LjI5OTM3MTI0MTQ3NDI3NWUtMjEgLTEuNTIzOTk5OTI5NDI4MTAwNiwwLjEzOTcwMDAxMDQxODg5MTksLTIuMzE0ODU5Nzc0MzUwODE5NWUtMjAgLTEuNTIzOTk5OTI5NDI4MTAwNiwwLjE1MjQwMDAwMTg4MzUwNjc3LC0xLjAwMDE5NTc3NzQyNjE1MDNlLTIwICY2Kze7LTEuNTIzOTk5OTI5NDI4MTAwNiwwLjE2NTA5OTk5MzM0ODEyMTY0LDMuMTQ0NjgyMTk0OTg1MTg4NGUtMjEgLTEuNTExMjk5OTY3NzY1ODA4LDAuMTY1MDk5OTkzMzQ4MTIxNjQsLTYuMDgyNTE3NTM4MDQzODM1ZS0yMSAtMS41MTEyOTk5Njc3NjU4MDgsMC4xNjUwOTk5OTMzNDgxMjE2NCwtNi4wODI1MTc1MzgwNDM4MzVlLTIxICY3Kzi8LTEuNTExMjk5OTY3NzY1ODA4LDAuMTY1MDk5OTkzMzQ4MTIxNjQsLTYuMDgyNTE3NTM4MDQzODM1ZS0yMSAtMS41MDQ5NDk5MjczMzAwMTcsMC4xNjUwOTk5OTMzNDgxMjE2NCwtNS4xNTk3OTc1NjQ3NDA5MzNlLTIxIC0xLjQ5MjI0OTk2NTY2NzcyNDYsMC4xNjUwOTk5OTMzNDgxMjE2NCwtNC4yMzcwNzc1OTE0MzgwMzA2ZS0yMSAmOCs5ui0xLjQ3OTU1MDAwNDAwNTQzMjEsMC4xNjUwOTk5OTMzNDgxMjE2NCwtMy4zMTQzNTc2MTgxMzUxMjgyZS0yMSAtMS40Nzk1NTAwMDQwMDU0MzIxLDAuMTc3Nzk5OTk5NzEzODk3Nyw4LjkwOTU2MjM3NzgwODY2MWUtMjEgLTEuNDc5NTUwMDA0MDA1NDMyMSwwLjE3Nzc5OTk5OTcxMzg5NzcsOC45MDk1NjIzNzc4MDg2NjFlLTIxICY5Kzq6LTEuNDc5NTUwMDA0MDA1NDMyMSwwLjE3Nzc5OTk5OTcxMzg5NzcsOC45MDk1NjIzNzc4MDg2NjFlLTIxIC0xLjQ3OTU1MDAwNDAwNTQzMjEsMC4yMTU5MDAwMDM5MTAwNjQ3LC04Ljg1OTEwNDM2MDQ0MjkyNmUtMjEgLTEuNDc5NTUwMDA0MDA1NDMyMSwwLjI0MTMwMDAwMTc0MDQ1NTYzLC05LjMyNDcwMzY0NzczMzcxMmUtMjEgJjorO7stMS40Nzk1NTAwMDQwMDU0MzIxLDAuMjY2Njk5OTk5NTcwODQ2NTYsLTkuNzkwMzAyOTM1MDI0NDk3ZS0yMSAtMS41MDQ5NDk5MjczMzAwMTcsMC4yNjY2OTk5OTk1NzA4NDY1NiwtNi4wOTk0MjMwNDE4MTI4ODhlLTIxIC0xLjUwNDk0OTkyNzMzMDAxNywwLjI2NjY5OTk5OTU3MDg0NjU2LC02LjA5OTQyMzA0MTgxMjg4OGUtMjEgJjsrPL0tMS41MDQ5NDk5MjczMzAwMTcsMC4yNjY2OTk5OTk1NzA4NDY1NiwtNi4wOTk0MjMwNDE4MTI4ODhlLTIxIC0xLjUxNzY1MDAwODIwMTU5OTEsMC4yNjY2OTk5OTk1NzA4NDY1NiwtOS43OTAzMDI5MzUwMjQ0OTdlLTIxIC0xLjUzMDM0OTk2OTg2Mzg5MTYsMC4yNjY2OTk5OTk1NzA4NDY1NiwtMy4zMzEyNjMxMjE5MDQxODA3ZS0yMSAmPCs9ty0xLjU0MzA0OTkzMTUyNjE4NCwwLjI2NjY5OTk5OTU3MDg0NjU2LDMuMTI3Nzc2NjkxMjE2MTM2ZS0yMSAtMS41NDMwNDk5MzE1MjYxODQsMC4yNzkzOTk5OTEwMzU0NjE0LDIuNDMzNjY4NzU5NzA3NTc2NWUtMjEgLTEuNTQzMDQ5OTMxNTI2MTg0LDAuMjc5Mzk5OTkxMDM1NDYxNCwyLjQzMzY2ODc1OTcwNzU3NjVlLTIxICY9Kz6TLTEuNTQzMDQ5OTMxNTI2MTg0LDAuMjc5Mzk5OTkxMDM1NDYxNCwyLjQzMzY2ODc1OTcwNzU3NjVlLTIxIC0xLjU0MzA0OTkzMTUyNjE4NCwwLjMwNDgwMDAwMzc2NzAxMzU1LDAuMCAtMS41NDMwNDk5MzE1MjYxODQsMC4zMjM4NTAwMDU4NjUwOTcwNSwwLjAgJj4rP4MtMS41NDMwNDk5MzE1MjYxODQsMC4zNDI5MDAwMDc5NjMxODA1NCwwLjAgLTEuNTIzOTk5OTI5NDI4MTAwNiwwLjM0MjkwMDAwNzk2MzE4MDU0LDAuMCAtMS41MjM5OTk5Mjk0MjgxMDA2LDAuMzQyOTAwMDA3OTYzMTgwNTQsMC4wICY/K0CELTEuNTIzOTk5OTI5NDI4MTAwNiwwLjM0MjkwMDAwNzk2MzE4MDU0LDAuMCAtMS4zNzE2MDAwMzE4NTI3MjIyLDAuMzQyOTAwMDA3OTYzMTgwNTQsMC4wIC0xLjM3MTYwMDAzMTg1MjcyMjIsMC4zNDI5MDAwMDc5NjMxODA1NCwwLjAgJkArQYQtMS4zNzE2MDAwMzE4NTI3MjIyLDAuMzQyOTAwMDA3OTYzMTgwNTQsMC4wIC0xLjM1MjU1MDAyOTc1NDYzODcsMC4zNDI5MDAwMDc5NjMxODA1NCwwLjAgLTEuMzUyNTUwMDI5NzU0NjM4NywwLjMyMzg1MDAwNTg2NTA5NzA1LDAuMCAmQStCgi0xLjM1MjU1MDAyOTc1NDYzODcsMC4zMDQ4MDAwMDM3NjcwMTM1NSwwLjAgLTEuMzUyNTUwMDI5NzU0NjM4NywwLjI3OTM5OTk5MTAzNTQ2MTQsMC4wIC0xLjM1MjU1MDAyOTc1NDYzODcsMC4yNzkzOTk5OTEwMzU0NjE0LDAuMCAmQitDgy0xLjM1MjU1MDAyOTc1NDYzODcsMC4yNzkzOTk5OTEwMzU0NjE0LDAuMCAtMS4zNTI1NTAwMjk3NTQ2Mzg3LDAuMjY2Njk5OTk5NTcwODQ2NTYsMC4wIC0xLjM2NTI0OTk5MTQxNjkzMTIsMC4yNjY2OTk5OTk1NzA4NDY1NiwwLjAgJkMrRIQtMS4zNzc5NDk5NTMwNzkyMjM2LDAuMjY2Njk5OTk5NTcwODQ2NTYsMC4wIC0xLjM5MDY1MDAzMzk1MDgwNTcsMC4yNjY2OTk5OTk1NzA4NDY1NiwwLjAgLTEuMzkwNjUwMDMzOTUwODA1NywwLjI2NjY5OTk5OTU3MDg0NjU2LDAuMCAmRCtFhC0xLjM5MDY1MDAzMzk1MDgwNTcsMC4yNjY2OTk5OTk1NzA4NDY1NiwwLjAgLTEuNDE2MDQ5OTU3Mjc1MzkwNiwwLjI2NjY5OTk5OTU3MDg0NjU2LDAuMCAtMS40MTYwNDk5NTcyNzUzOTA2LDAuMjQxMzAwMDAxNzQwNDU1NjMsMC4wICZFK0aBLTEuNDE2MDQ5OTU3Mjc1MzkwNiwwLjIxNTkwMDAwMzkxMDA2NDcsMC4wIC0xLjQxNjA0OTk1NzI3NTM5MDYsMC4xNzc3OTk5OTk3MTM4OTc3LDAuMCAtMS40MTYwNDk5NTcyNzUzOTA2LDAuMTc3Nzk5OTk5NzEzODk3NywwLjAgJkYrR4MtMS40MTYwNDk5NTcyNzUzOTA2LDAuMTc3Nzk5OTk5NzEzODk3NywwLjAgLTEuNDE2MDQ5OTU3Mjc1MzkwNiwwLjE2NTA5OTk5MzM0ODEyMTY0LDAuMCAtMS4zOTY5OTk5NTUxNzczMDcxLDAuMTY1MDk5OTkzMzQ4MTIxNjQsMC4wICZHK0iELTEuMzc3OTQ5OTUzMDc5MjIzNiwwLjE2NTA5OTk5MzM0ODEyMTY0LDAuMCAtMS4zODQyOTk5OTM1MTUwMTQ2LDAuMTY1MDk5OTkzMzQ4MTIxNjQsMC4wIC0xLjM4NDI5OTk5MzUxNTAxNDYsMC4xNjUwOTk5OTMzNDgxMjE2NCwwLjAgJkgrSYQtMS4zODQyOTk5OTM1MTUwMTQ2LDAuMTY1MDk5OTkzMzQ4MTIxNjQsMC4wIC0xLjM3MTYwMDAzMTg1MjcyMjIsMC4xNjUxMDAwMDgyNDkyODI4NCwwLjAgLTEuMzcxNjAwMDMxODUyNzIyMiwwLjE1MjQwMDAwMTg4MzUwNjc3LDAuMCAmSStKgy0xLjM3MTYwMDAzMTg1MjcyMjIsMC4xMzk2OTk5OTU1MTc3MzA3LDAuMCAtMS4zNzE2MDAwMzE4NTI3MjIyLDAuMDg4ODk5OTk5ODU2OTQ4ODUsMC4wIC0xLjM3MTYwMDAzMTg1MjcyMjIsMC4wODg4OTk5OTk4NTY5NDg4NSwwLjAgJkorS4QtMS4zNzE2MDAwMzE4NTI3MjIyLDAuMDg4ODk5OTk5ODU2OTQ4ODUsMC4wIC0xLjM3MTYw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 · `stashid` = ; · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `activepoints` = "9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 66" · `cornerpts` = "0 6 12 18 24 30 36 39 45 51 57 63 69" · `smoothpts` = "3 9 15 21 27 33 42 48 54 60 66 72" · `pivottransformfolder` = 0 · `pivottranslate` = -1.4477999806404114 0.20902446676766562 -5.461976982264211e-22 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/CreateCityRail/CreateTrack/convert1` — `convert`
- inputs: 0 ← `curve2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/CreateCityRail/CreateTrack/facet1` — `facet`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on" · `inlinedist` = 0.0001

#### `/CreateCityRail/CreateTrack/transform3` — `xform`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateCityRail/CreateTrack/delete7` — `delete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateTrack/attribdelete2` — `attribdelete`
- inputs: 0 ← `delete7`
- parms: `ptdel` = right · `primdel` = Cd

#### `/CreateCityRail/CreateTrack/resample2` — `resample`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 1 · `dosegs` = "off" · `segs` = 10

#### `/CreateCityRail/CreateTrack/DelPts2` — `grouprange`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateCityRail/CreateTrack/delete8` — `delete`
- inputs: 0 ← `DelPts2`
- parms [defaults: consensus(n=3347)]: `group` = DelPts* · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateTrack/orientalongcurve2` — `orientalongcurve`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/CreateCityRail/CreateTrack/attribwrangle2` — `attribwrangle`
- inputs: 0 ← `orientalongcurve2`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CreateTrack/sweep2` — `sweep::2.0`
- inputs: 0 ← `attribwrangle2`; 1 ← `transform3`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateCityRail/CreateTrack/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../RoadEdgeCurvesOut

#### `/CreateCityRail/CreateTrack/transform4` — `xform`
- inputs: 0 ← `object_merge9`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../box1/sizey")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCityRail/CreateTrack/delete9` — `delete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateTrack/attribdelete3` — `attribdelete`
- inputs: 0 ← `delete9`
- parms: `ptdel` = right · `primdel` = Cd

#### `/CreateCityRail/CreateTrack/resample3` — `resample`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 1 · `dosegs` = "off" · `segs` = 10

#### `/CreateCityRail/CreateTrack/DelPts3` — `grouprange`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/CreateCityRail/CreateTrack/delete10` — `delete`
- inputs: 0 ← `DelPts3`
- parms [defaults: consensus(n=3347)]: `group` = DelPts* · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/CreateCityRail/CreateTrack/orientalongcurve3` — `orientalongcurve`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/CreateCityRail/CreateTrack/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `orientalongcurve3`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CreateTrack/curve3` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "bezier" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm6` =  · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxFLKwQLdmVydGV4Y291bnQmBBFLKwUOcHJpbWl0aXZlY291bnQmBREBKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMTEtMzAgMTE6MzA6NDcmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBvjCyL8N4Km/vw6cPd3Jmz7godqeAEwoHisQEXByaW1jb3VudF9zdW1tYXJ5JhAnGSAgICAgICAgICAxIEJlemllciBDdXJ2ZQorERFhdHRyaWJ1dGVfc3VtbWFyeSYRJ/IqASAgICAgNSBwb2ludCBhdHRyaWJ1dGVzOglfX2ludGVybmFsX3B0bnVtLCBQLCBfX2Z1c2VfcHRudW0sIF9fcm91bmRlZF9jb3JuZXJfcGFydCwgX19yb3VuZGVkX2Nvcm5lcl9yYWRpdXMKICAgICAzIHByaW1pdGl2ZSBhdHRyaWJ1dGVzOglfX29yZGVyLCBfX2ludGVybmFsX3ByaW1udW0sIF9fdHlwZW5hbWUKICAgICA0IGdsb2JhbCBhdHRyaWJ1dGVzOglfX3NvZnR0cmFuc2Zvcm1fc2NhbGUsIF9fc29mdHRyYW5zZm9ybV90cmFuc2xhdGUsIF9fdHJhbnNmb3JtaW5nX2hhbmRsZSwgX19zb2Z0dHJhbnNmb3JtX3JvdGF0ZQorEg1ncm91cF9zdW1tYXJ5JhInhSAgICAgNSBwb2ludCBncm91cHM6CQlfX2F1dG9fcHRzCglfX2FjdGl2ZV9wdHMKCV9fc21vb3RoX3B0cwoJX19zb2Z0eGZvcm1fcHRzCglfX2Nvcm5lcl9wdHMKICAgICAxIHByaW1pdGl2ZSBncm91cHM6CV9fY29udmVydF9wcmltcwp9KxMIdG9wb2xvZ3kmE1srFAhwb2ludHJlZiYUWysVB2luZGljZXMmFUASSwAAAQACAAMABAAFAAYABwAIAAkACgALAAwADQAOAA8AEAARABIAEwAUABUAFgAXABgAGQAaABsAHAAdAB4AHwAgACEAIgAjACQAJQAmACcAKAApACoAKwAsAC0ALgAvADAAMQAyADMANAA1ADYANwA4ADkAOgA7ADwAPQA+AD8AQABBAEIAQwBEAEUARgBHAEgASQBKAF1dKxYKYXR0cmlidXRlcyYWWysXD3BvaW50YXR0cmlidXRlcyYXW1tbKxgFc2NvcGUmGCsZBnB1YmxpYyYZKxoEdHlwZSYaKxsHbnVtZXJpYyYbKxwEbmFtZSYcKx0BUCYdKx4Hb3B0aW9ucyYeeyYaeyYaKx8Gc3RyaW5nJh8rIAV2YWx1ZSYgKyEFcG9pbnQmIX19XVsrIgRzaXplJiIRAysjB3N0b3JhZ2UmIyskCGZwcmVhbDMyJiQrJQhkZWZhdWx0cyYlWyYiEQEmIysmCGZwcmVhbDY0JiYrJwZ2YWx1ZXMmJ0AaAQAAAAAAAAAAXSYnWyYiEQMmIyYkKygIcGFnZXNpemUmKBIABCspC3Jhd3BhZ2VkYXRhJilAGeGDUbm/vw6cPQAAAACDUbm/vw6cPQAAAACqgsW/vw6cPSCQhZ7RIse/vw6cPUD6M574wsi/vw6cPYCouZ34wsi/NBG2PQCpL574wsi/NBG2PQCpL574wsi/NBG2PQCpL574wsi/IgDPPeCh2p74wsi/lgLpPYDuPJ74wsi/hYIBPgCbbR3RIse/hYIBPoDK5Z3RIse/hYIBPoDK5Z3RIse/hYIBPoDK5Z0zosC/hYIBPoDuwp0MAr+/hYIBPoASoJ3lYb2/hYIBPgBtep3lYb2/wIMOPgBMKB7lYb2/wIMOPgBMKB7lYb2/wIMOPgBMKB7lYb2/cIc1PgBYJ57lYb2/5YlPPoAjMJ7lYb2/WoxpPgDvOJ4zosC/WoxpPgBu5p0zosC/WoxpPgBu5p0zosC/WoxpPgBu5p1bQsK/WoxpPgDvOJ6C4sO/WoxpPgC0e52pgsW/WoxpPgBUbB2pgsW/lI12PgDiNx2pgsW/lI12PgDiNx2pgsW/lI12PgDiNx2pgsW/BUiIPgAAAACpgsW/8QiSPgAAAACpgsW/3cmbPgAAAABuEsO/3cmbPgAAAABuEsO/3cmbPgAAAABuEsO/3cmbPgAAAACXkK+/3cmbPgAAAACXkK+/3cmbPgAAAACXkK+/3cmbPgAAAABcIK2/3cmbPgAAAABcIK2/8QiSPgAAAABcIK2/BUiIPgAAAABcIK2/lI12PgAAAABcIK2/lI12PgAAAABcIK2/lI12PgAAAABcIK2/WoxpPgAAAACDwK6/WoxpPgAAAACqYLC/WoxpPgAAAADSALK/WoxpPgAAAADSALK/WoxpPgAAAADSALK/WoxpPgAAAAAgQbW/WoxpPgAAAAAgQbW/5YlPPgAAAAAgQbW/cIc1PgAAAAAgQbW/wIMOPgAAAAAgQbW/wIMOPgAAAAAgQbW/wIMOPgAAAAAgQbW/hYIBPgAAAADl0LK/hYIBPgAAAACqYLC/hYIBPgAAAAA0gKu/hYIBPgAAAAA0gKu/hYIBPgAAAAA0gKu/hYIBPgAAAAAN4Km/hoIBPgAAAAAN4Km/lgLpPQAAAAAN4Km/IADPPQAAAAAN4Km/NBG2PQAAAAAN4Km/NBG2PQAAAAAN4Km/NBG2PQAAAAAN4Km/vw6cPQAAAAA0gKu/vw6cPQAAAABbIK2/vw6cPQAAAACDUbm/vw6cPQAAAABdXV1bWyYYJhkmGiYbJhwrKgxfX2Z1c2VfcHRudW0mKiYeeyYaeyYaJh8mICsrFW5vbmFyaXRobWV0aWNfaW50ZWdlciYrfX1dWyYiEQEmIyssBWludDMyJiwmJVsmIhEBJiMrLQVpbnQ2NCYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEJilAE0sAAAAAAQAAAAIAAAADAAAABAAAAAUAAAAGAAAABwAAAAgAAAAJAAAACgAAAAsAAAAMAAAADQAAAA4AAAAPAAAAEAAAABEAAAASAAAAEwAAABQAAAAVAAAAFgAAABcAAAAYAAAAGQAAABoAAAAbAAAAHAAAAB0AAAAeAAAAHwAAACAAAAAhAAAAIgAAACMAAAAkAAAAJQAAACYAAAAnAAAAKAAAACkAAAAqAAAAKwAAACwAAAAtAAAALgAAAC8AAAAwAAAAMQAAADIAAAAzAAAANAAAADUAAAA2AAAANwAAADgAAAA5AAAAOgAAADsAAAA8AAAAPQAAAD4AAAA/AAAAQAAAAEEAAABCAAAAQwAAAEQAAABFAAAARgAAAEcAAABIAAAASQAAAEoAAABdXV1bWyYYJhkmGiYbJhwrLhBfX2ludGVybmFsX3B0bnVtJi4mHnsmGnsmGiYfJiAmK319XVsmIhEBJiMmLCYlWyYiEQEmIyYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEJilAE0sAAAAAAQAAAAIAAAADAAAABAAAAAUAAAAGAAAABwAAAAgAAAAJAAAACgAAAAsAAAAMAAAADQAAAA4AAAAPAAAAEAAAABEAAAASAAAAEwAAABQAAAAVAAAAFgAAABcAAAAYAAAAGQAAABoAAAAbAAAAHAAAAB0AAAAeAAAAHwAAACAAAAAhAAAAIgAAACMAAAAkAAAAJQAAACYAAAAnAAAAKAAAACkAAAAqAAAAKwAAACwAAAAtAAAALgAAAC8AAAAwAAAAMQAAADIAAAAzAAAANAAAADUAAAA2AAAANwAAADgAAAA5AAAAOgAAADsAAAA8AAAAPQAAAD4AAAA/AAAAQAAAAEEAAABCAAAAQwAAAEQAAABFAAAARgAAAEcAAABIAAAASQAAAEoAAABdXV1bWyYYJhkmGiYbJhwrLxVfX3JvdW5kZWRfY29ybmVyX3BhcnQmLyYeeyYaeyYaJh8mICYrfX1dWyYiEQEmIyYsJiVbJiIRASYjJi0mJ0AUAf//////////XSYnWyYiEQEmIyYsJigSAAQrMBFjb25zdGFudHBhZ2VmbGFncyYwW0AQAQEAAABdJilAEwH/////XV1dW1smGCYZJhomGyYcKzEXX19yb3VuZGVkX2Nvcm5lcl9yYWRpdXMmMSYee31dWyYiEQEmIyYkJiVbJiIRASYjJiYmJ0AaAQAAAAAAAAAAXSYnWyYiEQEmIyYkJigSAAQmMFtAEAEBAAAAXSYpQBkBAAAAAF1dXV0rMhNwcmltaXRpdmVhdHRyaWJ1dGVzJjJbW1smGCYZJhomGyYcKzMSX19pbnRlcm5hbF9wcmltbnVtJjMmHnsmGnsmGiYfJiAmK319XVsmIhEBJiMmLCYlWyYiEQEmIyYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEJjBbQBABAQAAAF0mKUATAQAAAABdXV1bWyYYJhkmGiYbJhwrNAdfX29yZGVyJjQmHnsmGnsmGiYfJiAmK319XVsmIhEBJiMmLCYlWyYiEQEmIyYmJidAGgEAAAAAAAAAAF0mJ1smIhEBJiMmLCYoEgAEJjBbQBABAQAAAF0mKUATAQQAAABdXV1bWyYYJhkmGiYfJhwrNQpfX3R5cGVuYW1lJjUmHnt9XVsmIhEBJiMmLCs2B3N0cmluZ3MmNlsrNwtCZXppZXJDdXJ2ZSY3XSYVWyYiEQEmIyYsJigSAAQmMFtAEAEBAAAAXSYpQBMBAAAAAF1dXV0rOBBnbG9iYWxhdHRyaWJ1dGVzJjhbW1smGCYZJhomGyYcKzkWX19zb2Z0dHJhbnNmb3JtX3JvdGF0ZSY5Jh57Jhp7JhomHyYgKzoGdmVjdG9yJjp9fV1bJiIRAyYjJiQmJVsmIhEBJiMmJiYnQBoBAAAAAAAAAABdJidbJiIRAyYjJiQmKBIABCYwW0AQAQEAAABdJilAGQMAAAAAAAAAAAAAAABdXV1bWyYYJhkmGiYbJhwrOxVfX3NvZnR0cmFuc2Zvcm1fc2NhbGUmOyYeeyYaeyYaJh8mICY6fX1dWyYiEQMmIyYkJiVbJiIRASYjJiYmJ0AaAQAAAAAAAAAAXSYnWyYiEQMmIyYkJigSAAQmMFtAEAEBAAAAXSYpQBkDAACAPwAAgD8AAIA/XV1dW1smGCYZJhomGyYcKzwZX19zb2Z0dHJhbnNmb3JtX3RyYW5zbGF0ZSY8Jh57Jhp7JhomHyYgJjp9fV1bJiIRAyYjJiQmJVsmIhEBJiMmJiYnQBoBAAAAAAAAAABdJidbJiIRAyYjJiQmKBIABCYwW0AQAQEAAABdJilAGQMAAAAAAAAAAAAAAABdXV1bWyYYJhkmGiYbJhwrPRVfX3RyYW5zZm9ybWluZ19oYW5kbGUmPSYeeyYaeyYaJh8mICYrfX1dWyYiEQEmIyYsJiVbJiIRASYjJi0mJ0AUAQAAAAAAAAAAXSYnWyYiEQEmIyYsJigSAAQmMFtAEAEBAAAAXSYpQBMBAAAAAF1dXV1dKz4KcHJpbWl0aXZlcyY+W1tbJhomN11bKz8GdmVydGV4Jj9AEksAAAEAAgADAAQABQAGAAcACAAJAAoACwAMAA0ADgAPABAAEQASABMAFAAVABYAFwAYABkAGgAbABwAHQAeAB8AIAAhACIAIwAkACUAJgAnACgAKQAqACsALAAtAC4ALwAwADEAMgAzADQANQA2ADcAOAA5ADoAOwA8AD0APgA/AEAAQQBCAEMARABFAEYARwBIAEkASgArQAZjbG9zZWQmQDErQQViYXNpcyZBWyYaK0IGQmV6aWVyJkIrQwVvcmRlciZDEQQrRAVrbm90cyZEQBoaAAAAAAAAAAB7FK5H4XqkP3sUrkfherQ/uB6F61G4vj97FK5H4XrEP5qZmZmZmck/uB6F61G4zj/sUbgehevRP3sUrkfhetQ/CtejcD0K1z+amZmZmZnZPylcj8L1KNw/uB6F61G43j+kcD0K16PgP+xRuB6F6+E/MzMzMzMz4z97FK5H4XrkP8P1KFyPwuU/CtejcD0K5z9SuB6F61HoP5qZmZmZmek/4XoUrkfh6j8pXI/C9SjsP3E9CtejcO0/uB6F61G47j8AAAAAAADwP11dXV0rRQtwb2ludGdyb3VwcyZFW1tbJhwrRgpfX2F1dG9fcHRzJkZdWytHCXNlbGVjdGlvbiZHWytICXVub3JkZXJlZCZIWytJB2Jvb2xSTEUmSVsRSzBdXV1dXVtbJhwrSgxfX2FjdGl2ZV9wdHMmSl1bJkdbJkhbJklbEQgwETwxEQcwXV1dXV1bWyYcK0sMX19zbW9vdGhfcHRzJktdWyZHWyZIWyZJWxEDMBEBMREFMBEBMREFMBEBMREFMBEBMREFMBEBMREFMBEBMREIMBEBMREFMBEBMREFMBEBMREFMBEBMREFMBEBMREFMBEBMRECMF1dXV1dW1smHCtMD19fc29mdHhmb3JtX3B0cyZMXVsmR1smSFsmSVsRSzBdXV1dXVtbJhwrTQxfX2Nvcm5lcl9wdHMmTV1bJkdbJkhbJklbEQExEQUwEQExEQUwEQExEQUwEQExEQUwEQExEQUwEQExEQUwEQExEQIwEQExEQUwEQExEQUwEQExEQUwEQExEQUwEQExEQUwEQExEQUwXV1dXV1dK04PcHJpbWl0aXZlZ3JvdXBzJk5bW1smHCtPD19fY29udmVydF9wcmltcyZPXVsmR1smSFsrUAJpOCZQQBEBAF1dXV1dJwVpbmRleFsnDmludGVnZXJlbnRyaWVze30nDXN0cmluZ2VudHJpZXN7fScRaW50ZWdlcmtleWVudGlyZXN7fScQc3RyaW5na2V5ZW50cmllc3t9XScNaW5kZXhwb3NpdGlvbhRmAAAAAAAAAF0= · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEdKwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMTEtMzAgMTE6MzA6NDcmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8q0BICAgIDMyIHBvaW50IGF0dHJpYnV0ZXM6CWFjdGl2ZXBvaW50cywgc2NhbGUsIGFwcHJveGVuZHRhbmdlbnRzLCBtYWludGFpbnBvaW50LCBjb25zdHJhaW5zdHJhaWdodGVuLCBwbGFuZW9yaWcsIHNtb290aHB0cywgaGFuZGxlcDBwb3MsIHNlZ21lbnRiZXppZXJjbG9zZSwgY29ybmVycHRzLCByb3VuZGNvcm5lcnJhZGl1cywgYXV0b3B0cywgaGFuZGxlcDFwb3MsIGhhbmRsZXB0cywgcGxhbmVubWwsIHBpdm90dHJhbnNsYXRlLCByb3VuZGNvcm5lcnB0cywgaGFuZGxlcDJwb3MsIG9yZGVyLCBzb2Z0dHJhbnNmb3JtLCBwaXZvdHJvdGF0ZSwgb3B0eXBlLCBzb2Z0dHJhbnNmb3JtcmFkLCBhdXRvYmV6aWVyLCBpbnRlcnBtZXRob2QsIGFkZHB0cywgb3V0cHV0dHlwZSwgdHJhbnNsYXRlLCBQLCBhY3RpdmVwcmltLCByb3RhdGUsIGNvbnZlcnRjdXJ2ZXMKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5hbWUmGisbAVAmGyscB29wdGlvbnMmHHsmGHsmGCsdBnN0cmluZyYdKx4FdmFsdWUmHisfBXBvaW50Jh99fV1bKyAEc2l6ZSYgEQMrIQdzdG9yYWdlJiErIghmcHJlYWwzMiYiKyMIZGVmYXVsdHMmI1smIBEBJiErJAhmcHJlYWw2NCYkKyUGdmFsdWVzJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIismCHBhZ2VzaXplJiYSAAQrJxFjb25zdGFudHBhZ2VmbGFncyYnW0AQAQEAAABdKygLcmF3cGFnZWRhdGEmKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJh0mGispDGFjdGl2ZXBvaW50cyYpJhx7fV1bJiARASYhKyoFaW50MzImKisrB3N0cmluZ3MmK1srLAQwIDc1JiwrLQs2MyA2NiA2OSA3MiYtKy4IMyA2IDkgMTImLisvOjkgMTIgMTUgMTggMjEgMjQgMjcgMzAgMzMgMzYgMzkgNDIgNDUgNDggNTEgNTQgNTcgNjAgNjMgNjYmL10mE1smIBEBJiEmKiYmEgAEJihAEx3/////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////AAAAAAEAAAACAAAAAwAAAF1dXVtbJhYmFyYYJhkmGiswCmFjdGl2ZXByaW0mMCYceyYYeyYYJh0mHisxFW5vbmFyaXRobWV0aWNfaW50ZWdlciYxfX1dWyYgEQEmISYqJiNbJiARASYhKzIFaW50NjQmMiYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmHSYaKzMGYWRkcHRzJjMmHHt9XVsmIBEBJiEmKiYrWys01i0xLjQ0NzgwMDA0MDI0NTA1NjIsMC4wNzYyMDAwMDA5NDE3NTMzOSwwLjAgLTEuNDQ3ODAwMDQwMjQ1MDU2MiwwLjA3NjIwMDAwMDk0MTc1MzM5LDAuMCAtMS40OTg2MDAwMDYxMDM1MTU2LDAuMDc2MjAwMDAwOTQxNzUzMzksLTEuNDE0MTUzMTQ1MDk5NDg0NmUtMjAgLTEuNTExMjk5OTY3NzY1ODA4LDAuMDc2MjAwMDAwOTQxNzUzMzksLTkuNTI3OTMxNTg0NDgwMzM0ZS0yMSAmNCs1vS0xLjUyMzk5OTkyOTQyODEwMDYsMC4wNzYyMDAwMDA5NDE3NTMzOSwtNC45MTQzMzE3MTc5NjU4MjJlLTIxIC0xLjUyMzk5OTkyOTQyODEwMDYsMC4wODg4OTk5OTk4NTY5NDg4NSwtOS4yOTkzNzEyNDE0NzQyNzVlLTIxIC0xLjUyMzk5OTkyOTQyODEwMDYsMC4wODg4OTk5OTk4NTY5NDg4NSwtOS4yOTkzNzEyNDE0NzQyNzVlLTIxICY1Kza+LTEuNTIzOTk5OTI5NDI4MTAwNiwwLjA4ODg5OTk5OTg1Njk0ODg1LC05LjI5OTM3MTI0MTQ3NDI3NWUtMjEgLTEuNTIzOTk5OTI5NDI4MTAwNiwwLjEzOTcwMDAxMDQxODg5MTksLTIuMzE0ODU5Nzc0MzUwODE5NWUtMjAgLTEuNTIzOTk5OTI5NDI4MTAwNiwwLjE1MjQwMDAwMTg4MzUwNjc3LC0xLjAwMDE5NTc3NzQyNjE1MDNlLTIwICY2Kze7LTEuNTIzOTk5OTI5NDI4MTAwNiwwLjE2NTA5OTk5MzM0ODEyMTY0LDMuMTQ0NjgyMTk0OTg1MTg4NGUtMjEgLTEuNTExMjk5OTY3NzY1ODA4LDAuMTY1MDk5OTkzMzQ4MTIxNjQsLTYuMDgyNTE3NTM4MDQzODM1ZS0yMSAtMS41MTEyOTk5Njc3NjU4MDgsMC4xNjUwOTk5OTMzNDgxMjE2NCwtNi4wODI1MTc1MzgwNDM4MzVlLTIxICY3Kzi8LTEuNTExMjk5OTY3NzY1ODA4LDAuMTY1MDk5OTkzMzQ4MTIxNjQsLTYuMDgyNTE3NTM4MDQzODM1ZS0yMSAtMS41MDQ5NDk5MjczMzAwMTcsMC4xNjUwOTk5OTMzNDgxMjE2NCwtNS4xNTk3OTc1NjQ3NDA5MzNlLTIxIC0xLjQ5MjI0OTk2NTY2NzcyNDYsMC4xNjUwOTk5OTMzNDgxMjE2NCwtNC4yMzcwNzc1OTE0MzgwMzA2ZS0yMSAmOCs5ui0xLjQ3OTU1MDAwNDAwNTQzMjEsMC4xNjUwOTk5OTMzNDgxMjE2NCwtMy4zMTQzNTc2MTgxMzUxMjgyZS0yMSAtMS40Nzk1NTAwMDQwMDU0MzIxLDAuMTc3Nzk5OTk5NzEzODk3Nyw4LjkwOTU2MjM3NzgwODY2MWUtMjEgLTEuNDc5NTUwMDA0MDA1NDMyMSwwLjE3Nzc5OTk5OTcxMzg5NzcsOC45MDk1NjIzNzc4MDg2NjFlLTIxICY5Kzq6LTEuNDc5NTUwMDA0MDA1NDMyMSwwLjE3Nzc5OTk5OTcxMzg5NzcsOC45MDk1NjIzNzc4MDg2NjFlLTIxIC0xLjQ3OTU1MDAwNDAwNTQzMjEsMC4yMTU5MDAwMDM5MTAwNjQ3LC04Ljg1OTEwNDM2MDQ0MjkyNmUtMjEgLTEuNDc5NTUwMDA0MDA1NDMyMSwwLjI0MTMwMDAwMTc0MDQ1NTYzLC05LjMyNDcwMzY0NzczMzcxMmUtMjEgJjorO7stMS40Nzk1NTAwMDQwMDU0MzIxLDAuMjY2Njk5OTk5NTcwODQ2NTYsLTkuNzkwMzAyOTM1MDI0NDk3ZS0yMSAtMS41MDQ5NDk5MjczMzAwMTcsMC4yNjY2OTk5OTk1NzA4NDY1NiwtNi4wOTk0MjMwNDE4MTI4ODhlLTIxIC0xLjUwNDk0OTkyNzMzMDAxNywwLjI2NjY5OTk5OTU3MDg0NjU2LC02LjA5OTQyMzA0MTgxMjg4OGUtMjEgJjsrPL0tMS41MDQ5NDk5MjczMzAwMTcsMC4yNjY2OTk5OTk1NzA4NDY1NiwtNi4wOTk0MjMwNDE4MTI4ODhlLTIxIC0xLjUxNzY1MDAwODIwMTU5OTEsMC4yNjY2OTk5OTk1NzA4NDY1NiwtOS43OTAzMDI5MzUwMjQ0OTdlLTIxIC0xLjUzMDM0OTk2OTg2Mzg5MTYsMC4yNjY2OTk5OTk1NzA4NDY1NiwtMy4zMzEyNjMxMjE5MDQxODA3ZS0yMSAmPCs9ty0xLjU0MzA0OTkzMTUyNjE4NCwwLjI2NjY5OTk5OTU3MDg0NjU2LDMuMTI3Nzc2NjkxMjE2MTM2ZS0yMSAtMS41NDMwNDk5MzE1MjYxODQsMC4yNzkzOTk5OTEwMzU0NjE0LDIuNDMzNjY4NzU5NzA3NTc2NWUtMjEgLTEuNTQzMDQ5OTMxNTI2MTg0LDAuMjc5Mzk5OTkxMDM1NDYxNCwyLjQzMzY2ODc1OTcwNzU3NjVlLTIxICY9Kz6TLTEuNTQzMDQ5OTMxNTI2MTg0LDAuMjc5Mzk5OTkxMDM1NDYxNCwyLjQzMzY2ODc1OTcwNzU3NjVlLTIxIC0xLjU0MzA0OTkzMTUyNjE4NCwwLjMwNDgwMDAwMzc2NzAxMzU1LDAuMCAtMS41NDMwNDk5MzE1MjYxODQsMC4zMjM4NTAwMDU4NjUwOTcwNSwwLjAgJj4rP4MtMS41NDMwNDk5MzE1MjYxODQsMC4zNDI5MDAwMDc5NjMxODA1NCwwLjAgLTEuNTIzOTk5OTI5NDI4MTAwNiwwLjM0MjkwMDAwNzk2MzE4MDU0LDAuMCAtMS41MjM5OTk5Mjk0MjgxMDA2LDAuMzQyOTAwMDA3OTYzMTgwNTQsMC4wICY/K0CELTEuNTIzOTk5OTI5NDI4MTAwNiwwLjM0MjkwMDAwNzk2MzE4MDU0LDAuMCAtMS4zNzE2MDAwMzE4NTI3MjIyLDAuMzQyOTAwMDA3OTYzMTgwNTQsMC4wIC0xLjM3MTYwMDAzMTg1MjcyMjIsMC4zNDI5MDAwMDc5NjMxODA1NCwwLjAgJkArQYQtMS4zNzE2MDAwMzE4NTI3MjIyLDAuMzQyOTAwMDA3OTYzMTgwNTQsMC4wIC0xLjM1MjU1MDAyOTc1NDYzODcsMC4zNDI5MDAwMDc5NjMxODA1NCwwLjAgLTEuMzUyNTUwMDI5NzU0NjM4NywwLjMyMzg1MDAwNTg2NTA5NzA1LDAuMCAmQStCgi0xLjM1MjU1MDAyOTc1NDYzODcsMC4zMDQ4MDAwMDM3NjcwMTM1NSwwLjAgLTEuMzUyNTUwMDI5NzU0NjM4NywwLjI3OTM5OTk5MTAzNTQ2MTQsMC4wIC0xLjM1MjU1MDAyOTc1NDYzODcsMC4yNzkzOTk5OTEwMzU0NjE0LDAuMCAmQitDgy0xLjM1MjU1MDAyOTc1NDYzODcsMC4yNzkzOTk5OTEwMzU0NjE0LDAuMCAtMS4zNTI1NTAwMjk3NTQ2Mzg3LDAuMjY2Njk5OTk5NTcwODQ2NTYsMC4wIC0xLjM2NTI0OTk5MTQxNjkzMTIsMC4yNjY2OTk5OTk1NzA4NDY1NiwwLjAgJkMrRIQtMS4zNzc5NDk5NTMwNzkyMjM2LDAuMjY2Njk5OTk5NTcwODQ2NTYsMC4wIC0xLjM5MDY1MDAzMzk1MDgwNTcsMC4yNjY2OTk5OTk1NzA4NDY1NiwwLjAgLTEuMzkwNjUwMDMzOTUwODA1NywwLjI2NjY5OTk5OTU3MDg0NjU2LDAuMCAmRCtFhC0xLjM5MDY1MDAzMzk1MDgwNTcsMC4yNjY2OTk5OTk1NzA4NDY1NiwwLjAgLTEuNDE2MDQ5OTU3Mjc1MzkwNiwwLjI2NjY5OTk5OTU3MDg0NjU2LDAuMCAtMS40MTYwNDk5NTcyNzUzOTA2LDAuMjQxMzAwMDAxNzQwNDU1NjMsMC4wICZFK0aBLTEuNDE2MDQ5OTU3Mjc1MzkwNiwwLjIxNTkwMDAwMzkxMDA2NDcsMC4wIC0xLjQxNjA0OTk1NzI3NTM5MDYsMC4xNzc3OTk5OTk3MTM4OTc3LDAuMCAtMS40MTYwNDk5NTcyNzUzOTA2LDAuMTc3Nzk5OTk5NzEzODk3NywwLjAgJkYrR4MtMS40MTYwNDk5NTcyNzUzOTA2LDAuMTc3Nzk5OTk5NzEzODk3NywwLjAgLTEuNDE2MDQ5OTU3Mjc1MzkwNiwwLjE2NTA5OTk5MzM0ODEyMTY0LDAuMCAtMS4zOTY5OTk5NTUxNzczMDcxLDAuMTY1MDk5OTkzMzQ4MTIxNjQsMC4wICZHK0iELTEuMzc3OTQ5OTUzMDc5MjIzNiwwLjE2NTA5OTk5MzM0ODEyMTY0LDAuMCAtMS4zODQyOTk5OTM1MTUwMTQ2LDAuMTY1MDk5OTkzMzQ4MTIxNjQsMC4wIC0xLjM4NDI5OTk5MzUxNTAxNDYsMC4xNjUwOTk5OTMzNDgxMjE2NCwwLjAgJkgrSYQtMS4zODQyOTk5OTM1MTUwMTQ2LDAuMTY1MDk5OTkzMzQ4MTIxNjQsMC4wIC0xLjM3MTYwMDAzMTg1MjcyMjIsMC4xNjUxMDAwMDgyNDkyODI4NCwwLjAgLTEuMzcxNjAwMDMxODUyNzIyMiwwLjE1MjQwMDAwMTg4MzUwNjc3LDAuMCAmSStKgy0xLjM3MTYwMDAzMTg1MjcyMjIsMC4xMzk2OTk5OTU1MTc3MzA3LDAuMCAtMS4zNzE2MDAwMzE4NTI3MjIyLDAuMDg4ODk5OTk5ODU2OTQ4ODUsMC4wIC0xLjM3MTYwMDAzMTg1MjcyMjIsMC4wODg4OTk5OTk4NTY5NDg4NSwwLjAgJkorS4QtMS4zNzE2MDAwMzE4NTI3MjIyLDAuMDg4ODk5OTk5ODU2OTQ4ODUsMC4wIC0xLjM3MTYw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 · `stashid` = ; · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `activepoints` = "9 12 15 18 21 24 27 30 33 36 39 42 45 48 51 54 57 60 63 66" · `cornerpts` = "0 6 12 18 24 30 36 39 45 51 57 63 69" · `smoothpts` = "3 9 15 21 27 33 42 48 54 60 66 72" · `pivottransformfolder` = 0 · `pivottranslate` = -1.4477999806404114 0.20902446676766562 -5.461976982264211e-22 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/CreateCityRail/CreateTrack/convert2` — `convert`
- inputs: 0 ← `curve3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/CreateCityRail/CreateTrack/facet2` — `facet`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on" · `inlinedist` = 0.0001

#### `/CreateCityRail/CreateTrack/transform5` — `xform`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateCityRail/CreateTrack/sweep3` — `sweep::2.0`
- inputs: 0 ← `attribwrangle3`; 1 ← `transform5`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateCityRail/CreateTrack/merge2` — `merge`
- inputs: 0 ← `sweep3`; 1 ← `sweep2`

#### `/CreateCityRail/CreateTrack/merge1` — `merge` [display, render, template]
- inputs: 0 ← `merge2`; 1 ← `copytopoints1`

#### `/CreateCityRail/CreateTrack/output0` — `output`
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

#### `/CreateCityRail/CreateTrack/polyframe1` — `polyframe`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=48)]: `tangentu` = n

#### `/CreateCityRail/CreateTrack/deformationwrangle1` — `deformationwrangle`
- inputs: 0 ← `polyframe1`
- parms: `snippet` = <code below>

### Network `/CreateCityRail/CreateTunnel` (49 nodes, context Sop)

- dots: __dot1 ← sweep3 0 1; __dot2 ← sweep4 0 1

#### `/CreateCityRail/CreateTunnel/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../MainCurveOut

#### `/CreateCityRail/CreateTunnel/carve1` — `carve`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.497 · `secondu` = "on" · `domainu2` = 0.902 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/CreateTunnel/transform3` — `xform`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3618)]: `t` = 0 14 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCityRail/CreateTunnel/resample2` — `resample`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 4 · `dosegs` = "off" · `segs` = 10

#### `/CreateCityRail/CreateTunnel/curve2` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "bezier" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm6` =  · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEqKwQLdmVydGV4Y291bnQmBBEqKwUOcHJpbWl0aXZlY291bnQmBREBKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMTEtMzAgMTE6MzA6NDcmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBvgxPsH5MT5BAAAAACL9ikEAAAAAAAAAACsQEXByaW1jb3VudF9zdW1tYXJ5JhAnGSAgICAgICAgICAxIEJlemllciBDdXJ2ZQorERFhdHRyaWJ1dGVfc3VtbWFyeSYRJ/IqASAgICAgNSBwb2ludCBhdHRyaWJ1dGVzOglfX2ludGVybmFsX3B0bnVtLCBQLCBfX2Z1c2VfcHRudW0sIF9fcm91bmRlZF9jb3JuZXJfcGFydCwgX19yb3VuZGVkX2Nvcm5lcl9yYWRpdXMKICAgICAzIHByaW1pdGl2ZSBhdHRyaWJ1dGVzOglfX29yZGVyLCBfX2ludGVybmFsX3ByaW1udW0sIF9fdHlwZW5hbWUKICAgICA0IGdsb2JhbCBhdHRyaWJ1dGVzOglfX3NvZnR0cmFuc2Zvcm1fc2NhbGUsIF9fc29mdHRyYW5zZm9ybV90cmFuc2xhdGUsIF9fdHJhbnNmb3JtaW5nX2hhbmRsZSwgX19zb2Z0dHJhbnNmb3JtX3JvdGF0ZQorEg1ncm91cF9zdW1tYXJ5JhInhSAgICAgNSBwb2ludCBncm91cHM6CQlfX2F1dG9fcHRzCglfX2FjdGl2ZV9wdHMKCV9fc21vb3RoX3B0cwoJX19zb2Z0eGZvcm1fcHRzCglfX2Nvcm5lcl9wdHMKICAgICAxIHByaW1pdGl2ZSBncm91cHM6CV9fY29udmVydF9wcmltcwp9KxMIdG9wb2xvZ3kmE1srFAhwb2ludHJlZiYUWysVB2luZGljZXMmFUASKgAAAQACAAMABAAFAAYABwAhACIAIwAkACUAJgAIAAkACgAnACgAKQALAAwADQAOAA8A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 · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEoKwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMTEtMzAgMTE6MzA6NDcmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8q0BICAgIDMyIHBvaW50IGF0dHJpYnV0ZXM6CWFjdGl2ZXBvaW50cywgc2NhbGUsIGFwcHJveGVuZHRhbmdlbnRzLCBtYWludGFpbnBvaW50LCBjb25zdHJhaW5zdHJhaWdodGVuLCBwbGFuZW9yaWcsIHNtb290aHB0cywgaGFuZGxlcDBwb3MsIHNlZ21lbnRiZXppZXJjbG9zZSwgY29ybmVycHRzLCByb3VuZGNvcm5lcnJhZGl1cywgYXV0b3B0cywgaGFuZGxlcDFwb3MsIGhhbmRsZXB0cywgcGxhbmVubWwsIHBpdm90dHJhbnNsYXRlLCByb3VuZGNvcm5lcnB0cywgaGFuZGxlcDJwb3MsIG9yZGVyLCBzb2Z0dHJhbnNmb3JtLCBwaXZvdHJvdGF0ZSwgb3B0eXBlLCBzb2Z0dHJhbnNmb3JtcmFkLCBhdXRvYmV6aWVyLCBpbnRlcnBtZXRob2QsIGFkZHB0cywgb3V0cHV0dHlwZSwgdHJhbnNsYXRlLCBQLCBhY3RpdmVwcmltLCByb3RhdGUsIGNvbnZlcnRjdXJ2ZXMKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5hbWUmGisbAVAmGyscB29wdGlvbnMmHHsmGHsmGCsdBnN0cmluZyYdKx4FdmFsdWUmHisfBXBvaW50Jh99fV1bKyAEc2l6ZSYgEQMrIQdzdG9yYWdlJiErIghmcHJlYWwzMiYiKyMIZGVmYXVsdHMmI1smIBEBJiErJAhmcHJlYWw2NCYkKyUGdmFsdWVzJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIismCHBhZ2VzaXplJiYSAAQrJxFjb25zdGFudHBhZ2VmbGFncyYnW0AQAQEAAABdKygLcmF3cGFnZWRhdGEmKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJh0mGispDGFjdGl2ZXBvaW50cyYpJhx7fV1bJiARASYhKyoFaW50MzImKisrB3N0cmluZ3MmK1srLAQwIDI0JiwrLQgxNSAxOCAyMSYtKy4FMyA2IDkmLisvBzkgMTIgMTUmLyswATkmMCsxBDkgMTUmMSsyAjI2JjIrMwIyNSYzKzQCMjgmNCs1AjE4JjUrNgUxOCAyOCY2KzcCMzEmNys4AjM0JjgrOQIzNyY5KzoEOSAxMiY6KzsCNDEmOys8AjQwJjxdJhNbJiARASYhJiomJhIABCYoQBMo//////////////////////////////////////////8AAAAAAQAAAAIAAAADAAAABAAAAAUAAAD/////BgAAAAcAAAAIAAAABwAAAAcAAAAHAAAACAAAAAgAAAAJAAAACgAAAAsAAAALAAAACwAAAAsAAAAMAAAADAAAAAwAAAANAAAADQAAAAQAAAAOAAAADwAAAA8AAAAQAAAADwAAAF1dXVtbJhYmFyYYJhkmGis9CmFjdGl2ZXByaW0mPSYceyYYeyYYJh0mHis+FW5vbmFyaXRobWV0aWNfaW50ZWdlciY+fX1dWyYgEQEmISYqJiNbJiARASYhKz8FaW50NjQmPyYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYoQBMoAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAQAAAAEAAAABAAAAAQAAAAEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJh0mGitABmFkZHB0cyZAJhx7fV1bJiARASYhJiomK1srQU4wLjAsMC4wLDAuMCAwLjAsMC4wLDAuMCAtNy4zMTUxOTg4OTgzMTU0MywwLjAsMC4wIC0xMC45NzI3OTkzMDExNDc0NjEsMC4wLDAuMCAmQStCci0xNC42MzAzOTk3MDM5Nzk0OTIsMC4wLDAuMCAtMTQuNjMwMzk5NzAzOTc5NDkyLDIuNzQzMTk5ODI1Mjg2ODY1MiwwLjAgLTE0LjYzMDM5OTcwMzk3OTQ5MiwyLjc0MzE5OTgyNTI4Njg2NTIsMC4wICZCK0N/LTE0LjYzMDM5OTcwMzk3OTQ5MiwyLjc0MzE5OTgyNTI4Njg2NTIsMC4wIC0xNC42MzAzOTk3MDM5Nzk0OTIsNS40ODY0MDA2MDQyNDgwNDcsMC4wIC0xNC42MzAzOTk3MDM5Nzk0OTIsOC4yMjk1OTk5NTI2OTc3NTQsMC4wICZDK0RxLTE0LjYzMDM5OTcwMzk3OTQ5MiwxMC45NzI3OTkzMDExNDc0NjEsMC4wIC0xMC45NzI3OTkzMDExNDc0NjEsMTMuNzE1OTk5NjAzMjcxNDg0LDAuMCAwLjAsMTMuNzE1OTk5NjAzMjcxNDg0LDAuMCAmRCtFfTEwLjk3Mjc5OTMwMTE0NzQ2MSwxMy43MTU5OTk2MDMyNzE0ODQsMC4wIDE0LjYzMDM5OTcwMzk3OTQ5MiwxMC45NzI4MDAyNTQ4MjE3NzcsMC4wIDE0LjYzMDM5OTcwMzk3OTQ5Miw4LjIyOTU5OTk1MjY5Nzc1NCwwLjAgJkUrRn4xNC42MzAzOTk3MDM5Nzk0OTIsNS40ODYzOTk2NTA1NzM3MzA1LDAuMCAxNC42MzAzOTk3MDM5Nzk0OTIsMi43NDMxOTk4MjUyODY4NjUyLDAuMCAxNC42MzAzOTk3MDM5Nzk0OTIsMi43NDMxOTk4MjUyODY4NjUyLDAuMCAmRitHYDE0LjYzMDM5OTcwMzk3OTQ5MiwyLjc0MzE5OTgyNTI4Njg2NTIsMC4wIDE0LjYzMDM5ODc1MDMwNTE3NiwwLjAsMC4wIDEwLjk3Mjc5OTMwMTE0NzQ2MSwwLjAsMC4wICZHK0gyNy4zMTUxOTk4NTE5ODk3NDYsMC4wLDAuMCAwLjAsMC4wLDAuMCAwLjAsMC4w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 · `stashid` = ; · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `activepoints` = 41 · `cornerpts` = "0 6 9 18 25 28 31 34 37" · `smoothpts` = "3 12 15 21 40" · `pivottransformfolder` = 0 · `pivottranslate` = -10.972800254821777 9.144000053405762 0 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/CreateCityRail/CreateTunnel/resample3` — `resample`
- inputs: 0 ← `curve2`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = 0.4 · `dosegs` = "off" · `segs` = 10

#### `/CreateCityRail/CreateTunnel/facet1` — `facet`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on" · `inlinedist` = 0.0001

#### `/CreateCityRail/CreateTunnel/convert3` — `convert`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateCityRail/CreateTunnel/transform4` — `xform`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCityRail/CreateTunnel/convert2` — `convert`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateCityRail/CreateTunnel/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `convert2`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CreateTunnel/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 8 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCityRail/CreateTunnel/sweep2` — `sweep::2.0`
- inputs: 0 ← `attribwrangle3`; 1 ← `transform5`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateCityRail/CreateTunnel/orientalongcurve1` — `orientalongcurve`
- inputs: 0 ← `resample2`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/CreateCityRail/CreateTunnel/convert1` — `convert`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 3 · `divv` = 0 · `orderu` = 4

#### `/CreateCityRail/CreateTunnel/null1` — `null`
- inputs: 0 ← `sweep2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateCityRail/CreateTunnel/carve2` — `carve`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.8695 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/CreateTunnel/carve3` — `carve`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.138 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/CreateTunnel/carve6` — `carve`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.002 · `secondu` = "on" · `domainu2` = 0.998 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/CreateTunnel/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `reverse` = "on" · `t` = 0 1 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../circle2/scale")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateCityRail/CreateTunnel/sweep3` — `sweep::2.0`
- inputs: 0 ← `carve6`; 1 ← `circle1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateCityRail/CreateTunnel/carve5` — `carve`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.002 · `secondu` = "on" · `domainu2` = 0.998 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/CreateTunnel/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `reverse` = "on" · `t` = 0 -1 0 · `r` = 0 0 0 · `scale` = 0.3 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/CreateCityRail/CreateTunnel/sweep4` — `sweep::2.0`
- inputs: 0 ← `carve5`; 1 ← `circle2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "single" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateCityRail/CreateTunnel/merge2` — `merge`
- inputs: 0 ← `(__dot2)`; 1 ← `(__dot1)`

#### `/CreateCityRail/CreateTunnel/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateCityRail/CreateTunnel/curve3` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "bezier" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm6` =  · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEYKwQLdmVydGV4Y291bnQmBBEYKwUOcHJpbWl0aXZlY291bnQmBREBKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMTEtMzAgMTE6MzA6NDcmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBlrTTMFa00xBHhbqv9NNkkEAAAAAAAAAACsQEXByaW1jb3VudF9zdW1tYXJ5JhAnGSAgICAgICAgICAxIEJlemllciBDdXJ2ZQorERFhdHRyaWJ1dGVfc3VtbWFyeSYRJ/IqASAgICAgNSBwb2ludCBhdHRyaWJ1dGVzOglfX2ludGVybmFsX3B0bnVtLCBQLCBfX2Z1c2VfcHRudW0sIF9fcm91bmRlZF9jb3JuZXJfcGFydCwgX19yb3VuZGVkX2Nvcm5lcl9yYWRpdXMKICAgICAzIHByaW1pdGl2ZSBhdHRyaWJ1dGVzOglfX29yZGVyLCBfX2ludGVybmFsX3ByaW1udW0sIF9fdHlwZW5hbWUKICAgICA0IGdsb2JhbCBhdHRyaWJ1dGVzOglfX3NvZnR0cmFuc2Zvcm1fc2NhbGUsIF9fc29mdHRyYW5zZm9ybV90cmFuc2xhdGUsIF9fdHJhbnNmb3JtaW5nX2hhbmRsZSwgX19zb2Z0dHJhbnNmb3JtX3JvdGF0ZQorEg1ncm91cF9zdW1tYXJ5JhInjyAgICAgNiBwb2ludCBncm91cHM6CQlfX2RlbGV0ZQoJX19hY3RpdmVfcHRzCglfX2F1dG9fcHRzCglfX3Ntb290aF9wdHMKCV9fc29mdHhmb3JtX3B0cwoJX19jb3JuZXJfcHRzCiAgICAgMSBwcmltaXRpdmUgZ3JvdXBzOglfX2NvbnZlcnRfcHJpbXMKfSsTCHRvcG9sb2d5JhNbKxQIcG9pbnRyZWYmFFsrFQdpbmRpY2VzJhVAEhgAAAEAAgADAAQABQAGAAcAFQAWABcACAAJAAoACwAMAA0ADgAPABAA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 · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxE7KwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMTEtMzAgMTE6MzA6NDcmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8q0BICAgIDMyIHBvaW50IGF0dHJpYnV0ZXM6CWFjdGl2ZXBvaW50cywgc2NhbGUsIGFwcHJveGVuZHRhbmdlbnRzLCBtYWludGFpbnBvaW50LCBjb25zdHJhaW5zdHJhaWdodGVuLCBwbGFuZW9yaWcsIHNtb290aHB0cywgaGFuZGxlcDBwb3MsIHNlZ21lbnRiZXppZXJjbG9zZSwgY29ybmVycHRzLCByb3VuZGNvcm5lcnJhZGl1cywgYXV0b3B0cywgaGFuZGxlcDFwb3MsIGhhbmRsZXB0cywgcGxhbmVubWwsIHBpdm90dHJhbnNsYXRlLCByb3VuZGNvcm5lcnB0cywgaGFuZGxlcDJwb3MsIG9yZGVyLCBzb2Z0dHJhbnNmb3JtLCBwaXZvdHJvdGF0ZSwgb3B0eXBlLCBzb2Z0dHJhbnNmb3JtcmFkLCBhdXRvYmV6aWVyLCBpbnRlcnBtZXRob2QsIGFkZHB0cywgb3V0cHV0dHlwZSwgdHJhbnNsYXRlLCBQLCBhY3RpdmVwcmltLCByb3RhdGUsIGNvbnZlcnRjdXJ2ZXMKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5hbWUmGisbAVAmGyscB29wdGlvbnMmHHsmGHsmGCsdBnN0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////////////////////////////////////////////////////////////////////////////////////////////////////////////////XV1dW1smFiYXJhgmGSYaK1oRYXBwcm94ZW5kdGFuZ2VudHMmWiYceyYYeyYYJh0mHiZIfX1dWyYgEQEmISYqJiNbJiARASYhJkkmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJhkmGitbCmF1dG9iZXppZXImWyYceyYYeyYYJh0mHiZIfX1dWyYgEQEmISYqJiNbJiARASYhJkkmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJh0mGitcB2F1dG9wdHMmXCYce31dWyYgEQEmISYqJitbXSYTWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMB/////11dXVtbJhYmFyYYJhkmGitdE2NvbnN0cmFpbnN0cmFpZ2h0ZW4mXSYceyYYeyYYJh0mHiZIfX1dWyYgEQEmISYqJiNbJiARASYhJkkmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJhkmGiteDWNvbnZlcnRjdXJ2ZXMmXiYceyYYeyYYJh0mHiZIfX1dWyYgEQEmISYqJiNbJiARASYhJkkmJUAUAQEAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJh0mGitfCWNvcm5lcnB0cyZfJhx7fV1bJiARASYhJiomK1smQStgAzAgNiZgK2EGMCA2IDE4JmErYgkwIDYgMTggMjgmYitjDDAgNiAxOCAyNSAyOCZjK2QPMCA2IDE4IDI1IDI4IDMxJmQrZRIwIDYgMTggMjUgMjggMzEgMzQmZStmFTAgNiAxOCAyNSAyOCAzMSAzNCAzNyZmK2cXMCA2IDkgMTggMjUgMjggMzEgMzQgMzcmZytoFDAgNiA5IDE4IDI1IDI4IDMxIDM0JmgraREwIDYgOSAxOCAyNSAyOCAzMSZpK2oOMCA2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 · `stashid` = ; · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `activepoints` = 4 · `cornerpts` = "0 6 15" · `smoothpts` = "3 9 12 18 22" · `pivottransformfolder` = 0 · `pivottranslate` = -12.801599502563477 -1.8287999629974365 0 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/CreateCityRail/CreateTunnel/attribwrangle4` — `attribwrangle`
- inputs: 0 ← `convert2`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateCityRail/CreateTunnel/carve4` — `carve`
- inputs: 0 ← `attribwrangle4`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.25 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.001 · `secondv` = "on" · `domainv2` = 0.999 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateCityRail/CreateTunnel/resample4` — `resample`
- inputs: 0 ← `curve3`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = 0.4 · `dosegs` = "off" · `segs` = 10

#### `/CreateCityRail/CreateTunnel/facet2` — `facet`
- inputs: 0 ← `resample4`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on" · `inlinedist` = 0.0001

#### `/CreateCityRail/CreateTunnel/convert4` — `convert`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 0 · `divv` = 0 · `orderu` = 2

#### `/CreateCityRail/CreateTunnel/transform7` — `xform`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 ƒ`ch("../transform4/rz")` · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateCityRail/CreateTunnel/transform6` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`ch("../transform5/ty")` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateCityRail/CreateTunnel/sweep5` — `sweep::2.0`
- inputs: 0 ← `carve4`; 1 ← `transform6`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/CreateCityRail/CreateTunnel/convert5` — `convert`
- inputs: 0 ← `sweep5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 3 · `divv` = 0 · `orderu` = 4

#### `/CreateCityRail/CreateTunnel/blast1` — `blast`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=1024)]: `group` = 0-503 · `negate` = "off"

#### `/CreateCityRail/CreateTunnel/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 323064-323567 · `negate` = "off"

#### `/CreateCityRail/CreateTunnel/polyfill1` — `polyfill`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateCityRail/CreateTunnel/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateCityRail/CreateTunnel/clean1` — `clean`
- inputs: 0 ← `fuse2`

#### `/CreateCityRail/CreateTunnel/polyfill2` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateCityRail/CreateTunnel/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateCityRail/CreateTunnel/clean2` — `clean`
- inputs: 0 ← `fuse3`

#### `/CreateCityRail/CreateTunnel/boolean1` — `boolean::2.0`
- inputs: 0 ← `clean1`; 1 ← `clean2`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateCityRail/CreateTunnel/TummnelMain` — `attribcreate::2.0`
- inputs: 0 ← `boolean1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateCityRail/CreateTunnel/TummnelGlowTubes` — `attribcreate::2.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/CreateCityRail/CreateTunnel/merge4` — `merge` [display, render]
- inputs: 0 ← `TummnelMain`; 1 ← `TummnelGlowTubes`

#### `/CreateCityRail/CreateTunnel/output0` — `output`
- inputs: 0 ← `merge4`
- parms: `outputidx` = 0

### Network `/TrainTracks` (33 nodes, context Sop)

- sticky note `__stickynote2`: type = postitnote
matchesdef = 0

- sticky note `__stickynote3`: type = postitnote
matchesdef = 0

- sticky note `__stickynote4`: type = postitnote
matchesdef = 0

- network boxes: `__netbox2`, `__netbox3`, `__netbox4`

#### `/TrainTracks/InjestCurve` — `subnet`

#### `/TrainTracks/MainCurveOut` — `null`
- inputs: 0 ← `InjestCurve`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/material_assignments` — `AB::MaterialAssignments::1.0`
- nested HDA instance, **UNLOCKED / edited (matchesdef=0)**

#### `/TrainTracks/FreewayMasterIn2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrackTerrainOut

#### `/TrainTracks/FreewayMasterIn3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TrackOut

#### `/TrainTracks/merge3` — `merge`
- inputs: 0 ← `FreewayMasterIn2`; 1 ← `FreewayMasterIn3`

#### `/TrainTracks/normal1` — `normal`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/TrainTracks/material1` — `material`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/TrainTracks/UE_MAT_Ties` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = @name=RailroadTies · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../TrainTracks_Ties")`

#### `/TrainTracks/UE_MAT_Track` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Ties`
- parms [defaults: consensus(n=1005)]: `group` = @name=RailroadTrack · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../TrainTracks_Tracks")`

#### `/TrainTracks/UE_MAT_Terrain` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Track`
- parms [defaults: consensus(n=1005)]: `group` = @name=Terrain · `name1` = unreal_material · `type1` = "index" · `string1` = ƒ`chs("../../TrainTracks_Terrain")`

#### `/TrainTracks/switch1` — `switch`
- inputs: 0 ← `material1`; 1 ← `UE_MAT_Terrain`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../MaterialStyle")`

#### `/TrainTracks/pack1` — `pack`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=42)]: `createpath` = "on" · `packbyname` = "on" · `packedfragments` = "off" · `transfer_attributes` = "" · `transfer_groups` = ""

#### `/TrainTracks/switch2` — `switch`
- inputs: 0 ← `switch1`; 1 ← `pack1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../Pack")`

#### `/TrainTracks/output0` — `output` [display, render]
- inputs: 0 ← `switch2`
- parms: `outputidx` = 0

#### `/TrainTracks/InjetCurve` — `subnet`

#### `/TrainTracks/CurveOut` — `null`
- inputs: 0 ← `InjetCurve`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/sweep1` — `sweep::2.0`
- inputs: 0 ← `CurveOut`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "ribbon" · `cols` = 2 · `width` = 8 · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/TrainTracks/carve2` — `carve`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 0.5 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TrainTracks/carve3` — `carve`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TrainTracks/color4` — `color`
- inputs: 0 ← `carve3`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TrainTracks/carve1` — `carve`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TrainTracks/carve4` — `carve`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TrainTracks/color5` — `color`
- inputs: 0 ← `carve4`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TrainTracks/merge4` — `merge`
- inputs: 0 ← `color4`; 1 ← `color5`

#### `/TrainTracks/TrainTrackCenters` — `null`
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/CreateTrack` — `subnet`

#### `/TrainTracks/transform1` — `xform`
- inputs: 0 ← `CreateTrack`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.07 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/TrainTracks/TrackOut` — `null`
- inputs: 0 ← `transform1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/TrackTerrain` — `subnet`

#### `/TrainTracks/TrackTerrainOut` — `null`
- inputs: 0 ← `TrackTerrain`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/null1` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/output1` — `output`
- inputs: 0 ← `null1`
- parms: `outputidx` = 1

### Network `/TrainTracks/InjestCurve` (5 nodes, context Sop)


#### `/TrainTracks/InjestCurve/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../MasterCurveIn

#### `/TrainTracks/InjestCurve/resample3` — `resample`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 400

#### `/TrainTracks/InjestCurve/attribdelete3` — `attribdelete`
- inputs: 0 ← `resample3`
- parms: `ptdel` = "N curveu"

#### `/TrainTracks/InjestCurve/attribdelete4` — `attribdelete` [display, render]
- inputs: 0 ← `attribdelete3`
- parms: `primdel` = Cd

#### `/TrainTracks/InjestCurve/output0` — `output`
- inputs: 0 ← `attribdelete4`
- parms: `outputidx` = 0

### Network `/TrainTracks/material_assignments` (9 nodes, context Sop)


#### `/TrainTracks/material_assignments/mats` — `matnet`

#### `/TrainTracks/material_assignments/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/material_assignments/material1` — `material`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = "@name=RoadBottom @name=RoadSides" · `shop_materialpath1` = ../mats/Road_Concrete · `group2` = @name=RoadTop · `shop_materialpath2` = ../mats/Road_Asphalt

#### `/TrainTracks/material_assignments/UE_MAT_RoadMain` — `attribcreate::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1005)]: `group` = @name=RoadMain · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayAsphalt_Road.MI_FreewayAsphalt_Road'

#### `/TrainTracks/material_assignments/UE_MAT_Concrete` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_RoadMain`
- parms [defaults: consensus(n=1005)]: `group` = "@name=RoadConcrete @name=RoadMainEnds @name=SideSupportPost @name=SupportBeam @name=SupportColumn" · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayConcrete_Under.MI_FreewayConcrete_Under'

#### `/TrainTracks/material_assignments/UE_MAT_Concrete1` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Concrete`
- parms [defaults: consensus(n=1005)]: `group` = @name=RoadSides · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayAsphalt_Shoulder.MI_FreewayAsphalt_Shoulder'

#### `/TrainTracks/material_assignments/switch1` — `switch`
- inputs: 0 ← `material1`; 1 ← `UE_MAT_Concrete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

#### `/TrainTracks/material_assignments/null2` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/material_assignments/output0` — `output` [display, render]
- inputs: 0 ← `null2`
- parms: `outputidx` = 0

### Network `/TrainTracks/material_assignments/mats` (2 nodes, context Vop)


#### `/TrainTracks/material_assignments/mats/Road_Concrete` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/TrainTracks/material_assignments/mats/Road_Asphalt` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

### Network `/TrainTracks/InjetCurve` (3 nodes, context Sop)


#### `/TrainTracks/InjetCurve/MainCurveIn1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../MainCurveOut

#### `/TrainTracks/InjetCurve/convert1` — `convert`
- inputs: 0 ← `MainCurveIn1`
- parms [defaults: consensus(n=785)]: `totype` = "nurbCurve" · `divu` = 2 · `divv` = 2 · `orderu` = 2

#### `/TrainTracks/InjetCurve/output0` — `output` [display, render]
- inputs: 0 ← `convert1`
- parms: `outputidx` = 0

### Network `/TrainTracks/CreateTrack` (60 nodes, context Sop)

- dots: __dot1 ← foreach_end3 0 1

#### `/TrainTracks/CreateTrack/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RailroadTiePoints

#### `/TrainTracks/CreateTrack/attribdelete1` — `attribdelete`
- inputs: 0 ← `object_merge2`
- parms: `ptdel` = right · `primdel` = Cd

#### `/TrainTracks/CreateTrack/resample1` — `resample`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 2 · `dosegs` = "off" · `segs` = 10

#### `/TrainTracks/CreateTrack/DelPts1` — `grouprange`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=378)]: `groupname1` = `opname(".") · `grouptype1` = "points" · `start1` = 1 · `end1` = 1 · `invert1` = "on" · `selecttotal1` = 1

#### `/TrainTracks/CreateTrack/delete6` — `delete`
- inputs: 0 ← `DelPts1`
- parms [defaults: consensus(n=3347)]: `group` = DelPts* · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/TrainTracks/CreateTrack/orientalongcurve1` — `orientalongcurve`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=24)]: `upvectortype` = "y" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/TrainTracks/CreateTrack/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 2.3 0.3 0.3 · `t` = 0 0 0 · `divrate` = 8 4 4

#### `/TrainTracks/CreateTrack/EdgeBev1` — `groupcreate`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/TrainTracks/CreateTrack/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 2

#### `/TrainTracks/CreateTrack/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `polybevel1`

#### `/TrainTracks/CreateTrack/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/TrainTracks/CreateTrack/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "range"

#### `/TrainTracks/CreateTrack/color1` — `color`
- inputs: 0 ← `uvlayout1`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TrainTracks/CreateTrack/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = "x1 x2" · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TrainTracks/CreateTrack/subdivide1` — `subdivide`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 1 · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/TrainTracks/CreateTrack/transform1` — `xform`
- inputs: 0 ← `subdivide1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMAX` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/TrainTracks/CreateTrack/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/TrainTracks/CreateTrack/attribdelete5` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = *

#### `/TrainTracks/CreateTrack/RailroadTies` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/TrainTracks/CreateTrack/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `orientalongcurve1`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/TrainTracks/CreateTrack/foreach_begin3` — `block_begin`
- inputs: 0 ← `attribwrangle1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/TrainTracks/CreateTrack/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `RailroadTies`; 1 ← `foreach_begin3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/TrainTracks/CreateTrack/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RailCurvesOut

#### `/TrainTracks/CreateTrack/foreach_begin1` — `block_begin`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/TrainTracks/CreateTrack/attribdelete3` — `attribdelete`
- inputs: 0 ← `foreach_begin1`
- parms: `ptdel` = right · `primdel` = Cd

#### `/TrainTracks/CreateTrack/resample3` — `resample`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 1 · `dosegs` = "off" · `segs` = 10

#### `/TrainTracks/CreateTrack/orientalongcurve3` — `orientalongcurve`
- inputs: 0 ← `resample3`
- parms [defaults: consensus(n=24)]: `upvectortype` = "normal" · `rotation_folder` = 0 · `roll` = 0 · `outputyaxis` = "on" · `outputzaxis` = "on" · `outputtransform3` = "off"

#### `/TrainTracks/CreateTrack/attribwrangle3` — `attribwrangle`
- inputs: 0 ← `orientalongcurve3`
- parms: `snippet` = "v@up = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/TrainTracks/CreateTrack/curve3` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "bezier" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm6` =  · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxFLKwQLdmVydGV4Y291bnQmBBFLKwUOcHJpbWl0aXZlY291bnQmBREBKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMTEtMzAgMTE6MzA6NDcmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBvjCyL8N4Km/vw6cPd3Jmz7godqeAEwoHisQEXByaW1jb3VudF9zdW1tYXJ5JhAnGSAgICAgICAgICAxIEJlemllciBDdXJ2ZQorERFhdHRyaWJ1dGVfc3VtbWFyeSYRJ/IqASAgICAgNSBwb2ludCBhdHRyaWJ1dGVzOglfX2ludGVybmFsX3B0bnVtLCBQLCBfX2Z1c2VfcHRudW0sIF9fcm91bmRlZF9jb3JuZXJfcGFydCwgX19yb3VuZGVkX2Nvcm5lcl9yYWRpdXMKICAgICAzIHByaW1pdGl2ZSBhdHRyaWJ1dGVzOglfX29yZGVyLCBfX2ludGVybmFsX3ByaW1udW0sIF9fdHlwZW5hbWUKICAgICA0IGdsb2JhbCBhdHRyaWJ1dGVzOglfX3NvZnR0cmFuc2Zvcm1fc2NhbGUsIF9fc29mdHRyYW5zZm9ybV90cmFuc2xhdGUsIF9fdHJhbnNmb3JtaW5nX2hhbmRsZSwgX19zb2Z0dHJhbnNmb3JtX3JvdGF0ZQorEg1ncm91cF9zdW1tYXJ5JhInhSAgICAgNSBwb2ludCBncm91cHM6CQlfX2F1dG9fcHRzCglfX2FjdGl2ZV9wdHMKCV9fc21vb3RoX3B0cwoJX19zb2Z0eGZvcm1fcHRzCglfX2Nvcm5lcl9wdHMKICAgICAxIHByaW1pdGl2ZSBncm91cHM6CV9fY29udmVydF9wcmltcwp9KxMIdG9wb2xvZ3kmE1srFAhwb2ludHJlZiYUWysVB2luZGljZXMmFUASSwAAAQACAAMABAAFAAYABwAIAAkACgALAAwADQAOAA8AEAARABIAEwAUABUAFgAXABgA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 · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIyLjAuMzY4JgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEdKwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHBmFydGlzdCYHKwgHamhhbHNleSYIKwkIc29mdHdhcmUmCSsKEEhvdWRpbmkgMjIuMC4zNjgmCisLBGRhdGUmCysMEzIwMjYtMTEtMzAgMTE6MzA6NDcmDCsNCGhvc3RuYW1lJg0rDhNBTk0wMTIuY250di51c2MuZWR1Jg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8q0BICAgIDMyIHBvaW50IGF0dHJpYnV0ZXM6CWFjdGl2ZXBvaW50cywgc2NhbGUsIGFwcHJveGVuZHRhbmdlbnRzLCBtYWludGFpbnBvaW50LCBjb25zdHJhaW5zdHJhaWdodGVuLCBwbGFuZW9yaWcsIHNtb290aHB0cywgaGFuZGxlcDBwb3MsIHNlZ21lbnRiZXppZXJjbG9zZSwgY29ybmVycHRzLCByb3VuZGNvcm5lcnJhZGl1cywgYXV0b3B0cywgaGFuZGxlcDFwb3MsIGhhbmRsZXB0cywgcGxhbmVubWwsIHBpdm90dHJhbnNsYXRlLCByb3VuZGNvcm5lcnB0cywgaGFuZGxlcDJwb3MsIG9yZGVyLCBzb2Z0dHJhbnNmb3JtLCBwaXZvdHJvdGF0ZSwgb3B0eXBlLCBzb2Z0dHJhbnNmb3JtcmFkLCBhdXRvYmV6aWVyLCBpbnRlcnBtZXRob2QsIGFkZHB0cywgb3V0cHV0dHlwZSwgdHJhbnNsYXRlLCBQLCBhY3RpdmVwcmltLCByb3RhdGUsIGNvbnZlcnRjdXJ2ZXMKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5hbWUmGisbAVAmGyscB29wdGlvbnMmHHsmGHsmGCsdBnN0cmluZyYdKx4FdmFsdWUmHisfBXBvaW50Jh99fV1bKyAEc2l6ZSYgEQMrIQdzdG9yYWdlJiErIghmcHJlYWwzMiYiKyMIZGVmYXVsdHMmI1smIBEBJiErJAhmcHJlYWw2NCYkKyUGdmFsdWVzJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIismCHBhZ2VzaXplJiYSAAQrJxFjb25zdGFudHBhZ2VmbGFncyYnW0AQAQEAAABdKygLcmF3cGFnZWRhdGEmKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJh0mGispDGFjdGl2ZXBvaW50cyYpJhx7fV1bJiARASYhKyoFaW50MzImKisrB3N0cmluZ3MmK1srLAQwIDc1JiwrLQs2MyA2NiA2OSA3MiYtKy4IMyA2IDkgMTImLisvOjkgMTIgMTUgMTggMjEgMjQgMjcgMzAgMzMgMzYgMzkgNDIgNDUgNDggNTEgNTQgNTcgNjAgNjMgNjYmL10mE1smIBEBJiEmKiYmEgAEJihAEx3/////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////AAAAAAEAAAACAAAAAwAAAF1dXVtbJhYmFyYYJhkmGiswCmFjdGl2ZXByaW0mMCYceyYYeyYYJh0mHisxFW5vbmFyaXRobWV0aWNfaW50ZWdlciYxfX1dWyYgEQEmISYqJiNbJiARASYhKzIFaW50NjQmMiYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmHSYaKzMGYWRkcHRzJjMmHHt9XVsmIBEBJiEmKiYrWys01i0xLjQ0NzgwMDA0MDI0NTA1NjIsMC4wNzYyMDAwMDA5NDE3NTMzOSwwLjAgLTEuNDQ3ODAwMDQwMjQ1MDU2MiwwLjA3NjIwMDAwMDk0MTc1MzM5LDAuMCAtMS40OTg2MDAwMDYxMDM1MTU2LDAuMDc2MjAwMDAwOTQxNzUzMzksLTEuNDE0MTUzMTQ1MDk5NDg0NmUtMjAgLTEuNTExMjk5OTY3NzY1ODA4LDAuMDc2MjAwMDAwOTQxNzUzMzksLTkuNTI3OTMxNTg0NDgwMzM0ZS0yMSAmNCs1vS0xLjUyMzk5OTkyOTQyODEwMDYsMC4wNzYyMDAwMDA5NDE3NTMzOSwtNC45MTQzMzE3MTc5NjU4MjJlLTIxIC0xLjUyMzk5OTkyOTQyODEwMDYsMC4wODg4OTk5OTk4NTY5NDg4NSwtOS4yOTkzNzEyNDE0NzQyNzVlLTIxIC0xLjUyMzk5OTkyOTQyODEwMDYsMC4wODg4OTk5OTk4NTY5NDg4NSwtOS4yOTkzNzEyNDE0NzQyNzVlLTIxICY1Kza+LTEuNTIzOTk5OTI5NDI4MTAwNiwwLjA4ODg5OTk5OTg1Njk0ODg1LC05LjI5OTM3MTI0MTQ3NDI3NWUtMjEgLTEuNTIzOTk5OTI5NDI4MTAwNiwwLjEzOTcwMDAxMDQxODg5MTksLTIuMzE0ODU5Nzc0MzUwODE5NWUtMjAgLTEuNTIzOTk5OTI5NDI4MTAwNiwwLjE1MjQwMDAwMTg4MzUwNjc3LC0xLjAwMDE5NTc3NzQyNjE1MDNlLTIwICY2Kze7LTEuNTIzOTk5OTI5NDI4MTAwNiwwLjE2NTA5OTk5MzM0ODEyMTY0LDMuMTQ0NjgyMTk0OTg1MTg4NGUtMjEgLTEuNTExMjk5OTY3NzY1ODA4LDAuMTY1MDk5OTkzMzQ4MTIxNjQsLTYuMDgyNTE3NTM4MDQzODM1ZS0yMSAtMS41MTEyOTk5Njc3NjU4MDgsMC4xNjUwOTk5OTMzNDgxMjE2NCwtNi4wODI1MTc1MzgwNDM4MzVlLTIxICY3Kzi8LTEuNTExMjk5OTY3NzY1ODA4LDAuMTY1MDk5OTkzMzQ4MTIxNjQsLTYuMDgyNTE3NTM4MDQzODM1ZS0yMSAtMS41MDQ5NDk5MjczMzAwMTcsMC4xNjUwOTk5OTMzNDgxMjE2NCwtNS4xNTk3OTc1NjQ3NDA5MzNlLTIxIC0xLjQ5MjI0OTk2NTY2NzcyNDYsMC4xNjUwOTk5OTMzNDgxMjE2NCwtNC4yMzcwNzc1OTE0MzgwMzA2ZS0yMSAmOCs5ui0xLjQ3OTU1MDAwNDAwNTQzMjEsMC4xNjUwOTk5OTMzNDgxMjE2NCwtMy4zMTQzNTc2MTgxMzUxMjgyZS0yMSAtMS40Nzk1NTAwMDQwMDU0MzIxLDAuMTc3Nzk5OTk5NzEzODk3Nyw4LjkwOTU2MjM3NzgwODY2MWUtMjEgLTEuNDc5NTUwMDA0MDA1NDMyMSwwLjE3Nzc5OTk5OTcxMzg5NzcsOC45MDk1NjIzNzc4MDg2NjFlLTIxICY5Kzq6LTEuNDc5NTUwMDA0MDA1NDMyMSwwLjE3Nzc5OTk5OTcxMzg5NzcsOC45MDk1NjIzNzc4MDg2NjFlLTIxIC0xLjQ3OTU1MDAwNDAwNTQzMjEsMC4yMTU5MDAwMDM5MTAwNjQ3LC04Ljg1OTEwNDM2MDQ0MjkyNmUtMjEgLTEuNDc5NTUwMDA0MDA1NDMyMSwwLjI0MTMwMDAwMTc0MDQ1NTYzLC05LjMyNDcwMzY0NzczMzcxMmUtMjEgJjorO7stMS40Nzk1NTAwMDQwMDU0MzIxLDAuMjY2Njk5OTk5NTcwODQ2NTYsLTkuNzkwMzAyOTM1MDI0NDk3ZS0yMSAtMS41MDQ5NDk5MjczMzAwMTcsMC4yNjY2OTk5OTk1NzA4NDY1NiwtNi4wOTk0MjMwNDE4MTI4ODhlLTIxIC0xLjUwNDk0OTkyNzMzMDAxNywwLjI2NjY5OTk5OTU3MDg0NjU2LC02LjA5OTQyMzA0MTgxMjg4OGUtMjEgJjsrPL0tMS41MDQ5NDk5MjczMzAwMTcsMC4yNjY2OTk5OTk1NzA4NDY1NiwtNi4wOTk0MjMwNDE4MTI4ODhlLTIxIC0xLjUxNzY1MDAwODIwMTU5OTEsMC4yNjY2OTk5OTk1NzA4NDY1NiwtOS43OTAzMDI5MzUwMjQ0OTdlLTIxIC0xLjUzMDM0OTk2OTg2Mzg5MTYsMC4yNjY2OTk5OTk1NzA4NDY1NiwtMy4zMzEyNjMxMjE5MDQxODA3ZS0yMSAmPCs9ty0xLjU0MzA0OTkzMTUyNjE4NCwwLjI2NjY5OTk5OTU3MDg0NjU2LDMuMTI3Nzc2NjkxMjE2MTM2ZS0yMSAtMS41NDMwNDk5MzE1MjYxODQsMC4yNzkzOTk5OTEwMzU0NjE0LDIuNDMzNjY4NzU5NzA3NTc2NWUtMjEgLTEuNTQzMDQ5OTMxNTI2MTg0LDAuMjc5Mzk5OTkxMDM1NDYxNCwyLjQzMzY2ODc1OTcwNzU3NjVlLTIxICY9Kz6TLTEuNTQzMDQ5OTMxNTI2MTg0LDAuMjc5Mzk5OTkxMDM1NDYxNCwyLjQzMzY2ODc1OTcwNzU3NjVlLTIxIC0xLjU0MzA0OTkzMTUyNjE4NCwwLjMwNDgwMDAwMzc2NzAxMzU1LDAuMCAtMS41NDMwNDk5MzE1MjYxODQsMC4zMjM4NTAwMDU4NjUwOTcwNSwwLjAgJj4rP4MtMS41NDMwNDk5MzE1MjYxODQsMC4zNDI5MDAwMDc5NjMxODA1NCwwLjAgLTEuNTIzOTk5OTI5NDI4MTAwNiwwLjM0MjkwMDAwNzk2MzE4MDU0LDAuMCAtMS41MjM5OTk5Mjk0MjgxMDA2LDAuMzQyOTAwMDA3OTYzMTgwNTQsMC4wICY/K0CELTEuNTIzOTk5OTI5NDI4MTAwNiwwLjM0MjkwMDAwNzk2MzE4MDU0LDAuMCAtMS4zNzE2MDAwMzE4NTI3MjIyLDAuMzQyOTAwMDA3OTYzMTgwNTQsMC4wIC0xLjM3MTYwMDAzMTg1MjcyMjIsMC4zNDI5MDAwMDc5NjMxODA1NCwwLjAgJkArQYQtMS4zNzE2MDAwMzE4NTI3MjIyLDAuMzQyOTAwMDA3OTYzMTgwNTQsMC4wIC0xLjM1MjU1MDAyOTc1NDYzODcsMC4zNDI5MDAwMDc5NjMxODA1NCwwLjAgLTEuMzUyNTUwMDI5NzU0NjM4NywwLjMyMzg1MDAwNTg2NTA5NzA1LDAuMCAmQStCgi0xLjM1MjU1MDAyOTc1NDYzODcsMC4zMDQ4MDAwMDM3NjcwMTM1NSwwLjAgLTEuMzUyNTUwMDI5NzU0NjM4NywwLjI3OTM5OTk5MTAzNTQ2MTQsMC4wIC0xLjM1MjU1MDAyOTc1NDYzODcsMC4yNzkzOTk5OTEwMzU0NjE0LDAuMCAmQitDgy0xLjM1MjU1MDAyOTc1NDYzODcsMC4yNzkzOTk5OTEwMzU0NjE0LDAuMCAtMS4zNTI1NTAwMjk3NTQ2Mzg3LDAuMjY2Njk5OTk5NTcwODQ2NTYsMC4wIC0xLjM2NTI0OTk5MTQxNjkzMTIsMC4yNjY2OTk5OTk1NzA4NDY1NiwwLjAgJkMrRIQtMS4zNzc5NDk5NTMwNzkyMjM2LDAuMjY2Njk5OTk5NTcwODQ2NTYsMC4wIC0xLjM5MDY1MDAzMzk1MDgwNTcsMC4yNjY2OTk5OTk1NzA4NDY1NiwwLjAgLTEuMzkwNjUwMDMzOTUwODA1NywwLjI2NjY5OTk5OTU3MDg0NjU2LDAuMCAmRCtFhC0xLjM5MDY1MDAzMzk1MDgwNTcsMC4yNjY2OTk5OTk1NzA4NDY1NiwwLjAgLTEuNDE2MDQ5OTU3Mjc1MzkwNiwwLjI2NjY5OTk5OTU3MDg0NjU2LDAuMCAtMS40MTYwNDk5NTcyNzUzOTA2LDAuMjQxMzAwMDAxNzQwNDU1NjMsMC4wICZFK0aBLTEuNDE2MDQ5OTU3Mjc1MzkwNiwwLjIxNTkwMDAwMzkxMDA2NDcsMC4wIC0xLjQxNjA0OTk1NzI3NTM5MDYsMC4xNzc3OTk5OTk3MTM4OTc3LDAuMCAtMS40MTYwNDk5NTcyNzUzOTA2LDAuMTc3Nzk5OTk5NzEzODk3NywwLjAgJkYrR4MtMS40MTYwNDk5NTcyNzUzOTA2LDAuMTc3Nzk5OTk5NzEzODk3NywwLjAgLTEuNDE2MDQ5OTU3Mjc1MzkwNiwwLjE2NTA5OTk5MzM0ODEyMTY0LDAuMCAtMS4zOTY5OTk5NTUxNzczMDcxLDAuMTY1MDk5OTkzMzQ4MTIxNjQsMC4wICZHK0iELTEuMzc3OTQ5OTUzMDc5MjIzNiwwLjE2NTA5OTk5MzM0ODEyMTY0LDAuMCAtMS4zODQyOTk5OTM1MTUwMTQ2LDAuMTY1MDk5OTkzMzQ4MTIxNjQsMC4wIC0xLjM4NDI5OTk5MzUxNTAxNDYsMC4xNjUwOTk5OTMzNDgxMjE2NCwwLjAgJkgrSYQtMS4zODQyOTk5OTM1MTUwMTQ2LDAuMTY1MDk5OTkzMzQ4MTIxNjQsMC4wIC0xLjM3MTYwMDAzMTg1MjcyMjIsMC4xNjUxMDAwMDgyNDkyODI4NCwwLjAgLTEuMzcxNjAwMDMxODUyNzIyMiwwLjE1MjQwMDAwMTg4MzUwNjc3LDAuMCAmSStKgy0xLjM3MTYwMDAzMTg1MjcyMjIsMC4xMzk2OTk5OTU1MTc3MzA3LDAuMCAtMS4zNzE2MDAwMzE4NTI3MjIyLDAuMDg4ODk5OTk5ODU2OTQ4ODUsMC4wIC0xLjM3MTYwMDAzMTg1MjcyMjIsMC4wODg4OTk5OTk4NTY5NDg4NSwwLjAgJkorS4QtMS4zNzE2MDAwMzE4NTI3MjIyLDAuMDg4ODk5OTk5ODU2OTQ4ODUsMC4wIC0xLjM3MTYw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 · `stashid` = ; · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `cornerpts` = "0 6 12 18 24 30 36 39 45 51 57 63 69" · `smoothpts` = "3 9 15 21 27 33 42 48 54 60 66 72" · `pivottransformfolder` = 0 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/TrainTracks/CreateTrack/convert2` — `convert`
- inputs: 0 ← `curve3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/TrainTracks/CreateTrack/facet2` — `facet`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=82)]: `unique` = "off" · `inline` = "on" · `inlinedist` = 0.0001

#### `/TrainTracks/CreateTrack/transform5` — `xform`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/TrainTracks/CreateTrack/sweep3` — `sweep::2.0`
- inputs: 0 ← `attribwrangle3`; 1 ← `transform5`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/TrainTracks/CreateTrack/RailroadTrack` — `attribcreate::2.0`
- inputs: 0 ← `sweep3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/TrainTracks/CreateTrack/IN1` — `null`
- inputs: 0 ← `RailroadTrack`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/CreateTrack/attribwrangle7` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/TrainTracks/CreateTrack/switch_UE_Attributes2` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/TrainTracks/CreateTrack/foreach_end1` — `block_end`
- inputs: 0 ← `switch_UE_Attributes2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/TrainTracks/CreateTrack/color3` — `color`
- inputs: 0 ← `foreach_end1`
- parms: `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TrainTracks/CreateTrack/merge5` — `merge`
- inputs: 0 ← `color3`; 1 ← `(__dot1)`

#### `/TrainTracks/CreateTrack/transform2` — `xform`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/TrainTracks/CreateTrack/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-(ch("../box1/sizey") * 0.5)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/TrainTracks/CreateTrack/output0` — `output` [display, render]
- inputs: 0 ← `transform3`
- parms: `outputidx` = 0

#### `/TrainTracks/CreateTrack/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../TrainTrackCenters

#### `/TrainTracks/CreateTrack/attribdelete4` — `attribdelete`
- inputs: 0 ← `object_merge9`
- parms: `ptdel` = Cd

#### `/TrainTracks/CreateTrack/sweep1` — `sweep::2.0`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "ribbon" · `cols` = 1 · `width` = 1.435 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/TrainTracks/CreateTrack/delete1` — `delete`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/TrainTracks/CreateTrack/delete2` — `delete`
- inputs: 0 ← `sweep1`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/TrainTracks/CreateTrack/carve1` — `carve`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TrainTracks/CreateTrack/carve2` — `carve`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TrainTracks/CreateTrack/merge3` — `merge`
- inputs: 0 ← `carve1`; 1 ← `carve2`

#### `/TrainTracks/CreateTrack/carve3` — `carve`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TrainTracks/CreateTrack/carve4` — `carve`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.5 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TrainTracks/CreateTrack/merge4` — `merge`
- inputs: 0 ← `carve4`; 1 ← `carve3`

#### `/TrainTracks/CreateTrack/IN2` — `null`
- inputs: 0 ← `copytopoints1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/CreateTrack/attribwrangle6` — `attribwrangle`
- inputs: 0 ← `IN2`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/TrainTracks/CreateTrack/switch_UE_Attributes1` — `switch`
- inputs: 0 ← `IN2`; 1 ← `attribwrangle6`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/TrainTracks/CreateTrack/foreach_end3` — `block_end`
- inputs: 0 ← `switch_UE_Attributes1`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/TrainTracks/CreateTrack/RailCurvesOut` — `null`
- inputs: 0 ← `merge3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/CreateTrack/RailroadTiePoints` — `null`
- inputs: 0 ← `merge4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/TrainTracks/TrackTerrain` (33 nodes, context Sop)


#### `/TrainTracks/TrackTerrain/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CurveOut

#### `/TrainTracks/TrackTerrain/sweep2` — `sweep::2.0`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "ribbon" · `cols` = 2 · `width` = ƒ`ch("../../sweep1/width")+ 4` · `endcaptype` = "none" · `applyroll` = "off" · `upvectortype` = "y" · `useendupvector` = "on" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 1

#### `/TrainTracks/TrackTerrain/carve5` — `carve`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TrainTracks/TrackTerrain/delete1` — `delete`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/TrainTracks/TrackTerrain/delete2` — `delete`
- inputs: 0 ← `carve5`
- parms [defaults: consensus(n=3347)]: `group` = 1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/TrainTracks/TrackTerrain/transform1` — `xform`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.25 2 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/TrainTracks/TrackTerrain/transform2` — `xform`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.25 -2 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/TrainTracks/TrackTerrain/color2` — `color`
- inputs: 0 ← `transform1`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TrainTracks/TrackTerrain/EdgeCurve_01` — `null`
- inputs: 0 ← `color2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/TrackTerrain/color3` — `color`
- inputs: 0 ← `delete1`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TrainTracks/TrackTerrain/color4` — `color`
- inputs: 0 ← `delete2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TrainTracks/TrackTerrain/color5` — `color`
- inputs: 0 ← `transform2`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TrainTracks/TrackTerrain/EdgeCurve_02` — `null`
- inputs: 0 ← `color5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/TrackTerrain/merge5` — `merge`
- inputs: 0 ← `EdgeCurve_01`; 1 ← `color3`; 2 ← `color4`; 3 ← `EdgeCurve_02`

#### `/TrainTracks/TrackTerrain/skin1` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/TrainTracks/TrackTerrain/subnet1` — `subnet`
- inputs: 0 ← `skin1`

#### `/TrainTracks/TrackTerrain/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=301)]: `t` = -0.5 1 0 · `s` = ƒ`1/$SIZEX` 1 1

#### `/TrainTracks/TrackTerrain/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=301)]: `t` = 1 1 0 · `r` = 0 0 180 · `s` = 1 1 1

#### `/TrainTracks/TrackTerrain/convert1` — `convert`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/TrainTracks/TrackTerrain/EdgeBev1` — `groupcreate`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 359.1

#### `/TrainTracks/TrackTerrain/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.7 · `filletshape` = "round" · `divisions` = 4

#### `/TrainTracks/TrackTerrain/mountain1` — `attribnoise::2.0`
- inputs: 0 ← `polybevel1`
- parms: `attribs` = P · `displace` = "on" · `noiserange` = "zcentered" · `amplitude` = 0.1 · `amplitudetype` = "BUTTONS_decompose_transforms" · `rangemintype` = "BUTTONS_decompose_transforms" · `rangemaxtype` = "BUTTONS_decompose_transforms" · `midvaluetype` = "BUTTONS_decompose_transforms" · `rangevaluetype` = "BUTTONS_decompose_transforms" · `elementsizetype` = "BUTTONS_decompose_transforms" · `offsettype` = "BUTTONS_decompose_transforms" · `noiseexpression` = <code below> · `fractal` = "hmfT" · `oct` = 8 · `rough` = 0.4 · `remapramp1pos` = 0 · `remapramp1value` = 0 · `remapramp1interp` = "linear" · `remapramp2pos` = 1 · `remapramp2value` = 1 · `remapramp2interp` = "linear"

#### `/TrainTracks/TrackTerrain/polyreduce1` — `polyreduce::2.0`
- inputs: 0 ← `mountain1`
- parms [defaults: consensus(n=14)]: `group` = "" · `reductiontarget` = 0 · `target` = "poly_percent" · `percentage` = 10 · `finalcount` = 1000 · `reducepassedtarget` = "off" · `qualitytolerance` = 1e-5 · `usenormaldevthreshold` = "off" · `normaldevthreshold` = 90 · `outputgeo` = 0 · `originalpoints` = "off" · `preservequads` = "off" · `equalizelengths` = 1e-10 · `stiffen` = 0 · `boundaryweight` = 1 · `sepparm3` =  · `vattribseamweight` = 1 · `seamattribs` = "* ^N" · `features` = 0 · `hardfeaturepoints` = "" · `hardfeatureedges` = "" · `sepparm2` =  · `softfeaturepoints` = "" · `softfeaturepointweight` = 1 · `softfeatureedges` = "" · `softfeatureedgeweight` = 1 · `retentioncontrol` = 0 · `useretainattrib` = "off" · `retainattrib` = retention · `retainattribweight` = 1 · `viewbasedretentioncontrol` = 0 · `silhouetteweight` = 1 · `usesilhouettefalloff` = "off" · `silhouettefalloffdist` = 1 · `sepparm` =  · `frontfacingweight` = 1 · `usefrontfacingfalloff` = "off" · `frontfacingfalloffdist` = 1 · `decimationcontrol` = 0 · `controlattribs` = 0

#### `/TrainTracks/TrackTerrain/switch1` — `switch`
- inputs: 0 ← `mountain1`; 1 ← `polyreduce1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/TrainTracks/TrackTerrain/Terrain` — `attribcreate::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/TrainTracks/TrackTerrain/IN1` — `null`
- inputs: 0 ← `Terrain`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TrainTracks/TrackTerrain/attribwrangle7` — `attribwrangle`
- inputs: 0 ← `IN1`
- parms: `class` = "primitive" · `snippet` = <code below> · `bindings` = 0 · `groupbindings` = 0

#### `/TrainTracks/TrackTerrain/switch_UE_Attributes2` — `switch`
- inputs: 0 ← `IN1`; 1 ← `attribwrangle7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../UE_Attributes")`

#### `/TrainTracks/TrackTerrain/reverse1` — `reverse`
- inputs: 0 ← `switch_UE_Attributes2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/TrainTracks/TrackTerrain/attribdelete1` — `attribdelete`
- inputs: 0 ← `reverse1`
- parms: `ptdel` = right

#### `/TrainTracks/TrackTerrain/output0` — `output` [display, render]
- inputs: 0 ← `attribdelete1`
- parms: `outputidx` = 0

#### `/TrainTracks/TrackTerrain/subdivide1` — `subdivide`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 2 · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/TrainTracks/TrackTerrain/attribwrangle1` — `attribwrangle`
- parms: `bindings` = 0 · `groupbindings` = 0

### Network `/TrainTracks/TrackTerrain/subnet1` (5 nodes, context Sop)


#### `/TrainTracks/TrackTerrain/subnet1/uvtexture1` — `texture`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/TrainTracks/TrackTerrain/subnet1/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=301)]: `t` = 0 0 0 · `s` = -87.8 1 1

#### `/TrainTracks/TrackTerrain/subnet1/uvedit1` — `uvedit`
- inputs: 0 ← `uvtransform1`
- extra files (locked/stashed data?): uvedit1.gdelta
- parms [defaults: consensus(n=11)]: `group` = "0v0-1405 0v4218-5623" · `grouptype` = "vertices" · `uvattrib` = uv · `xOrd` = "srt" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 0.5017121086193977 1 · `shear` = 0 0 0 · `p` = -43.899757385253906 0.5 0 · `softparmsgrouper` = 0 · `rad` = 0 · `type` = "cubic" · `tandeg` = 0 0 · `kernel` = wyvill · `metric` = "uv" · `global` = "off" · `uvglobal` = "off" · `visualizefalloff` = "state" · `uvsew` = "off" · `apply` = 0 · `clearall` = 0

#### `/TrainTracks/TrackTerrain/subnet1/uvtransform2` — `uvtransform::2.0` [display, render]
- inputs: 0 ← `uvedit1`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `r` = 0 0 90 · `s` = 1 1 1

#### `/TrainTracks/TrackTerrain/subnet1/output0` — `output`
- inputs: 0 ← `uvtransform2`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
vector FlatNorm = @N;
FlatNorm.y = 0;
FlatNorm = normalize(FlatNorm);

v@right = cross({0,1,0}, FlatNorm);
v@up = cross(@N, @right);
```

### `/CreateFreeway/CleanUp_01/attribwrangle5` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateFreeway/CreateSideSupports/attribwrangle6` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateFreeway/CreateSideSupports/attribwrangle5` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateFreeway/CreateSideSupports/attribwrangle7` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateFreeway/CreateSideSupports/attribwrangle8` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateFreeway/CreateUnderSupports/attribwrangle5` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateFreeway/CreateUnderSupports/attribwrangle6` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateFreeway/CreateUnderSupports/attribwrangle7` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateFreeway/CreateMedian/attribwrangle6` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateFreeway/CreateLanes/attribwrangle7` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateFreeway/CreateLanes/attribwrangle6` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/SideRailsCurves/CurvatureBasedDeletes` · `snippet` (attribwrangle)
```c
@Cd = 0;
if(f@curvature > 0.99)
{
    @Cd = {1,0,0};
}

if(f@curvature < 0.01)
{
    @Cd = {0,1,0};
}

int LastPoint = neighbourcount(0, @ptnum);
if(LastPoint == 1)
{
    @Cd = {0,0,0};
}
```

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle1` · `snippet` (attribwrangle)
```c
// User controls
int min_val = chi("min_value");
int max_val = chi("max_value");
int seed    = chi("seed");

// Stable random per point
float r = rand(@ptnum + seed);

// Map to integer range (inclusive)
i@AddLight = int(floor(fit(r, 0.0, 1.0, min_val, max_val + 1)));
```

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle17` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle11` · `snippet` (attribwrangle)
```c
// User controls
int min_val = chi("min_value");
int max_val = chi("max_value");
int seed    = chi("seed");

// Stable random per point
float r = rand(@ptnum + seed);

// Map to integer range (inclusive)
i@AddTransfomer = int(floor(fit(r, 0.0, 1.0, min_val, max_val + 1)));
```

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle12` · `snippet` (attribwrangle)
```c
// User controls
int min_val = chi("min_value");
int max_val = chi("max_value");
int seed    = chi("seed");

// Stable random per point
float r = rand(@ptnum + seed);

// Map to integer range (inclusive)
i@MainPoleHeight = int(floor(fit(r, 0.0, 1.0, min_val, max_val + 1)));
```

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle10` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = v@N;
```

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle3` · `snippet` (attribwrangle)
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

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle6` · `snippet` (attribwrangle)
```c
int id = i@id;
string idg = "Inst_" + itoa(id);
setpointgroup(0, idg, @ptnum, 1, "set");
```

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle18` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle13` · `snippet` (attribwrangle)
```c
// User controls
int min_val = chi("min_value");
int max_val = chi("max_value");
int seed    = chi("seed");

// Stable random per point
float r = rand(@ptnum + seed);

// Map to integer range (inclusive)
i@AddLight = int(floor(fit(r, 0.0, 1.0, min_val, max_val + 1)));
```

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle14` · `snippet` (attribwrangle)
```c
// User controls
int min_val = chi("min_value");
int max_val = chi("max_value");
int seed    = chi("seed");

// Stable random per point
float r = rand(@ptnum + seed);

// Map to integer range (inclusive)
i@AddTransfomer = int(floor(fit(r, 0.0, 1.0, min_val, max_val + 1)));
```

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle15` · `snippet` (attribwrangle)
```c
// User controls
int min_val = chi("min_value");
int max_val = chi("max_value");
int seed    = chi("seed");

// Stable random per point
float r = rand(@ptnum + seed);

// Map to integer range (inclusive)
i@MainPoleHeight = int(floor(fit(r, 0.0, 1.0, min_val, max_val + 1)));
```

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle16` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = v@N;
```

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle8` · `snippet` (attribwrangle)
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

### `/CreateRoad/CreateUtilityPoles/CreateUtilityPoles/attribwrangle9` · `snippet` (attribwrangle)
```c
int id = i@id;
string idg = "Inst_" + itoa(id);
setpointgroup(0, idg, @ptnum, 1, "set");
```

### `/CreateRoad/CreateUtilityPoles/CreateWires/conditional_wire_creation` · `snippet` (attribwrangle)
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

### `/CreateRoad/CreateUtilityPoles/CreateWires/attribwrangle3` · `snippet` (attribwrangle)
```c
// User controls
int min_val = chi("min_value");
int max_val = chi("max_value");
int seed    = chi("seed");

// Stable random per primitive
float r = rand(@primnum + seed);

// Map to integer range (inclusive)
i@WireHeight = int(floor(fit(r, 0.0, 1.0, min_val, max_val + 1)));
```

### `/CreateRoad/CreateUtilityPoles/CreateWires/attribwrangle6` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/CreateUtilityPoles/CreateWires/conditional_wire_creation1` · `snippet` (attribwrangle)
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

### `/CreateRoad/CreateUtilityPoles/CreateWires/attribwrangle7` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/CreateUtilityPoles/CreateWires/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateRoad/CreateUtilityPoles/CreateWires/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/CreateRoad/CreateSideRails/attribwrangle5` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/CreateSideRails/attribwrangle6` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/CreateSideRails/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateRoad/CreateSideRails/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/CreateRoad/CreateSidePosts/attribwrangle5` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateRoad/CreateSidePosts/attribwrangle6` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateRoad/CreateSidePosts/attribwrangle4` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/CreateSidePosts/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateRoad/CreateSidePosts/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/CreateRoad/CreateSidePosts/attribwrangle8` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/CreateMainRoad/attribwrangle1` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/CreateRoadDetails/attribwrangle11` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/CreateRoadDetails/attribwrangle9` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/CreateRoadDetails/attribwrangle8` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateRoad/CreateRoadDetails/attribwrangle10` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateHighway/SideRailsCurves/CurvatureBasedDeletes` · `snippet` (attribwrangle)
```c
@Cd = 0;
if(f@curvature > 0.99)
{
    @Cd = {1,0,0};
}

if(f@curvature < 0.01)
{
    @Cd = {0,1,0};
}

int LastPoint = neighbourcount(0, @ptnum);
if(LastPoint == 1)
{
    @Cd = {0,0,0};
}
```

### `/CreateHighway/CreateUtilityPoles/AssemblePolesAndWires/attribwrangle5` · `snippet` (attribwrangle)
```c
float r = rand(@colorid*chi("seed_Wires"));
v@Cd=vector(chramp('Wires', r));
```

### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribwrangle3` · `snippet` (attribwrangle)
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

### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribwrangle6` · `snippet` (attribwrangle)
```c
int id = i@id;
string idg = "Inst_" + itoa(id);
setpointgroup(0, idg, @ptnum, 1, "set");
```

### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribwrangle8` · `snippet` (attribwrangle)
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

### `/CreateHighway/CreateUtilityPoles/CreateUtilityPoles/attribwrangle9` · `snippet` (attribwrangle)
```c
int id = i@id;
string idg = "Inst_" + itoa(id);
setpointgroup(0, idg, @ptnum, 1, "set");
```

### `/CreateHighway/CreateUtilityPoles/CreateWires/conditional_wire_creation` · `snippet` (attribwrangle)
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

### `/CreateHighway/CreateUtilityPoles/CreateWires/conditional_wire_creation1` · `snippet` (attribwrangle)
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

### `/CreateHighway/CreateSideRails/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateHighway/CreateSideRails/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/CreateHighway/CreateSidePosts/attribwrangle5` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateHighway/CreateSidePosts/attribwrangle6` · `snippet` (attribwrangle)
```c
v@up = {0.0, 1.0, 0.0};
v@orient = {0.0, 0.0, 1.0};
```

### `/CreateHighway/CreateSidePosts/attribwrangle1` · `snippet` (attribwrangle)
```c
int id = detail(1, "iteration", 0);
i@id = id;
```

### `/CreateHighway/CreateSidePosts/attribwrangle2` · `snippet` (attribwrangle)
```c
float r = rand(@id*chi("Seed_RampColor"));
v@Cd=vector(chramp('Ramp_Color', r));
```

### `/CreateCityRail/CleanUp_01/attribwrangle5` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateCityRail/CreateSideSupports/attribwrangle5` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateCityRail/CreateSideSupports/attribwrangle8` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateCityRail/CreateUnderSupports/attribwrangle5` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateCityRail/CreateUnderSupports/attribwrangle6` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/CreateCityRail/CreateTrack/deformationwrangle1` · `snippet` (deformationwrangle)
```c
pos = pos;
xform = xform;
```

### `/TrainTracks/CreateTrack/attribwrangle7` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/TrainTracks/CreateTrack/attribwrangle6` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```

### `/TrainTracks/TrackTerrain/mountain1` · `noiseexpression` (attribnoise::2.0)
```
// Parameters to modify:
// Location Attribute - pos
// Element Size - elementsize
// Offset - offset
```

### `/TrainTracks/TrackTerrain/attribwrangle7` · `snippet` (attribwrangle)
```c
s@unreal_instance = @name;
s@unreal_output_name = @name;
i@unreal_nanite_enabled = 1;
```
