# UtilityPolesGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/WorldBuilding/AB.UtilityPolesGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/UtilityPolesGenerator_2.0/AB_8_8Sop_1UtilityPoles_8_82.0`
- operator: `AB::UtilityPoles::2.0` label "Roads Simple"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `IconSVG`, `ExtraFileOptions`, `VHDA`
- node count (incl. root, excl. locked nested HDA contents): 260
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

`null` 22, `attribwrangle` 22, `convert` 15, `object_merge` 13, `delete` 13, `output` 12, `add` 11, `attribdelete` 11, `attribcreate::2.0` 11, `block_begin` 10, `xform` 10, `switch` 10, `subnet` 9, `resample` 9, `principledshader::2.0` 9, `color` 8, `groupcreate` 8, `block_end` 5, `merge` 4, `carve` 4, `line` 4, `sweep::2.0` 4, `material` 3, `normal` 3, `groupdelete` 3, `attribpromote` 3, `pack` 3, `copytopoints::2.0` 2, `polyframe` 2, `sort` 2, `grouprange` 2, `AB::UtilityPoleGenerator::3.0` 2, `matnet` 2, `polywire` 2, `uvunwrap` 2, `divide` 2, `connectivity` 1, `fuse::2.0` 1

## Nested HDA types used

- `AB::UtilityPoleGenerator::3.0` ×2

## Networks

### Network `/ (asset root)` (11 nodes, context Sop)

- sticky note `__stickynote2`: type = postitnote
matchesdef = 0

- sticky note `__stickynote3`: type = postitnote
matchesdef = 0

- sticky note `__stickynote4`: type = postitnote
matchesdef = 0

- network boxes: `__netbox1`, `__netbox3`, `__netbox4`

#### `/null1` — `null`
- inputs: 0 ← `(1)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad` — `subnet`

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

#### `/object_merge6` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../RoadOut

#### `/output0` — `output`
- inputs: 0 ← `object_merge6`
- parms: `outputidx` = 0

#### `/RoadOut` — `null`
- inputs: 0 ← `CreateRoad`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/CreateRoad` (19 nodes, context Sop)

- dots: __dot1 ← material1 0 1
- network boxes: `__netbox1`, `__netbox2`

#### `/CreateRoad/CreateUtilityPoles` — `subnet`

#### `/CreateRoad/CreateMainRoad` — `subnet`

#### `/CreateRoad/MainRoadOut` — `null`
- inputs: 0 ← `CreateMainRoad`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/UtilityPolesOut` — `null`
- inputs: 0 ← `CreateUtilityPoles`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/object_merge4` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../UtilityPolesOut

#### `/CreateRoad/UE_MAT_Concrete` — `attribcreate::2.0`
- inputs: 0 ← `object_merge4`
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
- inputs: 0 ← `object_merge4`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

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

### Network `/CreateRoad/CreateMainRoad` (33 nodes, context Sop)


#### `/CreateRoad/CreateMainRoad/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "nurbs" · `dir` = 1 0 0 · `dist` = ƒ`ch("../../../RoadWdth")` · `points` = 2 · `order` = 2

#### `/CreateRoad/CreateMainRoad/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../MasterCurveIn

#### `/CreateRoad/CreateMainRoad/resample3` — `resample`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 3 · `dosegs` = "off" · `segs` = 400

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

#### `/CreateRoad/CreateMainRoad/attribdelete4` — `attribdelete`
- inputs: 0 ← `attribdelete3`
- parms: `primdel` = Cd

#### `/CreateRoad/CreateMainRoad/ROAD_PROJECT_OUT1` — `null`
- inputs: 0 ← `attribpromote1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateRoad/CreateMainRoad/output0` — `output` [display, render]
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

## Code (wrangles, Python, multi-line strings) in full

### `/attribwrangle1` · `snippet` (attribwrangle)
```c
vector FlatNorm = @N;
FlatNorm.y = 0;
FlatNorm = normalize(FlatNorm);

v@right = cross({0,1,0}, FlatNorm);
v@up = cross(@N, @right);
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
