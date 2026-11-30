# DoorHardware 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Parts/AB.DoorHardware.2.0.hda`
- extracted: `C:/abtmp/mx/DoorHardware_2.0/AB_8_8Sop_1DoorHardware_8_82.0`
- operator: `AB::DoorHardware::2.0` label "AB Door Hardware"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 1002
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `HW_DoorHandleStyle` "Handle Style" ordinal · default `0` · menu: 0 `0` Residential, 1 `1` Pull Bars
- `RS_HandlePos` "Handle Position" ordinal · default `0` · menu: 0 `0` Left, 1 `1` Right
- `UVLayoutOn` "UV Layout On" toggle · default `1`
- `sepparm3` "Separator" separator · default ``
- `ResidentialHandleOptions1` "Residential Handle Options" label · default `Residential Handle Options` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }`
- `RS_HandleStyle` "Handle Style" ordinal · default `0` · hidewhen `{ HW_DoorHandleStyle != 0 }` · menu: 0 `0` Knob, 1 `1` Lever, 2 `2` Knob Fancy, 3 `3` Lever Antique
- `RS_01_AddBackPlate` "Add Backplate" toggle · default `1` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }`
- `RS_01_StemWidth` "Stem Width" float · default `0.04` · range `0.001 0.5` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }`
- `RS_01_StemLength` "Stem Length" float · default `0.04` · range `0.001 0.5` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }`
- `RS_01_FrontBevelSize` "Front Bevel Size" float · default `0.015` · range `0! 0.5` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }`
- `RS_01_FrontBevelShape` "Front Bevel Shape" ordinal · default `round` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `RS_01_divisions` "Divisions" integer · default `8` · range `1! 20` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }`
- `RS_01_BackBevelSize` "Back Bevel Size" float · default `0.015` · range `0! 0.5` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }`
- `RS_01_BackBevelShape` "Back Bevel" ordinal · default `round` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `divisions` "Divisions" integer · default `8` · range `1! 20` · disablewhen `{ filletshape == none }` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }`
- `RS_01_BackplateBevel` "Backplate Bevel" float · default `0.005` · range `-1 1` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }`
- `RS_01_DoorKnobColor` "Door Knob" color size 3 · default `0.435 0.278182 0.121365` · range `0 1` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }`
- `RS_01_BackplateColor` "Backplate Color" color size 3 · default `0.333 0.333 0.333` · range `0 1` · hidewhen `{ RS_HandleStyle != 0 } { HW_DoorHandleStyle != 0 }`
- `sepparm4` "Separator" separator · default `` · hidewhen `{ RS_HandleStyle != 1 }`
- `ResidentialHandleOptions2` "Lever Handle Options" label · default `Lever Handle Options` · hidewhen `{ RS_HandleStyle != 1 }`
- `ResHandle02Resolution` "Resolution" integer · default `0` · range `0 4` · hidewhen `{ RS_HandleStyle != 1 } { HW_DoorHandleStyle != 0 }`
- `ResHandle02HandleLength` "Handle Length" float · default `0.15` · range `0.0001 0.5` · hidewhen `{ RS_HandleStyle != 1 } { HW_DoorHandleStyle != 0 }`
- `ResHandle02StemRadius` "Stem Radius" float · default `0.02` · range `0 0.1` · hidewhen `{ RS_HandleStyle != 1 } { HW_DoorHandleStyle != 0 }`
- `ResHandle02StemLength` "Stem Length" float · default `0.05` · range `0.0001 0.1` · hidewhen `{ RS_HandleStyle != 1 } { HW_DoorHandleStyle != 0 }`
- `ResHandle02HandleThickness` "Handle Thickness" float · default `0.01` · range `0.0001 0.1` · hidewhen `{ RS_HandleStyle != 1 } { HW_DoorHandleStyle != 0 }`
- `ResHandle02HandleFrontScale` "Handle Front Scale" float · default `0.6` · range `0.0001! 1` · hidewhen `{ RS_HandleStyle != 1 } { HW_DoorHandleStyle != 0 }`
- `ResHandle02HandleFrontRoundness` "Front Roundness" float · default `1` · range `0! 1!` · hidewhen `{ RS_HandleStyle != 1 } { HW_DoorHandleStyle != 0 }`
- `ResHandle02CuspAngle` "Cusp Angle" float · default `22` · range `0! 180!` · hidewhen `{ RS_HandleStyle != 1 } { HW_DoorHandleStyle != 0 }`
- `ResHandle02Color` "Color" color size 3 · default `0.32 0.37 0.442` · range `0 1` · hidewhen `{ RS_HandleStyle != 1 } { HW_DoorHandleStyle != 0 }`
- `sepparm2` "Separator" separator · default `` · hidewhen `{ RS_HandleStyle != 2 } { HW_DoorHandleStyle != 0 }`
- `ResidentialHandleOptions3` "Residential Handle Options" label · default `Residential Handle Options` · hidewhen `{ RS_HandleStyle != 2 } { HW_DoorHandleStyle != 0 }`
- `color2` "RS_03" color size 3 · default `0.5 0.5 0.5` · range `0 1` · hidewhen `{ RS_HandleStyle != 2 } { HW_DoorHandleStyle != 0 }`
- `ResHandle03Scale` "Scale" float · default `1` · range `0.001! 1` · hidewhen `{ RS_HandleStyle != 2 } { HW_DoorHandleStyle != 0 }`
- `sepparm5` "Separator" separator · default `` · hidewhen `{ RS_HandleStyle != 3 } { HW_DoorHandleStyle != 0 }`
- `ResidentialHandleOptions4` "Residential Handle Options" label · default `Residential Handle Options` · hidewhen `{ RS_HandleStyle != 3 } { HW_DoorHandleStyle != 0 }`
- `ResHandle4color` "Handle Color" color size 3 · default `0.333 0.333 0.333` · range `0 1` · hidewhen `{ RS_HandleStyle != 3 } { HW_DoorHandleStyle != 0 }`
- `ResHandle04Scale` "Scale" float · default `1` · range `0.006 2` · hidewhen `{ RS_HandleStyle != 3 } { HW_DoorHandleStyle != 0 }`
- `sepparm6` "Separator" separator · default `` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `HW_PullBarStyle` "Pull Bar Style" ordinal · default `0` · hidewhen `{ HW_DoorHandleStyle != 1 }` · menu: 0 `0` 01, 1 `1` 02, 2 `3` 02
- `PB_01_Orientation` "Orientation" ordinal · default `0` · hidewhen `{ HW_DoorHandleStyle != 1 }` · menu: 0 `0` Horiz, 1 `1` Vert
- `PB_01_PullBarLength` "Length" float · default `0.4` · range `0.001 1` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_PullBarDepth` "Depth" float · default `0.1` · range `0.001 0.5` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_AddBevels` "Add Bevels" toggle · default `1` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_offset` "Bevel Amount" float · default `0.03` · range `0! 1` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_filletshape` "Shape" ordinal · default `round` · hidewhen `{ HW_DoorHandleStyle != 1 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `PB_01_divisions` "Tube Resolution" integer · default `12` · range `1! 20` · disablewhen `{ PB_01_filletshape == none }` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_MainTubeRad` "Tube Radius" float · default `0.015` · range `0 10` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `cuspangle` "Cusp Angle" float · default `60` · range `0! 180!` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `sepparm` "Spacer" separator · default `` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `labelparm` "Backplate Options" label · default `` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_AddBackplate` "Add Backplate" toggle · default `1` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_PlateDepth` "Plate Depth" float · default `0.01` · range `1e-05! 1` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_ScaleAdjX` "Scale Width" float · default `0` · range `0 1` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_ScaleAdjY` "Scale Height" float · default `0` · range `0 1` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_offset2` "Backplate Bevels" float · default `0.001` · range `0! 1` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_filletshape2` "Shape" ordinal · default `chamfer` · hidewhen `{ HW_DoorHandleStyle != 1 }` · menu: 0 `none` None, 1 `solid` Solid, 2 `crease` Crease, 3 `chamfer` Chamfer, 4 `round` Round
- `PB_01_divisions2` "Divisions" integer · default `1` · range `1! 20` · disablewhen `{ PB_01_filletshape2 == none }` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_cuspangle2` "Cusp Angle" float · default `0` · range `0! 180!` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_HandleColor` "Handle" color size 3 · default `0.333 0.333 0.333` · range `0 1` · hidewhen `{ HW_DoorHandleStyle != 1 }`
- `PB_01_BackplateColor` "Backplate" color size 3 · default `0.05 0.05 0.05` · range `0 1` · hidewhen `{ HW_DoorHandleStyle != 1 }`

## Node type census

`polysplit::2.0` 233, `xform` 177, `subnet` 69, `merge` 44, `polyextrude::2.0` 36, `output` 35, `blast` 35, `null` 32, `object_merge` 23, `edit` 22, `fuse::2.0` 18, `switch` 17, `groupcreate` 17, `uvunwrap` 16, `dissolve::2.0` 14, `groupdelete` 14, `reverse` 14, `polybevel::3.0` 13, `normal` 12, `delete` 11, `attribdelete` 10, `color` 10, `skin` 10, `carve` 9, `uvlayout::3.0` 9, `mirror` 9, `attribcreate::2.0` 8, `curve` 7, `convert` 7, `divide` 7, `resample` 6, `knife` 5, `uvflatten::3.0` 4, `polyfill` 4, `circle` 4, `ends` 4, `sweep::2.0` 4, `fuse` 4, `tube` 3, `add` 3, `bound` 3, `revolve::2.0` 2, `join` 2, `grid` 2, `AB::HardwareMaker::2.0` 2, `polybevel::2.0` 2, `copyxform` 1, `subdivide` 1, `name` 1, `hole` 1, `uvtransform::2.0` 1, `bend` 1, `sphere` 1, `box` 1, `line` 1

## Nested HDA types used

- `AB::HardwareMaker::2.0` ×2

## Networks

### Network `/ (asset root)` (5 nodes, context Sop)


#### `/Handles` — `subnet` [display, render]

#### `/Hardware` — `subnet`

#### `/switch2` — `switch`
- inputs: 0 ← `Handles`; 1 ← `Hardware`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/output0` — `output`
- inputs: 0 ← `switch2`
- parms: `outputidx` = 0

#### `/Parts` — `subnet`

### Network `/Handles` (4 nodes, context Sop)


#### `/Handles/AssembleResidential` — `subnet`

#### `/Handles/AssemblePullBars` — `subnet` [display, render]

#### `/Handles/switch_HandleType` — `switch`
- inputs: 0 ← `AssembleResidential`; 1 ← `AssemblePullBars`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../HW_DoorHandleStyle")`

#### `/Handles/output0` — `output`
- inputs: 0 ← `switch_HandleType`
- parms: `outputidx` = 0

### Network `/Handles/AssembleResidential` (6 nodes, context Sop)


#### `/Handles/AssembleResidential/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandleOut_001

#### `/Handles/AssembleResidential/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandleOut_003

#### `/Handles/AssembleResidential/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandleOut_002

#### `/Handles/AssembleResidential/object_merge4` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandleOut_004

#### `/Handles/AssembleResidential/switch_HandleType` — `switch`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge5`; 2 ← `object_merge3`; 3 ← `object_merge4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../RS_HandleStyle")`

#### `/Handles/AssembleResidential/output0` — `output`
- inputs: 0 ← `switch_HandleType`
- parms: `outputidx` = 0

### Network `/Handles/AssemblePullBars` (4 nodes, context Sop)


#### `/Handles/AssemblePullBars/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../Parts/DoorHandles/PullBars/PB_OUT_01

#### `/Handles/AssemblePullBars/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../Parts/DoorHandles/PullBars/PB_OUT_02

#### `/Handles/AssemblePullBars/switch1` — `switch`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../HW_PullBarStyle")`

#### `/Handles/AssemblePullBars/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Hardware` (6 nodes, context Sop)


#### `/Hardware/DoorPlates` — `subnet`

#### `/Hardware/DoorKnockers` — `subnet`

#### `/Hardware/DoorLocks` — `subnet`

#### `/Hardware/Hinges` — `subnet` [display, render]

#### `/Hardware/switch1` — `switch`
- inputs: 0 ← `DoorPlates`; 1 ← `DoorKnockers`; 2 ← `DoorLocks`; 3 ← `Hinges`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Hardware/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Hardware/DoorPlates` (2 nodes, context Sop)


#### `/Hardware/DoorPlates/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../Parts/DoorPlates/DoorPlate_001

#### `/Hardware/DoorPlates/output0` — `output` [display, render]
- inputs: 0 ← `object_merge2`
- parms: `outputidx` = 0

### Network `/Hardware/DoorKnockers` (2 nodes, context Sop)


#### `/Hardware/DoorKnockers/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../Parts/DoorKnockers/DoorKnocker_01

#### `/Hardware/DoorKnockers/output0` — `output` [display, render]
- inputs: 0 ← `object_merge2`
- parms: `outputidx` = 0

### Network `/Hardware/DoorLocks` (2 nodes, context Sop)


#### `/Hardware/DoorLocks/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../../Parts/DoorLocks/GT_DOOR_LOCK_001

#### `/Hardware/DoorLocks/output0` — `output` [display, render]
- inputs: 0 ← `object_merge1`
- parms: `outputidx` = 0

### Network `/Hardware/Hinges` (6 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010` — `null`
- inputs: 0 ← `Hinge_010`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Hardware/Hinges/HINGE_010` — `null`
- inputs: 0 ← `Hinge_010`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Hardware/Hinges/hinge_create_002` — `subnet`

#### `/Hardware/Hinges/HINGE_011` — `null`
- inputs: 0 ← `hinge_create_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Hardware/Hinges/switch1` — `switch`
- inputs: 0 ← `HINGE_010`; 1 ← `HINGE_011`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/Hardware/Hinges/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/Hardware/Hinges/Hinge_010` (8 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/create_rivets` — `subnet`

#### `/Hardware/Hinges/Hinge_010/hinge` — `subnet`

#### `/Hardware/Hinges/Hinge_010/merge2` — `merge`
- inputs: 0 ← `hinge`; 1 ← `create_rivets`

#### `/Hardware/Hinges/Hinge_010/transform2` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/Hinge_010/transform1` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/Hinge_010/mirror1` — `mirror`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Hardware/Hinges/Hinge_010/transform3` — `xform` [display, render]
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/Hinge_010/output0` — `output`
- inputs: 0 ← `transform3`
- parms: `outputidx` = 0

### Network `/Hardware/Hinges/Hinge_010/create_rivets` (6 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/create_rivets/HardwareMaker2` — `AB::HardwareMaker::2.0` [display, render]
- nested HDA instance, locked (matches definition)
- parms: `HardwareStyle` = "1" · `FinalScale` = 0.067 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `RivetSwitch` = 1 · `sepparm4` =  · `sepparm5` = 

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4` — `subnet`
- inputs: 0 ← `HardwareMaker2`

#### `/Hardware/Hinges/Hinge_010/create_rivets/transform1` — `xform`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/Hinge_010/create_rivets/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = -0.037911366671323776 0 0.008191633969545364 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/Hinge_010/create_rivets/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Hardware/Hinges/Hinge_010/create_rivets/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = xform

### Network `/Hardware/Hinges/Hinge_010/create_rivets/subnet4` (3 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3` — `subnet`
- inputs: 0 ← `(0)`

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet1` — `subnet` [display, render]
- inputs: 0 ← `(0)`

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/merge4` — `merge`
- inputs: 0 ← `subnet3`; 1 ← `subnet1`

### Network `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3` (25 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform35` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.3787762224674225 -0.5489367842674255 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform36` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.37574276328086853 -0.6831220984458923 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2` — `subnet`
- inputs: 0 ← `(0)`

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform38` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.24287571012973785 -0.7121933102607727 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform37` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.22083315253257751 -0.6555651426315308 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform40` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.27197179198265076 -0.5363651514053345 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform39` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.36421728134155273 -0.5113755464553833 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform45` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.2469811886548996 -0.8340315222740173 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform44` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.15443360805511475 -0.768447995185852 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform43` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.17916375398635864 -0.6952305436134338 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform42` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.3673331141471863 -0.6974949836730957 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform41` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.2764464020729065 -0.6768940091133118 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform48` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.068389892578125 -0.9081552624702454 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.3

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform47` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.13752852380275726 -0.8231446146965027 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.3

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform46` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.19809797406196594 -0.8413379192352295 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform50` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.33394500613212585 -0.6671983599662781 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.3

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform49` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.28033214807510376 -0.7491729259490967 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.3

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform51` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.2028646022081375 -0.7917829751968384 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform54` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.002411069581285119 -0.9388739466667175 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform53` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.006406232248991728 -0.8832080960273743 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform52` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.045805856585502625 -0.8428289294242859 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform55` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.07133147120475769 -0.852484405040741 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.3

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform56` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.15055564045906067 -0.4495161473751068 0 · `r` = 0 0 56.66223018561477 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/transform57` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.1773684322834015 -0.5203592777252197 0 · `r` = 0 0 56.66223018561477 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/merge5` — `merge` [display, render]
- inputs: 0 ← `subnet2`; 1 ← `transform35`; 2 ← `transform36`; 3 ← `transform38`; 4 ← `transform37`; 5 ← `transform40`; 6 ← `transform39`; 7 ← `transform45`; 8 ← `transform44`; 9 ← `transform43`; 10 ← `transform42`; 11 ← `transform41`; 12 ← `transform48`; 13 ← `transform47`; 14 ← `transform46`; 15 ← `transform50`; 16 ← `transform49`; 17 ← `transform51`; 18 ← `transform54`; 19 ← `transform53`; 20 ← `transform52`; 21 ← `transform55`; 22 ← `transform56`; 23 ← `transform57`

### Network `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2` (26 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform3` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.0038241443689912558 -0.6120901107788086 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform4` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.1691768765449524 -0.6083500385284424 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform5` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.17980481684207916 -0.6140245795249939 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform13` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.32153870165348053 -0.6158243417739868 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform14` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.41827769577503204 -0.6158243417739868 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform15` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.3235093057155609 -0.6083500385284424 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform16` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.4299221932888031 -0.6034005880355835 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform17` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.32848069071769714 -0.53789222240448 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform18` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.2734721302986145 -0.4613521695137024 0 · `r` = 0 0 29.006384729289216 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform19` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.19177044928073883 -0.421386182308197 0 · `r` = 0 0 29.006384729289216 · `s` = 0.8329752485805025 0.8329752485805025 0.8329752485805026 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform20` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.12835577130317688 -0.39262837171554565 0 · `r` = 0 0 29.006384729289216 · `s` = 0.8329752485805025 0.8329752485805025 0.8329752485805026 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform21` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.18764111399650574 -0.3737514615058899 0 · `r` = 0 0 29.006384729289216 · `s` = 0.8329752485805025 0.8329752485805025 0.8329752485805026 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform22` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.23822537064552307 -0.37832319736480713 0 · `r` = 0 0 29.006384729289216 · `s` = 0.8329752485805025 0.8329752485805025 0.8329752485805026 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform25` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.07857763022184372 -0.319266676902771 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform24` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.017941294237971306 -0.33851632475852966 0 · `r` = 0 0 29.006384729289216 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform26` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.05039067193865776 -0.38622790575027466 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform23` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.06113225594162941 -0.3675682544708252 0 · `r` = 0 0 29.006384729289216 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform27` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.008866467513144016 -0.28255489468574524 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform34` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.09957344830036163 -0.7438001036643982 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform33` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.1452508270740509 -0.7319983243942261 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform32` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.15912887454032898 -0.7703542113304138 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform31` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.18120262026786804 -0.8152666091918945 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform30` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.21726371347904205 -0.7596451640129089 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/merge3` — `merge` [display, render]
- inputs: 0 ← `transform3`; 1 ← `transform4`; 2 ← `transform5`; 3 ← `transform13`; 4 ← `transform14`; 5 ← `transform15`; 6 ← `transform16`; 7 ← `transform17`; 8 ← `transform18`; 9 ← `transform19`; 10 ← `transform20`; 11 ← `transform21`; 12 ← `transform22`; 13 ← `transform25`; 14 ← `transform24`; 15 ← `transform26`; 16 ← `transform23`; 17 ← `transform27`; 18 ← `transform34`; 19 ← `transform33`; 20 ← `transform32`; 21 ← `transform31`; 22 ← `transform30`

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform28` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.21923068165779114 -0.6537566781044006 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet3/subnet2/transform29` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.24261574447155 -0.7123286128044128 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

### Network `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet1` (9 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet1/transform12` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.1485312432050705 -0.49666664004325867 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet1/transform10` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.16143660247325897 -0.45582330226898193 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet1/transform11` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.10414247959852219 -0.48305219411849976 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet1/transform9` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.18526189029216766 -0.4134199917316437 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet1/transform8` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.21816346049308777 -0.46589234471321106 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet1/transform7` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.2445414513349533 -0.5214846730232239 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet1/transform6` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.21945814788341522 -0.5753589272499084 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet1/merge2` — `merge` [display, render]
- inputs: 0 ← `transform12`; 1 ← `transform10`; 2 ← `transform11`; 3 ← `transform9`; 4 ← `transform8`; 5 ← `transform7`; 6 ← `transform6`

#### `/Hardware/Hinges/Hinge_010/create_rivets/subnet4/subnet1/output0` — `output`
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/Hardware/Hinges/Hinge_010/hinge` (1 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/hinge/subnet3` — `subnet` [display, render]

### Network `/Hardware/Hinges/Hinge_010/hinge/subnet3` (4 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1` — `subnet`

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet2` — `subnet`
- inputs: 0 ← `subnet1`

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1` (36 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2` — `subnet`
- extra files (locked/stashed data?): subnet2.data

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=744)]: `splitloc` = "17963v448 17963v18" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17967v2 17967v32" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "17966v427 17966v2" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "17968v326 17968v416 17968v9 17968v80 17968e326:0.035174" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "17967v5 17967v86" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "17975v28 17975v78 17975v2 17975v27" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "17978v5 17978v15" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "17976v13 17976v41" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "17969v226 17969v19" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = "17982v3 17982v37" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = "17981v204 17981v4" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = "17983v187 17983v13" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = "17985v3 17985v24" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = "17984v171 17984v3" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=744)]: `splitloc` = "17986v152 17986v107 17986v64 17986v18" · `pathtype` = "shortest" · `close` = "on"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit16` — `polysplit::2.0`
- inputs: 0 ← `polysplit15`
- parms [defaults: consensus(n=744)]: `splitloc` = "17990v7 17990v26" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit17` — `polysplit::2.0`
- inputs: 0 ← `polysplit16`
- parms [defaults: consensus(n=744)]: `splitloc` = "17989v6 17989v33" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit18` — `polysplit::2.0`
- inputs: 0 ← `polysplit17`
- parms [defaults: consensus(n=744)]: `splitloc` = "17992v4 17992v19" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit19` — `polysplit::2.0`
- inputs: 0 ← `polysplit18`
- parms [defaults: consensus(n=744)]: `splitloc` = "17988v42 17988v1" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit20` — `polysplit::2.0`
- inputs: 0 ← `polysplit19`
- parms [defaults: consensus(n=744)]: `splitloc` = "17994v38 17994v3" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit21` — `polysplit::2.0`
- inputs: 0 ← `polysplit20`
- parms [defaults: consensus(n=744)]: `splitloc` = "17987v3 17987v42" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit22` — `polysplit::2.0`
- inputs: 0 ← `polysplit21`
- parms [defaults: consensus(n=744)]: `splitloc` = "17996v34 17996v8" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit23` — `polysplit::2.0`
- inputs: 0 ← `polysplit22`
- parms [defaults: consensus(n=744)]: `splitloc` = "17962v30 17962v9" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit24` — `polysplit::2.0`
- inputs: 0 ← `polysplit23`
- parms [defaults: consensus(n=744)]: `splitloc` = "17998v19 17998v2" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit25` — `polysplit::2.0`
- inputs: 0 ← `polysplit24`
- parms [defaults: consensus(n=744)]: `splitloc` = "17999v14 17999v11" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit26` — `polysplit::2.0`
- inputs: 0 ← `polysplit25`
- parms [defaults: consensus(n=744)]: `splitloc` = "17960v2 17960v34" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit27` — `polysplit::2.0`
- inputs: 0 ← `polysplit26`
- parms [defaults: consensus(n=744)]: `splitloc` = "18001v4 18001v17" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit28` — `polysplit::2.0`
- inputs: 0 ← `polysplit27`
- parms [defaults: consensus(n=744)]: `splitloc` = "17966v41 17966v64 17966v9 17966v40" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit29` — `polysplit::2.0`
- inputs: 0 ← `polysplit28`
- parms [defaults: consensus(n=744)]: `splitloc` = "18004v14 18004v4" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit30` — `polysplit::2.0`
- inputs: 0 ← `polysplit29`
- parms [defaults: consensus(n=744)]: `splitloc` = "18004v1 18004v22" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit31` — `polysplit::2.0`
- inputs: 0 ← `polysplit30`
- parms [defaults: consensus(n=744)]: `splitloc` = "18003v22 18003v1" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit32` — `polysplit::2.0`
- inputs: 0 ← `polysplit31`
- parms [defaults: consensus(n=744)]: `splitloc` = "18008v19 18008v14" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit33` — `polysplit::2.0`
- inputs: 0 ← `polysplit32`
- parms [defaults: consensus(n=744)]: `splitloc` = "17909v10 17909v35" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit34` — `polysplit::2.0`
- inputs: 0 ← `polysplit33`
- parms [defaults: consensus(n=744)]: `splitloc` = "18010v5 18010v13" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/polysplit35` — `polysplit::2.0` [display, render]
- inputs: 0 ← `polysplit34`
- parms [defaults: consensus(n=744)]: `splitloc` = "17942v12 17942v31" · `pathtype` = "shortest"

### Network `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2` (23 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1` — `subnet`
- extra files (locked/stashed data?): subnet1.data

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17891v12 17891v48" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17941v16 17941v31" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "17941v14 17941v11" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "17888v40 17888v3" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "17944v28 17944v10" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "17888v45 17888v10" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "17886v22 17886v160" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "17947v51 17947v121 17947v22" · `pathtype` = "shortest" · `close` = "on"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "17948v62 17948v42" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = "17952v50 17952v24" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = "17953v1 17953v25" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = "17951v1 17951v19" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = "17952v2 17952v23" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = "17900v37 17900v115" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=744)]: `splitloc` = "17956v3 17956v75" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit16` — `polysplit::2.0`
- inputs: 0 ← `polysplit15`
- parms [defaults: consensus(n=744)]: `splitloc` = "17956v72 17956v3" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit17` — `polysplit::2.0`
- inputs: 0 ← `polysplit16`
- parms [defaults: consensus(n=744)]: `splitloc` = "17883v550 17883v514" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit18` — `polysplit::2.0`
- inputs: 0 ← `polysplit17`
- parms [defaults: consensus(n=744)]: `splitloc` = "17960v525 17960v25" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit19` — `polysplit::2.0`
- inputs: 0 ← `polysplit18`
- parms [defaults: consensus(n=744)]: `splitloc` = "17961v27 17961v2" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit20` — `polysplit::2.0`
- inputs: 0 ← `polysplit19`
- parms [defaults: consensus(n=744)]: `splitloc` = "17961v1 17961v24" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit21` — `polysplit::2.0`
- inputs: 0 ← `polysplit20`
- parms [defaults: consensus(n=744)]: `splitloc` = "17963v1 17960v36 17960v499" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/polysplit22` — `polysplit::2.0` [display, render]
- inputs: 0 ← `polysplit21`
- parms [defaults: consensus(n=744)]: `splitloc` = "17959v1 17959v35" · `pathtype` = "shortest"

### Network `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1` (18 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2` — `subnet`
- extra files (locked/stashed data?): subnet2.data

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/fuse1` — `fuse`
- inputs: 0 ← `subnet2`

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17920v184 17920v15" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17924v2 17924v29" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "17923v167 17923v2" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "17925v148 17925v18 17925v59" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "17928v1 17928v88" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "17928v41 17928v86" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "17930v43 17930v3" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "17927v30 17927v6" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "17928v9 17928v40" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = "17928v36 17928v4" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = "17933v26 17933v7" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = "17912v28 17912v6" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = "17936v1 17936v47" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = "17937v3 17936v32 17936v45" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=744)]: `splitloc` = "17937v1 17937v31" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit16` — `polysplit::2.0` [display, render]
- inputs: 0 ← `polysplit15`
- parms [defaults: consensus(n=744)]: `splitloc` = "17939v27 17939v13" · `pathtype` = "shortest"

### Network `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2` (23 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1` — `subnet`

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=744)]: `splitloc` = "15896v1574 15896v1012 15896v973 15896v414 15896v1575" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17887v115 17887v710 17887v524 17887v303 17887v115" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "17890v132 17890v88 17890v30 17890v192" · `pathtype` = "shortest" · `close` = "on"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "17890v22 17890v167" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "17897v20 17897v23" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "17896v122 17896v17 17896v90 17896v122" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "17899v9 17899v30 17899f:0.838333,0.027032" · `pathtype` = "shortest" · `close` = "on"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "17901v1 17901v28" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "17888v33 17888v199" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = "17904e3:0.733528 17904v162" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = "17905v4 17905v156" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = "17886v12 17886v547 17886v510 17886f:0.977454,0.127221" · `pathtype` = "shortest" · `close` = "on"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = "17907v38 17909v2" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = "17910v443 17910v17" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=744)]: `splitloc` = "17910v100 17910v13 17910v415 17910v345" · `pathtype` = "shortest" · `close` = "on"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit16` — `polysplit::2.0`
- inputs: 0 ← `polysplit15`
- parms [defaults: consensus(n=744)]: `splitloc` = "17914v244 17914v1" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit17` — `polysplit::2.0`
- inputs: 0 ← `polysplit16`
- parms [defaults: consensus(n=744)]: `splitloc` = "17911v62 17911v77" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit18` — `polysplit::2.0`
- inputs: 0 ← `polysplit17`
- parms [defaults: consensus(n=744)]: `splitloc` = "17917v67 17917v4 17917v17 17917v66" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit19` — `polysplit::2.0`
- inputs: 0 ← `polysplit18`
- parms [defaults: consensus(n=744)]: `splitloc` = "17914v224 17914v19" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit20` — `polysplit::2.0`
- inputs: 0 ← `polysplit19`
- parms [defaults: consensus(n=744)]: `splitloc` = "17920v203 17920v2" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit21` — `polysplit::2.0`
- inputs: 0 ← `polysplit20`
- parms [defaults: consensus(n=744)]: `splitloc` = "17920v3 17920v36" · `pathtype` = "shortest"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/edit1` — `edit` [display, render]
- inputs: 0 ← `polysplit21`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 19870 · `grouptype` = "points" · `t` = 0.00010657310485839844 -0.0005680322647094727 0 · `s` = 1 1 1 · `p` = -0.1335849016904831 -0.7737361788749695 0 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1` (8 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0.463678,-0.577856,0 0.427281,-0.579194,0 0.39878,-0.579194,0 0.38018,-0.575849,0 0.364391,-0.566884,0 0.356496,-0.559123,0 0.347664,-0.546678,0 0.345657,-0.535974,0 0.347664,-0.525403,0 0.35382,-0.521923,0 0.361848,-0.525135,0 0.368271,-0.536375,0 0.377772,-0.546812,0 0.389681,-0.548685,0 0.397575,-0.54427,0 0.39878,-0.538382,0 0.392892,-0.5341,0 0.386469,-0.531959,0 0.382856,-0.526339,0 0.381117,-0.511754,0 0.376433,-0.502521,0 0.36894,-0.494626,0 0.355425,-0.489675,0 0.345791,-0.492084,0 0.340305,-0.496232,0 0.338298,-0.501183,0 0.337814,-0.502392,0 0.336935,-0.499405,0 0.334271,-0.493987,0 0.327916,-0.484587,0 0.318816,-0.473972,0 0.30618,-0.463597,0 0.295959,-0.457742,0 0.289436,-0.453376,0 0.286252,-0.449164,0 0.284454,-0.446031,0 0.283427,-0.443617,0 0.281115,-0.44372,0 0.277263,-0.443771,0 0.269559,-0.443001,0 0.261238,-0.440381,0 0.24685,-0.433011,0 0.234269,-0.421529,0 0.226774,-0.410597,0 0.224162,-0.398015,0 0.226224,-0.390728,0 0.231862,-0.38839,0 0.236262,-0.38949,0 0.240525,-0.39664,0 0.242656,-0.403172,0 0.247401,-0.411148,0 0.253795,-0.414448,0 0.258195,-0.41486,0 0.26232,-0.414448,0 0.262664,-0.412866,0 0.260189,-0.40936,0 0.257439,-0.403585,0 0.254963,-0.394028,0 0.254276,-0.38454,0 0.253176,-0.378833,0 0.249463,-0.372714,0 0.242038,-0.365357,0 0.233375,-0.361645,0 0.225399,-0.361851,0 0.219211,-0.36467,0 0.215499,-0.367832,0 0.213299,-0.370995,0 0.211786,-0.37402,0 0.21048,-0.377871,0 0.208761,-0.37512,0 0.206836,-0.371408,0 0.200785,-0.366045,0 0.195285,-0.363226,0 0.187241,-0.361645,0 0.176446,-0.364257,0 0.17019,-0.371064,0 0.168196,-0.381308,0 0.172802,-0.390521,0 0.178509,-0.393478,0 0.181534,-0.393753,0 0.183734,-0.392309,0 0.184009,-0.389971,0 0.185659,-0.386465,0 0.188753,-0.384265,0 0.192329,-0.38454,0 0.195354,-0.386465,0 0.198723,-0.390521,0 0.201198,-0.39554,0 0.208211,-0.410529,0 0.211098,-0.416785,0 0.204842,-0.413966,0 0.198998,-0.41101,0 0.160427,-0.394028,0 0.148579,-0.388297,0 0.141295,-0.383033,0 0.138627,-0.379499,0 0.13668,-0.376542,0 0.135309,-0.374306,0 0.131704,-0.375316,0 0.12716,-0.376109,0 0.120309,-0.375893,0 0.111871,-0.374595,0 0.0973035,-0.369763,0 0.0858368,-0.364859,0 0.0773269,-0.359811,0 0.0727114,-0.356493,0 0.069128,-0.353319,0 0.0659285,-0.349398,0 0.0624135,-0.350705,0 0.0588083,-0.351787,0 0.0524543,-0.352057,0 0.0433513,-0.351336,0 0.0250016,-0.345891,0 0.00992366,-0.339285,0 -0.0060092,-0.329104,0 -0.0134704,-0.321176,0 -0.0173565,-0.307886,0 -0.0144031,-0.299492,0 -0.0081854,-0.294051,0 -0.000879598,-0.29172,0 0.0107786,-0.29374,0 0.0201829,-0.297626,0 0.0277995,-0.299492,0 0.0330069,-0.29887,0 0.0371261,-0.295761,0 0.0382142,-0.291875,0 0.0382919,-0.288455,0 0.0371252,-0.286742,0 0.0354528,-0.286485,0 0.0329656,-0.286399,0 0.0277767,-0.28507,0 0.0219446,-0.282583,0 0.0163699,-0.279495,0 0.0096801,-0.275464,0 0.00273306,-0.272848,0 -0.00700139,-0.27079,0 -0.013005,-0.271133,0 -0.0224393,-0.274306,0 -0.0310159,-0.28061,0 -0.0375,-0.289934,0 -0.0398178,-0.299076,0 -0.0393028,-0.310665,0 -0.0364666,-0.318382,0 -0.0354872,-0.32132,0 -0.0363733,-0.322626,0 -0.0384719,-0.322439,0 -0.0420628,-0.32104,0 -0.0468197,-0.319781,0 -0.0506438,-0.318335,0 -0.053815,-0.31605,0 -0.0580589,-0.312646,0 -0.0610435,-0.309381,0 -0.0675995,-0.304392,0 -0.0749858,-0.300632,0 -0.0806262,-0.299087,0 -0.0887511,-0.299893,0 -0.095063,-0.300833,0 -0.100972,-0.302042,0 -0.100972,-0.302042,0 -0.109164,-0.302176,0 -0.114737,-0.30137,0 -0.118095,-0.300565,0 -0.120311,-0.301236,0 -0.122057,-0.303653,0 -0.121721,-0.306205,0 -0.119303,-0.308757,0 -0.114872,-0.311174,0 -0.107553,-0.31668,0 -0.102651,-0.321515,0 -0.095936,-0.328901,0 -0.0900941,-0.333937,0 -0.0824392,-0.337093,0 -0.0747844,-0.337026,0 -0.0665252,-0.336019,0 -0.0599446,-0.336153,0 -0.0508797,-0.337832,0 -0.0461793,-0.339376,0 -0.0428891,-0.341189,0 -0.0409418,-0.342264,0 -0.0433591,-0.343741,0 -0.0477237,-0.345151,0 -0.0531627,-0.347837,0 -0.0599446,-0.352201,0 -0.0691315,-0.364616,0 -0.0705079,-0.376032,0 -0.0625735,-0.39271,0 -0.0526151,-0.399673,0 -0.0444379,-0.403154,0 -0.0363416,-0.405988,0 -0.0309981,-0.408659,0 -0.0278406,-0.411331,0 -0.0253307,-0.414651,0 -0.0240353,-0.416756,0 -0.0215255,-0.416108,0 -0.0200681,-0.413598,0 -0.0190966,-0.409793,0 -0.0195824,-0.402911,0 -0.0229828,-0.397163,0 -0.0323745,-0.388581,0 -0.0390134,-0.383642,0 -0.044276,-0.376355,0 -0.0432235,-0.365668,0 -0.0360987,-0.357896,0 -0.02695,-0.3549,0 -0.0139959,-0.354495,0 0.00389682,-0.357572,0 0.0205751,-0.362835,0 0.0315293,-0.36743,0 0.0316121,-0.367512,0 0.0414591,-0.372891,0 0.0478306,-0.378435,0 0.0517198,-0.382324,0 0.0534575,-0.384062,0 0.0585051,-0.383731,0 0.0636355,-0.383648,0 0.0715793,-0.385055,0 0.0792748,-0.38671,0 0.0924318,-0.391758,0 0.102941,-0.396391,0 0.112291,-0.402184,0 0.117091,-0.407314,0 0.120897,-0.411948,0 0.126027,-0.411203,0 0.134054,-0.41079,0 0.143558,-0.412995,0 0.159483,-0.419513,0 0.183658,-0.4309,0 0.199005,-0.437501,0 0.202883,-0.439233,0 0.19884,-0.439976,0 0.190672,-0.441791,0 0.177882,-0.444267,0 0.165588,-0.444927,0 0.15907,-0.443524,0 0.155522,-0.439563,0 0.155852,-0.435768,0 0.158327,-0.43288,0 0.160555,-0.43156,0 0.160885,-0.429332,0 0.159153,-0.426609,0 0.153377,-0.424629,0 0.145703,-0.425537,0 0.138855,-0.429415,0 0.135802,-0.434778,0 0.134729,-0.446824,0 0.139267,-0.455405,0 0.146941,-0.461511,0 0.154614,-0.464399,0 0.161215,-0.465389,0 0.164021,-0.465719,0 0.165258,-0.467039,0 0.163196,-0.469597,0 0.156682,-0.478922,0 0.152667,-0.486707,0 0.150045,-0.49318,0 0.148488,-0.505881,0 0.150291,-0.517189,0 0.157829,-0.526858,0 0.166351,-0.532184,0 0.176594,-0.534397,0 0.185853,-0.533496,0 0.192819,-0.53071,0 0.198473,-0.52694,0 0.202897,-0.522843,0 0.207076,-0.520303,0 0.207158,-0.520303,0 0.213304,-0.518418,0 0.216172,-0.518009,0 0.215516,-0.512928,0 0.213222,-0.509159,0 0.207978,-0.507438,0 0.200931,-0.508176,0 0.193474,-0.510306,0 0.184542,-0.510306,0 0.178479,-0.507274,0 0.174709,-0.502604,0 0.173398,-0.489247,0 0.179544,-0.479824,0 0.184051,-0.474334,0 0.191507,-0.468106,0 0.201668,-0.462616,0 0.20175,-0.462534,0 0.218302,-0.457617,0 0.233544,-0.457781,0 0.242803,-0.460567,0 0.253455,-0.466303,0 0.259437,-0.473268,0 0.261486,-0.476792,0 0.263452,-0.481135,0 0.267386,-0.481299,0 0.273039,-0.480315,0 0.279267,-0.481135,0 0.296529,-0.487792,0 0.30367,-0.49362,0 0.311633,-0.50306,0 0.314998,-0.513157,0 0.315573,-0.516441,0 0.315327,-0.522187,0 0.311551,-0.520955,0 0.307118,-0.518821,0 0.300715,-0.516358,0 0.293409,-0.514388,0 0.280932,-0.51365,0 0.273708,-0.514963,0 0.264268,-0.52112,0 0.257866,-0.530067,0 0.257866,-0.53844,0 0.260492,-0.547387,0 0.266649,-0.55379,0 0.270671,-0.559044,0 0.272395,-0.564626,0 0.272559,-0.568484,0 0.276417,-0.569797,0 0.276417,-0.569715,0 0.281014,-0.568484,0 0.284544,-0.563805,0 0.284216,-0.558551,0 0.282245,-0.552313,0 0.283148,-0.545007,0 0.287499,-0.539261,0 0.292999,-0.53647,0 0.301043,-0.536962,0 0.306625,-0.540656,0 0.313192,-0.549358,0 0.319595,-0.557895,0 0.326162,-0.567335,0 0.334781,-0.577924,0 0.337818,-0.580961,0 0.339296,-0.583095,0 0.335356,-0.583424,0 0.330184,-0.58367,0 0.299539,-0.585597,0 0.281113,-0.586062,0 0.233268,-0.586991,0 0.203075,-0.588075,0 0.185423,-0.58761,0 0.178146,-0.586372,0 0.17381,-0.584514,0 0.16932,-0.580797,0 0.167462,-0.580797,0 0.163746,-0.583739,0 0.158791,-0.586372,0 0.151359,-0.58761,0 0.143462,-0.589159,0 0.118688,-0.590243,0 0.0931394,-0.590862,0 0.0586104,-0.591017,0 0.0322879,-0.591636,0 0.0160299,-0.591791,0 0.00488149,-0.591017,0 -0.00208624,-0.588075,0 -0.00611204,-0.585133,0 -0.00766043,-0.582656,0 -0.00998301,-0.585597,0 -0.0129249,-0.588539,0 -0.0189636,-0.591017,0 -0.0270152,-0.59272,0 -0.0572087,-0.593804,0 -0.0743958,-0.593959,0 -0.145312,-0.595352,0 -0.165286,-0.594578,0 -0.183247,-0.589314,0 -0.196563,-0.582036,0 -0.220563,-0.55881,0 -0.230163,-0.53961,0 -0.231712,-0.510036,0 -0.22335,-0.489443,0 -0.210344,-0.475817,0 -0.196254,-0.468385,0 -0.178138,-0.465443,0 -0.160641,-0.469469,0 -0.152125,-0.477675,0 -0.152434,-0.485727,0 -0.156925,-0.490372,0 -0.16188,-0.490372,0 -0.165905,-0.488514,0 -0.168383,-0.489443,0 -0.168073,-0.494398,0 -0.164357,-0.503843,0 -0.15677,-0.508798,0 -0.146551,-0.509417,0 -0.137105,-0.504772,0 -0.132305,-0.496875,0 -0.131376,-0.490062,0 -0.131376,-0.483249,0 -0.132151,-0.476746,0 -0.128899,-0.478914,0 -0.125183,-0.48294,0 -0.117441,-0.489133,0 -0.106912,-0.495172,0 -0.0931313,-0.497185,0 -0.0843055,-0.495017,0 -0.0795055,-0.489598,0 -0.0750152,-0.479533,0 -0.0784216,-0.475817,0 -0.0874022,-0.476901,0 -0.0937506,-0.475972,0 -0.105209,-0.471017,0 -0.12348,-0.456152,0 -0.140976,-0.446862,0 -0.157389,-0.441907,0 -0.165441,-0.442062,0 -0.173492,-0.442372,0 -0.182628,-0.442991,0 -0.177828,-0.438501,0 -0.174267,-0.433856,0 -0.170396,-0.425959,0 -0.169002,-0.417288,0 -0.17148,-0.409082,0 -0.177209,-0.402424,0 -0.18526,-0.399017,0 -0.193467,-0.399482,0 -0.200744,-0.404282,0 -0.206318,-0.408927,0 -0.210963,-0.410475,0 -0.213905,-0.412024,0 -0.212512,-0.416669,0 -0.207402,-0.419146,0 -0.200279,-0.418682,0 -0.19517,-0.419765,0 -0.192692,-0.422862,0 -0.193157,-0.429056,0 -0.196563,-0.434011,0 -0.204615,-0.441133,0 -0.215454,-0.448256,0 -0.233347,-0.46342,0 -0.24948,-0.485876,0 -0.25632,-0.503558,0 -0.258127,-0.52808,0 -0.251545,-0.552215,0 -0.242252,-0.568735,0 -0.230636,-0.581899,0 -0.21502,-0.595321,0 -0.207147,-0.600484,0 -0.21231,-0.600613,0 -0.21915,-0.600871,0 -0.286004,-0.601516,0 -0.309235,-0.601516,0 -0.323174,-0.601645,0 -0.335564,-0.600613,0 -0.348987,-0.596999,0 -0.358279,-0.592998,0 -0.365636,-0.586029,0 -0.372089,-0.576994,0 -0.374154,-0.566799,0 -0.369895,-0.558151,0 -0.363442,-0.556474,0 -0.352471,-0.558797,0 -0.343953,-0.563056,0 -0.336984,-0.563959,0 -0.330014,-0.561894,0 -0.326659,-0.557635,0 -0.326401,-0.552215,0 -0.328595,-0.549375,0 -0.334661,-0.549117,0 -0.344469,-0.546794,0 -0.352859,-0.542277,0 -0.362538,-0.537243,0 -0.37196,-0.534791,0 -0.381252,-0.535307,0 -0.389899,-0.540728,0 -0.396998,-0.549246,0 -0.400741,-0.560862,0 -0.39803,-0.576091,0 -0.392352,-0.586287,0 -0.382672,-0.596483,0 -0.374412,-0.601774,0 -0.369249,-0.604098,0 -0.365765,-0.605517,0 -0.367572,-0.607324,0 -0.374154,-0.607195,0 -0.382672,-0.606679,0 -0.390674,-0.605001,0 -0.407323,-0.598161,0 -0.413518,-0.595192,0 -0.418551,-0.59416,0 -0.428618,-0.595709,0 -0.434039,-0.599193,0 -0.440105,-0.605646,0 -0.446429,-0.611067,0 -0.452624,-0.613003,0 -0.455592,-0.615455,0 -0.453785,-0.619198,0 -0.449397,-0.62023,0 -0.444364,-0.622554,0 -0.439588,-0.626167,0 -0.433781,-0.632491,0 -0.426166,-0.636879,0 -0.416486,-0.636363,0 -0.406032,-0.633524,0 -0.396094,-0.629523,0 -0.386802,-0.626167,0 -0.377509,-0.624748,0 -0.369766,-0.624748,0 -0.364087,-0.625006,0 -0.368991,-0.627329,0 -0.376735,-0.630943,0 -0.386157,-0.637654,0 -0.393904,-0.649741,0 -0.398662,-0.662573,0 -0.399383,-0.673531,0 -0.395346,-0.688527,0 -0.382946,-0.696024,0 -0.382658,-0.696168,0 -0.368816,-0.697754,0 -0.359444,-0.694438,0 -0.350793,-0.688815,0 -0.343295,-0.68521,0 -0.33724,-0.683624,0 -0.331761,-0.684634,0 -0.328589,-0.686652,0 -0.325272,-0.683769,0 -0.325705,-0.676415,0 -0.329021,-0.670792,0 -0.335942,-0.668341,0 -0.345314,-0.668485,0 -0.353388,-0.671657,0 -0.362616,-0.673964,0 -0.370258,-0.669783,0 -0.373141,-0.663439,0 -0.3717,-0.655076,0 -0.362183,-0.643829,0 -0.351514,-0.636764,0 -0.337961,-0.631718,0 -0.323686,-0.629844,0 -0.303212,-0.628834,0 -0.262985,-0.627969,0 -0.218432,-0.627825,0 -0.206753,-0.627681,0 -0.21353,-0.631862,0 -0.222757,-0.638495,0 -0.233715,-0.650029,0 -0.249143,-0.675262,0 -0.256124,-0.697857,0 -0.2559,-0.717956,0 -0.248084,-0.743637,0 -0.227539,-0.769094,0 -0.213024,-0.779367,0 -0.202082,-0.785173,0 -0.193372,-0.792989,0 -0.189314,-0.798887,0 -0.189826,-0.803561,0 -0.191578,-0.807284,0 -0.196835,-0.80838,0 -0.20107,-0.808161,0 -0.205086,-0.808307,0 -0.208956,-0.810424,0 -0.210051,-0.813272,0 -0.208445,-0.815535,0 -0.202677,-0.818602,0 -0.196835,-0.823421,0 -0.189533,-0.828314,0 -0.180187,-0.829774,0 -0.172739,-0.826488,0 -0.166752,-0.817945,0 -0.164488,-0.806043,0 -0.169381,-0.79677,0 -0.173689,-0.789541,0 -0.177267,-0.785744,0 -0.181648,-0.781363,0 -0.177705,-0.782166,0 -0.169308,-0.783481,0 -0.157844,-0.783846,0 -0.144628,-0.781947,0 -0.136523,-0.779538,0 -0.12044,-0.770748,0 -0.110544,-0.764015,0 -0.100161,-0.756309,0 -0.0922923,-0.751604,0 -0.0867764,-0.750063,0 -0.0802059,-0.750712,0 -0.0769612,-0.752821,0 -0.0741222,-0.753145,0 -0.0737977,-0.749171,0 -0.0763123,-0.741546,0 -0.0793136,-0.736841,0 -0.0849918,-0.733272,0 -0.0914811,-0.731081,0 -0.0986194,-0.731244,0 -0.106488,-0.734164,0 -0.112653,-0.737814,0 -0.118574,-0.742032,0 -0.123603,-0.746007,0 -0.127091,-0.749576,0 -0.129849,-0.752253,0 -0.128552,-0.748846,0 -0.126929,-0.745034,0 -0.12701,-0.74041,0 -0.128633,-0.734732,0 -0.131796,-0.729054,0 -0.135852,-0.724187,0 -0.14226,-0.720212,0 -0.149399,-0.718914,0 -0.157916,-0.721023,0 -0.162783,-0.726215,0 -0.165297,-0.730838,0 -0.165703,-0.735137,0 -0.165541,-0.737165,0 -0.161972,-0.736841,0 -0.158402,-0.73676,0 -0.154266,-0.738058,0 -0.151508,-0.740978,0 -0.15167,-0.746088,0 -0.153698,-0.751523,0 -0.157997,-0.756228,0 -0.16546,-0.759797,0 -0.172273,-0.761257,0 -0.183386,-0.761663,0 -0.193932,-0.759959,0 -0.211243,-0.7498,0 -0.222556,-0.736244,0 -0.228895,-0.720445,0 -0.229968,-0.700648,0 -0.223434,-0.681631,0 -0.213291,-0.664564,0 -0.200223,-0.651106,0 -0.183742,-0.639403,0 -0.174087,-0.634722,0 -0.163067,-0.632674,0 -0.137125,-0.631309,0 -0.127081,-0.631114,0 -0.0415277,-0.629105,0 -0.0262006,-0.629718,0 -0.0160235,-0.632538,0 -0.0116093,-0.636217,0 -0.00547842,-0.639037,0 -0.00155468,-0.636462,0 0.00408568,-0.633887,0 0.0136498,-0.631802,0 0.0233365,-0.630821,0 0.0615929,-0.629718,0 0.0949447,-0.62935,0 0.13455,-0.62886,0 0.149141,-0.629227,0 0.160054,-0.632293,0 0.167411,-0.637198,0 0.17109,-0.635358,0 0.175749,-0.632293,0 0.184087,-0.629963,0 0.192302,-0.629227,0 0.202112,-0.628737,0 0.259791,-0.6273,0 0.302815,-0.626488,0 0.330212,-0.626082,0 0.339953,-0.625676,0 0.336097,-0.63075,0 0.329197,-0.6411,0 0.321688,-0.655103,0 0.313774,-0.66525,0 0.306977,-0.670707,0 0.298157,-0.674627,0 0.290684,-0.672544,0 0.286152,-0.669911,0 0.284253,-0.664459,0 0.284682,-0.658028,0 0.285784,-0.654475,0 0.284069,-0.647982,0 0.281252,-0.645103,0 0.27874,-0.644062,0 0.275923,-0.645532,0 0.274453,-0.64884,0 0.271757,-0.653127,0 0.267409,-0.659008,0 0.263305,-0.666848,0 0.261283,-0.675301,0 0.263182,-0.684672,0 0.269185,-0.692696,0 0.278924,-0.69827,0 0.289582,-0.699128,0 0.29828,-0.697474,0 0.306181,-0.694901,0 0.312858,-0.690798,0 0.317268,-0.688225,0 0.319044,-0.689021,0 0.31984,-0.69239,0 0.317084,-0.704824,0 0.312674,-0.710521,0 0.307712,-0.716033,0 0.299137,-0.723384,0 0.288908,-0.728713,0 0.280088,-0.730428,0 0.274453,-0.73055,0 0.269675,-0.729754,0 0.267347,-0.730489,0 0.266183,-0.733245,0 0.264775,-0.737349,0 0.262325,-0.741331,0 0.257302,-0.746414,0 0.249523,-0.751805,0 0.236721,-0.755847,0 0.227411,-0.755786,0 0.206825,-0.752232,0 0.206825,-0.752075,0 0.193786,-0.744849,0 0.18546,-0.738566,0 0.180591,-0.731182,0 0.177449,-0.71673,0 0.18169,-0.709347,0 0.187031,-0.704006,0 0.195514,-0.70322,0 0.201012,-0.70432,0 0.210909,-0.706676,0 0.21735,-0.704791,0 0.220963,-0.701178,0 0.221905,-0.69678,0 0.219549,-0.694423,0 0.214522,-0.694109,0 0.210438,-0.693166,0 0.203997,-0.690496,0 0.195986,-0.685469,0 0.186874,-0.682484,0 0.177449,-0.681856,0 0.162997,-0.688297,0 0.155456,-0.69568,0 0.152,-0.708875,0 0.152314,-0.7216,0 0.156713,-0.729611,0 0.162839,-0.738723,0 0.168023,-0.745006,0 0.171479,-0.748619,0 0.171479,-0.748619,0 0.173679,-0.750976,0 0.168495,-0.751761,0 0.16064,-0.752075,0 0.151686,-0.755846,0 0.143989,-0.761815,0 0.140218,-0.771869,0 0.142104,-0.781137,0 0.148387,-0.789149,0 0.158598,-0.791819,0 0.165981,-0.789306,0 0.168078,-0.786069,0 0.168709,-0.783881,0 0.16678,-0.781878,0 0.164369,-0.780728,0 0.163034,-0.778836,0 0.162811,-0.776351,0 0.165037,-0.773161,0 0.169005,-0.771455,0 0.173976,-0.770305,0 0.180022,-0.770082,0 0.188664,-0.770565,0 0.196751,-0.771492,0 0.20276,-0.773087,0 0.206135,-0.7742,0 0.20914,-0.775312,0 0.207359,-0.776351,0 0.203909,-0.777983,0 0.186624,-0.78644,0 0.166409,-0.795565,0 0.154243,-0.801055,0 0.143709,-0.804226,0 0.135001,-0.805853,0 0.128247,-0.804307,0 0.126863,-0.807725,0 0.124503,-0.811143,0 0.119295,-0.815863,0 0.110424,-0.821153,0 0.0984609,-0.826687,0 0.0878812,-0.830837,0 0.0785223,-0.833849,0 0.0692447,-0.835883,0 0.0644432,-0.835802,0 0.0624086,-0.835476,0 0.0610251,-0.837674,0 0.0591533,-0.840522,0 0.056305,-0.843777,0 0.0510151,-0.84687,0 0.0425514,-0.851102,0 0.016265,-0.86103,0 -0.00147631,-0.865995,0 -0.0144161,-0.867541,0 -0.0264606,-0.865425,0 -0.0341105,-0.858752,0 -0.0357382,-0.847765,0 -0.035494,-0.847684,0 -0.0315063,-0.839383,0 -0.0195431,-0.832058,0 -0.0144161,-0.827013,0 -0.0109166,-0.818142,0 -0.0121374,-0.81212,0 -0.0140091,-0.808783,0 -0.016532,-0.808213,0 -0.0190548,-0.810411,0 -0.0235309,-0.814073,0 -0.0292276,-0.817084,0 -0.0380169,-0.82156,0 -0.0470503,-0.826931,0 -0.0560837,-0.833605,0 -0.0625129,-0.843452,0 -0.0642219,-0.854927,0 -0.0605597,-0.866157,0 -0.0539677,-0.872912,0 -0.046562,-0.878039,0 -0.0400514,-0.880887,0 -0.0349243,-0.882108,0 -0.0334595,-0.883166,0 -0.0360637,-0.884794,0 -0.0411094,-0.886015,0 -0.0477827,-0.887561,0 -0.0540491,-0.888944,0 -0.0618618,-0.889433,0 -0.068291,-0.889351,0 -0.0754526,-0.890816,0 -0.0843233,-0.895943,0 -0.0902642,-0.904,0 -0.0963678,-0.912871,0 -0.102471,-0.917509,0 -0.10947,-0.921741,0 -0.11297,-0.925485,0 -0.112644,-0.929391,0 -0.108168,-0.931019,0 -0.101902,-0.929228,0 -0.0949029,-0.928252,0 -0.0852185,-0.928089,0 -0.0772742,-0.928858,0 -0.0669814,-0.929226,0 -0.0597518,-0.926652,0 -0.0530125,-0.921751,0 -0.0479886,-0.915869,0 -0.0418619,-0.910846,0 -0.0356126,-0.906802,0 -0.0298535,-0.903371,0 -0.0256873,-0.901288,0 -0.0256873,-0.903616,0 -0.0275254,-0.907905,0 -0.0286282,-0.91734,0 -0.0275254,-0.927633,0 -0.0225015,-0.939151,0 -0.0151494,-0.948096,0 0.00249552,-0.9541,0 0.0156067,-0.950302,0 0.0262671,-0.946013,0 0.0343544,-0.940499,0 0.0417065,-0.937068,0 0.0495486,-0.93572,0 0.0545725,-0.933147,0 0.0535923,-0.926775,0 0.0467304,-0.922119,0 0.0390107,-0.921996,0 0.0289629,-0.924324,0 0.0187926,-0.928368,0 0.0108278,-0.929593,0 0.00286312,-0.926897,0 -0.00203825,-0.922486,0 -0.00424386,-0.915624,0 -0.00412133,-0.915379,0 -0.0054692,-0.907415,0 -0.000690371,-0.899205,0 0.00972503,-0.888667,0 0.0250418,-0.880334,0 0.0419515,-0.874085,0 0.0535923,-0.869429,0 0.0637626,-0.868449,0 0.0725851,-0.869429,0 0.0767512,-0.869797,0 0.079692,-0.866733,0 0.0842258,-0.861587,0 0.0890046,-0.857788,0 0.0959891,-0.854602,0 0.105302,-0.850804,0 0.117065,-0.845902,0 0.127603,-0.842349,0 0.135077,-0.841736,0 0.137896,-0.841736,0 0.14341,-0.842349,0 0.147208,-0.83806,0 0.151252,-0.833404,0 0.157869,-0.827032,0 0.168284,-0.821028,0 0.178577,-0.816127,0 0.191198,-0.810122,0 0.203452,-0.804363,0 0.211294,-0.800075,0 0.218278,-0.796276,0 0.218033,-0.79983,0 0.214847,-0.807304,0 0.210068,-0.819558,0 0.202839,-0.82789,0 0.19757,-0.830218,0 0.193771,-0.828503,0 0.193526,-0.824336,0 0.193526,-0.82066,0 0.187522,-0.820538,0 0.182743,-0.823969,0 0.177842,-0.830463,0 0.176126,-0.836712,0 0.179067,-0.84578,0 0.185439,-0.852152,0 0.195364,-0.85448,0 0.203697,-0.854112,0 0.211049,-0.849456,0 0.216563,-0.843697,0 0.218033,-0.83904,0 0.220116,-0.837815,0 0.222934,-0.841246,0 0.226488,-0.846025,0 0.235923,-0.849946,0 0.245236,-0.850681,0 0.255406,-0.847986,0 0.26043,-0.839898,0 0.262268,-0.831443,0 0.264596,-0.817229,0 0.265331,-0.808162,0 0.268272,-0.802035,0 0.271581,-0.798604,0 0.268027,-0.794561,0 0.262023,-0.79358,0 0.257244,-0.796521,0 0.252588,-0.803261,0 0.249524,-0.810613,0 0.245848,-0.819435,0 0.240947,-0.822989,0 0.236903,-0.82115,0 0.23433,-0.815024,0 0.236291,-0.798849,0 0.241805,-0.789904,0 0.253568,-0.779611,0 0.267038,-0.771724,0 0.277204,-0.768363,0 0.284094,-0.767775,0 0.289051,-0.767943,0 0.290311,-0.767859,0 0.291319,-0.764667,0 0.292915,-0.761726,0 0.297032,-0.757693,0 0.301317,-0.753996,0 0.314844,-0.745091,0 0.323666,-0.737529,0 0.331143,-0.729547,0 0.337025,-0.719801,0 0.339713,-0.713584,0 0.339881,-0.711736,0 0.341057,-0.708375,0 0.342318,-0.710728,0 0.34467,-0.71392,0 0.350803,-0.716777,0 0.359037,-0.717953,0 0.368783,-0.717281,0 0.375841,-0.713416,0 0.380041,-0.709635,0 0.384223,-0.700208,0 0.385465,-0.688565,0 0.387483,-0.679872,0 0.392451,-0.672731,0 0.397729,-0.670558,0 0.40192,-0.670248,0 0.400834,-0.665125,0 0.396953,-0.661089,0 0.390743,-0.659226,0 0.383913,-0.659692,0 0.377238,-0.662175,0 0.372115,-0.668385,0 0.368079,-0.67506,0 0.364974,-0.681735,0 0.359696,-0.685305,0 0.353487,-0.68515,0 0.350072,-0.680959,0 0.349451,-0.672887,0 0.351158,-0.66171,0 0.35535,-0.654103,0 0.363422,-0.643858,0 0.372736,-0.637027,0 0.38531,-0.631749,0 0.399437,-0.629421,0 0.414805,-0.628334,0 0.432502,-0.6288,0 0.443213,-0.6288,0 0.456097,-0.62911,0 0.466346,-0.629234,0 0.466346,-0.629234,0 0.466346,-0.629234,0 0.466346,-0.629234,0 0.463678,-0.577856,0 " · `close` = "on"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/resample1` — `resample`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2000

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=1024)]: `group` = 1980 · `grouptype` = "points" · `negate` = "off"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 1980-1991 · `grouptype` = "points" · `negate` = "off"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1979-1980 · `grouptype` = "points" · `t` = -0.0004843771457672119 0 0 · `s` = 0 1 1 · `p` = 0.4590314030647278 -0.6035747528076172 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/fuse1` — `fuse`
- inputs: 0 ← `polyextrude1`

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/polybevel1` — `polybevel::2.0` [display, render]
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = "extrudeBackSeam extrudeFrontSeam" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

### Network `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet2` (8 nodes, context Sop)


#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet2/divide1` — `divide`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `noslivers` = "on" · `avoidsmallangles` = "on" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet2/uvunwrap1` — `uvunwrap`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet2/group1` — `groupcreate`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p7930-7931-7932-7933-7934-7935-5949-5950-5951-5952-5953-5954-5955-5956-5957-5958-5959-5960-5961-5962-5963-5964-5965-5966-5967-5968-5969-5970-5971-5972-5973-5974-5975-5976-5977-5978-5979-5980-5981-5982-5983-5984-5985-5986-5987-5988-5989-5990-5991-5992-5993-5994-5995-5996-5997-5998-5999-6000-6001-6002-6003-6004-6005-6006-6007-6008-6009-6010-6011-6012-6013-6014-6015-6016-6017-6018-6019-6020-6021-6022-6023-6024-6025-6026-6027-6028-6029-6030-6031-6032-6033-6034-6035-6036-6037-6038-6039-6040-6041-6042-6043-6044-6045-6046-6047-6048-6049-6050-6051-6052-6053-6054-6055-6056-6057-6058-6059-6060-6061-6062-6063-6064-6065-6066-6067-6068-6069-6070-6071-6072-6073-6074-6075-6076-6077-6078-6079-6080-6081-6082-6083-6084-6085-6086-6087-6088-6089-6090-6091-6092-6093-6094-6095-6096-6097-6098-6099-6100-6101-6102-6103-6104-6105-6106-6107-6108-6109-6110-6111-6112-6113-6114-6115-6116-6117-6118-6119-6120-6121-6122-6123-6124-6125-6126-6127-6128-6129-6130-6131-6132-6133-6134-6135-6136-6137-6138-6139-6140-6141-6142-6143-6144-6145-6146-6147-6148-6149-6150-6151-6152-6153-6154-6155-6156-6157-6158-6159-6160-6161-6162-6163-6164-6165-6166-6167-6168-6169-6170-6171-6172-6173-6174-6175-6176-6177-6178-6179-6180-6181-6182-6183-6184-6185-6186-6187-6188-6189-6190-6191-6192-6193-6194-6195-6196-6197-6198-6199-6200-6201-6202-6203-6204-6205-6206-6207-6208-6209-6210-6211-6212-6213-6214-6215-6216-6217-6218-6219-6220-6221-6222-6223-6224-6225-6226-6227-6228-6229-6230-6231-6232-6233-6234-6235-6236-6237-6238-6239-6240-6241-6242-6243-6244-6245-6246-6247-6248-6249-6250-6251-6252-6253-6254-6255-6256-6257-6258-6259-6260-6261-6262-6263-6264-6265-6266-6267-6268-6269-6270-6271-6272-6273-6274-6275-6276-6277-6278-6279-6280-6281-6282-6283-6284-6285-6286-6287-6288-6289-6290-6291-6292-6293-6294-6295-6296-6297-6298-6299-6300-6301-6302-6303-6304-6305-6306-6307-6308-6309-6310-6311-6312-6313-6314-6315-6316-6317-6318-6319-6320-6321-6322-6323-6324-6325-6326-6327-6328-6329-6330-6331-6332-6333-6334-6335-6336-6337-6338-6339-6340-6341-6342-6343-6344-6345-6346-6347-6348-6349-6350-6351-6352-6353-6354-6355-6356-6357-6358-6359-6360-6361-6362-6363-6364-6365-6366-6367-6368-6369-6370-6371-6372-6373-6374-6375-6376-6377-6378-6379-6380-6381-6382-6383-6384-6385-6386-6387-6388-6389-6390-6391-6392-6393-6394-6395-6396-6397-6398-6399-6400-6401-6402-6403-6404-6405-6406-6407-6408-6409-6410-6411-6412-6413-6414-6415-6416-6417-6418-6419-6420-6421-6422-6423-6424-6425-6426-6427-6428-6429-6430-6431-6432-6433-6434-6435-6436-6437-6438-6439-6440-6441-6442-6443-6444-6445-6446-6447-6448-6449-6450-6451-6452-6453-6454-6455-6456-6457-6458-6459-6460-6461-6462-6463-6464-6465-6466-6467-6468-6469-6470-6471-6472-6473-6474-6475-6476-6477-6478-6479-6480-6481-6482-6483-6484-6485-6486-6487-6488-6489-6490-6491-6492-6493-6494-6495-6496-6497-6498-6499-6500-6501-6502-6503-6504-6505-6506-6507-6508-6509-6510-6511-6512-6513-6514-6515-6516-6517-6518-6519-6520-6521-6522-6523-6524-6525-6526-6527-6528-6529-6530-6531-6532-6533-6534-6535-6536-6537-6538-6539-6540-6541-6542-6543-6544-6545-6546-6547-6548-6549-6550-6551-6552-6553-6554-6555-6556-6557-6558-6559-6560-6561-6562-6563-6564-6565-6566-6567-6568-6569-6570-6571-6572-6573-6574-6575-6576-6577-6578-6579-6580-6581-6582-6583-6584-6585-6586-6587-6588-6589-6590-6591-6592-6593-6594-6595-6596-6597-6598-6599-6600-6601-6602-6603-6604-6605-6606-6607-6608-6609-6610-6611-6612-6613-6614-6615-6616-6617-6618-6619-6620-6621-6622-6623-6624-6625-6626-6627-6628-6629-6630-6631-6632-6633-6634-6635-6636-6637-6638-6639-6640-6641-6642-6643-6644-6645-6646-6647-6648-6649-6650-6651-6652-6653-6654-6655-6656-6657-6658-6659-6660-6661-6662-6663-6664-6665-6666-6667-6668-6669-6670-6671-6672-6673-6674-6675-6676-6677-6678-6679-6680-6681-6682-6683-6684-6685-6686-6687-6688-6689-6690-6691-6692-6693-6694-6695-6696-6697-6698-6699-6700-6701-6702-6703-6704-6705-6706-6707-6708-6709-6710-6711-6712-6713-6714-6715-6716-6717-6718-6719-6720-6721-6722-6723-6724-6725-6726-6727-6728-6729-6730-6731-6732-6733-6734-6735-6736-6737-6738-6739-6740-6741-6742-6743-6744-6745-6746-6747-6748-6749-6750-6751-6752-6753-6754-6755-6756-6757-6758-6759-6760-6761-6762-6763-6764-6765-6766-6767-6768-6769-6770-6771-6772-6773-6774-6775-6776-6777-6778-6779-6780-6781-6782-6783-6784-6785-6786-6787-6788-6789-6790-6791-6792-6793-6794-6795-6796-6797-6798-6799-6800-6801-6802-6803-6804-6805-6806-6807-6808-6809-6810-6811-6812-6813-6814-6815-6816-6817-6818-6819-6820-6821-6822-6823-6824-6825-6826-6827-6828-6829-6830-6831-6832-6833-6834-6835-6836-6837-6838-6839-6840-6841-6842-6843-6844-6845-6846-6847-6848-6849-6850-6851-6852-6853-6854-6855-6856-6857-6858-6859-6860-6861-6862-6863-6864-6865-6866-6867-6868-6869-6870-6871-6872-6873-6874-6875-6876-6877-6878-6879-6880-6881-6882-6883-6884-6885-6886-6887-6888-6889-6890-6891-6892-6893-6894-6895-6896-6897-6898-6899-6900-6901-6902-6903-6904-6905-6906-6907-6908-6909-6910-6911-6912-6913-6914-6915-6916-6917-6918-6919-6920-6921-6922-6923-6924-6925-6926-6927-6928-6929-6930-6931-6932-6933-6934-6935-6936-6937-6938-6939-6940-6941-6942-6943-6944-6945-6946-6947-6948-6949-6950-6951-6952-6953-6954-6955-6956-6957-6958-6959-6960-6961-6962-6963-6964-6965-6966-6967-6968-6969-6970-6971-6972-6973-6974-6975-6976-6977-6978-6979-6980-6981-6982-6983-6984-6985-6986-6987-6988-6989-6990-6991-6992-6993-6994-6995-6996-6997-6998-6999-7000-7001-7002-7003-7004-7005-7006-7007-7008-7009-7010-7011-7012-7013-7014-7015-7016-7017-7018-7019-7020-7021-7022-7023-7024-7025-7026-7027-7028-7029-7030-7031-7032-7033-7034-7035-7036-7037-7038-7039-7040-7041-7042-7043-7044-7045-7046-7047-7048-7049-7050-7051-7052-7053-7054-7055-7056-7057-7058-7059-7060-7061-7062-7063-7064-7065-7066-7067-7068-7069-7070-7071-7072-7073-7074-7075-7076-7077-7078-7079-7080-7081-7082-7083-7084-7085-7086-7087-7088-7089-7090-7091-7092-7093-7094-7095-7096-7097-7098-7099-7100-7101-7102-7103-7104-7105-7106-7107-7108-7109-7110-7111-7112-7113-7114-7115-7116-7117-7118-7119-7120-7121-7122-7123-7124-7125-7126-7127-7128-7129-7130-7131-7132-7133-7134-7135-7136-7137-7138-7139-7140-7141-7142-7143-7144-7145-7146-7147-7148-7149-7150-7151-7152-7153-7154-7155-7156-7157-7158-7159-7160-7161-7162-7163-7164-7165-7166-7167-7168-7169-7170-7171-7172-7173-7174-7175-7176-7177-7178-7179-7180-7181-7182-7183-7184-7185-7186-7187-7188-7189-7190-7191-7192-7193-7194-7195-7196-7197-7198-7199-7200-7201-7202-7203-7204-7205-7206-7207-7208-7209-7210-7211-7212-7213-7214-7215-7216-7217-7218-7219-7220-7221-7222-7223-7224-7225-7226-7227-7228-7229-7230-7231-7232-7233-7234-7235-7236-7237-7238-7239-7240-7241-7242-7243-7244-7245-7246-7247-7248-7249-7250-7251-7252-7253-7254-7255-7256-7257-7258-7259-7260-7261-7262-7263-7264-7265-7266-7267-7268-7269-7270-7271-7272-7273-7274-7275-7276-7277-7278-7279-7280-7281-7282-7283-7284-7285-7286-7287-7288-7289-7290-7291-7292-7293-7294-7295-7296-7297-7298-7299-7300-7301-7302-7303-7304-7305-7306-7307-7308-7309-7310-7311-7312-7313-7314-7315-7316-7317-7318-7319-7320-7321-7322-7323-7324-7325-7326-7327-7328-7329-7330-7331-7332-7333-7334-7335-7336-7337-7338-7339-7340-7341-7342-7343-7344-7345-7346-7347-7348-7349-7350-7351-7352-7353-7354-7355-7356-7357-7358-7359-7360-7361-7362-7363-7364-7365-7366-7367-7368-7369-7370-7371-7372-7373-7374-7375-7376-7377-7378-7379-7380-7381-7382-7383-7384-7385-7386-7387-7388-7389-7390-7391-7392-7393-7394-7395-7396-7397-7398-7399-7400-7401-7402-7403-7404-7405-7406-7407-7408-7409-7410-7411-7412-7413-7414-7415-7416-7417-7418-7419-7420-7421-7422-7423-7424-7425-7426-7427-7428-7429-7430-7431-7432-7433-7434-7435-7436-7437-7438-7439-7440-7441-7442-7443-7444-7445-7446-7447-7448-7449-7450-7451-7452-7453-7454-7455-7456-7457-7458-7459-7460-7461-7462-7463-7464-7465-7466-7467-7468-7469-7470-7471-7472-7473-7474-7475-7476-7477-7478-7479-7480-7481-7482-7483-7484-7485-7486-7487-7488-7489-7490-7491-7492-7493-7494-7495-7496-7497-7498-7499-7500-7501-7502-7503-7504-7505-7506-7507-7508-7509-7510-7511-7512-7513-7514-7515-7516-7517-7518-7519-7520-7521-7522-7523-7524-7525-7526-7527-7528-7529-7530-7531-7532-7533-7534-7535-7536-7537-7538-7539-7540-7541-7542-7543-7544-7545-7546-7547-7548-7549-7550-7551-7552-7553-7554-7555-7556-7557-7558-7559-7560-7561-7562-7563-7564-7565-7566-7567-7568-7569-7570-7571-7572-7573-7574-7575-7576-7577-7578-7579-7580-7581-7582-7583-7584-7585-7586-7587-7588-7589-7590-7591-7592-7593-7594-7595-7596-7597-7598-7599-7600-7601-7602-7603-7604-7605-7606-7607-7608-7609-7610-7611-7612-7613-7614-7615-7616-7617-7618-7619-7620-7621-7622-7623-7624-7625-7626-7627-7628-7629-7630-7631-7632-7633-7634-7635-7636-7637-7638-7639-7640-7641-7642-7643-7644-7645-7646-7647-7648-7649-7650-7651-7652-7653-7654-7655-7656-7657-7658-7659-7660-7661-7662-7663-7664-7665-7666-7667-7668-7669-7670-7671-7672-7673-7674-7675-7676-7677-7678-7679-7680-7681-7682-7683-7684-7685-7686-7687-7688-7689-7690-7691-7692-7693-7694-7695-7696-7697-7698-7699-7700-7701-7702-7703-7704-7705-7706-7707-7708-7709-7710-7711-7712-7713-7714-7715-7716-7717-7718-7719-7720-7721-7722-7723-7724-7725-7726-7727-7728-7729-7730-7731-7732-7733-7734-7735-7736-7737-7738-7739-7740-7741-7742-7743-7744-7745-7746-7747-7748-7749-7750-7751-7752-7753-7754-7755-7756-7757-7758-7759-7760-7761-7762-7763-7764-7765-7766-7767-7768-7769-7770-7771-7772-7773-7774-7775-7776-7777-7778-7779-7780-7781-7782-7783-7784-7785-7786-7787-7788-7789-7790-7791-7792-7793-7794-7795-7796-7797-7798-7799-7800-7801-7802-7803-7804-7805-7806-7807-7808-7809-7810-7811-7812-7813-7814-7815-7816-7817-7818-7819-7820-7821-7822-7823-7824-7825-7826-7827-7828-7829-7830-7831-7832-7833-7834-7835-7836-7837-7838-7839-7840-7841-7842-7843-7844-7845-7846-7847-7848-7849-7850-7851-7852-7853-7854-7855-7856-7857-7858-7859-7860-7861-7862-7863-7864-7865-7866-7867-7868-7869-7870-7871-7872-7873-7874-7875-7876-7877-7878-7879-7880-7881-7882-7883-7884-7885-7886-7887-7888-7889-7890-7891-7892-7893-7894-7895-7896-7897-7898-7899-7900-7901-7902-7903-7904-7905-7906-7907-7908-7909-7910-7911-7912-7913-7914-7915-7916-7917-7918-7919-7920-7921-7922-7923-7924-7925-7926-7927-7928-7929-7930 p9917-9918-9919-9920-9921-9922-9923-9924-9925-9926-9927-9928-9929-9930-9931-9932-9933-9934-9935-9936-9937-9938-9939-9940-9941-9942-9943-9944-9945-9946-9947-9948-9949-9950-9951-9952-9953-9954-9955-9956-9957-9958-9959-9960-9961-9962-9963-9964-9965-9966-9967-9968-9969-9970-9971-9972-9973-9974-9975-9976-9977-9978-9979-9980-9981-9982-9983-9984-9985-9986-9987-9988-9989-9990-9991-9992-9993-9994-9995-9996-9997-9998-9999-10000-10001-10002-10003-10004-10005-10006-10007-10008-10009-10010-10011-10012-10013-10014-10015-10016-10017-10018-10019-10020-10021-10022-10023-10024-10025-10026-10027-10028-10029-10030-10031-10032-10033-10034-10035-10036-10037-10038-10039-10040-10041-10042-10043-10044-10045-10046-10047-10048-10049-10050-10051-10052-10053-10054-10055-10056-10057-10058-10059-10060-10061-10062-10063-10064-10065-10066-10067-10068-10069-10070-10071-10072-10073-10074-10075-10076-10077-10078-10079-10080-10081-10082-10083-10084-10085-10086-10087-10088-10089-10090-10091-10092-10093-10094-10095-10096-10097-10098-10099-10100-10101-10102-10103-10104-10105-10106-10107-10108-10109-10110-10111-10112-10113-10114-10115-10116-10117-10118-10119-10120-10121-10122-10123-10124-10125-10126-10127-10128-10129-10130-10131-10132-10133-10134-10135-10136-10137-10138-10139-10140-10141-10142-10143-10144-10145-10146-10147-10148-10149-10150-10151-10152-10153-10154-10155-10156-10157-10158-10159-10160-10161-10162-10163-10164-10165-10166-10167-10168-10169-10170-10171-10172-10173-10174-10175-10176-10177-10178-10179-10180-10181-10182-10183-10184-10185-10186-10187-10188-10189-10190-10191-10192-10193-10194-10195-10196-10197-10198-10199-10200-10201-10202-10203-10204-10205-10206-10207-10208-10209-10210-10211-10212-10213-10214-10215-10216-10217-10218-10219-10220-10221-10222-10223-10224-10225-10226-10227-10228-10229-10230-10231-10232-10233-10234-10235-10236-10237-10238-10239-10240-10241-10242-10243-10244-10245-10246-10247-10248-10249-10250-10251-10252-10253-10254-10255-10256-10257-10258-10259-10260-10261-10262-10263-10264-10265-10266-10267-10268-10269-10270-10271-10272-10273-10274-10275-10276-10277-10278-10279-10280-10281-10282-10283-10284-10285-10286-10287-10288-10289-10290-10291-10292-10293-10294-10295-10296-10297-10298-10299-10300-10301-10302-10303-10304-10305-10306-10307-10308-10309-10310-10311-10312-10313-10314-10315-10316-10317-10318-10319-10320-10321-10322-10323-10324-10325-10326-10327-10328-10329-10330-10331-10332-10333-10334-10335-10336-10337-10338-10339-10340-10341-10342-10343-10344-10345-10346-10347-10348-10349-10350-10351-10352-10353-10354-10355-10356-10357-10358-10359-10360-10361-10362-10363-10364-10365-10366-10367-10368-10369-10370-10371-10372-10373-10374-10375-10376-10377-10378-10379-10380-10381-10382-10383-10384-10385-10386-10387-10388-10389-10390-10391-10392-10393-10394-10395-10396-10397-10398-10399-10400-10401-10402-10403-10404-10405-10406-10407-10408-10409-10410-10411-10412-10413-10414-10415-10416-10417-10418-10419-10420-10421-10422-10423-10424-10425-10426-10427-10428-10429-10430-10431-10432-10433-10434-10435-10436-10437-10438-10439-10440-10441-10442-10443-10444-10445-10446-10447-10448-10449-10450-10451-10452-10453-10454-10455-10456-10457-10458-10459-10460-10461-10462-10463-10464-10465-10466-10467-10468-10469-10470-10471-10472-10473-10474-10475-10476-10477-10478-10479-10480-10481-10482-10483-10484-10485-10486-10487-10488-10489-10490-10491-10492-10493-10494-10495-10496-10497-10498-10499-10500-10501-10502-10503-10504-10505-10506-10507-10508-10509-10510-10511-10512-10513-10514-10515-10516-10517-10518-10519-10520-10521-10522-10523-10524-10525-10526-10527-10528-10529-10530-10531-10532-10533-10534-10535-10536-10537-10538-10539-10540-10541-10542-10543-10544-10545-10546-10547-10548-10549-10550-10551-10552-10553-10554-10555-10556-10557-10558-10559-10560-10561-10562-10563-10564-10565-10566-10567-10568-10569-10570-10571-10572-10573-10574-10575-10576-10577-10578-10579-10580-10581-10582-10583-10584-10585-10586-10587-10588-10589-10590-10591-10592-10593-10594-10595-10596-10597-10598-10599-10600-10601-10602-10603-10604-10605-10606-10607-10608-10609-10610-10611-10612-10613-10614-10615-10616-10617-10618-10619-10620-10621-10622-10623-10624-10625-10626-10627-10628-10629-10630-10631-10632-10633-10634-10635-10636-10637-10638-10639-10640-10641-10642-10643-10644-10645-10646-10647-10648-10649-10650-10651-10652-10653-10654-10655-10656-10657-10658-10659-10660-10661-10662-10663-10664-10665-10666-10667-10668-10669-10670-10671-10672-10673-10674-10675-10676-10677-10678-10679-10680-10681-10682-10683-10684-10685-10686-10687-10688-10689-10690-10691-10692-10693-10694-10695-10696-10697-10698-10699-10700-10701-10702-10703-10704-10705-10706-10707-10708-10709-10710-10711-10712-10713-10714-10715-10716-10717-10718-10719-10720-10721-10722-10723-10724-10725-10726-10727-10728-10729-10730-10731-10732-10733-10734-10735-10736-10737-10738-10739-10740-10741-10742-10743-10744-10745-10746-10747-10748-10749-10750-10751-10752-10753-10754-10755-10756-10757-10758-10759-10760-10761-10762-10763-10764-10765-10766-10767-10768-10769-10770-10771-10772-10773-10774-10775-10776-10777-10778-10779-10780-10781-10782-10783-10784-10785-10786-10787-10788-10789-10790-10791-10792-10793-10794-10795-10796-10797-10798-10799-10800-10801-10802-10803-10804-10805-10806-10807-10808-10809-10810-10811-10812-10813-10814-10815-10816-10817-10818-10819-10820-10821-10822-10823-10824-10825-10826-10827-10828-10829-10830-10831-10832-10833-10834-10835-10836-10837-10838-10839-10840-10841-10842-10843-10844-10845-10846-10847-10848-10849-10850-10851-10852-10853-10854-10855-10856-10857-10858-10859-10860-10861-10862-10863-10864-10865-10866-10867-10868-10869-10870-10871-10872-10873-10874-10875-10876-10877-10878-10879-10880-10881-10882-10883-10884-10885-10886-10887-10888-10889-10890-10891-10892-10893-10894-10895-10896-10897-10898-10899-10900-10901-10902-10903-10904-10905-10906-10907-10908-10909-10910-10911-10912-10913-10914-10915-10916-10917-10918-10919-10920-10921-10922-10923-10924-10925-10926-10927-10928-10929-10930-10931-10932-10933-10934-10935-10936-10937-10938-10939-10940-10941-10942-10943-10944-10945-10946-10947-10948-10949-10950-10951-10952-10953-10954-10955-10956-10957-10958-10959-10960-10961-10962-10963-10964-10965-10966-10967-10968-10969-10970-10971-10972-10973-10974-10975-10976-10977-10978-10979-10980-10981-10982-10983-10984-10985-10986-10987-10988-10989-10990-10991-10992-10993-10994-10995-10996-10997-10998-10999-11000-11001-11002-11003-11004-11005-11006-11007-11008-11009-11010-11011-11012-11013-11014-11015-11016-11017-11018-11019-11020-11021-11022-11023-11024-11025-11026-11027-11028-11029-11030-11031-11032-11033-11034-11035-11036-11037-11038-11039-11040-11041-11042-11043-11044-11045-11046-11047-11048-11049-11050-11051-11052-11053-11054-11055-11056-11057-11058-11059-11060-11061-11062-11063-11064-11065-11066-11067-11068-11069-11070-11071-11072-11073-11074-11075-11076-11077-11078-11079-11080-11081-11082-11083-11084-11085-11086-11087-11088-11089-11090-11091-11092-11093-11094-11095-11096-11097-11098-11099-11100-11101-11102-11103-11104-11105-11106-11107-11108-11109-11110-11111-11112-11113-11114-11115-11116-11117-11118-11119-11120-11121-11122-11123-11124-11125-11126-11127-11128-11129-11130-11131-11132-11133-11134-11135-11136-11137-11138-11139-11140-11141-11142-11143-11144-11145-11146-11147-11148-11149-11150-11151-11152-11153-11154-11155-11156-11157-11158-11159-11160-11161-11162-11163-11164-11165-11166-11167-11168-11169-11170-11171-11172-11173-11174-11175-11176-11177-11178-11179-11180-11181-11182-11183-11184-11185-11186-11187-11188-11189-11190-11191-11192-11193-11194-11195-11196-11197-11198-11199-11200-11201-11202-11203-11204-11205-11206-11207-11208-11209-11210-11211-11212-11213-11214-11215-11216-11217-11218-11219-11220-11221-11222-11223-11224-11225-11226-11227-11228-11229-11230-11231-11232-11233-11234-11235-11236-11237-11238-11239-11240-11241-11242-11243-11244-11245-11246-11247-11248-11249-11250-11251-11252-11253-11254-11255-11256-11257-11258-11259-11260-11261-11262-11263-11264-11265-11266-11267-11268-11269-11270-11271-11272-11273-11274-11275-11276-11277-11278-11279-11280-11281-11282-11283-11284-11285-11286-11287-11288-11289-11290-11291-11292-11293-11294-11295-11296-11297-11298-11299-11300-11301-11302-11303-11304-11305-11306-11307-11308-11309-11310-11311-11312-11313-11314-11315-11316-11317-11318-11319-11320-11321-11322-11323-11324-11325-11326-11327-11328-11329-11330-11331-11332-11333-11334-11335-11336-11337-11338-11339-11340-11341-11342-11343-11344-11345-11346-11347-11348-11349-11350-11351-11352-11353-11354-11355-11356-11357-11358-11359-11360-11361-11362-11363-11364-11365-11366-11367-11368-11369-11370-11371-11372-11373-11374-11375-11376-11377-11378-11379-11380-11381-11382-11383-11384-11385-11386-11387-11388-11389-11390-11391-11392-11393-11394-11395-11396-11397-11398-11399-11400-11401-11402-11403-11404-11405-11406-11407-11408-11409-11410-11411-11412-11413-11414-11415-11416-11417-11418-11419-11420-11421-11422-11423-11424-11425-11426-11427-11428-11429-11430-11431-11432-11433-11434-11435-11436-11437-11438-11439-11440-11441-11442-11443-11444-11445-11446-11447-11448-11449-11450-11451-11452-11453-11454-11455-11456-11457-11458-11459-11460-11461-11462-11463-11464-11465-11466-11467-11468-11469-11470-11471-11472-11473-11474-11475-11476-11477-11478-11479-11480-11481-11482-11483-11484-11485-11486-11487-11488-11489-11490-11491-11492-11493-11494-11495-11496-11497-11498-11499-11500-11501-11502-11503-11504-11505-11506-11507-11508-11509-11510-11511-11512-11513-11514-11515-11516-11517-11518-11519-11520-11521-11522-11523-11524-11525-11526-11527-11528-11529-11530-11531-11532-11533-11534-11535-11536-11537-11538-11539-11540-11541-11542-11543-11544-11545-11546-11547-11548-11549-11550-11551-11552-11553-11554-11555-11556-11557-11558-11559-11560-11561-11562-11563-11564-11565-11566-11567-11568-11569-11570-11571-11572-11573-11574-11575-11576-11577-11578-11579-11580-11581-11582-11583-11584-11585-11586-11587-11588-11589-11590-11591-11592-11593-11594-11595-11596-11597-11598-11599-11600-11601-11602-11603-11604-11605-11606-11607-11608-11609-11610-11611-11612-11613-11614-11615-11616-11617-11618-11619-11620-11621-11622-11623-11624-11625-11626-11627-11628-11629-11630-11631-11632-11633-11634-11635-11636-11637-11638-11639-11640-11641-11642-11643-11644-11645-11646-11647-11648-11649-11650-11651-11652-11653-11654-11655-11656-11657-11658-11659-11660-11661-11662-11663-11664-11665-11666-11667-11668-11669-11670-11671-11672-11673-11674-11675-11676-11677-11678-11679-11680-11681-11682-11683-11684-11685-11686-11687-11688-11689-11690-11691-11692-11693-11694-11695-11696-11697-11698-11699-11700-11701-11702-11703-11704-11705-11706-11707-11708-11709-11710-11711-11712-11713-11714-11715-11716-11717-11718-11719-11720-11721-11722-11723-11724-11725-11726-11727-11728-11729-11730-11731-11732-11733-11734-11735-11736-11737-11738-11739-11740-11741-11742-11743-11744-11745-11746-11747-11748-11749-11750-11751-11752-11753-11754-11755-11756-11757-11758-11759-11760-11761-11762-11763-11764-11765-11766-11767-11768-11769-11770-11771-11772-11773-11774-11775-11776-11777-11778-11779-11780-11781-11782-11783-11784-11785-11786-11787-11788-11789-11790-11791-11792-11793-11794-11795-11796-11797-11798-11799-11800-11801-11802-11803-11804-11805-11806-11807-11808-11809-11810-11811-11812-11813-11814-11815-11816-11817-11818-11819-11820-11821-11822-11823-11824-11825-11826-11827-11828-11829-11830-11831-11832-11833-11834-11835-11836-11837-11838-11839-11840-11841-11842-11843-11844-11845-11846-11847-11848-11849-11850-11851-11852-11853-11854-11855-11856-11857-11858-11859-11860-11861-11862-11863-11864-11865-11866-11867-11868-11869-11870-11871-11872-11873-11874-11875-11876-11877-11878-11879-11880-11881-11882-11883-11884-11885-11886-11887-11888-11889-11890-11891-11892-11893-11894-11895-11896-11897-9911-9912-9913-9914-9915-9916-9917 p5938-5939-5940-5941-5942-5943-5944-5945-5946-5947-5948-3974-3975-3976-3977-3978-3979-3980-3981 p9907-9908-9909-9910-7936-7937-7938-7939-7940-7941-7942-7943-7944-7945-7946-7947-7948-7949-7950-7951-7952-7953-7954-7955-7956-7957-7958-7959 p9905-9906-9907 p9908-9903-17850-3965-17869-9921-7927-15863-1978-11908-3983-3981-11905-1981-15866-7930-9918-17866-3968-17853-9905 p3983-3984-3985-3986-3987-3988-3989-3990-3991-3992-3993-3994-3995-3996-3997-3998-3999-4000-4001 p4008-4009-4010-4011-4012-4013-4014 p4007-4008-4559-12485-12486-12487-12488-4562-4007 p4001-4002 p4562-4563-4001 p4002-4562 p4558-4559-4560 p9384-9820-17767-3882-17952-10004-7844-15780-1895-11991-4066-4500-12426-1460-15345-7409-10439-18387-3447-17332-9386-9816-17763-3878-17956-10008-7840-15776-1891-11995-4070-4495-12421-1465-15350-7414-10434-18382-3452-17337-9391-9811-17758-3873-17961-10013-7835-15771-1886-12000-4075-4490-12416-1470-15355-7419-10429-18377-3457-17342-9396-9806-17753-3868-17966-10018-7830-15766-1881-12005-4080 p4605-12531-1355-15240-7304-10544-18492-3342-17227-9281-8548-16488-2603-19231-11283-6565-14501-616-13270-5338-4609-12535-1351-15236-7300-10548-18496-3338-17223-9277-8552-16492-2607-19227-11279-6569-14505-620-13266-5334-4613-12539-1347-15232-7296-10552-18500-3334-17219-9273-8556-16496-2611-19223-11275-6573-14509-624-13262-5330-4617-12543-1343-15228-7292-10556-18504-3330-17215-9269-8560-16500-2615-19219-11271-6577-14513-628-13258-5326-4621-12547-1339-15224-7288-10560-18508-3326-17211-9265-8564-16504-2619-19215-11267-6581-14517-632-13254-5322-4625-12551-1335-15220-7284-10564-18512-3322-17207-9261-8568-16508-2623-19211-11263-6585-14521-636-13250-5318-4629-12555-1331-15216-7280-10568-18516-3318-17203-9257-8572-16512-2627-19207-11259-6589-14525-640-13246-5314-4631-12557-1329-15214-7278-10570-18518-3316-17201-9255-8574-16514-2629-19205-11257-6591-14527-642-13244-5312-4633-12559-1327-15212-7276-10572-18520-3314-17199-9253-8576-16516-2631-19203-11255-6593-14529-644-13242-5310-4635-12561-1325-15210-7274-10574-18522-3312-17197-9251-8578-16518-2633-19201-11253-6595-14531-646-13240-5308-4637-12563-1323-15208-7272-10576-18524-3310-17195-9249-8580-16520-2635-19199-11251-6597-14533-648-13238-5306-4639-12565-1321-15206-7270-10578-18526-3308-17193-9247-8582-16522-2637-19197-11249-6599-14535-650-13236-5304-4641-12567-1319-15204-7268-10580-18528-3306-17191-9245-8584-16524-2639-19195-11247-6601-14537-652-13234-5302-4643-12569-1317-15202-7266-10582-18530-3304-17189-9243-8586-16526-2641-19193-11245-6603-14539-654-13232-5300 p5756-13691-195-14080-6144-11704-19652-2182-16067-8130-8308-16247-2362-19472-11524-6324-14260-375-13511-5578-5761-13696-190-14075-6139-11709-19657-2177-16062-8125-8313-16252-2367-19467-11519-6329-14265-380-13506-5573-5766-13701-185-14070-6134-11714-19662-2172-16057-8120-8318-16257-2372-19462-11514-6334-14270-385-13501-5568-5771-13706-180-14065-6129-11719-19667-2167-16052-8115-8323-16262-2377-19457-11509-6339-14275-390-13496-5563-5776-13711-175-14060-6124-11724-19672-2162-16047-8110-8328-16267-2382-19452-11504-6344-14280-395-13491-5558-5781-13716-170-14055-6119-11729-19677-2157-16042-8105-8333-16272-2387-19447-11499-6349-14285-400-13486-5553-5786-13721-165-14050-6114-11734-19682-2152-16037-8100-8338 p4678-5267-13199-687-14572-6636-11212-19160-2674-16559-8619-9208-17154-3269-18565-10617-7231-15167-1282-12604-4678" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet2/edit1` — `edit`
- inputs: 0 ← `group1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1978-1981 3965-3968 3981-3983 7927-7930 9903-9905 9918-9921 11905-11908 15863-15866 17850-17853 17866-17869" · `grouptype` = "points" · `t` = 0.07634425163269043 -0.0009431838989257813 1.0075047612190247e-5 · `s` = 1 1 1 · `p` = 0.4562779664993286 -0.6035747528076172 -0.004999999888241291 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet2/transform1` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet2/knife1` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet2/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Hardware/Hinges/Hinge_010/hinge/subnet3/subnet2/OUT` — `null` [display, render]
- inputs: 0 ← `uvunwrap2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Hardware/Hinges/HINGE_010` (8 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/create_rivets` — `subnet`

#### `/Hardware/Hinges/HINGE_010/hinge` — `subnet`

#### `/Hardware/Hinges/HINGE_010/merge2` — `merge`
- inputs: 0 ← `hinge`; 1 ← `create_rivets`

#### `/Hardware/Hinges/HINGE_010/transform2` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 180 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/HINGE_010/transform1` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/HINGE_010/mirror1` — `mirror`
- inputs: 0 ← `transform1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "off" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Hardware/Hinges/HINGE_010/transform3` — `xform` [display, render]
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/HINGE_010/output0` — `output`
- inputs: 0 ← `transform3`
- parms: `outputidx` = 0

### Network `/Hardware/Hinges/HINGE_010/create_rivets` (6 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/create_rivets/HardwareMaker2` — `AB::HardwareMaker::2.0` [display, render]
- nested HDA instance, locked (matches definition)
- parms: `HardwareStyle` = "1" · `FinalScale` = 0.067 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `RivetSwitch` = 1 · `sepparm4` =  · `sepparm5` = 

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4` — `subnet`
- inputs: 0 ← `HardwareMaker2`

#### `/Hardware/Hinges/HINGE_010/create_rivets/transform1` — `xform`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/HINGE_010/create_rivets/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = -0.037911366671323776 0 0.008191633969545364 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/HINGE_010/create_rivets/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Hardware/Hinges/HINGE_010/create_rivets/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = xform

### Network `/Hardware/Hinges/HINGE_010/create_rivets/subnet4` (3 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3` — `subnet`
- inputs: 0 ← `(0)`

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet1` — `subnet` [display, render]
- inputs: 0 ← `(0)`

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/merge4` — `merge`
- inputs: 0 ← `subnet3`; 1 ← `subnet1`

### Network `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3` (25 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform35` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.3787762224674225 -0.5489367842674255 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform36` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.37574276328086853 -0.6831220984458923 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2` — `subnet`
- inputs: 0 ← `(0)`

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform38` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.24287571012973785 -0.7121933102607727 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform37` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.22083315253257751 -0.6555651426315308 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform40` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.27197179198265076 -0.5363651514053345 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform39` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.36421728134155273 -0.5113755464553833 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform45` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.2469811886548996 -0.8340315222740173 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform44` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.15443360805511475 -0.768447995185852 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform43` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.17916375398635864 -0.6952305436134338 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform42` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.3673331141471863 -0.6974949836730957 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform41` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.2764464020729065 -0.6768940091133118 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform48` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.068389892578125 -0.9081552624702454 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.3

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform47` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.13752852380275726 -0.8231446146965027 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.3

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform46` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.19809797406196594 -0.8413379192352295 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform50` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.33394500613212585 -0.6671983599662781 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.3

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform49` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.28033214807510376 -0.7491729259490967 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.3

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform51` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.2028646022081375 -0.7917829751968384 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform54` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.002411069581285119 -0.9388739466667175 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform53` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.006406232248991728 -0.8832080960273743 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform52` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.045805856585502625 -0.8428289294242859 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform55` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.07133147120475769 -0.852484405040741 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.3

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform56` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.15055564045906067 -0.4495161473751068 0 · `r` = 0 0 56.66223018561477 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/transform57` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.1773684322834015 -0.5203592777252197 0 · `r` = 0 0 56.66223018561477 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/merge5` — `merge` [display, render]
- inputs: 0 ← `subnet2`; 1 ← `transform35`; 2 ← `transform36`; 3 ← `transform38`; 4 ← `transform37`; 5 ← `transform40`; 6 ← `transform39`; 7 ← `transform45`; 8 ← `transform44`; 9 ← `transform43`; 10 ← `transform42`; 11 ← `transform41`; 12 ← `transform48`; 13 ← `transform47`; 14 ← `transform46`; 15 ← `transform50`; 16 ← `transform49`; 17 ← `transform51`; 18 ← `transform54`; 19 ← `transform53`; 20 ← `transform52`; 21 ← `transform55`; 22 ← `transform56`; 23 ← `transform57`

### Network `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2` (26 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform3` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.0038241443689912558 -0.6120901107788086 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform4` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.1691768765449524 -0.6083500385284424 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform5` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.17980481684207916 -0.6140245795249939 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform13` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.32153870165348053 -0.6158243417739868 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform14` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.41827769577503204 -0.6158243417739868 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform15` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.3235093057155609 -0.6083500385284424 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform16` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.4299221932888031 -0.6034005880355835 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform17` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.32848069071769714 -0.53789222240448 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform18` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.2734721302986145 -0.4613521695137024 0 · `r` = 0 0 29.006384729289216 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform19` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.19177044928073883 -0.421386182308197 0 · `r` = 0 0 29.006384729289216 · `s` = 0.8329752485805025 0.8329752485805025 0.8329752485805026 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform20` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.12835577130317688 -0.39262837171554565 0 · `r` = 0 0 29.006384729289216 · `s` = 0.8329752485805025 0.8329752485805025 0.8329752485805026 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform21` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.18764111399650574 -0.3737514615058899 0 · `r` = 0 0 29.006384729289216 · `s` = 0.8329752485805025 0.8329752485805025 0.8329752485805026 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform22` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.23822537064552307 -0.37832319736480713 0 · `r` = 0 0 29.006384729289216 · `s` = 0.8329752485805025 0.8329752485805025 0.8329752485805026 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform25` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.07857763022184372 -0.319266676902771 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform24` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.017941294237971306 -0.33851632475852966 0 · `r` = 0 0 29.006384729289216 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform26` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.05039067193865776 -0.38622790575027466 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform23` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = 0.06113225594162941 -0.3675682544708252 0 · `r` = 0 0 29.006384729289216 · `s` = 1 1 1 · `scale` = 0.25

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform27` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.008866467513144016 -0.28255489468574524 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform34` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.09957344830036163 -0.7438001036643982 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform33` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.1452508270740509 -0.7319983243942261 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform32` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.15912887454032898 -0.7703542113304138 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform31` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.18120262026786804 -0.8152666091918945 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform30` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.21726371347904205 -0.7596451640129089 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/merge3` — `merge` [display, render]
- inputs: 0 ← `transform3`; 1 ← `transform4`; 2 ← `transform5`; 3 ← `transform13`; 4 ← `transform14`; 5 ← `transform15`; 6 ← `transform16`; 7 ← `transform17`; 8 ← `transform18`; 9 ← `transform19`; 10 ← `transform20`; 11 ← `transform21`; 12 ← `transform22`; 13 ← `transform25`; 14 ← `transform24`; 15 ← `transform26`; 16 ← `transform23`; 17 ← `transform27`; 18 ← `transform34`; 19 ← `transform33`; 20 ← `transform32`; 21 ← `transform31`; 22 ← `transform30`

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform28` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.21923068165779114 -0.6537566781044006 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet3/subnet2/transform29` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.24261574447155 -0.7123286128044128 0 · `r` = 0 0 43.51473794881322 · `s` = 1 1 1 · `scale` = 0.2

### Network `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet1` (9 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet1/transform12` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.1485312432050705 -0.49666664004325867 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet1/transform10` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.16143660247325897 -0.45582330226898193 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet1/transform11` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.10414247959852219 -0.48305219411849976 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet1/transform9` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.18526189029216766 -0.4134199917316437 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet1/transform8` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.21816346049308777 -0.46589234471321106 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet1/transform7` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.2445414513349533 -0.5214846730232239 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet1/transform6` — `xform`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=3618)]: `t` = -0.21945814788341522 -0.5753589272499084 0 · `r` = 0 0 17.102835764487782 · `s` = 1 1 1 · `scale` = 0.2

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet1/merge2` — `merge` [display, render]
- inputs: 0 ← `transform12`; 1 ← `transform10`; 2 ← `transform11`; 3 ← `transform9`; 4 ← `transform8`; 5 ← `transform7`; 6 ← `transform6`

#### `/Hardware/Hinges/HINGE_010/create_rivets/subnet4/subnet1/output0` — `output`
- inputs: 0 ← `merge2`
- parms: `outputidx` = 0

### Network `/Hardware/Hinges/HINGE_010/hinge` (1 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/hinge/subnet3` — `subnet` [display, render]

### Network `/Hardware/Hinges/HINGE_010/hinge/subnet3` (4 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1` — `subnet`

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet2` — `subnet`
- inputs: 0 ← `subnet1`

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1` (36 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2` — `subnet`
- extra files (locked/stashed data?): subnet2.data

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=744)]: `splitloc` = "17963v448 17963v18" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17967v2 17967v32" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "17966v427 17966v2" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "17968v326 17968v416 17968v9 17968v80 17968e326:0.035174" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "17967v5 17967v86" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "17975v28 17975v78 17975v2 17975v27" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "17978v5 17978v15" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "17976v13 17976v41" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "17969v226 17969v19" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = "17982v3 17982v37" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = "17981v204 17981v4" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = "17983v187 17983v13" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = "17985v3 17985v24" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = "17984v171 17984v3" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=744)]: `splitloc` = "17986v152 17986v107 17986v64 17986v18" · `pathtype` = "shortest" · `close` = "on"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit16` — `polysplit::2.0`
- inputs: 0 ← `polysplit15`
- parms [defaults: consensus(n=744)]: `splitloc` = "17990v7 17990v26" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit17` — `polysplit::2.0`
- inputs: 0 ← `polysplit16`
- parms [defaults: consensus(n=744)]: `splitloc` = "17989v6 17989v33" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit18` — `polysplit::2.0`
- inputs: 0 ← `polysplit17`
- parms [defaults: consensus(n=744)]: `splitloc` = "17992v4 17992v19" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit19` — `polysplit::2.0`
- inputs: 0 ← `polysplit18`
- parms [defaults: consensus(n=744)]: `splitloc` = "17988v42 17988v1" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit20` — `polysplit::2.0`
- inputs: 0 ← `polysplit19`
- parms [defaults: consensus(n=744)]: `splitloc` = "17994v38 17994v3" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit21` — `polysplit::2.0`
- inputs: 0 ← `polysplit20`
- parms [defaults: consensus(n=744)]: `splitloc` = "17987v3 17987v42" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit22` — `polysplit::2.0`
- inputs: 0 ← `polysplit21`
- parms [defaults: consensus(n=744)]: `splitloc` = "17996v34 17996v8" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit23` — `polysplit::2.0`
- inputs: 0 ← `polysplit22`
- parms [defaults: consensus(n=744)]: `splitloc` = "17962v30 17962v9" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit24` — `polysplit::2.0`
- inputs: 0 ← `polysplit23`
- parms [defaults: consensus(n=744)]: `splitloc` = "17998v19 17998v2" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit25` — `polysplit::2.0`
- inputs: 0 ← `polysplit24`
- parms [defaults: consensus(n=744)]: `splitloc` = "17999v14 17999v11" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit26` — `polysplit::2.0`
- inputs: 0 ← `polysplit25`
- parms [defaults: consensus(n=744)]: `splitloc` = "17960v2 17960v34" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit27` — `polysplit::2.0`
- inputs: 0 ← `polysplit26`
- parms [defaults: consensus(n=744)]: `splitloc` = "18001v4 18001v17" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit28` — `polysplit::2.0`
- inputs: 0 ← `polysplit27`
- parms [defaults: consensus(n=744)]: `splitloc` = "17966v41 17966v64 17966v9 17966v40" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit29` — `polysplit::2.0`
- inputs: 0 ← `polysplit28`
- parms [defaults: consensus(n=744)]: `splitloc` = "18004v14 18004v4" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit30` — `polysplit::2.0`
- inputs: 0 ← `polysplit29`
- parms [defaults: consensus(n=744)]: `splitloc` = "18004v1 18004v22" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit31` — `polysplit::2.0`
- inputs: 0 ← `polysplit30`
- parms [defaults: consensus(n=744)]: `splitloc` = "18003v22 18003v1" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit32` — `polysplit::2.0`
- inputs: 0 ← `polysplit31`
- parms [defaults: consensus(n=744)]: `splitloc` = "18008v19 18008v14" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit33` — `polysplit::2.0`
- inputs: 0 ← `polysplit32`
- parms [defaults: consensus(n=744)]: `splitloc` = "17909v10 17909v35" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit34` — `polysplit::2.0`
- inputs: 0 ← `polysplit33`
- parms [defaults: consensus(n=744)]: `splitloc` = "18010v5 18010v13" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/polysplit35` — `polysplit::2.0` [display, render]
- inputs: 0 ← `polysplit34`
- parms [defaults: consensus(n=744)]: `splitloc` = "17942v12 17942v31" · `pathtype` = "shortest"

### Network `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2` (23 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1` — `subnet`
- extra files (locked/stashed data?): subnet1.data

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17891v12 17891v48" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17941v16 17941v31" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "17941v14 17941v11" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "17888v40 17888v3" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "17944v28 17944v10" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "17888v45 17888v10" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "17886v22 17886v160" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "17947v51 17947v121 17947v22" · `pathtype` = "shortest" · `close` = "on"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "17948v62 17948v42" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = "17952v50 17952v24" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = "17953v1 17953v25" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = "17951v1 17951v19" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = "17952v2 17952v23" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = "17900v37 17900v115" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=744)]: `splitloc` = "17956v3 17956v75" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit16` — `polysplit::2.0`
- inputs: 0 ← `polysplit15`
- parms [defaults: consensus(n=744)]: `splitloc` = "17956v72 17956v3" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit17` — `polysplit::2.0`
- inputs: 0 ← `polysplit16`
- parms [defaults: consensus(n=744)]: `splitloc` = "17883v550 17883v514" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit18` — `polysplit::2.0`
- inputs: 0 ← `polysplit17`
- parms [defaults: consensus(n=744)]: `splitloc` = "17960v525 17960v25" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit19` — `polysplit::2.0`
- inputs: 0 ← `polysplit18`
- parms [defaults: consensus(n=744)]: `splitloc` = "17961v27 17961v2" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit20` — `polysplit::2.0`
- inputs: 0 ← `polysplit19`
- parms [defaults: consensus(n=744)]: `splitloc` = "17961v1 17961v24" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit21` — `polysplit::2.0`
- inputs: 0 ← `polysplit20`
- parms [defaults: consensus(n=744)]: `splitloc` = "17963v1 17960v36 17960v499" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/polysplit22` — `polysplit::2.0` [display, render]
- inputs: 0 ← `polysplit21`
- parms [defaults: consensus(n=744)]: `splitloc` = "17959v1 17959v35" · `pathtype` = "shortest"

### Network `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1` (18 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2` — `subnet`
- extra files (locked/stashed data?): subnet2.data

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/fuse1` — `fuse`
- inputs: 0 ← `subnet2`

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17920v184 17920v15" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17924v2 17924v29" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "17923v167 17923v2" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "17925v148 17925v18 17925v59" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "17928v1 17928v88" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "17928v41 17928v86" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "17930v43 17930v3" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "17927v30 17927v6" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "17928v9 17928v40" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = "17928v36 17928v4" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = "17933v26 17933v7" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = "17912v28 17912v6" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = "17936v1 17936v47" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = "17937v3 17936v32 17936v45" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=744)]: `splitloc` = "17937v1 17937v31" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/polysplit16` — `polysplit::2.0` [display, render]
- inputs: 0 ← `polysplit15`
- parms [defaults: consensus(n=744)]: `splitloc` = "17939v27 17939v13" · `pathtype` = "shortest"

### Network `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2` (23 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1` — `subnet`

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=744)]: `splitloc` = "15896v1574 15896v1012 15896v973 15896v414 15896v1575" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "17887v115 17887v710 17887v524 17887v303 17887v115" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "17890v132 17890v88 17890v30 17890v192" · `pathtype` = "shortest" · `close` = "on"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "17890v22 17890v167" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "17897v20 17897v23" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "17896v122 17896v17 17896v90 17896v122" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "17899v9 17899v30 17899f:0.838333,0.027032" · `pathtype` = "shortest" · `close` = "on"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "17901v1 17901v28" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "17888v33 17888v199" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = "17904e3:0.733528 17904v162" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit11` — `polysplit::2.0`
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=744)]: `splitloc` = "17905v4 17905v156" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit12` — `polysplit::2.0`
- inputs: 0 ← `polysplit11`
- parms [defaults: consensus(n=744)]: `splitloc` = "17886v12 17886v547 17886v510 17886f:0.977454,0.127221" · `pathtype` = "shortest" · `close` = "on"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit13` — `polysplit::2.0`
- inputs: 0 ← `polysplit12`
- parms [defaults: consensus(n=744)]: `splitloc` = "17907v38 17909v2" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit14` — `polysplit::2.0`
- inputs: 0 ← `polysplit13`
- parms [defaults: consensus(n=744)]: `splitloc` = "17910v443 17910v17" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit15` — `polysplit::2.0`
- inputs: 0 ← `polysplit14`
- parms [defaults: consensus(n=744)]: `splitloc` = "17910v100 17910v13 17910v415 17910v345" · `pathtype` = "shortest" · `close` = "on"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit16` — `polysplit::2.0`
- inputs: 0 ← `polysplit15`
- parms [defaults: consensus(n=744)]: `splitloc` = "17914v244 17914v1" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit17` — `polysplit::2.0`
- inputs: 0 ← `polysplit16`
- parms [defaults: consensus(n=744)]: `splitloc` = "17911v62 17911v77" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit18` — `polysplit::2.0`
- inputs: 0 ← `polysplit17`
- parms [defaults: consensus(n=744)]: `splitloc` = "17917v67 17917v4 17917v17 17917v66" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit19` — `polysplit::2.0`
- inputs: 0 ← `polysplit18`
- parms [defaults: consensus(n=744)]: `splitloc` = "17914v224 17914v19" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit20` — `polysplit::2.0`
- inputs: 0 ← `polysplit19`
- parms [defaults: consensus(n=744)]: `splitloc` = "17920v203 17920v2" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/polysplit21` — `polysplit::2.0`
- inputs: 0 ← `polysplit20`
- parms [defaults: consensus(n=744)]: `splitloc` = "17920v3 17920v36" · `pathtype` = "shortest"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/edit1` — `edit` [display, render]
- inputs: 0 ← `polysplit21`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 19870 · `grouptype` = "points" · `t` = 0.00010657310485839844 -0.0005680322647094727 0 · `s` = 1 1 1 · `p` = -0.1335849016904831 -0.7737361788749695 0 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1` (8 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0.463678,-0.577856,0 0.427281,-0.579194,0 0.39878,-0.579194,0 0.38018,-0.575849,0 0.364391,-0.566884,0 0.356496,-0.559123,0 0.347664,-0.546678,0 0.345657,-0.535974,0 0.347664,-0.525403,0 0.35382,-0.521923,0 0.361848,-0.525135,0 0.368271,-0.536375,0 0.377772,-0.546812,0 0.389681,-0.548685,0 0.397575,-0.54427,0 0.39878,-0.538382,0 0.392892,-0.5341,0 0.386469,-0.531959,0 0.382856,-0.526339,0 0.381117,-0.511754,0 0.376433,-0.502521,0 0.36894,-0.494626,0 0.355425,-0.489675,0 0.345791,-0.492084,0 0.340305,-0.496232,0 0.338298,-0.501183,0 0.337814,-0.502392,0 0.336935,-0.499405,0 0.334271,-0.493987,0 0.327916,-0.484587,0 0.318816,-0.473972,0 0.30618,-0.463597,0 0.295959,-0.457742,0 0.289436,-0.453376,0 0.286252,-0.449164,0 0.284454,-0.446031,0 0.283427,-0.443617,0 0.281115,-0.44372,0 0.277263,-0.443771,0 0.269559,-0.443001,0 0.261238,-0.440381,0 0.24685,-0.433011,0 0.234269,-0.421529,0 0.226774,-0.410597,0 0.224162,-0.398015,0 0.226224,-0.390728,0 0.231862,-0.38839,0 0.236262,-0.38949,0 0.240525,-0.39664,0 0.242656,-0.403172,0 0.247401,-0.411148,0 0.253795,-0.414448,0 0.258195,-0.41486,0 0.26232,-0.414448,0 0.262664,-0.412866,0 0.260189,-0.40936,0 0.257439,-0.403585,0 0.254963,-0.394028,0 0.254276,-0.38454,0 0.253176,-0.378833,0 0.249463,-0.372714,0 0.242038,-0.365357,0 0.233375,-0.361645,0 0.225399,-0.361851,0 0.219211,-0.36467,0 0.215499,-0.367832,0 0.213299,-0.370995,0 0.211786,-0.37402,0 0.21048,-0.377871,0 0.208761,-0.37512,0 0.206836,-0.371408,0 0.200785,-0.366045,0 0.195285,-0.363226,0 0.187241,-0.361645,0 0.176446,-0.364257,0 0.17019,-0.371064,0 0.168196,-0.381308,0 0.172802,-0.390521,0 0.178509,-0.393478,0 0.181534,-0.393753,0 0.183734,-0.392309,0 0.184009,-0.389971,0 0.185659,-0.386465,0 0.188753,-0.384265,0 0.192329,-0.38454,0 0.195354,-0.386465,0 0.198723,-0.390521,0 0.201198,-0.39554,0 0.208211,-0.410529,0 0.211098,-0.416785,0 0.204842,-0.413966,0 0.198998,-0.41101,0 0.160427,-0.394028,0 0.148579,-0.388297,0 0.141295,-0.383033,0 0.138627,-0.379499,0 0.13668,-0.376542,0 0.135309,-0.374306,0 0.131704,-0.375316,0 0.12716,-0.376109,0 0.120309,-0.375893,0 0.111871,-0.374595,0 0.0973035,-0.369763,0 0.0858368,-0.364859,0 0.0773269,-0.359811,0 0.0727114,-0.356493,0 0.069128,-0.353319,0 0.0659285,-0.349398,0 0.0624135,-0.350705,0 0.0588083,-0.351787,0 0.0524543,-0.352057,0 0.0433513,-0.351336,0 0.0250016,-0.345891,0 0.00992366,-0.339285,0 -0.0060092,-0.329104,0 -0.0134704,-0.321176,0 -0.0173565,-0.307886,0 -0.0144031,-0.299492,0 -0.0081854,-0.294051,0 -0.000879598,-0.29172,0 0.0107786,-0.29374,0 0.0201829,-0.297626,0 0.0277995,-0.299492,0 0.0330069,-0.29887,0 0.0371261,-0.295761,0 0.0382142,-0.291875,0 0.0382919,-0.288455,0 0.0371252,-0.286742,0 0.0354528,-0.286485,0 0.0329656,-0.286399,0 0.0277767,-0.28507,0 0.0219446,-0.282583,0 0.0163699,-0.279495,0 0.0096801,-0.275464,0 0.00273306,-0.272848,0 -0.00700139,-0.27079,0 -0.013005,-0.271133,0 -0.0224393,-0.274306,0 -0.0310159,-0.28061,0 -0.0375,-0.289934,0 -0.0398178,-0.299076,0 -0.0393028,-0.310665,0 -0.0364666,-0.318382,0 -0.0354872,-0.32132,0 -0.0363733,-0.322626,0 -0.0384719,-0.322439,0 -0.0420628,-0.32104,0 -0.0468197,-0.319781,0 -0.0506438,-0.318335,0 -0.053815,-0.31605,0 -0.0580589,-0.312646,0 -0.0610435,-0.309381,0 -0.0675995,-0.304392,0 -0.0749858,-0.300632,0 -0.0806262,-0.299087,0 -0.0887511,-0.299893,0 -0.095063,-0.300833,0 -0.100972,-0.302042,0 -0.100972,-0.302042,0 -0.109164,-0.302176,0 -0.114737,-0.30137,0 -0.118095,-0.300565,0 -0.120311,-0.301236,0 -0.122057,-0.303653,0 -0.121721,-0.306205,0 -0.119303,-0.308757,0 -0.114872,-0.311174,0 -0.107553,-0.31668,0 -0.102651,-0.321515,0 -0.095936,-0.328901,0 -0.0900941,-0.333937,0 -0.0824392,-0.337093,0 -0.0747844,-0.337026,0 -0.0665252,-0.336019,0 -0.0599446,-0.336153,0 -0.0508797,-0.337832,0 -0.0461793,-0.339376,0 -0.0428891,-0.341189,0 -0.0409418,-0.342264,0 -0.0433591,-0.343741,0 -0.0477237,-0.345151,0 -0.0531627,-0.347837,0 -0.0599446,-0.352201,0 -0.0691315,-0.364616,0 -0.0705079,-0.376032,0 -0.0625735,-0.39271,0 -0.0526151,-0.399673,0 -0.0444379,-0.403154,0 -0.0363416,-0.405988,0 -0.0309981,-0.408659,0 -0.0278406,-0.411331,0 -0.0253307,-0.414651,0 -0.0240353,-0.416756,0 -0.0215255,-0.416108,0 -0.0200681,-0.413598,0 -0.0190966,-0.409793,0 -0.0195824,-0.402911,0 -0.0229828,-0.397163,0 -0.0323745,-0.388581,0 -0.0390134,-0.383642,0 -0.044276,-0.376355,0 -0.0432235,-0.365668,0 -0.0360987,-0.357896,0 -0.02695,-0.3549,0 -0.0139959,-0.354495,0 0.00389682,-0.357572,0 0.0205751,-0.362835,0 0.0315293,-0.36743,0 0.0316121,-0.367512,0 0.0414591,-0.372891,0 0.0478306,-0.378435,0 0.0517198,-0.382324,0 0.0534575,-0.384062,0 0.0585051,-0.383731,0 0.0636355,-0.383648,0 0.0715793,-0.385055,0 0.0792748,-0.38671,0 0.0924318,-0.391758,0 0.102941,-0.396391,0 0.112291,-0.402184,0 0.117091,-0.407314,0 0.120897,-0.411948,0 0.126027,-0.411203,0 0.134054,-0.41079,0 0.143558,-0.412995,0 0.159483,-0.419513,0 0.183658,-0.4309,0 0.199005,-0.437501,0 0.202883,-0.439233,0 0.19884,-0.439976,0 0.190672,-0.441791,0 0.177882,-0.444267,0 0.165588,-0.444927,0 0.15907,-0.443524,0 0.155522,-0.439563,0 0.155852,-0.435768,0 0.158327,-0.43288,0 0.160555,-0.43156,0 0.160885,-0.429332,0 0.159153,-0.426609,0 0.153377,-0.424629,0 0.145703,-0.425537,0 0.138855,-0.429415,0 0.135802,-0.434778,0 0.134729,-0.446824,0 0.139267,-0.455405,0 0.146941,-0.461511,0 0.154614,-0.464399,0 0.161215,-0.465389,0 0.164021,-0.465719,0 0.165258,-0.467039,0 0.163196,-0.469597,0 0.156682,-0.478922,0 0.152667,-0.486707,0 0.150045,-0.49318,0 0.148488,-0.505881,0 0.150291,-0.517189,0 0.157829,-0.526858,0 0.166351,-0.532184,0 0.176594,-0.534397,0 0.185853,-0.533496,0 0.192819,-0.53071,0 0.198473,-0.52694,0 0.202897,-0.522843,0 0.207076,-0.520303,0 0.207158,-0.520303,0 0.213304,-0.518418,0 0.216172,-0.518009,0 0.215516,-0.512928,0 0.213222,-0.509159,0 0.207978,-0.507438,0 0.200931,-0.508176,0 0.193474,-0.510306,0 0.184542,-0.510306,0 0.178479,-0.507274,0 0.174709,-0.502604,0 0.173398,-0.489247,0 0.179544,-0.479824,0 0.184051,-0.474334,0 0.191507,-0.468106,0 0.201668,-0.462616,0 0.20175,-0.462534,0 0.218302,-0.457617,0 0.233544,-0.457781,0 0.242803,-0.460567,0 0.253455,-0.466303,0 0.259437,-0.473268,0 0.261486,-0.476792,0 0.263452,-0.481135,0 0.267386,-0.481299,0 0.273039,-0.480315,0 0.279267,-0.481135,0 0.296529,-0.487792,0 0.30367,-0.49362,0 0.311633,-0.50306,0 0.314998,-0.513157,0 0.315573,-0.516441,0 0.315327,-0.522187,0 0.311551,-0.520955,0 0.307118,-0.518821,0 0.300715,-0.516358,0 0.293409,-0.514388,0 0.280932,-0.51365,0 0.273708,-0.514963,0 0.264268,-0.52112,0 0.257866,-0.530067,0 0.257866,-0.53844,0 0.260492,-0.547387,0 0.266649,-0.55379,0 0.270671,-0.559044,0 0.272395,-0.564626,0 0.272559,-0.568484,0 0.276417,-0.569797,0 0.276417,-0.569715,0 0.281014,-0.568484,0 0.284544,-0.563805,0 0.284216,-0.558551,0 0.282245,-0.552313,0 0.283148,-0.545007,0 0.287499,-0.539261,0 0.292999,-0.53647,0 0.301043,-0.536962,0 0.306625,-0.540656,0 0.313192,-0.549358,0 0.319595,-0.557895,0 0.326162,-0.567335,0 0.334781,-0.577924,0 0.337818,-0.580961,0 0.339296,-0.583095,0 0.335356,-0.583424,0 0.330184,-0.58367,0 0.299539,-0.585597,0 0.281113,-0.586062,0 0.233268,-0.586991,0 0.203075,-0.588075,0 0.185423,-0.58761,0 0.178146,-0.586372,0 0.17381,-0.584514,0 0.16932,-0.580797,0 0.167462,-0.580797,0 0.163746,-0.583739,0 0.158791,-0.586372,0 0.151359,-0.58761,0 0.143462,-0.589159,0 0.118688,-0.590243,0 0.0931394,-0.590862,0 0.0586104,-0.591017,0 0.0322879,-0.591636,0 0.0160299,-0.591791,0 0.00488149,-0.591017,0 -0.00208624,-0.588075,0 -0.00611204,-0.585133,0 -0.00766043,-0.582656,0 -0.00998301,-0.585597,0 -0.0129249,-0.588539,0 -0.0189636,-0.591017,0 -0.0270152,-0.59272,0 -0.0572087,-0.593804,0 -0.0743958,-0.593959,0 -0.145312,-0.595352,0 -0.165286,-0.594578,0 -0.183247,-0.589314,0 -0.196563,-0.582036,0 -0.220563,-0.55881,0 -0.230163,-0.53961,0 -0.231712,-0.510036,0 -0.22335,-0.489443,0 -0.210344,-0.475817,0 -0.196254,-0.468385,0 -0.178138,-0.465443,0 -0.160641,-0.469469,0 -0.152125,-0.477675,0 -0.152434,-0.485727,0 -0.156925,-0.490372,0 -0.16188,-0.490372,0 -0.165905,-0.488514,0 -0.168383,-0.489443,0 -0.168073,-0.494398,0 -0.164357,-0.503843,0 -0.15677,-0.508798,0 -0.146551,-0.509417,0 -0.137105,-0.504772,0 -0.132305,-0.496875,0 -0.131376,-0.490062,0 -0.131376,-0.483249,0 -0.132151,-0.476746,0 -0.128899,-0.478914,0 -0.125183,-0.48294,0 -0.117441,-0.489133,0 -0.106912,-0.495172,0 -0.0931313,-0.497185,0 -0.0843055,-0.495017,0 -0.0795055,-0.489598,0 -0.0750152,-0.479533,0 -0.0784216,-0.475817,0 -0.0874022,-0.476901,0 -0.0937506,-0.475972,0 -0.105209,-0.471017,0 -0.12348,-0.456152,0 -0.140976,-0.446862,0 -0.157389,-0.441907,0 -0.165441,-0.442062,0 -0.173492,-0.442372,0 -0.182628,-0.442991,0 -0.177828,-0.438501,0 -0.174267,-0.433856,0 -0.170396,-0.425959,0 -0.169002,-0.417288,0 -0.17148,-0.409082,0 -0.177209,-0.402424,0 -0.18526,-0.399017,0 -0.193467,-0.399482,0 -0.200744,-0.404282,0 -0.206318,-0.408927,0 -0.210963,-0.410475,0 -0.213905,-0.412024,0 -0.212512,-0.416669,0 -0.207402,-0.419146,0 -0.200279,-0.418682,0 -0.19517,-0.419765,0 -0.192692,-0.422862,0 -0.193157,-0.429056,0 -0.196563,-0.434011,0 -0.204615,-0.441133,0 -0.215454,-0.448256,0 -0.233347,-0.46342,0 -0.24948,-0.485876,0 -0.25632,-0.503558,0 -0.258127,-0.52808,0 -0.251545,-0.552215,0 -0.242252,-0.568735,0 -0.230636,-0.581899,0 -0.21502,-0.595321,0 -0.207147,-0.600484,0 -0.21231,-0.600613,0 -0.21915,-0.600871,0 -0.286004,-0.601516,0 -0.309235,-0.601516,0 -0.323174,-0.601645,0 -0.335564,-0.600613,0 -0.348987,-0.596999,0 -0.358279,-0.592998,0 -0.365636,-0.586029,0 -0.372089,-0.576994,0 -0.374154,-0.566799,0 -0.369895,-0.558151,0 -0.363442,-0.556474,0 -0.352471,-0.558797,0 -0.343953,-0.563056,0 -0.336984,-0.563959,0 -0.330014,-0.561894,0 -0.326659,-0.557635,0 -0.326401,-0.552215,0 -0.328595,-0.549375,0 -0.334661,-0.549117,0 -0.344469,-0.546794,0 -0.352859,-0.542277,0 -0.362538,-0.537243,0 -0.37196,-0.534791,0 -0.381252,-0.535307,0 -0.389899,-0.540728,0 -0.396998,-0.549246,0 -0.400741,-0.560862,0 -0.39803,-0.576091,0 -0.392352,-0.586287,0 -0.382672,-0.596483,0 -0.374412,-0.601774,0 -0.369249,-0.604098,0 -0.365765,-0.605517,0 -0.367572,-0.607324,0 -0.374154,-0.607195,0 -0.382672,-0.606679,0 -0.390674,-0.605001,0 -0.407323,-0.598161,0 -0.413518,-0.595192,0 -0.418551,-0.59416,0 -0.428618,-0.595709,0 -0.434039,-0.599193,0 -0.440105,-0.605646,0 -0.446429,-0.611067,0 -0.452624,-0.613003,0 -0.455592,-0.615455,0 -0.453785,-0.619198,0 -0.449397,-0.62023,0 -0.444364,-0.622554,0 -0.439588,-0.626167,0 -0.433781,-0.632491,0 -0.426166,-0.636879,0 -0.416486,-0.636363,0 -0.406032,-0.633524,0 -0.396094,-0.629523,0 -0.386802,-0.626167,0 -0.377509,-0.624748,0 -0.369766,-0.624748,0 -0.364087,-0.625006,0 -0.368991,-0.627329,0 -0.376735,-0.630943,0 -0.386157,-0.637654,0 -0.393904,-0.649741,0 -0.398662,-0.662573,0 -0.399383,-0.673531,0 -0.395346,-0.688527,0 -0.382946,-0.696024,0 -0.382658,-0.696168,0 -0.368816,-0.697754,0 -0.359444,-0.694438,0 -0.350793,-0.688815,0 -0.343295,-0.68521,0 -0.33724,-0.683624,0 -0.331761,-0.684634,0 -0.328589,-0.686652,0 -0.325272,-0.683769,0 -0.325705,-0.676415,0 -0.329021,-0.670792,0 -0.335942,-0.668341,0 -0.345314,-0.668485,0 -0.353388,-0.671657,0 -0.362616,-0.673964,0 -0.370258,-0.669783,0 -0.373141,-0.663439,0 -0.3717,-0.655076,0 -0.362183,-0.643829,0 -0.351514,-0.636764,0 -0.337961,-0.631718,0 -0.323686,-0.629844,0 -0.303212,-0.628834,0 -0.262985,-0.627969,0 -0.218432,-0.627825,0 -0.206753,-0.627681,0 -0.21353,-0.631862,0 -0.222757,-0.638495,0 -0.233715,-0.650029,0 -0.249143,-0.675262,0 -0.256124,-0.697857,0 -0.2559,-0.717956,0 -0.248084,-0.743637,0 -0.227539,-0.769094,0 -0.213024,-0.779367,0 -0.202082,-0.785173,0 -0.193372,-0.792989,0 -0.189314,-0.798887,0 -0.189826,-0.803561,0 -0.191578,-0.807284,0 -0.196835,-0.80838,0 -0.20107,-0.808161,0 -0.205086,-0.808307,0 -0.208956,-0.810424,0 -0.210051,-0.813272,0 -0.208445,-0.815535,0 -0.202677,-0.818602,0 -0.196835,-0.823421,0 -0.189533,-0.828314,0 -0.180187,-0.829774,0 -0.172739,-0.826488,0 -0.166752,-0.817945,0 -0.164488,-0.806043,0 -0.169381,-0.79677,0 -0.173689,-0.789541,0 -0.177267,-0.785744,0 -0.181648,-0.781363,0 -0.177705,-0.782166,0 -0.169308,-0.783481,0 -0.157844,-0.783846,0 -0.144628,-0.781947,0 -0.136523,-0.779538,0 -0.12044,-0.770748,0 -0.110544,-0.764015,0 -0.100161,-0.756309,0 -0.0922923,-0.751604,0 -0.0867764,-0.750063,0 -0.0802059,-0.750712,0 -0.0769612,-0.752821,0 -0.0741222,-0.753145,0 -0.0737977,-0.749171,0 -0.0763123,-0.741546,0 -0.0793136,-0.736841,0 -0.0849918,-0.733272,0 -0.0914811,-0.731081,0 -0.0986194,-0.731244,0 -0.106488,-0.734164,0 -0.112653,-0.737814,0 -0.118574,-0.742032,0 -0.123603,-0.746007,0 -0.127091,-0.749576,0 -0.129849,-0.752253,0 -0.128552,-0.748846,0 -0.126929,-0.745034,0 -0.12701,-0.74041,0 -0.128633,-0.734732,0 -0.131796,-0.729054,0 -0.135852,-0.724187,0 -0.14226,-0.720212,0 -0.149399,-0.718914,0 -0.157916,-0.721023,0 -0.162783,-0.726215,0 -0.165297,-0.730838,0 -0.165703,-0.735137,0 -0.165541,-0.737165,0 -0.161972,-0.736841,0 -0.158402,-0.73676,0 -0.154266,-0.738058,0 -0.151508,-0.740978,0 -0.15167,-0.746088,0 -0.153698,-0.751523,0 -0.157997,-0.756228,0 -0.16546,-0.759797,0 -0.172273,-0.761257,0 -0.183386,-0.761663,0 -0.193932,-0.759959,0 -0.211243,-0.7498,0 -0.222556,-0.736244,0 -0.228895,-0.720445,0 -0.229968,-0.700648,0 -0.223434,-0.681631,0 -0.213291,-0.664564,0 -0.200223,-0.651106,0 -0.183742,-0.639403,0 -0.174087,-0.634722,0 -0.163067,-0.632674,0 -0.137125,-0.631309,0 -0.127081,-0.631114,0 -0.0415277,-0.629105,0 -0.0262006,-0.629718,0 -0.0160235,-0.632538,0 -0.0116093,-0.636217,0 -0.00547842,-0.639037,0 -0.00155468,-0.636462,0 0.00408568,-0.633887,0 0.0136498,-0.631802,0 0.0233365,-0.630821,0 0.0615929,-0.629718,0 0.0949447,-0.62935,0 0.13455,-0.62886,0 0.149141,-0.629227,0 0.160054,-0.632293,0 0.167411,-0.637198,0 0.17109,-0.635358,0 0.175749,-0.632293,0 0.184087,-0.629963,0 0.192302,-0.629227,0 0.202112,-0.628737,0 0.259791,-0.6273,0 0.302815,-0.626488,0 0.330212,-0.626082,0 0.339953,-0.625676,0 0.336097,-0.63075,0 0.329197,-0.6411,0 0.321688,-0.655103,0 0.313774,-0.66525,0 0.306977,-0.670707,0 0.298157,-0.674627,0 0.290684,-0.672544,0 0.286152,-0.669911,0 0.284253,-0.664459,0 0.284682,-0.658028,0 0.285784,-0.654475,0 0.284069,-0.647982,0 0.281252,-0.645103,0 0.27874,-0.644062,0 0.275923,-0.645532,0 0.274453,-0.64884,0 0.271757,-0.653127,0 0.267409,-0.659008,0 0.263305,-0.666848,0 0.261283,-0.675301,0 0.263182,-0.684672,0 0.269185,-0.692696,0 0.278924,-0.69827,0 0.289582,-0.699128,0 0.29828,-0.697474,0 0.306181,-0.694901,0 0.312858,-0.690798,0 0.317268,-0.688225,0 0.319044,-0.689021,0 0.31984,-0.69239,0 0.317084,-0.704824,0 0.312674,-0.710521,0 0.307712,-0.716033,0 0.299137,-0.723384,0 0.288908,-0.728713,0 0.280088,-0.730428,0 0.274453,-0.73055,0 0.269675,-0.729754,0 0.267347,-0.730489,0 0.266183,-0.733245,0 0.264775,-0.737349,0 0.262325,-0.741331,0 0.257302,-0.746414,0 0.249523,-0.751805,0 0.236721,-0.755847,0 0.227411,-0.755786,0 0.206825,-0.752232,0 0.206825,-0.752075,0 0.193786,-0.744849,0 0.18546,-0.738566,0 0.180591,-0.731182,0 0.177449,-0.71673,0 0.18169,-0.709347,0 0.187031,-0.704006,0 0.195514,-0.70322,0 0.201012,-0.70432,0 0.210909,-0.706676,0 0.21735,-0.704791,0 0.220963,-0.701178,0 0.221905,-0.69678,0 0.219549,-0.694423,0 0.214522,-0.694109,0 0.210438,-0.693166,0 0.203997,-0.690496,0 0.195986,-0.685469,0 0.186874,-0.682484,0 0.177449,-0.681856,0 0.162997,-0.688297,0 0.155456,-0.69568,0 0.152,-0.708875,0 0.152314,-0.7216,0 0.156713,-0.729611,0 0.162839,-0.738723,0 0.168023,-0.745006,0 0.171479,-0.748619,0 0.171479,-0.748619,0 0.173679,-0.750976,0 0.168495,-0.751761,0 0.16064,-0.752075,0 0.151686,-0.755846,0 0.143989,-0.761815,0 0.140218,-0.771869,0 0.142104,-0.781137,0 0.148387,-0.789149,0 0.158598,-0.791819,0 0.165981,-0.789306,0 0.168078,-0.786069,0 0.168709,-0.783881,0 0.16678,-0.781878,0 0.164369,-0.780728,0 0.163034,-0.778836,0 0.162811,-0.776351,0 0.165037,-0.773161,0 0.169005,-0.771455,0 0.173976,-0.770305,0 0.180022,-0.770082,0 0.188664,-0.770565,0 0.196751,-0.771492,0 0.20276,-0.773087,0 0.206135,-0.7742,0 0.20914,-0.775312,0 0.207359,-0.776351,0 0.203909,-0.777983,0 0.186624,-0.78644,0 0.166409,-0.795565,0 0.154243,-0.801055,0 0.143709,-0.804226,0 0.135001,-0.805853,0 0.128247,-0.804307,0 0.126863,-0.807725,0 0.124503,-0.811143,0 0.119295,-0.815863,0 0.110424,-0.821153,0 0.0984609,-0.826687,0 0.0878812,-0.830837,0 0.0785223,-0.833849,0 0.0692447,-0.835883,0 0.0644432,-0.835802,0 0.0624086,-0.835476,0 0.0610251,-0.837674,0 0.0591533,-0.840522,0 0.056305,-0.843777,0 0.0510151,-0.84687,0 0.0425514,-0.851102,0 0.016265,-0.86103,0 -0.00147631,-0.865995,0 -0.0144161,-0.867541,0 -0.0264606,-0.865425,0 -0.0341105,-0.858752,0 -0.0357382,-0.847765,0 -0.035494,-0.847684,0 -0.0315063,-0.839383,0 -0.0195431,-0.832058,0 -0.0144161,-0.827013,0 -0.0109166,-0.818142,0 -0.0121374,-0.81212,0 -0.0140091,-0.808783,0 -0.016532,-0.808213,0 -0.0190548,-0.810411,0 -0.0235309,-0.814073,0 -0.0292276,-0.817084,0 -0.0380169,-0.82156,0 -0.0470503,-0.826931,0 -0.0560837,-0.833605,0 -0.0625129,-0.843452,0 -0.0642219,-0.854927,0 -0.0605597,-0.866157,0 -0.0539677,-0.872912,0 -0.046562,-0.878039,0 -0.0400514,-0.880887,0 -0.0349243,-0.882108,0 -0.0334595,-0.883166,0 -0.0360637,-0.884794,0 -0.0411094,-0.886015,0 -0.0477827,-0.887561,0 -0.0540491,-0.888944,0 -0.0618618,-0.889433,0 -0.068291,-0.889351,0 -0.0754526,-0.890816,0 -0.0843233,-0.895943,0 -0.0902642,-0.904,0 -0.0963678,-0.912871,0 -0.102471,-0.917509,0 -0.10947,-0.921741,0 -0.11297,-0.925485,0 -0.112644,-0.929391,0 -0.108168,-0.931019,0 -0.101902,-0.929228,0 -0.0949029,-0.928252,0 -0.0852185,-0.928089,0 -0.0772742,-0.928858,0 -0.0669814,-0.929226,0 -0.0597518,-0.926652,0 -0.0530125,-0.921751,0 -0.0479886,-0.915869,0 -0.0418619,-0.910846,0 -0.0356126,-0.906802,0 -0.0298535,-0.903371,0 -0.0256873,-0.901288,0 -0.0256873,-0.903616,0 -0.0275254,-0.907905,0 -0.0286282,-0.91734,0 -0.0275254,-0.927633,0 -0.0225015,-0.939151,0 -0.0151494,-0.948096,0 0.00249552,-0.9541,0 0.0156067,-0.950302,0 0.0262671,-0.946013,0 0.0343544,-0.940499,0 0.0417065,-0.937068,0 0.0495486,-0.93572,0 0.0545725,-0.933147,0 0.0535923,-0.926775,0 0.0467304,-0.922119,0 0.0390107,-0.921996,0 0.0289629,-0.924324,0 0.0187926,-0.928368,0 0.0108278,-0.929593,0 0.00286312,-0.926897,0 -0.00203825,-0.922486,0 -0.00424386,-0.915624,0 -0.00412133,-0.915379,0 -0.0054692,-0.907415,0 -0.000690371,-0.899205,0 0.00972503,-0.888667,0 0.0250418,-0.880334,0 0.0419515,-0.874085,0 0.0535923,-0.869429,0 0.0637626,-0.868449,0 0.0725851,-0.869429,0 0.0767512,-0.869797,0 0.079692,-0.866733,0 0.0842258,-0.861587,0 0.0890046,-0.857788,0 0.0959891,-0.854602,0 0.105302,-0.850804,0 0.117065,-0.845902,0 0.127603,-0.842349,0 0.135077,-0.841736,0 0.137896,-0.841736,0 0.14341,-0.842349,0 0.147208,-0.83806,0 0.151252,-0.833404,0 0.157869,-0.827032,0 0.168284,-0.821028,0 0.178577,-0.816127,0 0.191198,-0.810122,0 0.203452,-0.804363,0 0.211294,-0.800075,0 0.218278,-0.796276,0 0.218033,-0.79983,0 0.214847,-0.807304,0 0.210068,-0.819558,0 0.202839,-0.82789,0 0.19757,-0.830218,0 0.193771,-0.828503,0 0.193526,-0.824336,0 0.193526,-0.82066,0 0.187522,-0.820538,0 0.182743,-0.823969,0 0.177842,-0.830463,0 0.176126,-0.836712,0 0.179067,-0.84578,0 0.185439,-0.852152,0 0.195364,-0.85448,0 0.203697,-0.854112,0 0.211049,-0.849456,0 0.216563,-0.843697,0 0.218033,-0.83904,0 0.220116,-0.837815,0 0.222934,-0.841246,0 0.226488,-0.846025,0 0.235923,-0.849946,0 0.245236,-0.850681,0 0.255406,-0.847986,0 0.26043,-0.839898,0 0.262268,-0.831443,0 0.264596,-0.817229,0 0.265331,-0.808162,0 0.268272,-0.802035,0 0.271581,-0.798604,0 0.268027,-0.794561,0 0.262023,-0.79358,0 0.257244,-0.796521,0 0.252588,-0.803261,0 0.249524,-0.810613,0 0.245848,-0.819435,0 0.240947,-0.822989,0 0.236903,-0.82115,0 0.23433,-0.815024,0 0.236291,-0.798849,0 0.241805,-0.789904,0 0.253568,-0.779611,0 0.267038,-0.771724,0 0.277204,-0.768363,0 0.284094,-0.767775,0 0.289051,-0.767943,0 0.290311,-0.767859,0 0.291319,-0.764667,0 0.292915,-0.761726,0 0.297032,-0.757693,0 0.301317,-0.753996,0 0.314844,-0.745091,0 0.323666,-0.737529,0 0.331143,-0.729547,0 0.337025,-0.719801,0 0.339713,-0.713584,0 0.339881,-0.711736,0 0.341057,-0.708375,0 0.342318,-0.710728,0 0.34467,-0.71392,0 0.350803,-0.716777,0 0.359037,-0.717953,0 0.368783,-0.717281,0 0.375841,-0.713416,0 0.380041,-0.709635,0 0.384223,-0.700208,0 0.385465,-0.688565,0 0.387483,-0.679872,0 0.392451,-0.672731,0 0.397729,-0.670558,0 0.40192,-0.670248,0 0.400834,-0.665125,0 0.396953,-0.661089,0 0.390743,-0.659226,0 0.383913,-0.659692,0 0.377238,-0.662175,0 0.372115,-0.668385,0 0.368079,-0.67506,0 0.364974,-0.681735,0 0.359696,-0.685305,0 0.353487,-0.68515,0 0.350072,-0.680959,0 0.349451,-0.672887,0 0.351158,-0.66171,0 0.35535,-0.654103,0 0.363422,-0.643858,0 0.372736,-0.637027,0 0.38531,-0.631749,0 0.399437,-0.629421,0 0.414805,-0.628334,0 0.432502,-0.6288,0 0.443213,-0.6288,0 0.456097,-0.62911,0 0.466346,-0.629234,0 0.466346,-0.629234,0 0.466346,-0.629234,0 0.466346,-0.629234,0 0.463678,-0.577856,0 " · `close` = "on"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/resample1` — `resample`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 2000

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/blast1` — `blast`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=1024)]: `group` = 1980 · `grouptype` = "points" · `negate` = "off"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=1024)]: `group` = 1980-1991 · `grouptype` = "points" · `negate` = "off"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/edit1` — `edit`
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1979-1980 · `grouptype` = "points" · `t` = -0.0004843771457672119 0 0 · `s` = 0 1 1 · `p` = 0.4590314030647278 -0.6035747528076172 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off" · `outputfrontseamgrp` = "on" · `outputbackseamgrp` = "on"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/fuse1` — `fuse`
- inputs: 0 ← `polyextrude1`

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet1/subnet2/subnet1/subnet2/subnet1/polybevel1` — `polybevel::2.0` [display, render]
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = "extrudeBackSeam extrudeFrontSeam" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

### Network `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet2` (8 nodes, context Sop)


#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet2/divide1` — `divide`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `noslivers` = "on" · `avoidsmallangles` = "on" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet2/uvunwrap1` — `uvunwrap`
- parms [defaults: consensus(n=702)]: `spacing` = 0.1

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet2/group1` — `groupcreate`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p7930-7931-7932-7933-7934-7935-5949-5950-5951-5952-5953-5954-5955-5956-5957-5958-5959-5960-5961-5962-5963-5964-5965-5966-5967-5968-5969-5970-5971-5972-5973-5974-5975-5976-5977-5978-5979-5980-5981-5982-5983-5984-5985-5986-5987-5988-5989-5990-5991-5992-5993-5994-5995-5996-5997-5998-5999-6000-6001-6002-6003-6004-6005-6006-6007-6008-6009-6010-6011-6012-6013-6014-6015-6016-6017-6018-6019-6020-6021-6022-6023-6024-6025-6026-6027-6028-6029-6030-6031-6032-6033-6034-6035-6036-6037-6038-6039-6040-6041-6042-6043-6044-6045-6046-6047-6048-6049-6050-6051-6052-6053-6054-6055-6056-6057-6058-6059-6060-6061-6062-6063-6064-6065-6066-6067-6068-6069-6070-6071-6072-6073-6074-6075-6076-6077-6078-6079-6080-6081-6082-6083-6084-6085-6086-6087-6088-6089-6090-6091-6092-6093-6094-6095-6096-6097-6098-6099-6100-6101-6102-6103-6104-6105-6106-6107-6108-6109-6110-6111-6112-6113-6114-6115-6116-6117-6118-6119-6120-6121-6122-6123-6124-6125-6126-6127-6128-6129-6130-6131-6132-6133-6134-6135-6136-6137-6138-6139-6140-6141-6142-6143-6144-6145-6146-6147-6148-6149-6150-6151-6152-6153-6154-6155-6156-6157-6158-6159-6160-6161-6162-6163-6164-6165-6166-6167-6168-6169-6170-6171-6172-6173-6174-6175-6176-6177-6178-6179-6180-6181-6182-6183-6184-6185-6186-6187-6188-6189-6190-6191-6192-6193-6194-6195-6196-6197-6198-6199-6200-6201-6202-6203-6204-6205-6206-6207-6208-6209-6210-6211-6212-6213-6214-6215-6216-6217-6218-6219-6220-6221-6222-6223-6224-6225-6226-6227-6228-6229-6230-6231-6232-6233-6234-6235-6236-6237-6238-6239-6240-6241-6242-6243-6244-6245-6246-6247-6248-6249-6250-6251-6252-6253-6254-6255-6256-6257-6258-6259-6260-6261-6262-6263-6264-6265-6266-6267-6268-6269-6270-6271-6272-6273-6274-6275-6276-6277-6278-6279-6280-6281-6282-6283-6284-6285-6286-6287-6288-6289-6290-6291-6292-6293-6294-6295-6296-6297-6298-6299-6300-6301-6302-6303-6304-6305-6306-6307-6308-6309-6310-6311-6312-6313-6314-6315-6316-6317-6318-6319-6320-6321-6322-6323-6324-6325-6326-6327-6328-6329-6330-6331-6332-6333-6334-6335-6336-6337-6338-6339-6340-6341-6342-6343-6344-6345-6346-6347-6348-6349-6350-6351-6352-6353-6354-6355-6356-6357-6358-6359-6360-6361-6362-6363-6364-6365-6366-6367-6368-6369-6370-6371-6372-6373-6374-6375-6376-6377-6378-6379-6380-6381-6382-6383-6384-6385-6386-6387-6388-6389-6390-6391-6392-6393-6394-6395-6396-6397-6398-6399-6400-6401-6402-6403-6404-6405-6406-6407-6408-6409-6410-6411-6412-6413-6414-6415-6416-6417-6418-6419-6420-6421-6422-6423-6424-6425-6426-6427-6428-6429-6430-6431-6432-6433-6434-6435-6436-6437-6438-6439-6440-6441-6442-6443-6444-6445-6446-6447-6448-6449-6450-6451-6452-6453-6454-6455-6456-6457-6458-6459-6460-6461-6462-6463-6464-6465-6466-6467-6468-6469-6470-6471-6472-6473-6474-6475-6476-6477-6478-6479-6480-6481-6482-6483-6484-6485-6486-6487-6488-6489-6490-6491-6492-6493-6494-6495-6496-6497-6498-6499-6500-6501-6502-6503-6504-6505-6506-6507-6508-6509-6510-6511-6512-6513-6514-6515-6516-6517-6518-6519-6520-6521-6522-6523-6524-6525-6526-6527-6528-6529-6530-6531-6532-6533-6534-6535-6536-6537-6538-6539-6540-6541-6542-6543-6544-6545-6546-6547-6548-6549-6550-6551-6552-6553-6554-6555-6556-6557-6558-6559-6560-6561-6562-6563-6564-6565-6566-6567-6568-6569-6570-6571-6572-6573-6574-6575-6576-6577-6578-6579-6580-6581-6582-6583-6584-6585-6586-6587-6588-6589-6590-6591-6592-6593-6594-6595-6596-6597-6598-6599-6600-6601-6602-6603-6604-6605-6606-6607-6608-6609-6610-6611-6612-6613-6614-6615-6616-6617-6618-6619-6620-6621-6622-6623-6624-6625-6626-6627-6628-6629-6630-6631-6632-6633-6634-6635-6636-6637-6638-6639-6640-6641-6642-6643-6644-6645-6646-6647-6648-6649-6650-6651-6652-6653-6654-6655-6656-6657-6658-6659-6660-6661-6662-6663-6664-6665-6666-6667-6668-6669-6670-6671-6672-6673-6674-6675-6676-6677-6678-6679-6680-6681-6682-6683-6684-6685-6686-6687-6688-6689-6690-6691-6692-6693-6694-6695-6696-6697-6698-6699-6700-6701-6702-6703-6704-6705-6706-6707-6708-6709-6710-6711-6712-6713-6714-6715-6716-6717-6718-6719-6720-6721-6722-6723-6724-6725-6726-6727-6728-6729-6730-6731-6732-6733-6734-6735-6736-6737-6738-6739-6740-6741-6742-6743-6744-6745-6746-6747-6748-6749-6750-6751-6752-6753-6754-6755-6756-6757-6758-6759-6760-6761-6762-6763-6764-6765-6766-6767-6768-6769-6770-6771-6772-6773-6774-6775-6776-6777-6778-6779-6780-6781-6782-6783-6784-6785-6786-6787-6788-6789-6790-6791-6792-6793-6794-6795-6796-6797-6798-6799-6800-6801-6802-6803-6804-6805-6806-6807-6808-6809-6810-6811-6812-6813-6814-6815-6816-6817-6818-6819-6820-6821-6822-6823-6824-6825-6826-6827-6828-6829-6830-6831-6832-6833-6834-6835-6836-6837-6838-6839-6840-6841-6842-6843-6844-6845-6846-6847-6848-6849-6850-6851-6852-6853-6854-6855-6856-6857-6858-6859-6860-6861-6862-6863-6864-6865-6866-6867-6868-6869-6870-6871-6872-6873-6874-6875-6876-6877-6878-6879-6880-6881-6882-6883-6884-6885-6886-6887-6888-6889-6890-6891-6892-6893-6894-6895-6896-6897-6898-6899-6900-6901-6902-6903-6904-6905-6906-6907-6908-6909-6910-6911-6912-6913-6914-6915-6916-6917-6918-6919-6920-6921-6922-6923-6924-6925-6926-6927-6928-6929-6930-6931-6932-6933-6934-6935-6936-6937-6938-6939-6940-6941-6942-6943-6944-6945-6946-6947-6948-6949-6950-6951-6952-6953-6954-6955-6956-6957-6958-6959-6960-6961-6962-6963-6964-6965-6966-6967-6968-6969-6970-6971-6972-6973-6974-6975-6976-6977-6978-6979-6980-6981-6982-6983-6984-6985-6986-6987-6988-6989-6990-6991-6992-6993-6994-6995-6996-6997-6998-6999-7000-7001-7002-7003-7004-7005-7006-7007-7008-7009-7010-7011-7012-7013-7014-7015-7016-7017-7018-7019-7020-7021-7022-7023-7024-7025-7026-7027-7028-7029-7030-7031-7032-7033-7034-7035-7036-7037-7038-7039-7040-7041-7042-7043-7044-7045-7046-7047-7048-7049-7050-7051-7052-7053-7054-7055-7056-7057-7058-7059-7060-7061-7062-7063-7064-7065-7066-7067-7068-7069-7070-7071-7072-7073-7074-7075-7076-7077-7078-7079-7080-7081-7082-7083-7084-7085-7086-7087-7088-7089-7090-7091-7092-7093-7094-7095-7096-7097-7098-7099-7100-7101-7102-7103-7104-7105-7106-7107-7108-7109-7110-7111-7112-7113-7114-7115-7116-7117-7118-7119-7120-7121-7122-7123-7124-7125-7126-7127-7128-7129-7130-7131-7132-7133-7134-7135-7136-7137-7138-7139-7140-7141-7142-7143-7144-7145-7146-7147-7148-7149-7150-7151-7152-7153-7154-7155-7156-7157-7158-7159-7160-7161-7162-7163-7164-7165-7166-7167-7168-7169-7170-7171-7172-7173-7174-7175-7176-7177-7178-7179-7180-7181-7182-7183-7184-7185-7186-7187-7188-7189-7190-7191-7192-7193-7194-7195-7196-7197-7198-7199-7200-7201-7202-7203-7204-7205-7206-7207-7208-7209-7210-7211-7212-7213-7214-7215-7216-7217-7218-7219-7220-7221-7222-7223-7224-7225-7226-7227-7228-7229-7230-7231-7232-7233-7234-7235-7236-7237-7238-7239-7240-7241-7242-7243-7244-7245-7246-7247-7248-7249-7250-7251-7252-7253-7254-7255-7256-7257-7258-7259-7260-7261-7262-7263-7264-7265-7266-7267-7268-7269-7270-7271-7272-7273-7274-7275-7276-7277-7278-7279-7280-7281-7282-7283-7284-7285-7286-7287-7288-7289-7290-7291-7292-7293-7294-7295-7296-7297-7298-7299-7300-7301-7302-7303-7304-7305-7306-7307-7308-7309-7310-7311-7312-7313-7314-7315-7316-7317-7318-7319-7320-7321-7322-7323-7324-7325-7326-7327-7328-7329-7330-7331-7332-7333-7334-7335-7336-7337-7338-7339-7340-7341-7342-7343-7344-7345-7346-7347-7348-7349-7350-7351-7352-7353-7354-7355-7356-7357-7358-7359-7360-7361-7362-7363-7364-7365-7366-7367-7368-7369-7370-7371-7372-7373-7374-7375-7376-7377-7378-7379-7380-7381-7382-7383-7384-7385-7386-7387-7388-7389-7390-7391-7392-7393-7394-7395-7396-7397-7398-7399-7400-7401-7402-7403-7404-7405-7406-7407-7408-7409-7410-7411-7412-7413-7414-7415-7416-7417-7418-7419-7420-7421-7422-7423-7424-7425-7426-7427-7428-7429-7430-7431-7432-7433-7434-7435-7436-7437-7438-7439-7440-7441-7442-7443-7444-7445-7446-7447-7448-7449-7450-7451-7452-7453-7454-7455-7456-7457-7458-7459-7460-7461-7462-7463-7464-7465-7466-7467-7468-7469-7470-7471-7472-7473-7474-7475-7476-7477-7478-7479-7480-7481-7482-7483-7484-7485-7486-7487-7488-7489-7490-7491-7492-7493-7494-7495-7496-7497-7498-7499-7500-7501-7502-7503-7504-7505-7506-7507-7508-7509-7510-7511-7512-7513-7514-7515-7516-7517-7518-7519-7520-7521-7522-7523-7524-7525-7526-7527-7528-7529-7530-7531-7532-7533-7534-7535-7536-7537-7538-7539-7540-7541-7542-7543-7544-7545-7546-7547-7548-7549-7550-7551-7552-7553-7554-7555-7556-7557-7558-7559-7560-7561-7562-7563-7564-7565-7566-7567-7568-7569-7570-7571-7572-7573-7574-7575-7576-7577-7578-7579-7580-7581-7582-7583-7584-7585-7586-7587-7588-7589-7590-7591-7592-7593-7594-7595-7596-7597-7598-7599-7600-7601-7602-7603-7604-7605-7606-7607-7608-7609-7610-7611-7612-7613-7614-7615-7616-7617-7618-7619-7620-7621-7622-7623-7624-7625-7626-7627-7628-7629-7630-7631-7632-7633-7634-7635-7636-7637-7638-7639-7640-7641-7642-7643-7644-7645-7646-7647-7648-7649-7650-7651-7652-7653-7654-7655-7656-7657-7658-7659-7660-7661-7662-7663-7664-7665-7666-7667-7668-7669-7670-7671-7672-7673-7674-7675-7676-7677-7678-7679-7680-7681-7682-7683-7684-7685-7686-7687-7688-7689-7690-7691-7692-7693-7694-7695-7696-7697-7698-7699-7700-7701-7702-7703-7704-7705-7706-7707-7708-7709-7710-7711-7712-7713-7714-7715-7716-7717-7718-7719-7720-7721-7722-7723-7724-7725-7726-7727-7728-7729-7730-7731-7732-7733-7734-7735-7736-7737-7738-7739-7740-7741-7742-7743-7744-7745-7746-7747-7748-7749-7750-7751-7752-7753-7754-7755-7756-7757-7758-7759-7760-7761-7762-7763-7764-7765-7766-7767-7768-7769-7770-7771-7772-7773-7774-7775-7776-7777-7778-7779-7780-7781-7782-7783-7784-7785-7786-7787-7788-7789-7790-7791-7792-7793-7794-7795-7796-7797-7798-7799-7800-7801-7802-7803-7804-7805-7806-7807-7808-7809-7810-7811-7812-7813-7814-7815-7816-7817-7818-7819-7820-7821-7822-7823-7824-7825-7826-7827-7828-7829-7830-7831-7832-7833-7834-7835-7836-7837-7838-7839-7840-7841-7842-7843-7844-7845-7846-7847-7848-7849-7850-7851-7852-7853-7854-7855-7856-7857-7858-7859-7860-7861-7862-7863-7864-7865-7866-7867-7868-7869-7870-7871-7872-7873-7874-7875-7876-7877-7878-7879-7880-7881-7882-7883-7884-7885-7886-7887-7888-7889-7890-7891-7892-7893-7894-7895-7896-7897-7898-7899-7900-7901-7902-7903-7904-7905-7906-7907-7908-7909-7910-7911-7912-7913-7914-7915-7916-7917-7918-7919-7920-7921-7922-7923-7924-7925-7926-7927-7928-7929-7930 p9917-9918-9919-9920-9921-9922-9923-9924-9925-9926-9927-9928-9929-9930-9931-9932-9933-9934-9935-9936-9937-9938-9939-9940-9941-9942-9943-9944-9945-9946-9947-9948-9949-9950-9951-9952-9953-9954-9955-9956-9957-9958-9959-9960-9961-9962-9963-9964-9965-9966-9967-9968-9969-9970-9971-9972-9973-9974-9975-9976-9977-9978-9979-9980-9981-9982-9983-9984-9985-9986-9987-9988-9989-9990-9991-9992-9993-9994-9995-9996-9997-9998-9999-10000-10001-10002-10003-10004-10005-10006-10007-10008-10009-10010-10011-10012-10013-10014-10015-10016-10017-10018-10019-10020-10021-10022-10023-10024-10025-10026-10027-10028-10029-10030-10031-10032-10033-10034-10035-10036-10037-10038-10039-10040-10041-10042-10043-10044-10045-10046-10047-10048-10049-10050-10051-10052-10053-10054-10055-10056-10057-10058-10059-10060-10061-10062-10063-10064-10065-10066-10067-10068-10069-10070-10071-10072-10073-10074-10075-10076-10077-10078-10079-10080-10081-10082-10083-10084-10085-10086-10087-10088-10089-10090-10091-10092-10093-10094-10095-10096-10097-10098-10099-10100-10101-10102-10103-10104-10105-10106-10107-10108-10109-10110-10111-10112-10113-10114-10115-10116-10117-10118-10119-10120-10121-10122-10123-10124-10125-10126-10127-10128-10129-10130-10131-10132-10133-10134-10135-10136-10137-10138-10139-10140-10141-10142-10143-10144-10145-10146-10147-10148-10149-10150-10151-10152-10153-10154-10155-10156-10157-10158-10159-10160-10161-10162-10163-10164-10165-10166-10167-10168-10169-10170-10171-10172-10173-10174-10175-10176-10177-10178-10179-10180-10181-10182-10183-10184-10185-10186-10187-10188-10189-10190-10191-10192-10193-10194-10195-10196-10197-10198-10199-10200-10201-10202-10203-10204-10205-10206-10207-10208-10209-10210-10211-10212-10213-10214-10215-10216-10217-10218-10219-10220-10221-10222-10223-10224-10225-10226-10227-10228-10229-10230-10231-10232-10233-10234-10235-10236-10237-10238-10239-10240-10241-10242-10243-10244-10245-10246-10247-10248-10249-10250-10251-10252-10253-10254-10255-10256-10257-10258-10259-10260-10261-10262-10263-10264-10265-10266-10267-10268-10269-10270-10271-10272-10273-10274-10275-10276-10277-10278-10279-10280-10281-10282-10283-10284-10285-10286-10287-10288-10289-10290-10291-10292-10293-10294-10295-10296-10297-10298-10299-10300-10301-10302-10303-10304-10305-10306-10307-10308-10309-10310-10311-10312-10313-10314-10315-10316-10317-10318-10319-10320-10321-10322-10323-10324-10325-10326-10327-10328-10329-10330-10331-10332-10333-10334-10335-10336-10337-10338-10339-10340-10341-10342-10343-10344-10345-10346-10347-10348-10349-10350-10351-10352-10353-10354-10355-10356-10357-10358-10359-10360-10361-10362-10363-10364-10365-10366-10367-10368-10369-10370-10371-10372-10373-10374-10375-10376-10377-10378-10379-10380-10381-10382-10383-10384-10385-10386-10387-10388-10389-10390-10391-10392-10393-10394-10395-10396-10397-10398-10399-10400-10401-10402-10403-10404-10405-10406-10407-10408-10409-10410-10411-10412-10413-10414-10415-10416-10417-10418-10419-10420-10421-10422-10423-10424-10425-10426-10427-10428-10429-10430-10431-10432-10433-10434-10435-10436-10437-10438-10439-10440-10441-10442-10443-10444-10445-10446-10447-10448-10449-10450-10451-10452-10453-10454-10455-10456-10457-10458-10459-10460-10461-10462-10463-10464-10465-10466-10467-10468-10469-10470-10471-10472-10473-10474-10475-10476-10477-10478-10479-10480-10481-10482-10483-10484-10485-10486-10487-10488-10489-10490-10491-10492-10493-10494-10495-10496-10497-10498-10499-10500-10501-10502-10503-10504-10505-10506-10507-10508-10509-10510-10511-10512-10513-10514-10515-10516-10517-10518-10519-10520-10521-10522-10523-10524-10525-10526-10527-10528-10529-10530-10531-10532-10533-10534-10535-10536-10537-10538-10539-10540-10541-10542-10543-10544-10545-10546-10547-10548-10549-10550-10551-10552-10553-10554-10555-10556-10557-10558-10559-10560-10561-10562-10563-10564-10565-10566-10567-10568-10569-10570-10571-10572-10573-10574-10575-10576-10577-10578-10579-10580-10581-10582-10583-10584-10585-10586-10587-10588-10589-10590-10591-10592-10593-10594-10595-10596-10597-10598-10599-10600-10601-10602-10603-10604-10605-10606-10607-10608-10609-10610-10611-10612-10613-10614-10615-10616-10617-10618-10619-10620-10621-10622-10623-10624-10625-10626-10627-10628-10629-10630-10631-10632-10633-10634-10635-10636-10637-10638-10639-10640-10641-10642-10643-10644-10645-10646-10647-10648-10649-10650-10651-10652-10653-10654-10655-10656-10657-10658-10659-10660-10661-10662-10663-10664-10665-10666-10667-10668-10669-10670-10671-10672-10673-10674-10675-10676-10677-10678-10679-10680-10681-10682-10683-10684-10685-10686-10687-10688-10689-10690-10691-10692-10693-10694-10695-10696-10697-10698-10699-10700-10701-10702-10703-10704-10705-10706-10707-10708-10709-10710-10711-10712-10713-10714-10715-10716-10717-10718-10719-10720-10721-10722-10723-10724-10725-10726-10727-10728-10729-10730-10731-10732-10733-10734-10735-10736-10737-10738-10739-10740-10741-10742-10743-10744-10745-10746-10747-10748-10749-10750-10751-10752-10753-10754-10755-10756-10757-10758-10759-10760-10761-10762-10763-10764-10765-10766-10767-10768-10769-10770-10771-10772-10773-10774-10775-10776-10777-10778-10779-10780-10781-10782-10783-10784-10785-10786-10787-10788-10789-10790-10791-10792-10793-10794-10795-10796-10797-10798-10799-10800-10801-10802-10803-10804-10805-10806-10807-10808-10809-10810-10811-10812-10813-10814-10815-10816-10817-10818-10819-10820-10821-10822-10823-10824-10825-10826-10827-10828-10829-10830-10831-10832-10833-10834-10835-10836-10837-10838-10839-10840-10841-10842-10843-10844-10845-10846-10847-10848-10849-10850-10851-10852-10853-10854-10855-10856-10857-10858-10859-10860-10861-10862-10863-10864-10865-10866-10867-10868-10869-10870-10871-10872-10873-10874-10875-10876-10877-10878-10879-10880-10881-10882-10883-10884-10885-10886-10887-10888-10889-10890-10891-10892-10893-10894-10895-10896-10897-10898-10899-10900-10901-10902-10903-10904-10905-10906-10907-10908-10909-10910-10911-10912-10913-10914-10915-10916-10917-10918-10919-10920-10921-10922-10923-10924-10925-10926-10927-10928-10929-10930-10931-10932-10933-10934-10935-10936-10937-10938-10939-10940-10941-10942-10943-10944-10945-10946-10947-10948-10949-10950-10951-10952-10953-10954-10955-10956-10957-10958-10959-10960-10961-10962-10963-10964-10965-10966-10967-10968-10969-10970-10971-10972-10973-10974-10975-10976-10977-10978-10979-10980-10981-10982-10983-10984-10985-10986-10987-10988-10989-10990-10991-10992-10993-10994-10995-10996-10997-10998-10999-11000-11001-11002-11003-11004-11005-11006-11007-11008-11009-11010-11011-11012-11013-11014-11015-11016-11017-11018-11019-11020-11021-11022-11023-11024-11025-11026-11027-11028-11029-11030-11031-11032-11033-11034-11035-11036-11037-11038-11039-11040-11041-11042-11043-11044-11045-11046-11047-11048-11049-11050-11051-11052-11053-11054-11055-11056-11057-11058-11059-11060-11061-11062-11063-11064-11065-11066-11067-11068-11069-11070-11071-11072-11073-11074-11075-11076-11077-11078-11079-11080-11081-11082-11083-11084-11085-11086-11087-11088-11089-11090-11091-11092-11093-11094-11095-11096-11097-11098-11099-11100-11101-11102-11103-11104-11105-11106-11107-11108-11109-11110-11111-11112-11113-11114-11115-11116-11117-11118-11119-11120-11121-11122-11123-11124-11125-11126-11127-11128-11129-11130-11131-11132-11133-11134-11135-11136-11137-11138-11139-11140-11141-11142-11143-11144-11145-11146-11147-11148-11149-11150-11151-11152-11153-11154-11155-11156-11157-11158-11159-11160-11161-11162-11163-11164-11165-11166-11167-11168-11169-11170-11171-11172-11173-11174-11175-11176-11177-11178-11179-11180-11181-11182-11183-11184-11185-11186-11187-11188-11189-11190-11191-11192-11193-11194-11195-11196-11197-11198-11199-11200-11201-11202-11203-11204-11205-11206-11207-11208-11209-11210-11211-11212-11213-11214-11215-11216-11217-11218-11219-11220-11221-11222-11223-11224-11225-11226-11227-11228-11229-11230-11231-11232-11233-11234-11235-11236-11237-11238-11239-11240-11241-11242-11243-11244-11245-11246-11247-11248-11249-11250-11251-11252-11253-11254-11255-11256-11257-11258-11259-11260-11261-11262-11263-11264-11265-11266-11267-11268-11269-11270-11271-11272-11273-11274-11275-11276-11277-11278-11279-11280-11281-11282-11283-11284-11285-11286-11287-11288-11289-11290-11291-11292-11293-11294-11295-11296-11297-11298-11299-11300-11301-11302-11303-11304-11305-11306-11307-11308-11309-11310-11311-11312-11313-11314-11315-11316-11317-11318-11319-11320-11321-11322-11323-11324-11325-11326-11327-11328-11329-11330-11331-11332-11333-11334-11335-11336-11337-11338-11339-11340-11341-11342-11343-11344-11345-11346-11347-11348-11349-11350-11351-11352-11353-11354-11355-11356-11357-11358-11359-11360-11361-11362-11363-11364-11365-11366-11367-11368-11369-11370-11371-11372-11373-11374-11375-11376-11377-11378-11379-11380-11381-11382-11383-11384-11385-11386-11387-11388-11389-11390-11391-11392-11393-11394-11395-11396-11397-11398-11399-11400-11401-11402-11403-11404-11405-11406-11407-11408-11409-11410-11411-11412-11413-11414-11415-11416-11417-11418-11419-11420-11421-11422-11423-11424-11425-11426-11427-11428-11429-11430-11431-11432-11433-11434-11435-11436-11437-11438-11439-11440-11441-11442-11443-11444-11445-11446-11447-11448-11449-11450-11451-11452-11453-11454-11455-11456-11457-11458-11459-11460-11461-11462-11463-11464-11465-11466-11467-11468-11469-11470-11471-11472-11473-11474-11475-11476-11477-11478-11479-11480-11481-11482-11483-11484-11485-11486-11487-11488-11489-11490-11491-11492-11493-11494-11495-11496-11497-11498-11499-11500-11501-11502-11503-11504-11505-11506-11507-11508-11509-11510-11511-11512-11513-11514-11515-11516-11517-11518-11519-11520-11521-11522-11523-11524-11525-11526-11527-11528-11529-11530-11531-11532-11533-11534-11535-11536-11537-11538-11539-11540-11541-11542-11543-11544-11545-11546-11547-11548-11549-11550-11551-11552-11553-11554-11555-11556-11557-11558-11559-11560-11561-11562-11563-11564-11565-11566-11567-11568-11569-11570-11571-11572-11573-11574-11575-11576-11577-11578-11579-11580-11581-11582-11583-11584-11585-11586-11587-11588-11589-11590-11591-11592-11593-11594-11595-11596-11597-11598-11599-11600-11601-11602-11603-11604-11605-11606-11607-11608-11609-11610-11611-11612-11613-11614-11615-11616-11617-11618-11619-11620-11621-11622-11623-11624-11625-11626-11627-11628-11629-11630-11631-11632-11633-11634-11635-11636-11637-11638-11639-11640-11641-11642-11643-11644-11645-11646-11647-11648-11649-11650-11651-11652-11653-11654-11655-11656-11657-11658-11659-11660-11661-11662-11663-11664-11665-11666-11667-11668-11669-11670-11671-11672-11673-11674-11675-11676-11677-11678-11679-11680-11681-11682-11683-11684-11685-11686-11687-11688-11689-11690-11691-11692-11693-11694-11695-11696-11697-11698-11699-11700-11701-11702-11703-11704-11705-11706-11707-11708-11709-11710-11711-11712-11713-11714-11715-11716-11717-11718-11719-11720-11721-11722-11723-11724-11725-11726-11727-11728-11729-11730-11731-11732-11733-11734-11735-11736-11737-11738-11739-11740-11741-11742-11743-11744-11745-11746-11747-11748-11749-11750-11751-11752-11753-11754-11755-11756-11757-11758-11759-11760-11761-11762-11763-11764-11765-11766-11767-11768-11769-11770-11771-11772-11773-11774-11775-11776-11777-11778-11779-11780-11781-11782-11783-11784-11785-11786-11787-11788-11789-11790-11791-11792-11793-11794-11795-11796-11797-11798-11799-11800-11801-11802-11803-11804-11805-11806-11807-11808-11809-11810-11811-11812-11813-11814-11815-11816-11817-11818-11819-11820-11821-11822-11823-11824-11825-11826-11827-11828-11829-11830-11831-11832-11833-11834-11835-11836-11837-11838-11839-11840-11841-11842-11843-11844-11845-11846-11847-11848-11849-11850-11851-11852-11853-11854-11855-11856-11857-11858-11859-11860-11861-11862-11863-11864-11865-11866-11867-11868-11869-11870-11871-11872-11873-11874-11875-11876-11877-11878-11879-11880-11881-11882-11883-11884-11885-11886-11887-11888-11889-11890-11891-11892-11893-11894-11895-11896-11897-9911-9912-9913-9914-9915-9916-9917 p5938-5939-5940-5941-5942-5943-5944-5945-5946-5947-5948-3974-3975-3976-3977-3978-3979-3980-3981 p9907-9908-9909-9910-7936-7937-7938-7939-7940-7941-7942-7943-7944-7945-7946-7947-7948-7949-7950-7951-7952-7953-7954-7955-7956-7957-7958-7959 p9905-9906-9907 p9908-9903-17850-3965-17869-9921-7927-15863-1978-11908-3983-3981-11905-1981-15866-7930-9918-17866-3968-17853-9905 p3983-3984-3985-3986-3987-3988-3989-3990-3991-3992-3993-3994-3995-3996-3997-3998-3999-4000-4001 p4008-4009-4010-4011-4012-4013-4014 p4007-4008-4559-12485-12486-12487-12488-4562-4007 p4001-4002 p4562-4563-4001 p4002-4562 p4558-4559-4560 p9384-9820-17767-3882-17952-10004-7844-15780-1895-11991-4066-4500-12426-1460-15345-7409-10439-18387-3447-17332-9386-9816-17763-3878-17956-10008-7840-15776-1891-11995-4070-4495-12421-1465-15350-7414-10434-18382-3452-17337-9391-9811-17758-3873-17961-10013-7835-15771-1886-12000-4075-4490-12416-1470-15355-7419-10429-18377-3457-17342-9396-9806-17753-3868-17966-10018-7830-15766-1881-12005-4080 p4605-12531-1355-15240-7304-10544-18492-3342-17227-9281-8548-16488-2603-19231-11283-6565-14501-616-13270-5338-4609-12535-1351-15236-7300-10548-18496-3338-17223-9277-8552-16492-2607-19227-11279-6569-14505-620-13266-5334-4613-12539-1347-15232-7296-10552-18500-3334-17219-9273-8556-16496-2611-19223-11275-6573-14509-624-13262-5330-4617-12543-1343-15228-7292-10556-18504-3330-17215-9269-8560-16500-2615-19219-11271-6577-14513-628-13258-5326-4621-12547-1339-15224-7288-10560-18508-3326-17211-9265-8564-16504-2619-19215-11267-6581-14517-632-13254-5322-4625-12551-1335-15220-7284-10564-18512-3322-17207-9261-8568-16508-2623-19211-11263-6585-14521-636-13250-5318-4629-12555-1331-15216-7280-10568-18516-3318-17203-9257-8572-16512-2627-19207-11259-6589-14525-640-13246-5314-4631-12557-1329-15214-7278-10570-18518-3316-17201-9255-8574-16514-2629-19205-11257-6591-14527-642-13244-5312-4633-12559-1327-15212-7276-10572-18520-3314-17199-9253-8576-16516-2631-19203-11255-6593-14529-644-13242-5310-4635-12561-1325-15210-7274-10574-18522-3312-17197-9251-8578-16518-2633-19201-11253-6595-14531-646-13240-5308-4637-12563-1323-15208-7272-10576-18524-3310-17195-9249-8580-16520-2635-19199-11251-6597-14533-648-13238-5306-4639-12565-1321-15206-7270-10578-18526-3308-17193-9247-8582-16522-2637-19197-11249-6599-14535-650-13236-5304-4641-12567-1319-15204-7268-10580-18528-3306-17191-9245-8584-16524-2639-19195-11247-6601-14537-652-13234-5302-4643-12569-1317-15202-7266-10582-18530-3304-17189-9243-8586-16526-2641-19193-11245-6603-14539-654-13232-5300 p5756-13691-195-14080-6144-11704-19652-2182-16067-8130-8308-16247-2362-19472-11524-6324-14260-375-13511-5578-5761-13696-190-14075-6139-11709-19657-2177-16062-8125-8313-16252-2367-19467-11519-6329-14265-380-13506-5573-5766-13701-185-14070-6134-11714-19662-2172-16057-8120-8318-16257-2372-19462-11514-6334-14270-385-13501-5568-5771-13706-180-14065-6129-11719-19667-2167-16052-8115-8323-16262-2377-19457-11509-6339-14275-390-13496-5563-5776-13711-175-14060-6124-11724-19672-2162-16047-8110-8328-16267-2382-19452-11504-6344-14280-395-13491-5558-5781-13716-170-14055-6119-11729-19677-2157-16042-8105-8333-16272-2387-19447-11499-6349-14285-400-13486-5553-5786-13721-165-14050-6114-11734-19682-2152-16037-8100-8338 p4678-5267-13199-687-14572-6636-11212-19160-2674-16559-8619-9208-17154-3269-18565-10617-7231-15167-1282-12604-4678" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet2/edit1` — `edit`
- inputs: 0 ← `group1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "1978-1981 3965-3968 3981-3983 7927-7930 9903-9905 9918-9921 11905-11908 15863-15866 17850-17853 17866-17869" · `grouptype` = "points" · `t` = 0.07634425163269043 -0.0009431838989257813 1.0075047612190247e-5 · `s` = 1 1 1 · `p` = 0.4562779664993286 -0.6035747528076172 -0.004999999888241291 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet2/transform1` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet2/knife1` — `knife`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 0 1

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet2/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Hardware/Hinges/HINGE_010/hinge/subnet3/subnet2/OUT` — `null` [display, render]
- inputs: 0 ← `uvunwrap2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Hardware/Hinges/hinge_create_002` (23 nodes, context Sop)


#### `/Hardware/Hinges/hinge_create_002/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 0.10000000149011612 0.025000005960464478 · `t` = 0 0 -0.012500002980232239 · `divrate` = 4 4 4

#### `/Hardware/Hinges/hinge_create_002/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "-0.5,0.075,0 0.5,0.075,0 0.5,0.075,0 0.5,0.075,0 0.5,0.075,0 0.6,0.075,0 0.6,0.175,0 0.55,0.225,0 0.45,0.175,0 0.4,0.15,0 0.4,0.15,0 " · `close` = "off"

#### `/Hardware/Hinges/hinge_create_002/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 7 · `grouptype` = "points" · `t` = 0.013033032417297363 0.0007634460926055908 0 · `s` = 1 1 1 · `p` = 0.550000011920929 0.22499999403953552 0 · `leadislandhint` = 7 · `distmetric` = "surface"

#### `/Hardware/Hinges/hinge_create_002/line1` — `line`
- parms [defaults: consensus(n=191)]: `type` = "poly" · `dir` = 1 0 0 · `dist` = 0.025 · `points` = 2 · `order` = 4

#### `/Hardware/Hinges/hinge_create_002/resample1` — `resample`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 100

#### `/Hardware/Hinges/hinge_create_002/group1` — `groupcreate`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `size` = 0.9937432110309601 0.01930294930934906 1 · `t` = 0.0031283944845199585 0.07233826071023941 0 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Hardware/Hinges/hinge_create_002/delete1` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Hardware/Hinges/hinge_create_002/edit3` — `edit`
- inputs: 0 ← `delete1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 1 · `grouptype` = "points" · `t` = -0.0070683956146240234 0 0 · `s` = 1 1 1 · `p` = 0.507068395614624 0.07500000298023224 0 · `leadislandhint` = 1 · `distmetric` = "surface"

#### `/Hardware/Hinges/hinge_create_002/transform1` — `xform`
- inputs: 0 ← `line1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 ƒ`$YMIN` 0

#### `/Hardware/Hinges/hinge_create_002/sweep1` — `sweep::2.0`
- inputs: 0 ← `edit3`; 1 ← `transform1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 0 0 0 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyscale` = "on" · `scaleramp` = 3 · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "off" · `overrideexistinguvs` = "off" · `attributes_folder` = 0 · `scaleramp2pos` = 0.7526236772537231 · `scaleramp3pos` = 1 · `scaleramp3value` = 0.517241358757019 · `scaleramp3interp` = "linear"

#### `/Hardware/Hinges/hinge_create_002/blast1` — `blast`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=1024)]: `group` = 2 · `negate` = "on"

#### `/Hardware/Hinges/hinge_create_002/mirror1` — `mirror`
- inputs: 0 ← `sweep1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 -1 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Hardware/Hinges/hinge_create_002/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=2149)]: `group` = p2-0 · `dist` = 0.15000003576278687 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Hardware/Hinges/hinge_create_002/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "1e2 " · `dist` = 0.5999999642372131 · `inset` = 0 · `divs` = 25 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `thicknessramp` = 5 · `thicknessramp2pos` = 0.11755485832691193 · `thicknessramp2value` = 0.5344827771186829 · `thicknessramp3pos` = 0.4858934283256531 · `thicknessramp3value` = 1.5 · `thicknessramp4pos` = 0.8119122385978699 · `thicknessramp4value` = 0.5 · `thicknessramp5value` = 0.2931034564971924

#### `/Hardware/Hinges/hinge_create_002/reverse1` — `reverse`
- inputs: 0 ← `mirror1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Hardware/Hinges/hinge_create_002/merge1` — `merge`
- inputs: 0 ← `polyextrude2`; 1 ← `reverse1`

#### `/Hardware/Hinges/hinge_create_002/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.04 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Hardware/Hinges/hinge_create_002/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = 89-115 · `dist` = 0 · `inset` = 0.017 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Hardware/Hinges/hinge_create_002/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = 335-361 · `dist` = 0.009354859590530396 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Hardware/Hinges/hinge_create_002/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=385)]: `group` = "p238-7 p239-6" · `grouptype` = "edges" · `offset` = 0.0160534807142158 · `filletshape` = "round" · `divisions` = 4

#### `/Hardware/Hinges/hinge_create_002/transform2` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$XMIN` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Hardware/Hinges/hinge_create_002/uvunwrap1` — `uvunwrap` [display, render]
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Hardware/Hinges/hinge_create_002/output0` — `output`
- inputs: 0 ← `uvunwrap1`
- parms: `outputidx` = 0

### Network `/Parts` (4 nodes, context Sop)


#### `/Parts/DoorHandles` — `subnet`

#### `/Parts/DoorPlates` — `subnet`

#### `/Parts/DoorLocks` — `subnet`

#### `/Parts/DoorKnockers` — `subnet` [display, render]

### Network `/Parts/DoorHandles` (2 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential` — `subnet`

#### `/Parts/DoorHandles/PullBars` — `subnet` [display, render]

### Network `/Parts/DoorHandles/DoorHandlesResidential` (8 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003` — `subnet` [display, render]

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004` — `subnet`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandleOut_004` — `null`
- inputs: 0 ← `RS_DoorHandle_004`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandleOut_003` — `null`
- inputs: 0 ← `RS_DoorHandle_003`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001` — `subnet`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandleOut_001` — `null`
- inputs: 0 ← `RS_DoorHandle_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002` — `subnet`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandleOut_002` — `null`
- inputs: 0 ← `RS_DoorHandle_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003` (3 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1` — `subnet`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/XForm_FinalAdj` — `xform`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../../../../ResHandle03Scale")`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/output0` — `output` [display, render]
- inputs: 0 ← `XForm_FinalAdj`
- parms: `outputidx` = 0

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1` (19 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/curve2` — `curve`
- extra files (locked/stashed data?): curve2.data
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "-0.25,0,0 -0.25,0,0.075 -0.25,0,0.075 -0.25,0,0.075 -0.25,0,0.075 -0.25,0,0.125 -0.2,0,0.125 -0.1,0,0.125 -0.1,0,0.125 -0.1,0,0.125 -0.1,0,0.125 -0.075,0,0.125 -0.075,0,0.15 -0.075,0,0.175 -0.075,0,0.375 -0.075,0,0.375 -0.075,0,0.375 -0.075,0,0.375 -0.225,0,0.375 -0.225,0,0.375 -0.225,0,0.375 -0.225,0,0.375 -0.275,0,0.375 -0.275,0,0.425 -0.275,0,0.425 -0.275,0,0.425 -0.275,0,0.425 -0.5,0,0.425 -0.5,0,0.5 -0.5,0,0.5 -0.5,0,0.5 -0.5,0,0.5 -0.55,0,0.5 -0.55,0,0.55 -0.5,0,0.55 -0.5,0,0.55 -0.5,0,0.55 -0.5,0,0.55 -0.5,0,0.75 -0.25,0,0.825 -0.1,0,0.825 -0.1,0,0.825 -0.1,0,0.825 -0.1,0,0.825 -0.1,0,0.85 -0.075,0,0.85 -0.075,0,0.825 -0.075,0,0.825 -0.075,0,0.825 -0.075,0,0.825 0,0,0.825 " · `close` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/edit6` — `edit`
- inputs: 0 ← `curve2`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 44-45 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 0.6318275608548541 1 1 · `p` = -0.15000000596046448 0 0.8500000238418579 · `leadislandhint` = 45 · `distmetric` = "surface"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/revolve1` — `revolve::2.0`
- inputs: 0 ← `edit6`
- parms: `sepparm3` =  · `dir` = 0 0 1 · `divs` = 40 · `sepparm` =  · `sepparm2` =  · `uv_folder` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/carve3` — `carve`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.9 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/edit5` — `edit`
- inputs: 0 ← `carve3`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 167 · `grouptype` = "points" · `t` = 0.007365405559539795 -0.0033994317054748535 0 · `s` = 1 1 1 · `p` = -0.5574795007705688 0.17787450551986694 0.550000011920929 · `leadislandhint` = 167 · `distmetric` = "surface"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/copy1` — `copyxform`
- inputs: 0 ← `edit5`
- parms: `sourcegroup` = "" · `sourcegrouptype` = "guess" · `ncy` = 10 · `pack` = "off" · `pivot` = "centroid" · `viewportlod` = "full" · `rOrd` = "xyz" · `t` = 0 0 0 · `r` = 0 0 36 · `s` = 1 1 1 · `shear` = 0 0 0 · `p` = 0 0 0 · `newgroups` = "off" · `newgroupprefix` = copyGroup · `docopyattrib` = "off" · `copyattrib` = copynum

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/join1` — `join`
- inputs: 0 ← `copy1`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 1 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/subnet10` — `subnet`
- inputs: 0 ← `join1`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `subnet10`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/seam1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 120

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `seam1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = seam1 · `alignments` = 0 · `layoutseamgroup` = seam1 · `lalignments` = 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/normal6` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/attribdelete2` — `attribdelete`
- inputs: 0 ← `normal6`
- parms: `dtldel` = *

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/transform1` — `xform`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorHandle_03

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../../color2r")` ƒ`ch("../../../../../../color2g")` ƒ`ch("../../../../../../color2b")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/subnet10` (8 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/subnet10/convert2` — `convert` [display, render]
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/subnet10/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=160)]: `group` = "p82-83-84-85-86-87-88-89-90-91-92-93-94-95-96-97-98-99-100-101-102-103-104-105-106-107-108-109-110-111-112-113-114-115-116-117-118-119-120-121-122 p123-124-125-126-127-128-129-130-131-132-133-134-135-136-137-138-139-140-141-142-143-144-145-146-147-148-149-150-151-152-153-154-155-156-157-158-159-160-161-162-163 p205-206-207-208-209-210-211-212-213-214-215-216-217-218-219-220-221-222-223-224-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245 p246-247-248-249-250-251-252-253-254-255-256-257-258-259-260-261-262-263-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278-279-280-281-282-283-284-285-286 p287-288-289-290-291-292-293-294-295-296-297-298-299-300-301-302-303-304-305-306-307-308-309-310-311-312-313-314-315-316-317-318-319-320-321-322-323-324-325-326-327 p369-370-371-372-373-374-375-376-377-378-379-380-381-382-383-384-385-386-387-388-389-390-391-392-393-394-395-396-397-398-399-400-401-402-403-404-405-406-407-408-409 p451-452-453-454-455-456-457-458-459-460-461-462-463-464-465-466-467-468-469-470-471-472-473-474-475-476-477-478-479-480-481-482-483-484-485-486-487-488-489-490-491 p492-493-494-495-496-497-498-499-500-501-502-503-504-505-506-507-508-509-510-511-512-513-514-515-516-517-518-519-520-521-522-523-524-525-526-527-528-529-530-531-532"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/subnet10/fuse5` — `fuse::2.0` [template]
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/subnet10/dissolve3` — `dissolve::2.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=160)]: `group` = "p139-138-137-136-135-134-133-132-131-130-129-128-127-126-125-124-123-122-121-120-159-158-157-156-155-154-153-152-151-150-149-148-147-146-145-144-143-142-141-140-139 p57-58-59-60-61-62-63-64-65-66-67-68-69-70-71-72-73-74-75-76-77-78-79-40-41-42-43-44-45-46-47-48-49-50-51-52-53-54-55-56-57 p950-951-952-953-954-955-956-957-958-959-920-921-922-923-924-925-926-927-928-929-930-931-932-933-934-935-936-937-938-939-940-941-942-943-944-945-946-947-948-949-950 p870-871-872-873-874-875-876-877-878-879-840-841-842-843-844-845-846-847-848-849-850-851-852-853-854-855-856-857-858-859-860-861-862-863-864-865-866-867-868-869-870"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/subnet10/dissolve4` — `dissolve::2.0`
- inputs: 0 ← `dissolve3`
- parms [defaults: consensus(n=160)]: `group` = p912-911-910-909-908-907-906-905-904-903-902-901-900-899-898-897-896-895-894-893-892-891-890-889-888-887-886-885-884-883-882-881-880-919-918-917-916-915-914-913-912

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/subnet10/dissolve5` — `dissolve::2.0`
- inputs: 0 ← `dissolve4`
- parms [defaults: consensus(n=160)]: `group` = p950-951-952-953-954-955-956-957-958-959-920-921-922-923-924-925-926-927-928-929-930-931-932-933-934-935-936-937-938-939-940-941-942-943-944-945-946-947-948-949-950

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/subnet10/dissolve6` — `dissolve::2.0`
- inputs: 0 ← `dissolve5`
- parms [defaults: consensus(n=160)]: `group` = p1032-1033-1034-1035-1036-1037-1038-1039-1000-1001-1002-1003-1004-1005-1006-1007-1008-1009-1010-1011-1012-1013-1014-1015-1016-1017-1018-1019-1020-1021-1022-1023-1024-1025-1026-1027-1028-1029-1030-1031-1032

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_003/subnet1/subnet10/dissolve7` — `dissolve::2.0`
- inputs: 0 ← `dissolve6`
- parms [defaults: consensus(n=160)]: `group` = "p129-128-127-126-125-124-123-122-121-120-159-158-157-156-155-154-153-152-151-150-149-148-147-146-145-144-143-142-141-140-139-138-137-136-135-134-133-132-131-130-129 p208-209-210-211-212-213-214-215-216-217-218-219-220-221-222-223-224-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-200-201-202-203-204-205-206-207-208 p248-249-250-251-252-253-254-255-256-257-258-259-260-261-262-263-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278-279-240-241-242-243-244-245-246-247-248 p288-289-290-291-292-293-294-295-296-297-298-299-300-301-302-303-304-305-306-307-308-309-310-311-312-313-314-315-316-317-318-319-280-281-282-283-284-285-286-287-288 p328-329-330-331-332-333-334-335-336-337-338-339-340-341-342-343-344-345-346-347-348-349-350-351-352-353-354-355-356-357-358-359-320-321-322-323-324-325-326-327-328 p488-489-490-491-492-493-494-495-496-497-498-499-500-501-502-503-504-505-506-507-508-509-510-511-512-513-514-515-516-517-518-519-480-481-482-483-484-485-486-487-488 p408-409-410-411-412-413-414-415-416-417-418-419-420-421-422-423-424-425-426-427-428-429-430-431-432-433-434-435-436-437-438-439-400-401-402-403-404-405-406-407-408"

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004` (3 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1` — `subnet` [display, render]

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/XForm_FinalAdj` — `xform`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 180 · `s` = 1 1 1 · `scale` = ƒ`ch("../../../../../ResHandle04Scale")`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/output0` — `output`
- inputs: 0 ← `XForm_FinalAdj`
- parms: `outputidx` = 0

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1` (27 nodes, context Sop)

- dots: __dot1 ← subnet4 0 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4` — `subnet`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/blast1` — `blast`
- inputs: 0 ← `subnet4`
- parms [defaults: consensus(n=1024)]: `group` = 312-323 · `negate` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/blast2` — `blast`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=1024)]: `group` = 312-323 · `negate` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/fuse2` — `fuse::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/seam1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p129-117-105-93-9 p14-38-50-62-74-26 p9-8-7-6-5-4-3-2-1-0-11-10-9 p182-158 p218-326-314-302-290-278-266-254-242-230-194-206-182 p158-170-141-153 p3-87-99-111-123 p9-14" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `seam1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = seam1 · `alignments` = 28 · `layoutseamgroup` = seam1 · `lalignments` = 0 · `align_group0` = "63v2-3 64v2-3 65v2-3 66v2-3 67v2-3 68v2-3 75v0-1 76v0-1 77v0-1 78v0-1 79v0-1 80v0-1 " · `align_axis0` = "uaxis" · `align_group1` = "63v1-2 64v0 64v3 75v1-2 76v0 76v3 87v1-2 88v0 88v3 99v1-2 100v0 100v3 " · `align_axis1` = "vaxis" · `align_group2` = "75v2-3 76v2-3 77v2-3 78v2-3 79v2-3 80v2-3 87v0-1 88v0-1 89v0-1 90v0-1 91v0-1 92v0-1 " · `align_axis2` = "uaxis" · `align_group3` = "87v2-3 88v2-3 89v2-3 90v2-3 91v2-3 92v2-3 99v0-1 100v0-1 101v0-1 102v0-1 103v0-1 104v0-1 " · `align_axis3` = "uaxis" · `align_group4` = "63v0-1 64v0-1 65v0-1 66v0-1 67v0-1 68v0-1 " · `align_axis4` = "uaxis" · `align_group5` = "65v1-2 66v0 66v3 77v1-2 78v0 78v3 89v1-2 90v0 90v3 101v1-2 102v0 102v3 " · `align_axis5` = "vaxis" · `align_group6` = "67v1-2 68v0 68v3 79v1-2 80v0 80v3 91v1-2 92v0 92v3 103v1-2 104v0 104v3 " · `align_axis6` = "vaxis" · `align_group7` = "63v0 63v3 75v0 75v3 87v0 87v3 99v0 99v3 " · `align_axis7` = "vaxis" · `align_group8` = "68v1-2 80v1-2 92v1-2 104v1-2 " · `align_axis8` = "vaxis" · `align_group9` = "12v2-3 13v2-3 14v2 15v2-3 16v2-3 17v2-3 18v2-3 19v2-3 20v2-3 21v2-3 22v2-3 23v2-3 24v0-1 25v0-1 26v1 27v0-1 28v0-1 29v0-1 30v0-1 31v0-1 32v0-1 33v0-1 34v0-1 35v0-1 " · `align_axis9` = "vaxis" · `align_group10` = "36v2-3 37v2-3 38v2 39v2-3 40v2-3 41v2-3 42v2-3 43v2-3 44v2-3 45v2-3 46v2-3 47v2-3 48v0-1 49v0-1 50v1 51v0-1 52v0-1 53v0-1 54v0-1 55v0-1 56v0-1 57v0-1 58v0-1 59v0-1 " · `align_axis10` = "vaxis" · `align_group11` = "0v0-1 1v0-1 2v1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 300v0-1 301v0-1 302v0-1 303v0-1 304v0-1 305v0-1 306v0-1 307v0-1 308v0 309v0-1 310v0-1 311v0-1 " · `align_axis11` = "vaxis" · `align_group12` = "300v2-3 301v2-3 302v2-3 303v2-3 304v2-3 305v2-3 306v2-3 307v2-3 308v3 309v2-3 310v2-3 311v2-3 " · `align_axis12` = "vaxis" · `align_group13` = "84v2-3 85v2-3 86v2-3 93v2-3 94v2-3 95v2-3 96v0-1 97v0-1 98v0-1 105v0-1 106v0-1 107v0-1 " · `align_axis13` = "uaxis" · `align_group14` = "60v1-2 61v0 61v3 72v1-2 73v0 73v3 84v1-2 85v0 85v3 96v1-2 97v0 97v3 " · `align_axis14` = "vaxis" · `align_group15` = "60v2-3 61v2-3 62v2-3 69v2-3 70v2-3 71v2-3 72v0-1 73v0-1 74v0-1 81v0-1 82v0-1 83v0-1 " · `align_axis15` = "uaxis" · `align_group16` = "72v2-3 73v2-3 74v2-3 81v2-3 82v2-3 83v2-3 84v0-1 85v0-1 86v0-1 93v0-1 94v0-1 95v0-1 " · `align_axis16` = "uaxis" · `align_group17` = "60v0-1 61v0-1 62v0-1 69v0-1 70v0-1 71v0-1 " · `align_axis17` = "uaxis" · `align_group18` = "61v1-2 62v0 62v3 73v1-2 74v0 74v3 85v1-2 86v0 86v3 97v1-2 98v0 98v3 " · `align_axis18` = "vaxis" · `align_group19` = "62v1-2 74v1-2 86v1-2 98v1-2 " · `align_axis19` = "vaxis" · `align_group20` = "69v0 69v3 81v0 81v3 93v0 93v3 105v0 105v3 " · `align_axis20` = "vaxis" · `align_group21` = "69v1-2 70v0 70v3 81v1-2 82v0 82v3 93v1-2 94v0 94v3 105v1-2 106v0 106v3 " · `align_axis21` = "vaxis" · `align_group22` = "144v2-3 145v2-3 146v2-3 147v2-3 148v2-3 149v2-3 150v2-3 151v2-3 152v2-3 153v2-3 154v2-3 155v2-3 156v0-1 157v0-1 158v0-1 159v0-1 160v0-1 161v0-1 162v0-1 163v0-1 164v0-1 165v0-1 166v0-1 167v0-1 " · `align_axis22` = "vaxis" · `align_group23` = "132v2-3 133v2-3 134v2-3 135v2-3 136v2-3 137v2-3 138v2-3 139v2-3 140v2-3 141v2-3 142v2-3 143v2-3 144v0-1 145v0-1 146v0-1 147v0-1 148v0-1 149v0-1 150v0-1 151v0-1 152v0-1 153v0-1 154v0-1 155v0-1 " · `align_axis23` = "vaxis" · `align_group24` = "216v2-3 217v2-3 218v2-3 219v2-3 220v2-3 221v2-3 222v2-3 223v2-3 224v2-3 225v2-3 226v2-3 227v2-3 228v0-1 229v0-1 230v0-1 231v0-1 232v0-1 233v0-1 234v0-1 235v0-1 236v0-1 237v0-1 238v0-1 239v0-1 " · `align_axis24` = "vaxis" · `align_group25` = "180v2-3 181v3 182v2-3 183v2-3 184v2-3 185v2-3 186v2-3 187v2-3 188v2-3 189v2-3 190v2-3 191v2-3 192v0-1 193v0 194v0-1 195v0-1 196v0-1 197v0-1 198v0-1 199v0-1 200v0-1 201v0-1 202v0-1 203v0-1 " · `align_axis25` = "vaxis" · `align_group26` = "252v2-3 253v3 254v2-3 255v2-3 256v2-3 257v2-3 258v2-3 259v2-3 260v2-3 261v2-3 262v2-3 263v2-3 264v0-1 265v0 266v0-1 267v0-1 268v0-1 269v0-1 270v0-1 271v0-1 272v0-1 273v0-1 274v0-1 275v0-1 " · `align_axis26` = "vaxis" · `align_group27` = "276v2-3 277v3 278v2-3 279v2-3 280v2-3 281v2-3 282v2-3 283v2-3 284v2-3 285v2-3 286v2-3 287v2-3 288v0-1 289v0 290v0-1 291v0-1 292v0-1 293v0-1 294v0-1 295v0-1 296v0-1 297v0-1 298v0-1 299v0-1 " · `align_axis27` = "vaxis"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/merge4` — `merge`
- inputs: 0 ← `uvflatten1`; 1 ← `uvunwrap2`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/transform1` — `xform`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0605397544503212 -3.6213785409924815e-5 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 0.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0.028 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/attribdelete1` — `attribdelete`
- inputs: 0 ← `transform5`
- parms: `dtldel` = *

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1061)]: `group1` = seam1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subdivide1` — `subdivide`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=19)]: `subdivide` = "" · `creases` = "" · `algorithm` = "osdcc" · `iterations` = 1 · `overridecrease` = "off" · `creaseweight` = 0 · `outputcrease` = "off" · `outcreasegroup` = creases · `closeholes` = "pull" · `surroundpoly` = "edges" · `bias` = 1 · `updatenmls` = "on" · `smoothvertex` = "on" · `consisttopology` = "off" · `linearcreases` = "off" · `buildpolysoups` = "off" · `indepcurves` = "off" · `removeholes` = "on" · `vtxboundary` = "corner" · `fvarlinear` = "corner1" · `creasemethod` = "uniform" · `trianglesubd` = "catclark"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `subdivide1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.0010823337448465462 · `filletshape` = "round" · `divisions` = 2

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/transform6` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../../../../../ResHandle04Scale")`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/groupdelete2` — `groupdelete`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorHandle_04

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/normal1` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../../ResHandle4colorr")` ƒ`ch("../../../../../../ResHandle4colorg")` ƒ`ch("../../../../../../ResHandle4colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4` (22 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.025 · `height` = 0.2 · `cols` = 12

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/transform10` — `xform`
- inputs: 0 ← `tube2`
- parms [defaults: consensus(n=3618)]: `t` = -0.5064381957054138 1.0437554121017456 0.10000000149011612 · `r` = 0 90 0 · `s` = 0.6666594637460663 0.6666594637460663 0.6666594637460663 · `scale` = 0.858

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2` — `subnet`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/edit3` — `edit`
- inputs: 0 ← `transform10`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0-11 · `grouptype` = "points" · `t` = -0.09466126561164856 0 0 · `s` = 1 1 1 · `p` = -0.4492388069629669 1.0437554121017456 0.10000000149011612 · `leadislandhint` = 11 · `distmetric` = "surface"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = 0 · `dist` = 0.009171366691589355 · `inset` = 0 · `divs` = 2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = 13 · `dist` = 0.09291034936904907 · `inset` = 0.0041 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = 37 · `dist` = 0.01017877459526062 · `inset` = 0 · `divs` = 2 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = 49 · `dist` = 0.03341403603553772 · `inset` = 0 · `divs` = 10 · `spinetype` = "curved" · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `thicknessramp` = 4 · `thicknessramp2pos` = 0.12978056073188782 · `thicknessramp2value` = 0.6551724076271057 · `thicknessramp3pos` = 0.6921629905700684 · `thicknessramp3value` = 1 · `thicknessramp4pos` = 0.9943573474884033 · `thicknessramp4value` = 0.43103447556495667

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/edit4` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = p42-43-44-45-46-47-36-37-38-39-40-41-42 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1.1252702978332896 1.1252702978332896 1.1252702978332896 · `p` = -0.5393143892288208 1.0437554121017456 0.10000000149011612 · `leadislandhint` = p41-42 · `distmetric` = "surface"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/merge4` — `merge`
- inputs: 0 ← `subnet2`; 1 ← `edit4`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=160)]: `group` = "p32-33-34-35-24-25-26-27-28-29-30-31-32 p3-2-1-0-11-10-9-8-7-6-5-4-3"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/blast1` — `blast`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=1024)]: `group` = 109 · `negate` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=744)]: `splitloc` = "296v2 298v2" · `pathtype` = "shortest"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "314v9 314v1" · `pathtype` = "shortest"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "314v7 314v1" · `pathtype` = "shortest"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "315v5 315v1" · `pathtype` = "shortest"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "316v3 316v1" · `pathtype` = "shortest"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "55v2 57v2" · `pathtype` = "shortest"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "319v9 319v1" · `pathtype` = "shortest"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "319v7 319v1" · `pathtype` = "shortest"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "320v5 320v1" · `pathtype` = "shortest"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/polysplit10` — `polysplit::2.0` [display, render]
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = "321v3 321v1" · `pathtype` = "shortest"

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2` (13 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 1 1 · `radscale` = 0.025 · `height` = 0.2 · `cols` = 12

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/transform1` — `xform`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3618)]: `t` = -0.5706788897514343 1.0437554121017456 0 · `r` = 0 0 0 · `s` = 0.6666594637460663 0.6666594637460663 0.6666594637460663 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = 0 · `dist` = 0.030665725469589233 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = 13 · `dist` = 0.02957458794116974 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = 25 · `dist` = 0.05642560124397278 · `inset` = 0 · `divs` = 5 · `spinetype` = "curved" · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off" · `thicknessramp` = 3 · `thicknessramp1value` = 0.5517241358757019 · `thicknessramp2pos` = 0.3816872537136078 · `thicknessramp3pos` = 1 · `thicknessramp3value` = 0.36206895112991333

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/blast1` — `blast`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=1024)]: `group` = 0 · `negate` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/edit3` — `edit`
- inputs: 0 ← `blast1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 12-23 · `grouptype` = "points" · `t` = 0 0 0.10825902223587036 · `s` = 1 1 1 · `p` = -0.5706788897514343 1.0437554121017456 -0.06666594743728638 · `leadislandhint` = 23 · `distmetric` = "surface"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = "p13-12 p14-13 p15-14 p16-15 p17-16 p18-17 p19-18 p20-19 p21-20 p22-21 p23-22 p12-23" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.0025519616901874542 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/edit4` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "97e2 98e2 99e2 100e2 101e2 102e2 103e2 104e2 105e2 106e2 107e2 108e2 " · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 2.339798788498011 2.339798788498011 2.339798788498011 · `p` = -0.5706788897514343 1.0437554121017456 0.03904111310839653 · `leadislandhint` = "108e2 " · `distmetric` = "surface"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = "97e2 98e2 99e2 100e2 101e2 102e2 103e2 104e2 105e2 106e2 107e2 108e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 -0.004315368831203155 · `scale` = 1.0724275371635372 1.072427537163537 1.0724275371635374 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2149)]: `group` = "109e2 110e2 111e2 112e2 113e2 114e2 115e2 116e2 117e2 118e2 119e2 120e2 " · `dist` = 0.0021134708211362095 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.03839284457768052 -0.07021941698248035 -0.008918788351550046 · `scale` = 1.0672756953386577 1.0672756953386577 1.0672756953386577 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = "121e2 122e2 123e2 124e2 125e2 126e2 127e2 128e2 129e2 130e2 131e2 132e2 " · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.0033694766461849213 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_004/subnet1/subnet4/subnet2/transform5` — `xform` [display, render]
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=3618)]: `t` = 0.005187809467315674 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001` (34 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 5 · `closedall` = "off" · `usept0` = "on" · `pt0` = ƒ`ch("../../../../../RS_01_StemWidth")*0.5` 0 0 · `pt1` = ƒ`ch("pt0x")` 0 ƒ`ch("../../../../../RS_01_StemLength")` · `pt2` = 0.05 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` 0 ƒ`ch("pt2z")+.03` · `pt4` = 0 0 ƒ`ch("pt3z")`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=385)]: `group` = 3 · `grouptype` = "points" · `offset` = ƒ`ch("../../../../../RS_01_FrontBevelSize")` · `filletshape` = ƒ`ch("../../../../../RS_01_FrontBevelShape")` · `divisions` = ƒ`ch("../../../../../RS_01_divisions")`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=385)]: `group` = 2 · `grouptype` = "points" · `offset` = ƒ`ch("../../../../../RS_01_BackBevelSize")` · `filletshape` = ƒ`ch("../../../../../RS_01_BackBevelShape")` · `divisions` = ƒ`ch("../../../../../divisions")`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/revolve1` — `revolve::2.0`
- inputs: 0 ← `polybevel2`
- parms: `sepparm3` =  · `dir` = 0 0 1 · `divs` = 44 · `sepparm` =  · `sepparm2` =  · `uv_folder` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/reverse1` — `reverse`
- inputs: 0 ← `revolve1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/fuse1` — `fuse::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/delete1` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = ƒ`ch("../../../../../RS_01_BackplateBevel")` · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../polyextrude1/inset")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/merge1` — `merge`
- inputs: 0 ← `fuse1`; 1 ← `polyextrude2`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/transform1` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/bound1` — `bound`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/delete2` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/reverse2` — `reverse`
- inputs: 0 ← `delete2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/transform2` — `xform`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1.2 3 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/transform3` — `xform`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/DoorKnob` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 -0.05 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/BackPlate` — `groupcreate`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/merge2` — `merge`
- inputs: 0 ← `DoorKnob`; 1 ← `BackPlate`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/switch_AddBackplate` — `switch` [display, render]
- inputs: 0 ← `DoorKnob`; 1 ← `merge2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../RS_01_AddBackPlate")`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/transform5` — `xform`
- inputs: 0 ← `switch_AddBackplate`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/normal1` — `normal`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/color1` — `color`
- inputs: 0 ← `uvlayout1`
- parms: `group` = DorrKnob · `class` = 3 · `color` = ƒ`ch("../../../../../RS_01_DoorKnobColorr")` ƒ`ch("../../../../../RS_01_DoorKnobColorg")` ƒ`ch("../../../../../RS_01_DoorKnobColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/color2` — `color`
- inputs: 0 ← `color1`
- parms: `group` = BackPlate · `class` = 3 · `color` = ƒ`ch("../../../../../RS_01_BackplateColorr")` ƒ`ch("../../../../../RS_01_BackplateColorg")` ƒ`ch("../../../../../RS_01_BackplateColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=1061)]: `group1` = patch

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/name1` — `name`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=46)]: `namefromgroupmask` = * · `group1` = BackPlate · `name1` = Backplate

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `name1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_001/output0` — `output`
- inputs: 0 ← `groupdelete2`
- parms: `outputidx` = 0

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002` (22 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HandleBackplateOut

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HandleStemOut

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../CreateHandleOut

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/merge3` — `merge`
- inputs: 0 ← `object_merge2`; 1 ← `object_merge1`; 2 ← `object_merge6`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/transform1` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/normal1` — `normal`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = ƒ`ch("../../../../../ResHandle02CuspAngle")` · `origifzero` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/switch1` — `switch`
- inputs: 0 ← `uvunwrap1`; 1 ← `attribdelete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../UVLayoutOn")`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorHandle_02

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/color1` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../ResHandle02Colorr")` ƒ`ch("../../../../../ResHandle02Colorg")` ƒ`ch("../../../../../ResHandle02Colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../../../ResHandle02StemRadius")` · `order` = 4 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate` — `subnet`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/HandleBackplateOut` — `null`
- inputs: 0 ← `CreateBackplate`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem` — `subnet`
- inputs: 0 ← `circle1`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/HandleStemOut` — `null`
- inputs: 0 ← `CreateHandleStem`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HandleStemOut

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle` — `subnet`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleOut` — `null`
- inputs: 0 ← `CreateHandle`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate` (15 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateHandleStem/CoreCircleout

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/transform11` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/transform7` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.02232041279785335 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/merge4` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `transform11`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.005 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.002 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.3 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/skin1` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/transform12` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.0059561654925346375 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.005 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/merge5` — `merge`
- inputs: 0 ← `transform11`; 1 ← `transform7`; 2 ← `transform8`; 3 ← `transform9`; 4 ← `transform10`; 5 ← `transform12`; 6 ← `transform13`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/skin3` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/merge6` — `merge`
- inputs: 0 ← `skin1`; 1 ← `skin3`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/convert1` — `convert`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../../../ResHandle02Resolution")` · `divv` = ƒ`ch("../../../../../../ResHandle02Resolution")` · `orderu` = 4

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateBackplate/output0` — `output` [display, render]
- inputs: 0 ← `convert1`
- parms: `outputidx` = 0

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem` (17 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/CoreCircleout` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/transform6` — `xform`
- inputs: 0 ← `CoreCircleout`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../../../../../ResHandle02StemLength")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/merge3` — `merge`
- inputs: 0 ← `CoreCircleout`; 1 ← `transform6`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/skin2` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/HandleStemHandleStart` — `null`
- inputs: 0 ← `transform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/transform1` — `xform`
- inputs: 0 ← `HandleStemHandleStart`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 180 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/carve1` — `carve`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "on" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/transform15` — `xform`
- inputs: 0 ← `HandleStemHandleStart`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`ch("../../../../../../ResHandle02HandleThickness")` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/HandleStemTerminator` — `null`
- inputs: 0 ← `transform15`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/transform2` — `xform`
- inputs: 0 ← `HandleStemTerminator`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 180 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/carve2` — `carve`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "on" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/merge1` — `merge`
- inputs: 0 ← `carve1`; 1 ← `carve2`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/skin3` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/merge4` — `merge`
- inputs: 0 ← `skin2`; 1 ← `skin3`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/convert1` — `convert`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../../../ResHandle02Resolution")` · `divv` = 0 · `orderu` = 4

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/reverse3` — `reverse`
- inputs: 0 ← `convert1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandleStem/output0` — `output` [display, render]
- inputs: 0 ← `reverse3`
- parms: `outputidx` = 0

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle` (46 nodes, context Sop)

- dots: __dot1 ← object_merge4 0 1

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateHandleStem/HandleStemHandleStart

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/ends1` — `ends`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/carve1` — `carve`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "on" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateHandleStem/HandleStemTerminator

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/ends2` — `ends`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=70)]: `closeu` = "unroll"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/carve2` — `carve`
- inputs: 0 ← `ends2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0.25 · `secondu` = "on" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/transform16` — `xform`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-ch("../../../../../../ResHandle02HandleLength")` 0 0 · `r` = 0 0 0 · `s` = ƒ`ch("../../../../../../ResHandle02HandleFrontRoundness")` 1 1 · `scale` = ƒ`ch("../../../../../../ResHandle02HandleFrontScale")` · `p` = ƒ`$XMIN` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/merge7` — `merge`
- inputs: 0 ← `carve1`; 1 ← `transform16`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/skin4` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HandleBackOut

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/reverse5` — `reverse`
- inputs: 0 ← `object_merge1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/merge8` — `merge`
- inputs: 0 ← `reverse5`; 1 ← `(__dot1)`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/transform17` — `xform`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`ch("../transform16/tx")` 0 0 · `r` = 0 0 0 · `s` = ƒ`ch("../transform16/sx")0000000000000001` 1 1 · `scale` = ƒ`ch("../transform16/scale")` · `p` = ƒ`$XMIN` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/merge9` — `merge`
- inputs: 0 ← `carve2`; 1 ← `transform17`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/skin5` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/HandleFrontOut` — `null`
- inputs: 0 ← `skin5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/HandleBackOut` — `null`
- inputs: 0 ← `skin4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/object_merge4` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HandleFrontOut

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides` — `subnet`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/HandleSidesOut` — `null`
- inputs: 0 ← `CreateHandleSides`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/merge4` — `merge`
- inputs: 0 ← `merge8`; 1 ← `HandleSidesOut`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/object_merge8` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateHandleStem/HandleStemTerminator

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/convert3` — `convert`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../../../ResHandle02Resolution")` · `divv` = 0 · `orderu` = 4

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/object_merge9` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../HandleKeyHole

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/merge11` — `merge`
- inputs: 0 ← `convert3`; 1 ← `object_merge9`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/output0` — `output` [display, render]
- inputs: 0 ← `merge11`
- parms: `outputidx` = 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/transform1` — `xform`
- inputs: 0 ← `object_merge8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.8 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.005 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/merge1` — `merge`
- inputs: 0 ← `object_merge8`; 1 ← `transform1`; 2 ← `transform2`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/convert2` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../../../ResHandle02Resolution")` · `divv` = ƒ`ch("../../../../../../ResHandle02Resolution")` · `orderu` = 4

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/ends3` — `ends`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=70)]: `closeu` = "sameclosure"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/convert1` — `convert`
- inputs: 0 ← `ends3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../../../ResHandle02Resolution")` · `divv` = ƒ`ch("../../../../../../ResHandle02Resolution")` · `orderu` = 4

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/FaceOut` — `null`
- inputs: 0 ← `convert1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "xy" · `size` = ƒ`bbox("../FaceOut", D_XSIZE)*0.15` ƒ`bbox("../FaceOut", D_YSIZE)* 0.65` · `t` = ƒ`centroid("../FaceOut", D_X)` ƒ`centroid("../FaceOut", D_Y)` ƒ`centroid("../FaceOut", D_Z)` · `r` = 0 0 0 · `rows` = 2 · `cols` = 2 · `orderu` = 2 · `orderv` = 2

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/merge12` — `merge`
- inputs: 0 ← `FaceOut`; 1 ← `grid1`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/hole1` — `hole`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=3)]: `group` = "" · `break` = "off" · `dist` = 0.001 · `angle` = 1 · `snap` = "off" · `removeunusedpoints` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.014171512797474861 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/merge13` — `merge`
- inputs: 0 ← `hole1`; 1 ← `polyextrude1`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/merge10` — `merge`
- inputs: 0 ← `convert2`; 1 ← `merge13`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/reverse1` — `reverse`
- inputs: 0 ← `merge10`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/fuse1` — `fuse::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.0005 · `filletshape` = "round" · `divisions` = 3

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/HandleKeyHole` — `null`
- inputs: 0 ← `polybevel1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/convert4` — `convert`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../../../../../../ResHandle02Resolution")` · `divv` = ƒ`ch("../../../../../../ResHandle02Resolution")` · `orderu` = 4

### Network `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides` (22 nodes, context Sop)


#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../HandleBackOut

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/carve3` — `carve`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/null1` — `null`
- inputs: 0 ← `carve3`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/object_merge3` — `object_merge` [display, render]
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../HandleFrontOut

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/carve4` — `carve`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=386)]: `firstu` = "on" · `domainu1` = 0 · `secondu` = "on" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/null2` — `null`
- inputs: 0 ← `carve4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/merge10` — `merge`
- inputs: 0 ← `null1`; 1 ← `null2`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/knife1` — `knife`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=1007)]: `knifeop` = "above" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/knife2` — `knife`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 0 1 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/skin6` — `skin`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/skin7` — `skin`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/reverse4` — `reverse`
- inputs: 0 ← `skin6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/merge11` — `merge`
- inputs: 0 ← `reverse4`; 1 ← `skin7`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/carve5` — `carve`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/null3` — `null`
- inputs: 0 ← `carve5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/carve6` — `carve`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 1 · `firstv` = "off" · `domainv1` = 0.25 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/null4` — `null`
- inputs: 0 ← `carve6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/merge12` — `merge`
- inputs: 0 ← `null4`; 1 ← `null3`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/skin8` — `skin`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/reverse6` — `reverse`
- inputs: 0 ← `skin8`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/merge4` — `merge`
- inputs: 0 ← `merge11`; 1 ← `reverse6`

#### `/Parts/DoorHandles/DoorHandlesResidential/RS_DoorHandle_002/CreateHandle/CreateHandleSides/output0` — `output`
- inputs: 0 ← `merge4`
- parms: `outputidx` = 0

### Network `/Parts/DoorHandles/PullBars` (4 nodes, context Sop)


#### `/Parts/DoorHandles/PullBars/PullBar_001` — `subnet` [display, render]

#### `/Parts/DoorHandles/PullBars/PB_OUT_01` — `null`
- inputs: 0 ← `PullBar_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/PullBars/PullBar_002` — `subnet`

#### `/Parts/DoorHandles/PullBars/PB_OUT_02` — `null`
- inputs: 0 ← `PullBar_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Parts/DoorHandles/PullBars/PullBar_001` (31 nodes, context Sop)


#### `/Parts/DoorHandles/PullBars/PullBar_001/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0 ƒ`ch("../../../../../PB_01_PullBarDepth")` · `pt2` = 0 ƒ`ch("../../../../../PB_01_PullBarLength")` ƒ`ch("pt1z")` · `pt3` = 0 ƒ`ch("../../../../../PB_01_PullBarLength")` 0

#### `/Parts/DoorHandles/PullBars/PullBar_001/transform1` — `xform`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/PullBars/PullBar_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=385)]: `group` = "1 2" · `grouptype` = "points" · `offset` = ƒ`ch("../../../../../PB_01_offset")` · `filletshape` = ƒ`ch("../../../../../PB_01_filletshape")` · `divisions` = ƒ`ch("../../../../../PB_01_divisions")`

#### `/Parts/DoorHandles/PullBars/PullBar_001/switch_AddBevels` — `switch`
- inputs: 0 ← `transform1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../PB_01_AddBevels")`

#### `/Parts/DoorHandles/PullBars/PullBar_001/transform2` — `xform`
- inputs: 0 ← `switch_AddBevels`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 90 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/PullBars/PullBar_001/switch_Orientation` — `switch`
- inputs: 0 ← `switch_AddBevels`; 1 ← `transform2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../PB_01_Orientation")`

#### `/Parts/DoorHandles/PullBars/PullBar_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../../../PB_01_MainTubeRad")` · `order` = 4 · `divs` = 22 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/DoorHandles/PullBars/PullBar_001/sweep1` — `sweep::2.0`
- inputs: 0 ← `switch_Orientation`; 1 ← `circle1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Parts/DoorHandles/PullBars/PullBar_001/reverse3` — `reverse`
- inputs: 0 ← `sweep1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/PullBars/PullBar_001/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PullBar

#### `/Parts/DoorHandles/PullBars/PullBar_001/normal1` — `normal`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = ƒ`ch("../../../../../cuspangle")` · `origifzero` = "on"

#### `/Parts/DoorHandles/PullBars/PullBar_001/color2` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../PB_01_HandleColorr")` ƒ`ch("../../../../../PB_01_HandleColorg")` ƒ`ch("../../../../../PB_01_HandleColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/DoorHandles/PullBars/PullBar_001/OUT` — `null`
- inputs: 0 ← `color2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/PullBars/PullBar_001/bound1` — `bound`
- inputs: 0 ← `OUT`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/Parts/DoorHandles/PullBars/PullBar_001/delete1` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/DoorHandles/PullBars/PullBar_001/reverse1` — `reverse`
- inputs: 0 ← `delete1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/PullBars/PullBar_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = -0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/PullBars/PullBar_001/reverse2` — `reverse`
- inputs: 0 ← `polyextrude1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/PullBars/PullBar_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../../PB_01_PlateDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/PullBars/PullBar_001/transform3` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1+ch("../../../../../PB_01_ScaleAdjX")` ƒ`1+ch("../../../../../PB_01_ScaleAdjY")` 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorHandles/PullBars/PullBar_001/EdgeBev1` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Parts/DoorHandles/PullBars/PullBar_001/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = ƒ`ch("../../../../../PB_01_offset2")` · `filletshape` = ƒ`ch("../../../../../PB_01_filletshape2")` · `divisions` = ƒ`ch("../../../../../PB_01_divisions2")`

#### `/Parts/DoorHandles/PullBars/PullBar_001/switch_AddBackplateBevels` — `switch`
- inputs: 0 ← `EdgeBev1`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../PB_01_AddBackplate")`

#### `/Parts/DoorHandles/PullBars/PullBar_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `switch_AddBackplateBevels`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/DoorHandles/PullBars/PullBar_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/DoorHandles/PullBars/PullBar_001/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Backplate

#### `/Parts/DoorHandles/PullBars/PullBar_001/normal2` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = ƒ`ch("../../../../../PB_01_cuspangle2")` · `origifzero` = "on"

#### `/Parts/DoorHandles/PullBars/PullBar_001/color3` — `color`
- inputs: 0 ← `normal2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../PB_01_BackplateColorr")` ƒ`ch("../../../../../PB_01_BackplateColorg")` ƒ`ch("../../../../../PB_01_BackplateColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/DoorHandles/PullBars/PullBar_001/merge1` — `merge`
- inputs: 0 ← `OUT`; 1 ← `color3`

#### `/Parts/DoorHandles/PullBars/PullBar_001/switch_AddBackplate` — `switch`
- inputs: 0 ← `OUT`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../PB_01_AddBackplate")`

#### `/Parts/DoorHandles/PullBars/PullBar_001/output0` — `output` [display, render]
- inputs: 0 ← `switch_AddBackplate`
- parms: `outputidx` = 0

### Network `/Parts/DoorHandles/PullBars/PullBar_002` (34 nodes, context Sop)


#### `/Parts/DoorHandles/PullBars/PullBar_002/add2` — `add`
- parms [defaults: consensus(n=450)]: `points` = 6 · `closedall` = "off" · `usept0` = "on" · `pt1` = 0 0 ƒ`ch("../../../../../PB_01_PullBarDepth")` · `pt2` = ƒ`-ch("pt1z")` 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` ƒ`ch("../../../../../PB_01_PullBarLength")` ƒ`ch("pt1z")` · `pt4` = 0 ƒ`ch("../../../../../PB_01_PullBarLength")` ƒ`ch("pt1z")` · `pt5` = 0 ƒ`ch("../../../../../PB_01_PullBarLength")` 0

#### `/Parts/DoorHandles/PullBars/PullBar_002/transform1` — `xform`
- inputs: 0 ← `add2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/PullBars/PullBar_002/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=385)]: `group` = "1 2 3 4" · `grouptype` = "points" · `offset` = ƒ`ch("../../../../../PB_01_offset")` · `filletshape` = ƒ`ch("../../../../../PB_01_filletshape")` · `divisions` = ƒ`ch("../../../../../PB_01_divisions")`

#### `/Parts/DoorHandles/PullBars/PullBar_002/switch_AddBevels` — `switch`
- inputs: 0 ← `transform1`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../PB_01_AddBevels")`

#### `/Parts/DoorHandles/PullBars/PullBar_002/transform2` — `xform`
- inputs: 0 ← `switch_AddBevels`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 90 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorHandles/PullBars/PullBar_002/switch_Orientation` — `switch`
- inputs: 0 ← `switch_AddBevels`; 1 ← `transform2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../PB_01_Orientation")`

#### `/Parts/DoorHandles/PullBars/PullBar_002/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../../../PB_01_MainTubeRad")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/DoorHandles/PullBars/PullBar_002/sweep1` — `sweep::2.0`
- inputs: 0 ← `switch_Orientation`; 1 ← `circle1`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Parts/DoorHandles/PullBars/PullBar_002/delete2` — `delete`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3347)]: `group` = "0 5" · `negate` = "keep" · `entity` = "point" · `range` = 0 ƒ`$N`

#### `/Parts/DoorHandles/PullBars/PullBar_002/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = ƒ`ch("../../../../../PB_01_MainTubeRad")` · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/DoorHandles/PullBars/PullBar_002/sweep2` — `sweep::2.0`
- inputs: 0 ← `delete2`; 1 ← `circle2`
- parms [defaults: consensus(n=117)]: `surface_folder` = 2 2 2 · `surfaceshape` = "input" · `cols` = 8 · `endcaptype` = "none" · `applyroll` = "on" · `upvectortype` = "normal" · `useendupvector` = "off" · `computeuvs` = "on" · `overrideexistinguvs` = "off" · `attributes_folder` = 0

#### `/Parts/DoorHandles/PullBars/PullBar_002/bound1` — `bound`
- inputs: 0 ← `sweep2`
- parms [defaults: consensus(n=101)]: `minpad` = 0 0 0 · `maxpad` = 0 0 0

#### `/Parts/DoorHandles/PullBars/PullBar_002/delete1` — `delete`
- inputs: 0 ← `bound1`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/DoorHandles/PullBars/PullBar_002/reverse1` — `reverse`
- inputs: 0 ← `delete1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/PullBars/PullBar_002/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = -0.05 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputside` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/PullBars/PullBar_002/reverse2` — `reverse`
- inputs: 0 ← `polyextrude1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/PullBars/PullBar_002/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`ch("../../../../../PB_01_PlateDepth")` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/Parts/DoorHandles/PullBars/PullBar_002/reverse3` — `reverse`
- inputs: 0 ← `sweep1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/DoorHandles/PullBars/PullBar_002/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PullBar

#### `/Parts/DoorHandles/PullBars/PullBar_002/normal1` — `normal`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = ƒ`ch("../../../../../cuspangle")` · `origifzero` = "on"

#### `/Parts/DoorHandles/PullBars/PullBar_002/color2` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../PB_01_HandleColorr")` ƒ`ch("../../../../../PB_01_HandleColorg")` ƒ`ch("../../../../../PB_01_HandleColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/DoorHandles/PullBars/PullBar_002/OUT` — `null`
- inputs: 0 ← `color2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorHandles/PullBars/PullBar_002/transform3` — `xform`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`1+ch("../../../../../PB_01_ScaleAdjX")` ƒ`1+ch("../../../../../PB_01_ScaleAdjY")` 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorHandles/PullBars/PullBar_002/EdgeBev1` — `groupcreate`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/Parts/DoorHandles/PullBars/PullBar_002/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = ƒ`ch("../../../../../PB_01_offset2")` · `filletshape` = ƒ`ch("../../../../../PB_01_filletshape2")` · `divisions` = ƒ`ch("../../../../../PB_01_divisions2")`

#### `/Parts/DoorHandles/PullBars/PullBar_002/switch_AddBackplateBevels` — `switch`
- inputs: 0 ← `EdgeBev1`; 1 ← `polybevel2`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../PB_01_AddBackplate")`

#### `/Parts/DoorHandles/PullBars/PullBar_002/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `switch_AddBackplateBevels`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/DoorHandles/PullBars/PullBar_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/DoorHandles/PullBars/PullBar_002/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Backplate

#### `/Parts/DoorHandles/PullBars/PullBar_002/normal2` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = ƒ`ch("../../../../../PB_01_cuspangle2")` · `origifzero` = "on"

#### `/Parts/DoorHandles/PullBars/PullBar_002/color3` — `color`
- inputs: 0 ← `normal2`
- parms: `class` = 3 · `color` = ƒ`ch("../../../../../PB_01_BackplateColorr")` ƒ`ch("../../../../../PB_01_BackplateColorg")` ƒ`ch("../../../../../PB_01_BackplateColorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/DoorHandles/PullBars/PullBar_002/merge1` — `merge`
- inputs: 0 ← `OUT`; 1 ← `color3`

#### `/Parts/DoorHandles/PullBars/PullBar_002/switch_AddBackplate` — `switch`
- inputs: 0 ← `OUT`; 1 ← `merge1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../../../PB_01_AddBackplate")`

#### `/Parts/DoorHandles/PullBars/PullBar_002/output0` — `output` [display, render]
- inputs: 0 ← `switch_AddBackplate`
- parms: `outputidx` = 0

### Network `/Parts/DoorPlates` (4 nodes, context Sop)


#### `/Parts/DoorPlates/CreateDoorPlate_001` — `subnet`

#### `/Parts/DoorPlates/DoorPlate_001` — `null`
- inputs: 0 ← `CreateDoorPlate_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_002` — `subnet` [display, render]

#### `/Parts/DoorPlates/DoorPlate_002` — `null`
- inputs: 0 ← `CreateDoorPlate_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Parts/DoorPlates/CreateDoorPlate_001` (30 nodes, context Sop)

- dots: __dot1 ← polyextrude17 0 1

#### `/Parts/DoorPlates/CreateDoorPlate_001/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "-2.5,0,0 -2.5,0.875,0 -2.5,0.875,0 -2.5,0.875,0 -2.5,0.875,0 -2.125,0.875,0 -2.125,0.875,0 -2.125,0.875,0 -2.125,0.875,0 -2.125,0.65,0 -1.875,0.65,0 -0.75,0.65,0 -0.75,0.65,0 -0.75,0.65,0 -0.75,0.65,0 -0.75,0.65,0 -0.469187,0.651299,0 -0.46776,0.652726,0 -0.255146,0.75832,0 -0.00400454,0.803982,0 0.24571,0.759747,0 0.501132,0.625614,0 0.66523,0.447247,0 0.762262,0.251756,0 0.774397,0.199515,0 0.78462,0.150624,0 0.85,0.15,0 0.9,0.15,0 1,0.25,0 1.15,0.25,0 1.325,0.075,0 1.325,0.075,0 1.45,0.025,0 1.45,0.025,0 1.575,0,0 " · `close` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/mirror2` — `mirror`
- inputs: 0 ← `curve1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 0 1 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Parts/DoorPlates/CreateDoorPlate_001/join2` — `join`
- inputs: 0 ← `mirror2`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 1 · `knotmult` = "off" · `proximity` = "on" · `dir` = "ujoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/ends1` — `ends`
- inputs: 0 ← `join2`
- parms [defaults: consensus(n=70)]: `closeu` = "closesharp"

#### `/Parts/DoorPlates/CreateDoorPlate_001/resample1` — `resample`
- inputs: 0 ← `ends1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.05 · `dosegs` = "off" · `segs` = 10

#### `/Parts/DoorPlates/CreateDoorPlate_001/fuse4` — `fuse::2.0`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorPlates/CreateDoorPlate_001/blast9` — `blast`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=1024)]: `group` = "33-59 161-187" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/blast10` — `blast`
- inputs: 0 ← `blast9`
- parms [defaults: consensus(n=1024)]: `group` = "0-17 149-165" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/blast11` — `blast`
- inputs: 0 ← `blast10`
- parms [defaults: consensus(n=1024)]: `group` = "64 66" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/blast12` — `blast`
- inputs: 0 ← `blast11`
- parms [defaults: consensus(n=1024)]: `group` = "1-6 122-127" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/edit7` — `edit`
- inputs: 0 ← `blast12`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0 · `grouptype` = "points" · `t` = -0.02287149429321289 0 0 · `s` = 1 1 1 · `p` = -2.477128505706787 0.875 0 · `leadislandhint` = 0 · `distmetric` = "surface"

#### `/Parts/DoorPlates/CreateDoorPlate_001/blast13` — `blast`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=1024)]: `group` = "9 107" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/DoorPlateOut` — `null`
- inputs: 0 ← `blast13`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../DoorPlateOut

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8` — `subnet`
- inputs: 0 ← `object_merge1`

#### `/Parts/DoorPlates/CreateDoorPlate_001/polyextrude17` — `polyextrude::2.0`
- inputs: 0 ← `subnet8`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.05 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/delete3` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/DoorPlates/CreateDoorPlate_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/DoorPlates/CreateDoorPlate_001/delete2` — `delete`
- inputs: 0 ← `polyextrude17`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Parts/DoorPlates/CreateDoorPlate_001/seam2` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p28-29 p66-29 p0-74 p58-79 p59-53 p54-60 p4-61 p5-62 p21-70 p37-69" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/DoorPlates/CreateDoorPlate_001/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `seam2`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = seam2 · `alignments` = 0 · `layoutseamgroup` = seam2 · `lalignments` = 0

#### `/Parts/DoorPlates/CreateDoorPlate_001/merge8` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvflatten2`

#### `/Parts/DoorPlates/CreateDoorPlate_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/Parts/DoorPlates/CreateDoorPlate_001/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `r` = 0 0 90 · `s` = 1 1 1

#### `/Parts/DoorPlates/CreateDoorPlate_001/normal6` — `normal`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Parts/DoorPlates/CreateDoorPlate_001/attribdelete2` — `attribdelete`
- inputs: 0 ← `normal6`
- parms: `dtldel` = *

#### `/Parts/DoorPlates/CreateDoorPlate_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/DoorPlates/CreateDoorPlate_001/transform1` — `xform`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.1

#### `/Parts/DoorPlates/CreateDoorPlate_001/transform2` — `xform` [display, render]
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 0.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Parts/DoorPlates/CreateDoorPlate_001/output0` — `output`
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

### Network `/Parts/DoorPlates/CreateDoorPlate_001/subnet8` (10 nodes, context Sop)


#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/subnet7` — `subnet`
- inputs: 0 ← `(0)`

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `subnet7`
- parms [defaults: consensus(n=744)]: `splitloc` = "0v4 0v54" · `pathtype` = "shortest"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "0v1 0v49" · `pathtype` = "shortest"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "1v16 1v32" · `pathtype` = "shortest"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "2v7 2v9" · `pathtype` = "shortest"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "4v9 4v6" · `pathtype` = "shortest"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "0v8 0v5" · `pathtype` = "shortest"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "6v3 6v6" · `pathtype` = "shortest"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/fuse5` — `fuse::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/divide1` — `divide` [display, render]
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

### Network `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/subnet7` (10 nodes, context Sop)


#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/subnet7/blast14` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = "10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 74 76 78 80 82 84 86 88 90 92 94 96 98 100 102 104" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/subnet7/blast15` — `blast`
- inputs: 0 ← `blast14`
- parms [defaults: consensus(n=1024)]: `group` = "26 56" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/subnet7/blast16` — `blast`
- inputs: 0 ← `blast15`
- parms [defaults: consensus(n=1024)]: `group` = "27 53" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/subnet7/blast17` — `blast`
- inputs: 0 ← `blast16`
- parms [defaults: consensus(n=1024)]: `group` = "28 50" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/subnet7/blast18` — `blast`
- inputs: 0 ← `blast17`
- parms [defaults: consensus(n=1024)]: `group` = "29 47" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/subnet7/blast19` — `blast`
- inputs: 0 ← `blast18`
- parms [defaults: consensus(n=1024)]: `group` = "30 44" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/subnet7/blast20` — `blast`
- inputs: 0 ← `blast19`
- parms [defaults: consensus(n=1024)]: `group` = "31 41" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/subnet7/blast21` — `blast`
- inputs: 0 ← `blast20`
- parms [defaults: consensus(n=1024)]: `group` = "32 38" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/subnet7/blast22` — `blast`
- inputs: 0 ← `blast21`
- parms [defaults: consensus(n=1024)]: `group` = "32 36" · `grouptype` = "points" · `negate` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_001/subnet8/subnet7/blast23` — `blast` [display, render]
- inputs: 0 ← `blast22`
- parms [defaults: consensus(n=1024)]: `group` = "2 4 6 8 58 60 62 64" · `grouptype` = "points" · `negate` = "off"

### Network `/Parts/DoorPlates/CreateDoorPlate_002` (12 nodes, context Sop)


#### `/Parts/DoorPlates/CreateDoorPlate_002/subnet3` — `subnet`

#### `/Parts/DoorPlates/CreateDoorPlate_002/mirror1` — `mirror`
- inputs: 0 ← `subnet3`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = -0.4608328342437744 1 0.03222949430346489 · `dir` = 0 1 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Parts/DoorPlates/CreateDoorPlate_002/fuse1` — `fuse::2.0`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorPlates/CreateDoorPlate_002/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = p109-108-107-106-105-104-103-102-101-100-99-98-97-96-95-94-93-92-91-90-89-88-87-86-85-84-83-82-81-80-79-78-77-76-75-74-73-72-71-70-69-68-67-66-65-64-63-62-61-60-121-181-182-183-184-185-186-187-188-189-190-191-192-193-194-195-196-197-198-199-200-201-202-203-204-205-206-207-208-209-210-211-212-213-214-215-216-217-218-219-220-221-222-223-224-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-119-118-117-116-115-114-113-112-111-110-109 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/Parts/DoorPlates/CreateDoorPlate_002/delete1` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/DoorPlates/CreateDoorPlate_002/divide1` — `divide`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `noslivers` = "on" · `avoidsmallangles` = "on" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Parts/DoorPlates/CreateDoorPlate_002/merge3` — `merge`
- inputs: 0 ← `polyfill1`; 1 ← `divide1`

#### `/Parts/DoorPlates/CreateDoorPlate_002/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/DoorPlates/CreateDoorPlate_002/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Parts/DoorPlates/CreateDoorPlate_002/transform1` — `xform`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMAX`

#### `/Parts/DoorPlates/CreateDoorPlate_002/transform2` — `xform` [display, render]
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 0.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Parts/DoorPlates/CreateDoorPlate_002/output0` — `output`
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

### Network `/Parts/DoorPlates/CreateDoorPlate_002/subnet3` (11 nodes, context Sop)


#### `/Parts/DoorPlates/CreateDoorPlate_002/subnet3/transform12` — `xform`
- extra files (locked/stashed data?): transform12.data
- parms [defaults: consensus(n=3618)]: `t` = -0.46524812281131744 0 -0.057313621044158936 · `r` = 0 0 0 · `s` = 0.4170299110176176 0.4170299110176176 0.4170299110176176 · `scale` = 0.16 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorPlates/CreateDoorPlate_002/subnet3/blast1` — `blast`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=1024)]: `group` = 2-220 · `negate` = "on"

#### `/Parts/DoorPlates/CreateDoorPlate_002/subnet3/edit5` — `edit`
- inputs: 0 ← `blast1`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 219-437 · `grouptype` = "points" · `t` = 0 0 0.007328927516937256 · `s` = 1 1 1 · `p` = -0.5643571615219116 1 0.03627580776810646 · `leadislandhint` = 437 · `distmetric` = "surface"

#### `/Parts/DoorPlates/CreateDoorPlate_002/subnet3/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=160)]: `group` = "p260-68 p261-67 p65-263 p64-264 p62-266 p61-267 p59-269 p58-270 p56-272 p55-273 p53-275 p52-276 p50-278 p49-279 p47-281 p46-282 p44-284 p43-285 p40-288 p41-287"

#### `/Parts/DoorPlates/CreateDoorPlate_002/subnet3/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=160)]: `group` = "p227-61 p226-62 p225-63 p224-64 p223-65 p221-67 p222-66 p217-71 p216-72 p214-74 p213-75 p212-76 p211-77"

#### `/Parts/DoorPlates/CreateDoorPlate_002/subnet3/dissolve3` — `dissolve::2.0`
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=160)]: `group` = p198-64

#### `/Parts/DoorPlates/CreateDoorPlate_002/subnet3/dissolve4` — `dissolve::2.0`
- inputs: 0 ← `dissolve3`
- parms [defaults: consensus(n=160)]: `group` = "p228-32 p229-31 p230-30 p231-29 p232-28 p233-27"

#### `/Parts/DoorPlates/CreateDoorPlate_002/subnet3/dissolve5` — `dissolve::2.0`
- inputs: 0 ← `dissolve4`
- parms [defaults: consensus(n=160)]: `group` = "p228-20 p229-19 p231-17 p232-16 p235-13 p14-234"

#### `/Parts/DoorPlates/CreateDoorPlate_002/subnet3/knife2` — `knife`
- inputs: 0 ← `dissolve5`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = -0.5643571615219116 1 0.03791731595993042 · `dir` = -6.123234262925839e-17 -1 0

#### `/Parts/DoorPlates/CreateDoorPlate_002/subnet3/dissolve6` — `dissolve::2.0`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=160)]: `group` = "p126-1 p125-2"

#### `/Parts/DoorPlates/CreateDoorPlate_002/subnet3/dissolve7` — `dissolve::2.0` [display, render]
- inputs: 0 ← `dissolve6`
- parms [defaults: consensus(n=160)]: `group` = "p112-11 p12-111"

### Network `/Parts/DoorLocks` (2 nodes, context Sop)


#### `/Parts/DoorLocks/GT_DOOR_LOCK_001` — `subnet` [display, render]

#### `/Parts/DoorLocks/GT_door_lock_001` — `subnet` [display, render]

### Network `/Parts/DoorLocks/GT_DOOR_LOCK_001` (8 nodes, context Sop)


#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2` — `subnet`

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/transform1` — `xform` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 0.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/Lock_001` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/output0` — `output`
- inputs: 0 ← `Lock_001`
- parms: `outputidx` = 0

### Network `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2` (28 nodes, context Sop)


#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0,0.25,0 -0.0451607,0.202019,0 -0.15,0.2,0 -0.225,0.225,0 -0.225,0.225,0 -0.225,0.225,0 -0.275,0.175,0 -0.275,0.175,0 -0.275,0.175,0 -0.275,0.175,0 -0.225,0.15,0 -0.197729,0.125735,0 -0.225,0.1,0 -0.275,-0.025,0 -0.183095,-0.119939,0 -0.075,-0.175,0 0,-0.175,0 " · `close` = "off"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 12 · `grouptype` = "points" · `t` = 0.02499997615814209 -0.02500000223517418 0 · `s` = 1 1 1 · `p` = -0.2499999850988388 0.07500000298023224 0 · `leadislandhint` = 12 · `distmetric` = "surface"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/resample1` — `resample`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 100

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/mirror1` — `mirror`
- inputs: 0 ← `resample1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/polyfill1` — `polyfill`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=158)]: `group` = p250-251-252-253-254-255-256-257-258-259-260-261-262-263-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278-279-280-281-282-283-284-285-286-287-288-289-290-291-292-293-294-295-296-297-298-299-300-301-302-303-304-305-306-307-308-309-310-311-312-313-314-315-316-317-318-319-320-321-322-323-324-325-326-327-328-329-330-331-332-333-334-335-336-337-338-339-340-341-342-343-344-345-346-347-348-349-350-351-352-353-354-355-356-357-358-359-360-361-362-363-364-365-366-367-368-369-370-371-372-373-374-375-376-377-378-379-380-381-382-383-384-385-386-387-388-389-390-391-392-393-394-395-396-397-398-399-200-201-202-203-204-205-206-207-208-209-210-211-212-213-214-215-216-217-218-219-220-221-222-223-224-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245-246-247-248-249-250 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = 200 · `dist` = 0 · `inset` = 0.02 · `divs` = 3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = 401-600 · `dist` = -0.006123796105384827 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = 200 · `dist` = -0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=385)]: `group` = "p559-560-561-562-563-564-565-566-567-568-569-570-571-572-573-574-575-576-577 p578-579-580-581-582-583-584-585-586-587-588-589-590-591-592-593-594-595-596-597-598-599 p400-401-402-403-404-405-406-407-408-409-410-411-412-413-414-415-416-417-418-419-420-421-422-423-424-425-426-427-428-429-430-431-432-433-434-435-436-437-438-439-440-441-442-443-444-445-446-447-448-449-450-451-452-453-454-455-456-457-458-459-460-461-462-463-464-465-466-467-468-469-470-471-472-473-474-475-476-477-478-479-480-481-482-483-484-485-486-487-488-489-490-491-492-493-494-495-496-497-498-499-500-501-502-503-504-505-506-507-508-509-510-511-512-513-514-515-516-517-518-519-520-521-522-523-524-525-526-527-528-529-530-531-532-533-534-535-536-537-538-539-540-541-542-543-544-545-546-547-548-549-550-551-552-553-554-555-556-557-558-559 p370-371-372-373-374-375-376-377-378-379-380-381-382-383-384-385-386-387-388-389-390-391-392-393-394-395-396-397-398-399-200-201-202-203-204-205-206-207-208-209-210-211-212-213-214-215-216-217-218-219-220-221-222-223-224-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245-246-247-248-249-250-251-252-253-254-255-256-257-258-259-260-261-262-263-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278-279-280-281-282-283-284-285-286-287-288-289-290-291-292-293-294-295-296-297-298-299-300-301-302-303-304-305-306-307-308-309-310-311-312-313-314-315-316-317-318-319-320-321-322-323-324-325-326-327-328-329-330-331-332-333-334-335-336-337-338-339-340-341-342-343-344-345-346-347-348-349-350-351-352-353-354-355-356-357-358-359-360-361-362-363-364-365-366-367-368-369-370 p599-600-601-602-603-604-605-606-607-608-609-610-611-612-613-614-615-616-617-618-619-620-621-622-623-624-625-626-627-628-629-630-631-632-633-634-635-636-637-638-639-640-641-642-643-644-645-646-647-648-649-650-651-652-653-654-655-656-657-658-659-660-661-662-663-664-665-666-667-668-669-670-671-672-673-674-675-676-677-678-679-680-681-682-683-684-685-686-687-688-689-690-691-692-693-694-695-696-697-698-699-700-701-702-703-704-705-706-707-708-709-710-711-712-713-714-715-716-717-718-719-720-721-722-723-724-725-726-727-728-729-730-731-732-733-734-735-736-737-738-739-740-741-742-743-744-745-746-747-748-749-750-751-752-753-754-755-756-757-758-759-760-761-762-763-764-765-766-767-768-769-770-771-772-773-774-775-776-777-578 p800-799-798-797-796-795-794-793-792-791-790-789-788-787-786-785-784-783-782-781-780-779 p807-806-805-804-803-802-801 p800-801 p400-577 p779-778-977-976-975-974-973-972-971-970-969-968-967-966-965-964-963-962-961-960-959-958-957-956-955-954-953-952-951-950-949-948-947-946-945-944-943-942-941-940-939-938-937-936-935-934-933-932-931-930-929-928-927-926-925-924-923-922-921-920-919-918-917-916-915-914-913-912-911-910-909-908-907-906-905-904-903-902-901-900-899-898-897-896-895-894-893-892-891-890-889-888-887-886-885-884-883-882-881-880-879-878-877-876-875-874-873-872-871-870-869-868-867-866-865-864-863-862-861-860-859-858-857-856-855-854-853-852-851-850-849-848-847-846-845-844-843-842-841-840-839-838-837-836-835-834-833-832-831-830-829-828-827-826-825-824-823-822-821-820-819-818-817-816-815 p809-810-811-812-813-814-815 p427-1405-1404-426 p807-808-809" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 3

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/blast5` — `blast`
- extra files (locked/stashed data?): blast5.data
- parms [defaults: consensus(n=1024)]: `group` = "0-11 2569-2736" · `negate` = "on"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/blast1` — `blast`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1024)]: `group` = 1200 · `negate` = "off"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1` — `subnet`
- inputs: 0 ← `blast5`

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=744)]: `splitloc` = "18v1 20v2 20v2" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "23v2 23v8" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "25v8 25v3" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 17v12 · `pathtype` = "shortest" · `close` = "on"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "17v12 17v5" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/blast2` — `blast`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=1024)]: `group` = "1 3-7" · `negate` = "off"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/edit2` — `edit`
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 108 · `grouptype` = "points" · `t` = 0.0007248669862747192 0.0018365532159805298 0 · `s` = 1 1 1 · `p` = 0.13367828726768494 0.18258333206176758 0.09000001847743988 · `leadislandhint` = 108 · `distmetric` = "surface"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/divide1` — `divide`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/fuse3` — `fuse::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/mirror2` — `mirror`
- inputs: 0 ← `fuse3`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = 12-179 · `negate` = "on"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/merge1` — `merge`
- inputs: 0 ← `blast1`; 1 ← `mirror2`; 2 ← `blast6`
- extra files (locked/stashed data?): merge1.data

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1` (11 nodes, context Sop)


#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 12-179 · `negate` = "off"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=744)]: `splitloc` = "4v18 3v4" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "11v1 11v12" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "10v2 12v9" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "14v1 16v6" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "7v13 7v0" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "6f:0.414745,0.126454 6v18" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "20v8 20v5" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "21v1 21v15" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "21f:0.999657,0.164264 21v13" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_DOOR_LOCK_001/subnet2/subnet1/edit2` — `edit` [display, render]
- inputs: 0 ← `polysplit9`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 207 · `grouptype` = "points" · `t` = -0.0008171945810317993 0.00218316912651062 0 · `s` = 1 1 1 · `p` = 0.210961252450943 0.19684498012065887 0.09000009298324585 · `leadislandhint` = 207 · `distmetric` = "surface"

### Network `/Parts/DoorLocks/GT_door_lock_001` (8 nodes, context Sop)


#### `/Parts/DoorLocks/GT_door_lock_001/subnet2` — `subnet`

#### `/Parts/DoorLocks/GT_door_lock_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `subnet2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/DoorLocks/GT_door_lock_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "off" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Parts/DoorLocks/GT_door_lock_001/normal1` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "on"

#### `/Parts/DoorLocks/GT_door_lock_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/Parts/DoorLocks/GT_door_lock_001/transform1` — `xform` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 0.1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Parts/DoorLocks/GT_door_lock_001/Lock_001` — `groupcreate`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/DoorLocks/GT_door_lock_001/output0` — `output`
- inputs: 0 ← `Lock_001`
- parms: `outputidx` = 0

### Network `/Parts/DoorLocks/GT_door_lock_001/subnet2` (28 nodes, context Sop)


#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/curve1` — `curve`
- parms [defaults: consensus(n=103)]: `type` = "nurbs" · `coords` = "0,0.25,0 -0.0451607,0.202019,0 -0.15,0.2,0 -0.225,0.225,0 -0.225,0.225,0 -0.225,0.225,0 -0.275,0.175,0 -0.275,0.175,0 -0.275,0.175,0 -0.275,0.175,0 -0.225,0.15,0 -0.197729,0.125735,0 -0.225,0.1,0 -0.275,-0.025,0 -0.183095,-0.119939,0 -0.075,-0.175,0 0,-0.175,0 " · `close` = "off"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/edit1` — `edit`
- inputs: 0 ← `curve1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 12 · `grouptype` = "points" · `t` = 0.02499997615814209 -0.02500000223517418 0 · `s` = 1 1 1 · `p` = -0.2499999850988388 0.07500000298023224 0 · `leadislandhint` = 12 · `distmetric` = "surface"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/resample1` — `resample`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 100

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/mirror1` — `mirror`
- inputs: 0 ← `resample1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/polyfill1` — `polyfill`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=158)]: `group` = p250-251-252-253-254-255-256-257-258-259-260-261-262-263-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278-279-280-281-282-283-284-285-286-287-288-289-290-291-292-293-294-295-296-297-298-299-300-301-302-303-304-305-306-307-308-309-310-311-312-313-314-315-316-317-318-319-320-321-322-323-324-325-326-327-328-329-330-331-332-333-334-335-336-337-338-339-340-341-342-343-344-345-346-347-348-349-350-351-352-353-354-355-356-357-358-359-360-361-362-363-364-365-366-367-368-369-370-371-372-373-374-375-376-377-378-379-380-381-382-383-384-385-386-387-388-389-390-391-392-393-394-395-396-397-398-399-200-201-202-203-204-205-206-207-208-209-210-211-212-213-214-215-216-217-218-219-220-221-222-223-224-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245-246-247-248-249-250 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2149)]: `group` = 200 · `dist` = 0 · `inset` = 0.02 · `divs` = 3 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = 401-600 · `dist` = -0.006123796105384827 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = 200 · `dist` = -0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=385)]: `group` = "p559-560-561-562-563-564-565-566-567-568-569-570-571-572-573-574-575-576-577 p578-579-580-581-582-583-584-585-586-587-588-589-590-591-592-593-594-595-596-597-598-599 p400-401-402-403-404-405-406-407-408-409-410-411-412-413-414-415-416-417-418-419-420-421-422-423-424-425-426-427-428-429-430-431-432-433-434-435-436-437-438-439-440-441-442-443-444-445-446-447-448-449-450-451-452-453-454-455-456-457-458-459-460-461-462-463-464-465-466-467-468-469-470-471-472-473-474-475-476-477-478-479-480-481-482-483-484-485-486-487-488-489-490-491-492-493-494-495-496-497-498-499-500-501-502-503-504-505-506-507-508-509-510-511-512-513-514-515-516-517-518-519-520-521-522-523-524-525-526-527-528-529-530-531-532-533-534-535-536-537-538-539-540-541-542-543-544-545-546-547-548-549-550-551-552-553-554-555-556-557-558-559 p370-371-372-373-374-375-376-377-378-379-380-381-382-383-384-385-386-387-388-389-390-391-392-393-394-395-396-397-398-399-200-201-202-203-204-205-206-207-208-209-210-211-212-213-214-215-216-217-218-219-220-221-222-223-224-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245-246-247-248-249-250-251-252-253-254-255-256-257-258-259-260-261-262-263-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278-279-280-281-282-283-284-285-286-287-288-289-290-291-292-293-294-295-296-297-298-299-300-301-302-303-304-305-306-307-308-309-310-311-312-313-314-315-316-317-318-319-320-321-322-323-324-325-326-327-328-329-330-331-332-333-334-335-336-337-338-339-340-341-342-343-344-345-346-347-348-349-350-351-352-353-354-355-356-357-358-359-360-361-362-363-364-365-366-367-368-369-370 p599-600-601-602-603-604-605-606-607-608-609-610-611-612-613-614-615-616-617-618-619-620-621-622-623-624-625-626-627-628-629-630-631-632-633-634-635-636-637-638-639-640-641-642-643-644-645-646-647-648-649-650-651-652-653-654-655-656-657-658-659-660-661-662-663-664-665-666-667-668-669-670-671-672-673-674-675-676-677-678-679-680-681-682-683-684-685-686-687-688-689-690-691-692-693-694-695-696-697-698-699-700-701-702-703-704-705-706-707-708-709-710-711-712-713-714-715-716-717-718-719-720-721-722-723-724-725-726-727-728-729-730-731-732-733-734-735-736-737-738-739-740-741-742-743-744-745-746-747-748-749-750-751-752-753-754-755-756-757-758-759-760-761-762-763-764-765-766-767-768-769-770-771-772-773-774-775-776-777-578 p800-799-798-797-796-795-794-793-792-791-790-789-788-787-786-785-784-783-782-781-780-779 p807-806-805-804-803-802-801 p800-801 p400-577 p779-778-977-976-975-974-973-972-971-970-969-968-967-966-965-964-963-962-961-960-959-958-957-956-955-954-953-952-951-950-949-948-947-946-945-944-943-942-941-940-939-938-937-936-935-934-933-932-931-930-929-928-927-926-925-924-923-922-921-920-919-918-917-916-915-914-913-912-911-910-909-908-907-906-905-904-903-902-901-900-899-898-897-896-895-894-893-892-891-890-889-888-887-886-885-884-883-882-881-880-879-878-877-876-875-874-873-872-871-870-869-868-867-866-865-864-863-862-861-860-859-858-857-856-855-854-853-852-851-850-849-848-847-846-845-844-843-842-841-840-839-838-837-836-835-834-833-832-831-830-829-828-827-826-825-824-823-822-821-820-819-818-817-816-815 p809-810-811-812-813-814-815 p427-1405-1404-426 p807-808-809" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 3

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/blast5` — `blast`
- extra files (locked/stashed data?): blast5.data
- parms [defaults: consensus(n=1024)]: `group` = "0-11 2569-2736" · `negate` = "on"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/blast1` — `blast`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1024)]: `group` = 1200 · `negate` = "off"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1` — `subnet`
- inputs: 0 ← `blast5`

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=744)]: `splitloc` = "18v1 20v2 20v2" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "23v2 23v8" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "25v8 25v3" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 17v12 · `pathtype` = "shortest" · `close` = "on"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "17v12 17v5" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/blast2` — `blast`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=1024)]: `group` = "1 3-7" · `negate` = "off"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/edit2` — `edit`
- inputs: 0 ← `blast2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 108 · `grouptype` = "points" · `t` = 0.0007248669862747192 0.0018365532159805298 0 · `s` = 1 1 1 · `p` = 0.13367828726768494 0.18258333206176758 0.09000001847743988 · `leadislandhint` = 108 · `distmetric` = "surface"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/divide1` — `divide`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 3 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/fuse3` — `fuse::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/mirror2` — `mirror`
- inputs: 0 ← `fuse3`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/blast6` — `blast`
- inputs: 0 ← `blast5`
- parms [defaults: consensus(n=1024)]: `group` = 12-179 · `negate` = "on"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/merge1` — `merge`
- inputs: 0 ← `blast1`; 1 ← `mirror2`; 2 ← `blast6`
- extra files (locked/stashed data?): merge1.data

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/output0` — `output` [display, render]
- inputs: 0 ← `merge1`
- parms: `outputidx` = 0

### Network `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1` (11 nodes, context Sop)


#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1/blast2` — `blast`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=1024)]: `group` = 12-179 · `negate` = "off"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `blast2`
- parms [defaults: consensus(n=744)]: `splitloc` = "4v18 3v4" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "11v1 11v12" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "10v2 12v9" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "14v1 16v6" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "7v13 7v0" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "6f:0.414745,0.126454 6v18" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "20v8 20v5" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "21v1 21v15" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "21f:0.999657,0.164264 21v13" · `pathtype` = "shortest"

#### `/Parts/DoorLocks/GT_door_lock_001/subnet2/subnet1/edit2` — `edit` [display, render]
- inputs: 0 ← `polysplit9`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 207 · `grouptype` = "points" · `t` = -0.0008171945810317993 0.00218316912651062 0 · `s` = 1 1 1 · `p` = 0.210961252450943 0.19684498012065887 0.09000009298324585 · `leadislandhint` = 207 · `distmetric` = "surface"

### Network `/Parts/DoorKnockers` (2 nodes, context Sop)


#### `/Parts/DoorKnockers/CreateDoorKnocker_01` — `subnet`

#### `/Parts/DoorKnockers/DoorKnocker_01` — `null` [display, render]
- inputs: 0 ← `CreateDoorKnocker_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

### Network `/Parts/DoorKnockers/CreateDoorKnocker_01` (36 nodes, context Sop)

- dots: __dot1 ← transform6 0 1; __dot2 ← group1 0 1

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/grid1` — `grid`
- parms [defaults: consensus(n=220)]: `orient` = "zx" · `size` = 0.1 0.1 · `t` = 0 0 0 · `r` = 0 45 0 · `rows` = 2 · `cols` = 2

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `grid1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 3 · `inset` = 0 · `twist` = 900 · `divs` = 100 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/transform2` — `xform`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/Seam1` — `groupcreate`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p4-400-396-392-388-384-380-376-372-368-364-360-356-352-348-344-340-336-332-328-324-320-316-312-308-304-300-296-292-288-284-280-276-272-268-264-260-256-252-248-244-240-236-232-228-224-220-216-212-208-204-200-196-192-188-184-180-176-172-168-164-160-156-152-148-144-140-136-132-128-124-120-116-112-108-104-100-96-92-88-84-80-76-72-68-64-60-56-52-48-44-40-36-32-28-24-20-16-12-8-0 p1-9-13-17-21-25-29-33-37-41-45-49-53-57-61-65-69-73-77-81-85-89-93-97-101-105-109-113-117-121-125-129-133-137-141-145-149-153-157-161-165-169-173-177-181-185-189-193-197-201-205-209-213-217-221-225-229-233-237-241-245-249-253-257-261-265-269-273-277-281-285-289-293-297-301-305-309-313-317-321-325-329-333-337-341-345-349-353-357-361-365-369-373-377-381-385-389-393-397-401-5 p3-10-14-18-22-26-30-34-38-42-46-50-54-58-62-66-70-74-78-82-86-90-94-98-102-106-110-114-118-122-126-130-134-138-142-146-150-154-158-162-166-170-174-178-182-186-190-194-198-202-206-210-214-218-222-226-230-234-238-242-246-250-254-258-262-266-270-274-278-282-286-290-294-298-302-306-310-314-318-322-326-330-334-338-342-346-350-354-358-362-366-370-374-378-382-386-390-394-398-402-6 p2-11-15-19-23-27-31-35-39-43-47-51-55-59-63-67-71-75-79-83-87-91-95-99-103-107-111-115-119-123-127-131-135-139-143-147-151-155-159-163-167-171-175-179-183-187-191-195-199-203-207-211-215-219-223-227-231-235-239-243-247-251-255-259-263-267-271-275-279-283-287-291-295-299-303-307-311-315-319-323-327-331-335-339-343-347-351-355-359-363-367-371-375-379-383-387-391-395-399-403-7" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `Seam1`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = Seam1 · `alignments` = 0 · `layoutseamgroup` = Seam1 · `lalignments` = 0

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/bend2` — `bend`
- inputs: 0 ← `uvflatten2`
- parms: `maskmode` = "maskoff" · `bendfolder` = 0 · `bendmode` = "angle" · `bend` = 360 · `bendscalemode_angle` = "none" · `bendscalemode_dir` = "none" · `twistfolder` = 0 · `twistscalemode` = "none" · `lengthscalefolder` = 0 · `lengthscalescalemode` = "none" · `taperfolder` = 0 · `tapermode` = "linear" · `taperscalemode` = "none" · `squishscalemode` = "none" · `upvectorcontrol` = "yaxis" · `dir` = 0 1 0 · `length` = 3 · `taperprofile1pos` = 0 · `taperprofile1value` = 1 · `taperprofile1interp` = "linear"

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `bend2`
- parms [defaults: consensus(n=385)]: `group` = Seam1 · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 5

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/switch1` — `switch`
- inputs: 0 ← `bend2`; 1 ← `polybevel1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `switch1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/transform3` — `xform`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 1 1 1 · `t` = 0 0.4749999940395355 0 · `scale` = 0.13 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=702)]: `spacing` = 1.9186991713941097

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/merge1` — `merge`
- inputs: 0 ← `uvunwrap3`; 1 ← `transform3`

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/tube2` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 10 10 · `radscale` = 0.07 · `height` = 0.08 · `cols` = 44

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/transform4` — `xform`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN-.02` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/merge2` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `transform4`

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/transform5` — `xform`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/delete3` — `delete`
- inputs: 0 ← `(__dot2)`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/group1` — `groupcreate`
- inputs: 0 ← `tube2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/delete2` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/fuse4` — `fuse::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 4

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/merge3` — `merge`
- inputs: 0 ← `delete3`; 1 ← `polybevel2`

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/transform1` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/divide1` — `divide`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/normal1` — `normal`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = *

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = DoorKnocker_01

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/color1` — `color` [display, render]
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/output0` — `output` [template]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

#### `/Parts/DoorKnockers/CreateDoorKnocker_01/transform6` — `xform`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMAX` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

## Code (wrangles, Python, multi-line strings) in full
