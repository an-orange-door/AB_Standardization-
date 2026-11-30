# ElectronicComponentGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Parts/AB.ElectronicComponentGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/ElectronicComponentGenerator_1.0/AB_8_8Sop_1ElectronicComponentGenerator_8_81.0`
- operator: `AB::ElectronicComponentGenerator::1.0` label "AB Electronic Component"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 367
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `PartChoice` "Part Choice" ordinal · default `0` · menu: 0 `0` Knobs, 1 `1` Dials, 2 `2` Switches & Toggles, 3 `3` Brackets, 4 `4` Inputs, 5 `5` PowerLights
- `sepparm` "Separator" separator · default ``
- `KnobOptions` "Knob Options" label · default `Knob Options` · hidewhen `{ PartChoice != 0 }`
- `KnobStyle` "Knob Style" integer · default `0` · range `0 5!` · hidewhen `{ PartChoice != 0 }`
- `DialOptions` "Dial Option" label · default `Dial Option` · hidewhen `{ PartChoice != 1 }`
- `DialStyle` "Dial Style" integer · default `0` · range `0 1` · hidewhen `{ PartChoice != 1 }`
- `SwitchToggleOptions` "Switch & Toggle Options" label · default `Switch & Toggle Options` · hidewhen `{ PartChoice != 2 }`
- `SwitchToggleChoice` "Switch & Toggle Choice" integer · default `0` · range `0 1` · hidewhen `{ PartChoice != 2 }`
- `ToggleScale` "Toggle Scale" float · default `0.1` · range `0 10` · hidewhen `{ PartChoice != 2 }`
- `ToggleRotate` "Toggle Rotate" float · default `0` · range `-20 20` · hidewhen `{ PartChoice != 2 }`
- `color` "Color" color size 3 · default `0.5 0.5 0.5` · range `0 1` · hidewhen `{ PartChoice != 2 }`
- `BracketOptions` "Bracket Options" label · default `Bracket Options` · hidewhen `{ PartChoice != 3 }`

## Node type census

`xform` 63, `merge` 34, `attribcreate::2.0` 19, `output` 17, `polyextrude::2.0` 17, `skin` 17, `null` 15, `convert` 15, `uvunwrap` 15, `subnet` 14, `color` 13, `groupcreate` 12, `polybevel::3.0` 12, `normal` 11, `groupdelete` 10, `reverse` 9, `fuse::2.0` 7, `delete` 7, `attribdelete` 6, `circle` 6, `carve` 5, `divide` 4, `polyfill` 4, `AB::GroupWalls::2.0` 3, `switch` 3, `curve::2.0` 3, `tube` 2, `uvflatten::3.0` 2, `uvlayout::3.0` 2, `resample` 2, `sphere` 2, `texture` 2, `mirror` 1, `box` 1, `boolean::2.0` 1, `polywire` 1, `add` 1, `edit` 1, `attribwrangle` 1, `AB::HardwareMaker::2.0` 1, `copytopoints::2.0` 1, `uvtransform::2.0` 1, `join` 1, `revolve::2.0` 1, `object_merge` 1

## Nested HDA types used

- `AB::GroupWalls::2.0` ×3
- `AB::HardwareMaker::2.0` ×1

## Networks

### Network `/ (asset root)` (17 nodes, context Sop)


#### `/CreateKnobs` — `subnet`

#### `/Knob_01` — `null`
- inputs: 0 ← `CreateKnobs`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateSmallMetalHandle` — `subnet`

#### `/SmallMetalHandleOut` — `null`
- inputs: 0 ← `CreateSmallMetalHandle`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateDials` — `subnet`

#### `/DialsOut` — `null`
- inputs: 0 ← `CreateDials`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateToggles` — `subnet`

#### `/Toggles` — `null`
- inputs: 0 ← `CreateToggles`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateInputs` — `subnet`

#### `/InputsOut` — `null`
- inputs: 0 ← `CreateInputs`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreatePowerLights` — `subnet` [template]

#### `/switch1` — `switch`
- inputs: 0 ← `Knob_01`; 1 ← `DialsOut`; 2 ← `Toggles`; 3 ← `SmallMetalHandleOut`; 4 ← `InputsOut`; 5 ← `CreatePowerLights`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../PartChoice")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/InputsCutterOut` — `null`
- inputs: 0 ← `CreateInputs` (out 1)
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/null1` — `null`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch2` — `switch`
- inputs: 0 ← `null1`; 1 ← `null1`; 2 ← `null1`; 3 ← `null1`; 4 ← `InputsCutterOut`; 5 ← `CreatePowerLights`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../PartChoice")`

#### `/output1` — `output`
- inputs: 0 ← `switch2`
- parms: `outputidx` = 1

### Network `/CreateKnobs` (14 nodes, context Sop)


#### `/CreateKnobs/CreateKnob_01` — `subnet`

#### `/CreateKnobs/Knob_01` — `null`
- inputs: 0 ← `CreateKnob_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateKnobs/CreateKnob_02` — `subnet`

#### `/CreateKnobs/Knob_02` — `null`
- inputs: 0 ← `CreateKnob_02`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateKnobs/CreateKnob_03` — `subnet`

#### `/CreateKnobs/Knob_03` — `null`
- inputs: 0 ← `CreateKnob_03`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateKnobs/CreateKnob_04` — `subnet`

#### `/CreateKnobs/Knob_04` — `null`
- inputs: 0 ← `CreateKnob_04`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateKnobs/CreateKnob_05` — `subnet`

#### `/CreateKnobs/Knob_05` — `null`
- inputs: 0 ← `CreateKnob_05`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateKnobs/CreateKnob_06` — `subnet`

#### `/CreateKnobs/Knob_06` — `null`
- inputs: 0 ← `CreateKnob_06`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateKnobs/switch1` — `switch`
- inputs: 0 ← `Knob_01`; 1 ← `Knob_02`; 2 ← `Knob_03`; 3 ← `Knob_04`; 4 ← `Knob_05`; 5 ← `Knob_06`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../KnobStyle")`

#### `/CreateKnobs/output0` — `output` [display, render]
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/CreateKnobs/CreateKnob_01` (22 nodes, context Sop)


#### `/CreateKnobs/CreateKnob_01/ptube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 0.5 0.5 · `radscale` = 0.16 · `height` = 0.01 · `cols` = 44

#### `/CreateKnobs/CreateKnob_01/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `ptube1`

#### `/CreateKnobs/CreateKnob_01/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=2149)]: `group` = z1 · `dist` = 0.004 · `inset` = 0.002 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateKnobs/CreateKnob_01/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude6`
- parms [defaults: consensus(n=2149)]: `group` = z1 · `dist` = 0 · `inset` = 0.04 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateKnobs/CreateKnob_01/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude7`
- parms [defaults: consensus(n=2149)]: `group` = z1 · `dist` = 0.03 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateKnobs/CreateKnob_01/polyextrude9` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude8`
- parms [defaults: consensus(n=2149)]: `group` = z1 · `dist` = 0.002 · `inset` = -0.002 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateKnobs/CreateKnob_01/polyextrude10` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude9`
- parms [defaults: consensus(n=2149)]: `group` = z1 · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateKnobs/CreateKnob_01/polyextrude11` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude10`
- parms [defaults: consensus(n=2149)]: `group` = z1 · `dist` = 0.01 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateKnobs/CreateKnob_01/polyextrude12` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude11`
- parms [defaults: consensus(n=2149)]: `group` = z1 · `dist` = 0 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateKnobs/CreateKnob_01/polyextrude13` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude12`
- parms [defaults: consensus(n=2149)]: `group` = z1 · `dist` = -0.002 · `inset` = 0.01 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateKnobs/CreateKnob_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateKnobs/CreateKnob_01/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 3

#### `/CreateKnobs/CreateKnob_01/Seam1` — `groupcreate`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p78-77-76-75-74-73-72-71-70-69-68-67-66-65-64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-47-46-45-44-87-86-85-84-83-82-81-80-79-78 p76-32-780-1483-1420-717-692-1395-1332-629-604-1307-1244-541-516-1219-1156-453-428-1131-1068-365-340-1043-980-277-254-957-890-187-166-869-802-99 p110-109-108-107-106-105-104-103-102-101-100-99-98-97-96-95-94-93-92-91-90-89-88-131-130-129-128-127-126-125-124-123-122-121-120-119-118-117-116-115-114-113-112-111-110 p330-329-328-327-326-325-324-323-322-321-320-319-318-317-316-315-314-313-312-311-310-309-308-351-350-349-348-347-346-345-344-343-342-341-340-339-338-337-336-335-334-333-332-331-330 p377-376-375-374-373-372-371-370-369-368-367-366-365-364-363-362-361-360-359-358-357-356-355-354-353-352-395-394-393-392-391-390-389-388-387-386-385-384-383-382-381-380-379-378-377 p728-727-726-725-724-723-722-721-720-719-718-717-716-715-714-713-712-711-710-709-708-707-706-705-704-747-746-745-744-743-742-741-740-739-738-737-736-735-734-733-732-731-730-729-728 p640-639-638-637-636-635-634-633-632-631-630-629-628-627-626-625-624-623-622-621-620-619-618-617-616-659-658-657-656-655-654-653-652-651-650-649-648-647-646-645-644-643-642-641-640 p594-593-592-591-590-589-588-587-586-585-584-583-582-581-580-579-578-577-576-575-574-573-572-615-614-613-612-611-610-609-608-607-606-605-604-603-602-601-600-599-598-597-596-595-594 p54-10-758-1461-1442-739-670-1373-1354-651-582-1285-1266-563-494-1197-1178-475-406-1109-1090-387-318-1021-1002-299-232-935-912-209-144-847-824-121 p65-21-769-1472-1431-728-681-1384-1343-640-593-1296-1255-552-505-1208-1167-464-417-1120-1079-376-329-1032-991-288-243-946-901-198-155-858-813-110 p87-43-791-1494-1409-706-703-1406-1321-618-615-1318-1233-530-527-1230-1145-442-439-1142-1057-354-351-1054-969-266-221-924-923-176-133-836-835-88" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateKnobs/CreateKnob_01/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `Seam1`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = Seam* · `alignments` = 0 · `layoutseamgroup` = Seam* · `lalignments` = 0

#### `/CreateKnobs/CreateKnob_01/divide1` — `divide`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreateKnobs/CreateKnob_01/groupdelete2` — `groupdelete`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateKnobs/CreateKnob_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete2`

#### `/CreateKnobs/CreateKnob_01/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Knob_01

#### `/CreateKnobs/CreateKnob_01/color2` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateKnobs/CreateKnob_01/transform1` — `xform`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateKnobs/CreateKnob_01/transform2` — `xform` [display, render]
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `addattrib` = "on"

#### `/CreateKnobs/CreateKnob_01/output0` — `output`
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

### Network `/CreateKnobs/CreateKnob_02` (73 nodes, context Sop)

- dots: __dot1 ← transform1 0 1

#### `/CreateKnobs/CreateKnob_02/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 1 · `order` = 2 · `divs` = 40 · `arc` = "closed" · `angle` = 0 360

#### `/CreateKnobs/CreateKnob_02/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.04999999701976776 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateKnobs/CreateKnob_02/merge1` — `merge`
- inputs: 0 ← `circle1`; 1 ← `transform1`

#### `/CreateKnobs/CreateKnob_02/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.04999999701976776 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.49

#### `/CreateKnobs/CreateKnob_02/transform3` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.06932009756565094 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.49

#### `/CreateKnobs/CreateKnob_02/merge2` — `merge`
- inputs: 0 ← `transform2`; 1 ← `transform3`

#### `/CreateKnobs/CreateKnob_02/MetPlate1` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateKnobs/CreateKnob_02/ArrowPts1` — `groupcreate`
- inputs: 0 ← `MetPlate1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebsphere" · `size` = 0.018 0.018 2 · `t` = ƒ`bbox("../MetPlate1", D_XMIN)` 0 ƒ`centroid("../MetPlate1", D_Z)` · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/CreateKnobs/CreateKnob_02/transform4` — `xform`
- inputs: 0 ← `ArrowPts1`
- parms [defaults: consensus(n=3618)]: `group` = ArrowPts1 · `grouptype` = "points" · `t` = -0.4 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateKnobs/CreateKnob_02/skin1` — `skin`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateKnobs/CreateKnob_02/skin2` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateKnobs/CreateKnob_02/reverse2` — `reverse`
- inputs: 0 ← `circle1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateKnobs/CreateKnob_02/merge3` — `merge`
- inputs: 0 ← `reverse2`; 1 ← `skin2`; 2 ← `(__dot1)`

#### `/CreateKnobs/CreateKnob_02/delete1` — `delete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreateKnobs/CreateKnob_02/reverse1` — `reverse`
- inputs: 0 ← `delete1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateKnobs/CreateKnob_02/delete2` — `delete`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3347)]: `group` = 0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateKnobs/CreateKnob_02/merge4` — `merge`
- inputs: 0 ← `reverse1`; 1 ← `skin1`; 2 ← `delete2`

#### `/CreateKnobs/CreateKnob_02/convert4` — `convert`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateKnobs/CreateKnob_02/fuse4` — `fuse::2.0`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateKnobs/CreateKnob_02/EdgeBev3` — `groupcreate`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateKnobs/CreateKnob_02/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev3`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 1

#### `/CreateKnobs/CreateKnob_02/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateKnobs/CreateKnob_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateKnobs/CreateKnob_02/divide1` — `divide`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreateKnobs/CreateKnob_02/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Knob02BackPlate

#### `/CreateKnobs/CreateKnob_02/normal1` — `normal`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateKnobs/CreateKnob_02/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = 0.5878260135650635 0.8669999837875366 0.8669999837875366 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateKnobs/CreateKnob_02/transform6` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.04033994674682617 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateKnobs/CreateKnob_02/convert3` — `convert`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateKnobs/CreateKnob_02/fuse3` — `fuse::2.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateKnobs/CreateKnob_02/EdgeBev2` — `groupcreate`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateKnobs/CreateKnob_02/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = "edges" · `offset` = 0.006 · `filletshape` = "round" · `divisions` = 1

#### `/CreateKnobs/CreateKnob_02/groupdelete2` — `groupdelete`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateKnobs/CreateKnob_02/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateKnobs/CreateKnob_02/divide2` — `divide`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreateKnobs/CreateKnob_02/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `divide2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Knob02MetalArrow

#### `/CreateKnobs/CreateKnob_02/normal2` — `normal`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateKnobs/CreateKnob_02/color2` — `color`
- inputs: 0 ← `normal2`
- parms: `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateKnobs/CreateKnob_02/transform5` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.04999999701976776 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.3

#### `/CreateKnobs/CreateKnob_02/transform7` — `xform`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.346516951918602 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateKnobs/CreateKnob_02/transform9` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.29 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateKnobs/CreateKnob_02/merge6` — `merge`
- inputs: 0 ← `transform5`; 1 ← `transform7`; 2 ← `transform9`

#### `/CreateKnobs/CreateKnob_02/skin4` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateKnobs/CreateKnob_02/transform8` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateKnobs/CreateKnob_02/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.2 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateKnobs/CreateKnob_02/merge7` — `merge`
- inputs: 0 ← `transform8`; 1 ← `transform10`

#### `/CreateKnobs/CreateKnob_02/skin5` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateKnobs/CreateKnob_02/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateKnobs/CreateKnob_02/merge8` — `merge`
- inputs: 0 ← `transform10`; 1 ← `transform11`

#### `/CreateKnobs/CreateKnob_02/skin6` — `skin`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateKnobs/CreateKnob_02/merge10` — `merge`
- inputs: 0 ← `skin4`; 1 ← `skin5`; 2 ← `skin6`

#### `/CreateKnobs/CreateKnob_02/convert2` — `convert`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateKnobs/CreateKnob_02/fuse2` — `fuse::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateKnobs/CreateKnob_02/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateKnobs/CreateKnob_02/transform12` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.08014631271362305 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.9 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateKnobs/CreateKnob_02/transform13` — `xform`
- inputs: 0 ← `transform12`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.0276108980178833 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateKnobs/CreateKnob_02/merge9` — `merge`
- inputs: 0 ← `transform11`; 1 ← `transform12`; 2 ← `transform13`

#### `/CreateKnobs/CreateKnob_02/skin7` — `skin`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "on"

#### `/CreateKnobs/CreateKnob_02/convert1` — `convert`
- inputs: 0 ← `skin7`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 6 · `orderu` = 4

#### `/CreateKnobs/CreateKnob_02/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateKnobs/CreateKnob_02/merge11` — `merge`
- inputs: 0 ← `EdgeBev1`; 1 ← `fuse1`

#### `/CreateKnobs/CreateKnob_02/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.014 · `filletshape` = "round" · `divisions` = 4

#### `/CreateKnobs/CreateKnob_02/groupdelete3` — `groupdelete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateKnobs/CreateKnob_02/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `groupdelete3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateKnobs/CreateKnob_02/divide3` — `divide`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `brick` = "off" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/CreateKnobs/CreateKnob_02/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `divide3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Knob02BlackPlastic

#### `/CreateKnobs/CreateKnob_02/normal3` — `normal`
- inputs: 0 ← `attribcreate3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateKnobs/CreateKnob_02/color3` — `color`
- inputs: 0 ← `normal3`
- parms: `class` = 3 · `color` = 0.05000000074505806 0.05000000074505806 0.05000000074505806 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateKnobs/CreateKnob_02/merge5` — `merge`
- inputs: 0 ← `color1`; 1 ← `color2`; 2 ← `color3`

#### `/CreateKnobs/CreateKnob_02/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/CreateKnobs/CreateKnob_02/transform14` — `xform`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.1

#### `/CreateKnobs/CreateKnob_02/transform15` — `xform` [display, render]
- inputs: 0 ← `transform14`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `addattrib` = "on"

#### `/CreateKnobs/CreateKnob_02/output0` — `output`
- inputs: 0 ← `transform15`
- parms: `outputidx` = 0

### Network `/CreateKnobs/CreateKnob_03` (17 nodes, context Sop)


#### `/CreateKnobs/CreateKnob_03/curve1` — `curve::2.0`
- extra files (locked/stashed data?): curve1.data
- parms: `sepparm3` =  · `outputtype` = "bezier" · `convertcurves` = "on" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIwLjUuMzcwJgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEQKwQLdmVydGV4Y291bnQmBBEQKwUOcHJpbWl0aXZlY291bnQmBREBKwYEaW5mbyYGeysHCGhvc3RuYW1lJgcrCAlBT0QtQVctMDEmCCsJBGRhdGUmCSsKEzIwMjQtMTEtMTEgMDc6MzM6MzcmCisLBmFydGlzdCYLKwwFam9yZGEmDCsNCHNvZnR3YXJlJg0rDhBIb3VkaW5pIDIwLjUuMzcwJg4rDwZib3VuZHMmD0AZBq5H4b0AAAAAuuz/PgrXYz8AAAAAAAAAACsQEXByaW1jb3VudF9zdW1tYXJ5JhAnGSAgICAgICAgICAxIEJlemllciBDdXJ2ZQorERFhdHRyaWJ1dGVfc3VtbWFyeSYRJ7ggICAgIDQgcG9pbnQgYXR0cmlidXRlczoJX19wdHByaW1pZHgsIFAsIF9faW50ZXJuYWxfcHRudW0sIF9fcHRpZHhpbnByaW0KICAgICAyIHByaW1pdGl2ZSBhdHRyaWJ1dGVzOglfX3ByaW1fbGFzdHB0aWR4LCBfX2ludGVybmFsX3ByaW1udW0KICAgICAxIGdsb2JhbCBhdHRyaWJ1dGVzOglfX3JvdW5kZWRjb3JuZXJwdHMKKxINZ3JvdXBfc3VtbWFyeSYSJ40gICAgIDUgcG9pbnQgZ3JvdXBzOgkJX19hbmNob3JfcG9pbnRzCglfX2F1dG9fcHRzCglfX3JvdW5kX2Nvcm5lcl9wdHMKCV9fYnJva2VuX3B0cwoJX191bmJhbGFuY2VkX3B0cwogICAgIDEgcHJpbWl0aXZlIGdyb3VwczoJX19pbnB1dF9wcmltcwp9KxMIdG9wb2xvZ3kmE1srFAhwb2ludHJlZiYUWysVB2luZGljZXMmFUASEAAAAQACAAMABAAFAAYABwAIAAkACgALAAwADQAOAA8AXV0rFgphdHRyaWJ1dGVzJhZbKxcPcG9pbnRhdHRyaWJ1dGVzJhdbW1srGAVzY29wZSYYKxkGcHVibGljJhkrGgR0eXBlJhorGwdudW1lcmljJhsrHARuYW1lJhwrHQFQJh0rHgdvcHRpb25zJh57Jhp7JhorHwZzdHJpbmcmHysgBXZhbHVlJiArIQVwb2ludCYhfX1dWysiBHNpemUmIhEDKyMHc3RvcmFnZSYjKyQIZnByZWFsMzImJCslCGRlZmF1bHRzJiVbJiIRASYjKyYIZnByZWFsNjQmJisnBnZhbHVlcyYnQBoBAAAAAAAAAABdJidbJiIRAyYjJiQrKAhwYWdlc2l6ZSYoEgAEKykLcmF3cGFnZWRhdGEmKUAZMAAAAAAAAAA/AAAAAKIijLy67P8+AAAAAK5H4b1cjwI/AAAAAK5H4b32KBw/AAAAAK5H4b3WozA/AAAAAArXo7yPwjU/AAAAAArXo7wUrkc/AAAAAArXo7zMzEw/AAAAAArXo7zMzEw/AAAAAArXo7zMzEw/AAAAAArXo7zMzEw/AAAAAArXo7woXE8/AAAAAArXo7yZmVk/AAAAAArXo7xSuF4/AAAAAArXo7wK12M/AAAAAAAAAAAK12M/AAAAAF1dXVtbJhgmGSYaJhsmHCsqEF9faW50ZXJuYWxfcHRudW0mKiYeeyYaeyYaJh8mICsrFW5vbmFyaXRobWV0aWNfaW50ZWdlciYrfX1dWyYiEQEmIyssBWludDMyJiwmJVsmIhEBJiMrLQVpbnQ2NCYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEJilAExAAAAAAAQAAAAIAAAADAAAABAAAAAUAAAAGAAAABwAAAAgAAAAJAAAACgAAAAsAAAAMAAAADQAAAA4AAAAPAAAAXV1dW1smGCYZJhomGyYcKy4NX19wdGlkeGlucHJpbSYuJh57Jhp7JhomHyYgJit9fV1bJiIRASYjJiwmJVsmIhEBJiMmLSYnQBQB//////////9dJidbJiIRASYjJiwmKBIABCYpQBMQAAAAAAEAAAACAAAAAwAAAAQAAAAFAAAABgAAAAcAAAAIAAAACQAAAAoAAAALAAAADAAAAA0AAAAOAAAADwAAAF1dXVtbJhgmGSYaJhsmHCsvC19fcHRwcmltaWR4Ji8mHnsmGnsmGiYfJiAmK319XVsmIhEBJiMmLCYlWyYiEQEmIyYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEKzARY29uc3RhbnRwYWdlZmxhZ3MmMFtAEAEBAAAAXSYpQBMBAAAAAF1dXV0rMRNwcmltaXRpdmVhdHRyaWJ1dGVzJjFbW1smGCYZJhomGyYcKzISX19pbnRlcm5hbF9wcmltbnVtJjImHnsmGnsmGiYfJiAmK319XVsmIhEBJiMmLCYlWyYiEQEmIyYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEJjBbQBABAQAAAF0mKUATAQAAAABdXV1bWyYYJhkmGiYbJhwrMxBfX3ByaW1fbGFzdHB0aWR4JjMmHnsmGnsmGiYfJiAmK319XVsmIhEBJiMmLCYlWyYiEQEmIyYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEJjBbQBABAQAAAF0mKUATAQ8AAABdXV1dKzQQZ2xvYmFsYXR0cmlidXRlcyY0W1tbJhgmGSYaJh8mHCs1El9fcm91bmRlZGNvcm5lcnB0cyY1Jh57fV1bJiIRASYjJiwrNgdzdHJpbmdzJjZbXSYVWyYiEQEmIyYsJigSAAQmMFtAEAEBAAAAXSYpQBMB/////11dXV1dKzcKcHJpbWl0aXZlcyY3W1tbJhorOAtCZXppZXJDdXJ2ZSY4XVsrOQZ2ZXJ0ZXgmOUASEAAAAQACAAMABAAFAAYABwAIAAkACgALAAwADQAOAA8AKzoGY2xvc2VkJjowKzsFYmFzaXMmO1smGis8BkJlemllciY8Kz0Fb3JkZXImPREEKz4Fa25vdHMmPkAaBgAAAAAAAAAAmpmZmZmZyT+amZmZmZnZPzQzMzMzM+M/mpmZmZmZ6T8AAAAAAADwP11dXV0rPwtwb2ludGdyb3VwcyY/W1tbJhwrQA9fX2FuY2hvcl9wb2ludHMmQF1bK0EJc2VsZWN0aW9uJkFbK0IJdW5vcmRlcmVkJkJbK0MCaTgmQ0AREAEAAAEAAAEAAAEAAAEAAAFdXV1dW1smHCtECl9fYXV0b19wdHMmRF1bJkFbJkJbJkNAERAAAAAAAAAAAAAAAAAAAAAAXV1dXVtbJhwrRRJfX3JvdW5kX2Nvcm5lcl9wdHMmRV1bJkFbJkJbJkNAERAAAAAAAAAAAAAAAAAAAAAAXV1dXVtbJhwrRgxfX2Jyb2tlbl9wdHMmRl1bJkFbJkJbJkNAERABAAAAAAAAAAABAAAAAAAAXV1dXVtbJhwrRxBfX3VuYmFsYW5jZWRfcHRzJkddWyZBWyZCWyZDQBEQAAAAAQAAAQAAAAAAAQAAAV1dXV1dK0gPcHJpbWl0aXZlZ3JvdXBzJkhbW1smHCtJDV9faW5wdXRfcHJpbXMmSV1bJkFbJkJbJkNAEQEBXV1dXV0nBWluZGV4WycOaW50ZWdlcmVudHJpZXN7fScNc3RyaW5nZW50cmllc3t9JxFpbnRlZ2Vya2V5ZW50aXJlc3t9JxBzdHJpbmdrZXllbnRyaWVze31dJw1pbmRleHBvc2l0aW9uFGYAAAAAAAAAXQ== · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIwLjUuMzcwJgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxE6KwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHCGhvc3RuYW1lJgcrCAlBT0QtQVctMDEmCCsJBGRhdGUmCSsKEzIwMjQtMTEtMTEgMDc6MzM6MzcmCisLBmFydGlzdCYLKwwFam9yZGEmDCsNCHNvZnR3YXJlJg0rDhBIb3VkaW5pIDIwLjUuMzcwJg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8rABICAgIDMwIHBvaW50IGF0dHJpYnV0ZXM6CWFkZHB0cywgbWFpbnRhaW5wb2ludCwgaGFuZGxlcDBwb3MsIHRyYW5zbGF0ZSwgUCwgYWN0aXZlcHJpbSwgb3B0eXBlLCBwaXZvdHJvdGF0ZSwgaGFuZGxlcDFwb3MsIHJvdW5kY29ybmVycHRzLCBoYW5kbGVwMnBvcywgZ3JvdXBzaW5nbGVwb2ludCwgcm90YXRlLCBhdXRvYmV6aWVyLCBhY3RpdmVwb2ludHMsIG91dHB1dHR5cGUsIHBsYW5lbm1sLCBzY2FsZSwgYXV0b3B0cywgcGxhbmVvcmlnLCBjb25zdHJhaW5zdHJhaWdodGVuLCBhcHByb3hlbmR0YW5nZW50cywgcm91bmRjb3JuZXJyYWRpdXMsIHNlZ21lbnRiZXppZXJjbG9zZSwgaW50ZXJwbWV0aG9kLCBjb3JuZXJwdHMsIHBpdm90dHJhbnNsYXRlLCBzbW9vdGhwdHMsIGhhbmRsZXB0cywgb3JkZXIKICAgICAxIGdsb2JhbCBhdHRyaWJ1dGVzOgl2YXJtYXAKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5hbWUmGisbAVAmGyscB29wdGlvbnMmHHsmGHsmGCsdBnN0cmluZyYdKx4FdmFsdWUmHisfBXBvaW50Jh99fV1bKyAEc2l6ZSYgEQMrIQdzdG9yYWdlJiErIghmcHJlYWwzMiYiKyMIZGVmYXVsdHMmI1smIBEBJiErJAhmcHJlYWw2NCYkKyUGdmFsdWVzJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIismCHBhZ2VzaXplJiYSAAQrJxFjb25zdGFudHBhZ2VmbGFncyYnW0AQAQEAAABdKygLcmF3cGFnZWRhdGEmKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJh0mGispDGFjdGl2ZXBvaW50cyYpJhx7fV1bJiARASYhKyoFaW50MzImKisrB3N0cmluZ3MmK1srLAE2JiwrLQEzJi0rLgEwJi4rLwExJi8rMAM2IDkmMCsxAjEyJjErMgc5IDEyIDE1JjIrMwE0JjMrNAIxNSY0KzUBMiY1KzYGNiA5IDEyJjYrNwIxNCY3XSYTWyYgEQEmISYqJiYSAAQmKEATOv//////////////////////////AAAAAAEAAAABAAAAAQAAAAIAAAADAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAFAAAABgAAAAUAAAAFAAAAAQAAAAEAAAABAAAABwAAAAcAAAABAAAAAQAAAAEAAAAIAAAACAAAAAgAAAABAAAAAQAAAAEAAAAHAAAAAQAAAAEAAAAJAAAAAwAAAAIAAAACAAAAAgAAAAkAAAAJAAAABwAAAAEAAAAAAAAAAAAAAAoAAAAIAAAACwAAAAEAAAABAAAAAQAAAAEAAAAJAAAAAwAAAAkAAABdXV1bWyYWJhcmGCYZJhorOAphY3RpdmVwcmltJjgmHHsmGHsmGCYdJh4rORVub25hcml0aG1ldGljX2ludGVnZXImOX19XVsmIBEBJiEmKiYjWyYgEQEmISs6BWludDY0JjomJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJh0mGis7BmFkZHB0cyY7Jhx7fV1bJiARASYhJiomK1srPIEwLjAsMC41LDAuMCAtMC4wOTk5OTk5OTQwMzk1MzU1MiwwLjUsMC4wIC0wLjA5OTk5OTk5NDAzOTUzNTUyLDAuNTk5OTk5OTY0MjM3MjEzMSwwLjAgLTAuMDk5OTk5OTk0MDM5NTM1NTIsMC41OTk5OTk5NjQyMzcyMTMxLDAuMCAmPCs9gy0wLjA5OTk5OTk5NDAzOTUzNTUyLDAuNTk5OTk5OTY0MjM3MjEzMSwwLjAgLTAuMDk5OTk5OTk3NzY0ODI1ODIsMC42OTk5OTk5ODgwNzkwNzEsMC4wIC0wLjAyOTk5OTk5OTMyOTQ0Nzc0NiwwLjY5OTk5OTk4ODA3OTA3MSwwLjAgJj0rPmgwLjAzOTk5OTk5NTM4MDY0MDAzLDAuNjk5OTk5OTg4MDc5MDcxLDAuMCAtMC4wMjk5OTk5OTkzMjk0NDc3NDYsMC43NSwwLjAgLTAuMDI5OTk5OTk5MzI5NDQ3NzQ2LDAuNzUsMC4wICY+Kz93LTAuMDI5OTk5OTk5MzI5NDQ3NzQ2LDAuNzUsMC4wIC0wLjAyOTk5OTk5OTMyOTQ0Nzc0NiwwLjg1OTk5OTk1NDcwMDQ3LDAuMCAtMC4wMjk5OTk5OTkzMjk0NDc3NDYsMC44OTk5OTk5NzYxNTgxNDIxLDAuMCAmPytAdS0wLjAyOTk5OTk5OTMyOTQ0Nzc0NiwwLjkzOTk5OTk5NzYxNTgxNDIsMC4wIC0wLjAyOTk5OTk5OTMyOTQ0Nzc0NiwwLjk2OTk5OTk2OTAwNTU4NDcsMC4wIDAuMCwwLjk2OTk5OTk2OTAwNTU4NDcsMC4wICZAXSYTWyYgEQEmISYqJiYSAAQmKEATOgAAAAABAAAAAgAAAAMAAAAEAAAA//////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////////9dXV1bWyYWJhcmGCYZJhorQRFhcHByb3hlbmR0YW5nZW50cyZBJhx7Jhh7JhgmHSYeJjl9fV1bJiARASYhJiomI1smIBEBJiEmOiYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihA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AAAAAAAAAAAAgD8AAAAAAAAAAI/C9bwzMzM/AAAAAI/C9bwzMzM/AAAAAI/C9bwzMzM/AAAAAMzMzL0zMzM/AAAAAMzMTL0AAAA/AAAAAMzMzL0zMzM/AAAAAMzMzL0zMzM/AAAAAMzMzL0zMzM/AAAAAI/C9bzrUTg/AAAAAI/C9bzrUTg/AAAAAI/C9bzMzEw/AAAAAOtReD/rUXg/AAAAAOtReD/rUXg/AAAAAI/C9bwK12M/AAAAAI/C9bwK12M/AAAAAI/C9bzMzEw/AAAAAMzMzL1H4To/AAAAAMzMzL17FC4/AAAAAMzMzL0zMzM/AAAAANh2zr38MjM/AAAAAMzMzL0ehSs/AAAAAMzMzL0zMzM/AAAAAK5H4b3sUTg/AAAAAAAAAAAg16O8AAAAAI/C9bz1KFw/AAAAAAAAAACAwvW8AAAAAAAAAACAwvW8AAAAAOdA/L3m8Tk/AAAAAOdA/L3MBTY/AAAAAGxR/r3tiTY/AAAAAI/C9b0u9TY/AAAAAI/C9b0u9TY/AAAAAArXo7wAAAA/AAAAAI/C9b2kcD0/AAAAAI/C9b2kcD0/AAAAAArXo7wAAAA/AAAAAI/C9b2kcD0/AAAAAI/C9b2kcD0/AAAAAI/C9b2PwjU/AAAAAK5H4b0zMzM/AAAAALnu4L0wMzM/AAAAAI/C9bzMzEw/AAAAAI/C9bzMzEw/AAAAAI/C9bzMzEw/AAAAAArXYz8K12M/AAAAAArXo7xSuF4/AAAAALnu4L0wMzM/AAAAALnu4L3UozA/AAAAAHTK4b3QozA/AAAAAK5H4b3WozA/AAAAAKIijLy67P8+AAAAAK5H4b3WozA/AAAAAK5H4b3WozA/AAAAAF1dXVtbJhYmFyYYJhkmGitNCWhhbmRsZXB0cyZNJhx7Jhh7JhgmHSYeJjl9fV1bJiARAyYhJiomI1smIBEBJiEmOiYlQBQB//////////9dJiVbJiARAyYhJiomJhIABCYoQBOu////////////////////////////////////////////////////////////////////////////////BQAAAAYAAAAHAAAA////////////////////////////////AgAAAAMAAAAEAAAA/////wAAAAABAAAAAgAAAAMAAAAEAAAA////////////////////////////////BQAAAAYAAAAHAAAA////////////////BQAAAAYAAAAHAAAADgAAAA8AAAD/////////////////////CwAAAAwAAAANAAAACwAAAAwAAAANAAAABQAAAAYAAAAHAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAADgAAAA8AAAD/////CwAAAAwAAAANAAAADgAAAA8AAAD/////////////////////AgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAA/////wAAAAABAAAAAgAAAAMAAAAEAAAA/////////////////////wAAAAABAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAABQAAAAYAAAAHAAAABQAAAAYAAAAHAAAA////////////////DgAAAA8AAAD/////CwAAAAwAAAANAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAA/////wAAAAABAAAAAgAAAAMAAAAEAAAAAgAAAAMAAAAEAAAAXV1dW1smFiYXJhgmGSYaK04MaW50ZXJwbWV0aG9kJk4mHHsmGHsmGCYdJh4mOX19XVsmIBEBJiEmKiYjWyYgEQEmISY6JiVAFAEAAAAAAAAAAF0mJVsmIBEBJiEmKiYmEgAEJidbQBABAQAAAF0mKEATAQAAAABdXV1bWyYWJhcmGCYZJhorTw1tYWludGFpbnBvaW50Jk8mHHsmGHsmGCYdJh4mOX19XVsmIBEBJiEmKiYjWyYgEQEmISY6JiVAFAEAAAAAAAAAAF0mJVsmIBEBJiEmKiYmEgAEJidbQBABAQAAAF0mKEATAQAAAABdXV1bWyYWJhcmGCYdJhorUAZvcHR5cGUmUCYce31dWyYgEQEmISYqJitbK1ELYXBwZW5kcG9pbnQmUStSEGJlemllcmhhbmRsZW1vdmUmUitTBmV4cGFuZCZTK1QGc21vb3RoJlQrVQl0cmFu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diZhcHByb3hlbmR0YW5nZW50cyAtPiBBUFBST1hFTkRUQU5HRU5UUyZ2K3cYb3V0cHV0dHlwZSAtPiBPVVRQVVRUWVBFJncreA5vcmRlciAtPiBPUkRFUiZ4K3kmcm91bmRjb3JuZXJyYWRpdXMgLT4gUk9VTkRDT1JORVJSQURJVVMmeSt6FmNvcm5lcnB0cyAtPiBDT1JORVJQVFMmeit7FnNtb290aHB0cyAtPiBTTU9PVEhQVFMmeyt8EmF1dG9wdHMgLT4gQVVUT1BUUyZ8K30gcm91bmRjb3JuZXJwdHMgLT4gUk9VTkRDT1JORVJQVFMmfSt+KmNvbnN0cmFpbnN0cmFpZ2h0ZW4gLT4gQ09OU1RSQUlOU1RSQUlHSFRFTiZ+K38caW50ZXJwbWV0aG9kIC0+IElOVEVSUE1FVEhPRCZ/K4AWdHJhbnNsYXRlIC0+IFRSQU5TTEFURSaAK4EQcm90YXRlIC0+IFJPVEFURSaBK4IOc2NhbGUgLT4gU0NBTEUmgiuDIHBpdm90dHJhbnNsYXRlIC0+IFBJVk9UVFJBTlNMQVRFJoMrhBpwaXZvdHJvdGF0ZSAtPiBQSVZPVFJPVEFURSaEK4UWaGFuZGxlcHRzIC0+IEhBTkRMRVBUUyaFK4YaaGFuZGxlcDBwb3MgLT4gSEFORExFUDBQT1MmhiuHGmhhbmRsZXAxcG9zIC0+IEhBTkRMRVAxUE9TJocriBpoYW5kbGVwMnBvcyAtPiBIQU5ETEVQMlBPUyaIK4kWcGxhbmVvcmlnIC0+IFBMQU5FT1JJRyaJK4oUcGxhbmVubWwgLT4gUExBTkVOTUwmiiuLGGF1dG9iZXppZXIgLT4gQVVUT0JFWklFUiaLK4woc2VnbWVudGJlemllcmNsb3NlIC0+IFNFR01FTlRCRVpJRVJDTE9TRSaMXSYTWyYgER0mISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMdAAAAAAEAAAACAAAAAwAAAAQAAAAFAAAABgAAAAcAAAAIAAAACQAAAAoAAAALAAAADAAAAA0AAAAOAAAADwAAABAAAAARAAAAEgAAABMAAAAUAAAAFQAAABYAAAAXAAAAGAAAABkAAAAaAAAAGwAAABwAAABdXV1dXSuNCnByaW1pdGl2ZXMmjVtdJwVpbmRleFsnDmludGVnZXJlbnRyaWVze30nDXN0cmluZ2VudHJpZXN7fScRaW50ZWdlcmtleWVudGlyZXN7fScQc3RyaW5na2V5ZW50cmllc3t9XScNaW5kZXhwb3NpdGlvbhRmAAAAAAAAAF0= · `stashid` = ; · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `cornerpts` = "0 9" · `smoothpts` = "3 6 12 15" · `pivottransformfolder` = 0 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0 · `handlep0pos` = -0.10999999940395355 0.5099999904632568 0 · `handlep1pos` = -0.10999999940395355 0.6100000143051147 0 · `handlep2pos` = -0.10999999940395355 0.6899999380111694 0

#### `/CreateKnobs/CreateKnob_03/mirror1` — `mirror`
- inputs: 0 ← `curve1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = 0 0 0 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "off" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/CreateKnobs/CreateKnob_03/resample1` — `resample`
- inputs: 0 ← `mirror1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "on" · `length` = 0.005 · `dosegs` = "off" · `segs` = 10

#### `/CreateKnobs/CreateKnob_03/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `resample1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 -0.14 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateKnobs/CreateKnob_03/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateKnobs/CreateKnob_03/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateKnobs/CreateKnob_03/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateKnobs/CreateKnob_03/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.006 · `filletshape` = "round" · `divisions` = 6

#### `/CreateKnobs/CreateKnob_03/transform1` — `xform`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateKnobs/CreateKnob_03/transform2` — `xform`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.08474832028150558 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateKnobs/CreateKnob_03/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.2 · `p` = 0 0 ƒ`$ZMIN`

#### `/CreateKnobs/CreateKnob_03/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateKnobs/CreateKnob_03/normal1` — `normal`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateKnobs/CreateKnob_03/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateKnobs/CreateKnob_03/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = KnobStyle_01

#### `/CreateKnobs/CreateKnob_03/transform4` — `xform` [display, render]
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `addattrib` = "on"

#### `/CreateKnobs/CreateKnob_03/output0` — `output`
- inputs: 0 ← `transform4`
- parms: `outputidx` = 0

### Network `/CreateKnobs/CreateKnob_04` (19 nodes, context Sop)


#### `/CreateKnobs/CreateKnob_04/circle7` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 0.1 · `order` = 4 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/CreateKnobs/CreateKnob_04/transform51` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.14969484508037567 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateKnobs/CreateKnob_04/transform52` — `xform`
- inputs: 0 ← `transform51`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.015 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.72 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateKnobs/CreateKnob_04/transform53` — `xform`
- inputs: 0 ← `transform52`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.015 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateKnobs/CreateKnob_04/merge29` — `merge`
- inputs: 0 ← `transform51`; 1 ← `transform52`; 2 ← `transform53`

#### `/CreateKnobs/CreateKnob_04/skin1` — `skin`
- inputs: 0 ← `merge29`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateKnobs/CreateKnob_04/merge30` — `merge`
- inputs: 0 ← `circle7`; 1 ← `transform51`

#### `/CreateKnobs/CreateKnob_04/skin2` — `skin`
- inputs: 0 ← `merge30`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateKnobs/CreateKnob_04/convert1` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateKnobs/CreateKnob_04/convert2` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 5 · `divtrim` = 4 · `orderu` = 4

#### `/CreateKnobs/CreateKnob_04/merge31` — `merge`
- inputs: 0 ← `convert1`; 1 ← `convert2`

#### `/CreateKnobs/CreateKnob_04/fuse7` — `fuse::2.0`
- inputs: 0 ← `merge31`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.0001 · `deldegenpoints` = "on"

#### `/CreateKnobs/CreateKnob_04/polybevel23` — `polybevel::3.0`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=385)]: `group` = p44-45-46-47-48-49-50-51-52-53-54-55-56-57-58-59-60-61-62-63-64-65-66-67-68-69-70-71-72-73-74-75-76-77-78-79-80-81-82-83-84-85-86-87-44 · `grouptype` = "edges" · `offset` = 0.021 · `filletshape` = "round" · `divisions` = 4

#### `/CreateKnobs/CreateKnob_04/polyfill3` — `polyfill`
- inputs: 0 ← `polybevel23`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateKnobs/CreateKnob_04/uvunwrap11` — `uvunwrap`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateKnobs/CreateKnob_04/normal1` — `normal`
- inputs: 0 ← `uvunwrap11`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateKnobs/CreateKnob_04/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = KnobStyle_02

#### `/CreateKnobs/CreateKnob_04/transform2` — `xform` [display, render]
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `addattrib` = "on"

#### `/CreateKnobs/CreateKnob_04/output0` — `output`
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

### Network `/CreateKnobs/CreateKnob_05` (11 nodes, context Sop)


#### `/CreateKnobs/CreateKnob_05/circle7` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 0.02 · `order` = 4 · `divs` = 100 · `arc` = "closed" · `angle` = 0 360

#### `/CreateKnobs/CreateKnob_05/polyextrude19` — `polyextrude::2.0`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01686299405992031 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateKnobs/CreateKnob_05/EdgeBev12` — `groupcreate`
- inputs: 0 ← `polyextrude19`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateKnobs/CreateKnob_05/polybevel19` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev12`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.0006 · `filletshape` = "round" · `divisions` = 6

#### `/CreateKnobs/CreateKnob_05/polyfill3` — `polyfill`
- inputs: 0 ← `polybevel19`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "quads" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateKnobs/CreateKnob_05/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateKnobs/CreateKnob_05/uvunwrap11` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateKnobs/CreateKnob_05/normal1` — `normal`
- inputs: 0 ← `uvunwrap11`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateKnobs/CreateKnob_05/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = KnobStyle_03

#### `/CreateKnobs/CreateKnob_05/transform2` — `xform` [display, render]
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `addattrib` = "on"

#### `/CreateKnobs/CreateKnob_05/output0` — `output`
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

### Network `/CreateKnobs/CreateKnob_06` (16 nodes, context Sop)


#### `/CreateKnobs/CreateKnob_06/circle6` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 0.01 · `order` = 4 · `divs` = 48 · `arc` = "closed" · `angle` = 0 360

#### `/CreateKnobs/CreateKnob_06/polyextrude18` — `polyextrude::2.0`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0.01686299405992031 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateKnobs/CreateKnob_06/box3` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 0.0038684457540512085 0.010548986494541168 0.017469849437475204 · `t` = 0 0.005274493247270584 0.008734924718737602 · `divrate` = 2 2 2

#### `/CreateKnobs/CreateKnob_06/polybevel20` — `polybevel::3.0`
- inputs: 0 ← `box3`
- parms [defaults: consensus(n=385)]: `group` = p2-3 · `grouptype` = "edges" · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 12

#### `/CreateKnobs/CreateKnob_06/boolean13` — `boolean::2.0`
- inputs: 0 ← `polyextrude18`; 1 ← `polybevel20`
- parms [defaults: consensus(n=97)]: `booleanop` = "union" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/CreateKnobs/CreateKnob_06/EdgeBev12` — `groupcreate`
- inputs: 0 ← `boolean13`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/CreateKnobs/CreateKnob_06/polybevel23` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev12`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = 4 · `offset` = 0.0001680902349429459 · `filletshape` = "round" · `divisions` = 6

#### `/CreateKnobs/CreateKnob_06/group9` — `groupcreate`
- inputs: 0 ← `polybevel23`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 0 -1 · `angle` = 0

#### `/CreateKnobs/CreateKnob_06/delete24` — `delete`
- inputs: 0 ← `group9`
- parms [defaults: consensus(n=3347)]: `group` = group9 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreateKnobs/CreateKnob_06/polyfill3` — `polyfill`
- inputs: 0 ← `delete24`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/CreateKnobs/CreateKnob_06/groupdelete1` — `groupdelete`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateKnobs/CreateKnob_06/uvunwrap11` — `uvunwrap`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateKnobs/CreateKnob_06/normal1` — `normal`
- inputs: 0 ← `uvunwrap11`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateKnobs/CreateKnob_06/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = KnobStyle_04

#### `/CreateKnobs/CreateKnob_06/transform2` — `xform` [display, render]
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `addattrib` = "on"

#### `/CreateKnobs/CreateKnob_06/output0` — `output`
- inputs: 0 ← `transform2`
- parms: `outputidx` = 0

### Network `/CreateSmallMetalHandle` (12 nodes, context Sop)


#### `/CreateSmallMetalHandle/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "off" · `usept0` = "on" · `pt0` = 0.05 0 0 · `pt1` = ƒ`ch("pt0x")` 0 0.05 · `pt2` = ƒ`-ch("pt0x")` 0 ƒ`ch("pt1z")` · `pt3` = ƒ`ch("pt2x")` 0 0

#### `/CreateSmallMetalHandle/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=385)]: `group` = "" · `grouptype` = "points" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 6

#### `/CreateSmallMetalHandle/polywire1` — `polywire`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=68)]: `radius` = 0.006 · `jointcorrect` = "on" · `maxscale` = 2 · `div` = 12 · `segscale` = ƒ`1.0 / $NSEG` ƒ`1.0 - 1.0 / $NSEG`

#### `/CreateSmallMetalHandle/GroupWalls3` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `polywire1`

#### `/CreateSmallMetalHandle/polyextrude19` — `polyextrude::2.0`
- inputs: 0 ← `GroupWalls3`
- parms [defaults: consensus(n=2149)]: `group` = z2 · `dist` = 0 · `inset` = -0.003 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateSmallMetalHandle/polyextrude20` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude19`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.0018 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreateSmallMetalHandle/groupdelete2` — `groupdelete`
- inputs: 0 ← `polyextrude20`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateSmallMetalHandle/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete2`

#### `/CreateSmallMetalHandle/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = SmallMetalHandle

#### `/CreateSmallMetalHandle/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateSmallMetalHandle/color8` — `color`
- inputs: 0 ← `uvunwrap1`
- parms: `class` = 3 · `color` = 0.3330000042915344 0.3330000042915344 0.3330000042915344 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateSmallMetalHandle/output0` — `output` [display, render]
- inputs: 0 ← `color8`
- parms: `outputidx` = 0

### Network `/CreateDials` (2 nodes, context Sop)


#### `/CreateDials/Dial_01` — `subnet` [display, render]

#### `/CreateDials/output0` — `output`
- inputs: 0 ← `Dial_01`
- parms: `outputidx` = 0

### Network `/CreateDials/Dial_01` (82 nodes, context Sop)

- dots: __dot1 ← transform8 0 1; __dot2 ← transform8 0 1; __dot3 ← transform7 0 1

#### `/CreateDials/Dial_01/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 1 · `order` = 4 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/CreateDials/Dial_01/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.96

#### `/CreateDials/Dial_01/edit1` — `edit`
- inputs: 0 ← `transform1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = 34 · `grouptype` = "points" · `t` = 0 0.6034042835235596 0 · `s` = 1 1 1 · `p` = -3.276372240179626e-7 -1.0034042596817017 0 · `leadislandhint` = 34 · `distmetric` = "surface" · `rad` = 0.779

#### `/CreateDials/Dial_01/merge1` — `merge`
- inputs: 0 ← `circle1`; 1 ← `edit1`

#### `/CreateDials/Dial_01/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateDials/Dial_01/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.04 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDials/Dial_01/transform3` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.04 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateDials/Dial_01/transform6` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.03999999538064003 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.02 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateDials/Dial_01/merge2` — `merge`
- inputs: 0 ← `circle1`; 1 ← `transform2`; 2 ← `transform3`; 3 ← `transform6`

#### `/CreateDials/Dial_01/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateDials/Dial_01/transform4` — `xform`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.00037653952836990377 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.98 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateDials/Dial_01/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.025932440757751467 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.98 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateDials/Dial_01/merge4` — `merge`
- inputs: 0 ← `edit1`; 1 ← `transform4`; 2 ← `transform5`

#### `/CreateDials/Dial_01/skin3` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateDials/Dial_01/merge3` — `merge`
- inputs: 0 ← `skin1`; 1 ← `skin3`

#### `/CreateDials/Dial_01/reverse1` — `reverse`
- inputs: 0 ← `skin2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateDials/Dial_01/transform7` — `xform`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateDials/Dial_01/transform8` — `xform`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.2 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateDials/Dial_01/merge5` — `merge`
- inputs: 0 ← `transform7`; 1 ← `transform8`

#### `/CreateDials/Dial_01/transform9` — `xform`
- inputs: 0 ← `transform8`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.05 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.01 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateDials/Dial_01/transform10` — `xform`
- inputs: 0 ← `transform9`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.05 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.02 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateDials/Dial_01/transform11` — `xform`
- inputs: 0 ← `transform10`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.008 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateDials/Dial_01/skin4` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateDials/Dial_01/reverse2` — `reverse`
- inputs: 0 ← `skin4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateDials/Dial_01/transform12` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.03 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.98

#### `/CreateDials/Dial_01/transform13` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.03999999910593033 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.98

#### `/CreateDials/Dial_01/merge6` — `merge`
- inputs: 0 ← `(__dot3)`; 1 ← `(__dot2)`

#### `/CreateDials/Dial_01/skin5` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateDials/Dial_01/carve1` — `carve`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateDials/Dial_01/transform15` — `xform`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 30 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateDials/Dial_01/resample1` — `resample`
- inputs: 0 ← `transform15`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 3

#### `/CreateDials/Dial_01/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `resample1`
- parms: `snippet` = "@N = {0.0, 0.0, 1.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/CreateDials/Dial_01/HardwareMaker1` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `HardwareStyle` = "1" · `FinalScale` = 0.18 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/CreateDials/Dial_01/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `HardwareMaker1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/CreateDials/Dial_01/merge7` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `transform9`; 2 ← `transform10`; 3 ← `transform11`

#### `/CreateDials/Dial_01/skin6` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateDials/Dial_01/reverse4` — `reverse`
- inputs: 0 ← `skin6`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateDials/Dial_01/transform14` — `xform`
- inputs: 0 ← `transform11`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.10799999441951513 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateDials/Dial_01/merge8` — `merge`
- inputs: 0 ← `transform11`; 1 ← `transform14`

#### `/CreateDials/Dial_01/skin7` — `skin`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateDials/Dial_01/reverse5` — `reverse`
- inputs: 0 ← `skin7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateDials/Dial_01/color2` — `color`
- inputs: 0 ← `transform12`
- parms: `class` = 3 · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateDials/Dial_01/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateDials/Dial_01/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Dial01Glass

#### `/CreateDials/Dial_01/color3` — `color`
- inputs: 0 ← `transform13`
- parms: `class` = 3 · `color` = 0.666700005531311 0.666700005531311 0.666700005531311 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateDials/Dial_01/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateDials/Dial_01/attribcreate3` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap3`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Dial01Graphic

#### `/CreateDials/Dial_01/merge9` — `merge`
- inputs: 0 ← `attribcreate2`; 1 ← `attribcreate3`

#### `/CreateDials/Dial_01/convert1` — `convert`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 2 · `orderu` = 4

#### `/CreateDials/Dial_01/convert3` — `convert`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 3 · `orderu` = 4

#### `/CreateDials/Dial_01/convert4` — `convert`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/CreateDials/Dial_01/convert5` — `convert`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 3 · `orderu` = 4

#### `/CreateDials/Dial_01/convert6` — `convert`
- inputs: 0 ← `reverse5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/CreateDials/Dial_01/merge12` — `merge`
- inputs: 0 ← `convert1`; 1 ← `convert3`; 2 ← `convert4`; 3 ← `convert5`; 4 ← `convert6`

#### `/CreateDials/Dial_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/CreateDials/Dial_01/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/CreateDials/Dial_01/color1` — `color`
- inputs: 0 ← `uvflatten1`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateDials/Dial_01/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Dial01MainPlate

#### `/CreateDials/Dial_01/convert2` — `convert`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 1 · `orderu` = 4

#### `/CreateDials/Dial_01/merge10` — `merge`
- inputs: 0 ← `attribcreate1`; 1 ← `convert2`

#### `/CreateDials/Dial_01/normal1` — `normal`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateDials/Dial_01/color4` — `color`
- inputs: 0 ← `copytopoints1`
- parms: `class` = 3 · `color` = 0.10000000149011612 0.10000000149011612 0.10000000149011612 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateDials/Dial_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `color4`
- parms: `dtldel` = xform

#### `/CreateDials/Dial_01/merge11` — `merge`
- inputs: 0 ← `normal1`; 1 ← `attribdelete1`

#### `/CreateDials/Dial_01/transform17` — `xform`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/CreateDials/Dial_01/curve1` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "polygon" · `convertcurves` = "on" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIwLjUuMzcwJgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEEKwQLdmVydGV4Y291bnQmBBEEKwUOcHJpbWl0aXZlY291bnQmBREBKwYEaW5mbyYGeysHCGhvc3RuYW1lJgcrCAlBT0QtQVctMDEmCCsJBGRhdGUmCSsKEzIwMjQtMTEtMTEgMDc6MzM6MzcmCisLBmFydGlzdCYLKwwFam9yZGEmDCsNCHNvZnR3YXJlJg0rDhBIb3VkaW5pIDIwLjUuMzcwJg4rDwZib3VuZHMmD0AZBrgeRT/helQ/mZmZvszMTD4AAAAAAAAAACsQEXByaW1jb3VudF9zdW1tYXJ5JhAnFCAgICAgICAgICAxIFBvbHlnb24KKxERYXR0cmlidXRlX3N1bW1hcnkmESe4ICAgICA0IHBvaW50IGF0dHJpYnV0ZXM6CV9fcHRwcmltaWR4LCBQLCBfX2ludGVybmFsX3B0bnVtLCBfX3B0aWR4aW5wcmltCiAgICAgMiBwcmltaXRpdmUgYXR0cmlidXRlczoJX19wcmltX2xhc3RwdGlkeCwgX19pbnRlcm5hbF9wcmltbnVtCiAgICAgMSBnbG9iYWwgYXR0cmlidXRlczoJX19yb3VuZGVkY29ybmVycHRzCisSDWdyb3VwX3N1bW1hcnkmEidZICAgICAyIHBvaW50IGdyb3VwczoJCV9fYW5jaG9yX3BvaW50cwoJX19hdXRvX3B0cwogICAgIDEgcHJpbWl0aXZlIGdyb3VwczoJX19pbnB1dF9wcmltcwp9KxMIdG9wb2xvZ3kmE1srFAhwb2ludHJlZiYUWysVB2luZGljZXMmFUASBAAAAQACAAMAXV0rFgphdHRyaWJ1dGVzJhZbKxcPcG9pbnRhdHRyaWJ1dGVzJhdbW1srGAVzY29wZSYYKxkGcHVibGljJhkrGgR0eXBlJhorGwdudW1lcmljJhsrHARuYW1lJhwrHQFQJh0rHgdvcHRpb25zJh57Jhp7JhorHwZzdHJpbmcmHysgBXZhbHVlJiArIQVwb2ludCYhfX1dWysiBHNpemUmIhEDKyMHc3RvcmFnZSYjKyQIZnByZWFsMzImJCslCGRlZmF1bHRzJiVbJiIRASYjKyYIZnByZWFsNjQmJisnBnZhbHVlcyYnQBoBAAAAAAAAAABdJidbJiIRAyYjJiQrKAhwYWdlc2l6ZSYoEgAEKykLcmF3cGFnZWRhdGEmKUAZDMzMTD+ZmZm+AAAAALgeRT+4HoW+AAAAAMzMTD/MzEw+AAAAAOF6VD+4HoW+AAAAAF1dXVtbJhgmGSYaJhsmHCsqEF9faW50ZXJuYWxfcHRudW0mKiYeeyYaeyYaJh8mICsrFW5vbmFyaXRobWV0aWNfaW50ZWdlciYrfX1dWyYiEQEmIyssBWludDMyJiwmJVsmIhEBJiMrLQVpbnQ2NCYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEJilAEwQAAAAAAQAAAAIAAAADAAAAXV1dW1smGCYZJhomGyYcKy4NX19wdGlkeGlucHJpbSYuJh57Jhp7JhomHyYgJit9fV1bJiIRASYjJiwmJVsmIhEBJiMmLSYnQBQB//////////9dJidbJiIRASYjJiwmKBIABCYpQBMEAAAAAAEAAAACAAAAAwAAAF1dXVtbJhgmGSYaJhsmHCsvC19fcHRwcmltaWR4Ji8mHnsmGnsmGiYfJiAmK319XVsmIhEBJiMmLCYlWyYiEQEmIyYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEKzARY29uc3RhbnRwYWdlZmxhZ3MmMFtAEAEBAAAAXSYpQBMBAAAAAF1dXV0rMRNwcmltaXRpdmVhdHRyaWJ1dGVzJjFbW1smGCYZJhomGyYcKzISX19pbnRlcm5hbF9wcmltbnVtJjImHnsmGnsmGiYfJiAmK319XVsmIhEBJiMmLCYlWyYiEQEmIyYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEJjBbQBABAQAAAF0mKUATAQAAAABdXV1bWyYYJhkmGiYbJhwrMxBfX3ByaW1fbGFzdHB0aWR4JjMmHnsmGnsmGiYfJiAmK319XVsmIhEBJiMmLCYlWyYiEQEmIyYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEJjBbQBABAQAAAF0mKUATAQMAAABdXV1dKzQQZ2xvYmFsYXR0cmlidXRlcyY0W1tbJhgmGSYaJh8mHCs1El9fcm91bmRlZGNvcm5lcnB0cyY1Jh57fV1bJiIRASYjJiwrNgdzdHJpbmdzJjZbXSYVWyYiEQEmIyYsJigSAAQmMFtAEAEBAAAAXSYpQBMB/////11dXV1dKzcKcHJpbWl0aXZlcyY3W1tbJhorOANwX3ImOF1bKzkDc192JjkRACs6A25fcCY6EQErOwNuX3YmO0ARAQRdXV0rPAtwb2ludGdyb3VwcyY8W1tbJhwrPQ9fX2FuY2hvcl9wb2ludHMmPV1bKz4Jc2VsZWN0aW9uJj5bKz8JdW5vcmRlcmVkJj9bK0ACaTgmQEARBAEBAQFdXV1dW1smHCtBCl9fYXV0b19wdHMmQV1bJj5bJj9bJkBAEQQAAAAAXV1dXV0rQg9wcmltaXRpdmVncm91cHMmQltbWyYcK0MNX19pbnB1dF9wcmltcyZDXVsmPlsmP1smQEARAQFdXV1dXScFaW5kZXhbJw5pbnRlZ2VyZW50cmllc3t9Jw1zdHJpbmdlbnRyaWVze30nEWludGVnZXJrZXllbnRpcmVze30nEHN0cmluZ2tleWVudHJpZXN7fV0nDWluZGV4cG9zaXRpb24UZgAAAAAAAABd · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIwLjUuMzcwJgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEGKwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHCGhvc3RuYW1lJgcrCAlBT0QtQVctMDEmCCsJBGRhdGUmCSsKEzIwMjQtMTEtMTEgMDc6MzM6MzcmCisLBmFydGlzdCYLKwwFam9yZGEmDCsNCHNvZnR3YXJlJg0rDhBIb3VkaW5pIDIwLjUuMzcwJg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8rABICAgIDMwIHBvaW50IGF0dHJpYnV0ZXM6CWFkZHB0cywgbWFpbnRhaW5wb2ludCwgaGFuZGxlcDBwb3MsIHRyYW5zbGF0ZSwgUCwgYWN0aXZlcHJpbSwgb3B0eXBlLCBwaXZvdHJvdGF0ZSwgaGFuZGxlcDFwb3MsIHJvdW5kY29ybmVycHRzLCBoYW5kbGVwMnBvcywgZ3JvdXBzaW5nbGVwb2ludCwgcm90YXRlLCBhdXRvYmV6aWVyLCBhY3RpdmVwb2ludHMsIG91dHB1dHR5cGUsIHBsYW5lbm1sLCBzY2FsZSwgYXV0b3B0cywgcGxhbmVvcmlnLCBjb25zdHJhaW5zdHJhaWdodGVuLCBhcHByb3hlbmR0YW5nZW50cywgcm91bmRjb3JuZXJyYWRpdXMsIHNlZ21lbnRiZXppZXJjbG9zZSwgaW50ZXJwbWV0aG9kLCBjb3JuZXJwdHMsIHBpdm90dHJhbnNsYXRlLCBzbW9vdGhwdHMsIGhhbmRsZXB0cywgb3JkZXIKICAgICAxIGdsb2JhbCBhdHRyaWJ1dGVzOgl2YXJtYXAKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5hbWUmGisbAVAmGyscB29wdGlvbnMmHHsmGHsmGCsdBnN0cmluZyYdKx4FdmFsdWUmHisfBXBvaW50Jh99fV1bKyAEc2l6ZSYgEQMrIQdzdG9yYWdlJiErIghmcHJlYWwzMiYiKyMIZGVmYXVsdHMmI1smIBEBJiErJAhmcHJlYWw2NCYkKyUGdmFsdWVzJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIismCHBhZ2VzaXplJiYSAAQrJxFjb25zdGFudHBhZ2VmbGFncyYnW0AQAQEAAABdKygLcmF3cGFnZWRhdGEmKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJh0mGispDGFjdGl2ZXBvaW50cyYpJhx7fV1bJiARASYhKyoFaW50MzImKisrB3N0cmluZ3MmK1srLAMwIDQmLCstATImLV0mE1smIBEBJiEmKiYmEgAEJihAEwb/////////////////////AAAAAAEAAABdXV1bWyYWJhcmGCYZJhorLgphY3RpdmVwcmltJi4mHHsmGHsmGCYdJh4rLxVub25hcml0aG1ldGljX2ludGVnZXImL319XVsmIBEBJiEmKiYjWyYgEQEmISswBWludDY0JjAmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJh0mGisxBmFkZHB0cyYxJhx7fV1bJiARASYhJiomK1srMlgwLjc5OTk5OTk1MjMxNjI4NDIsLTAuMjk5OTk5OTgyMTE4NjA2NTcsMC4wIDAuNzY5OTk5OTgwOTI2NTEzNywtMC4yNTk5OTk5OTA0NjMyNTY4NCwwLjAgJjIrMyswLjc5OTk5OTk1MjMxNjI4NDIsMC4wOTk5OTk5OTQwMzk1MzU1MiwwLjAgJjMrNCwwLjgyOTk5OTk4MzMxMDY5OTUsLTAuMjU5OTk5OTkwNDYzMjU2ODQsMC4wICY0KzUsMC43OTk5OTk5NTIzMTYyODQyLC0wLjI5OTk5OTk4MjExODYwNjU3LDAuMCAmNV0mE1smIBEBJiEmKiYmEgAEJihAEwYAAAAAAQAAAAIAAAADAAAA//////////9dXV1bWyYWJhcmGCYZJhorNhFhcHByb3hlbmR0YW5nZW50cyY2Jhx7Jhh7JhgmHSYeJi99fV1bJiARASYhJiomI1smIBEBJiEmMCYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmGSYaKzcKYXV0b2JlemllciY3Jhx7Jhh7JhgmHSYeJi99fV1bJiARASYhJiomI1smIBEBJiEmMCYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmHSYaKzgHYXV0b3B0cyY4Jhx7fV1bJiARASYhJiomK1tdJhNbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwH/////XV1dW1smFiYXJhgmGSYaKzkTY29uc3RyYWluc3RyYWlnaHRlbiY5Jhx7Jhh7JhgmHSYeJi99fV1bJiARASYhJiomI1smIBEBJiEmMCYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmHSYaKzoJY29ybmVycHRzJjomHHt9XVsmIBEBJiEmKiYrW10mE1smIBEBJiEmKiYmEgAEJidbQBABAQAAAF0mKEATAf////9dXV1bWyYWJhcmGCYZJhorOxBncm91cHNpbmdsZXBvaW50JjsmHHsmGHsmGCYdJh4mL319XVsmIBEBJiEmKiYjWyYgEQEmISYwJiVAFAEAAAAAAAAAAF0mJVsmIBEBJiEmKiYmEgAEJihAEwYAAAAAAAAAAAAAAAAAAAAAAAAAAAEAAABdXV1bWyYWJhcmGCYZJhorPAtoYW5kbGVwMHBvcyY8Jhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYnW0AQAQEAAABdJihAGQMAAIC/AAAAAAAAAABdXV1bWyYWJhcmGCYZJhorPQtoYW5kbGVwMXBvcyY9Jhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYnW0AQAQEAAABdJihAGQMAAAAAAAAAAAAAAABdXV1bWyYWJhcmGCYZJhorPgtoYW5kbGVwMnBvcyY+Jhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYnW0AQAQEAAABdJihAGQMAAIA/AAAAAAAAAABdXV1bWyYWJhcmGCYZJhorPwloYW5kbGVwdHMmPyYceyYYeyYYJh0mHiYvfX1dWyYgEQMmISYqJiNbJiARASYhJjAmJUAUAf//////////XSYlWyYgEQMmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMD////////////////XV1dW1smFiYXJhgmGSYaK0AMaW50ZXJwbWV0aG9kJkAmHHsmGHsmGCYdJh4mL319XVsmIBEBJiEmKiYjWyYgEQEmISYwJiVAFAEAAAAAAAAAAF0mJVsmIBEBJiEmKiYmEgAEJidbQBABAQAAAF0mKEATAQAAAABdXV1bWyYWJhcmGCYZJhorQQ1tYWludGFpbnBvaW50JkEmHHsmGHsmGCYdJh4mL319XVsmIBEBJiEmKiYjWyYgEQEmISYwJiVAFAEAAAAAAAAAAF0mJVsmIBEBJiEmKiYmEgAEJidbQBABAQAAAF0mKEATAQAAAABdXV1bWyYWJhcmGCYdJhorQgZvcHR5cGUmQiYce31dWyYgEQEmISYqJitbK0MLYXBwZW5kcG9pbnQmQytEBGZ1c2UmRCtFCXRyYW5zZm9ybSZFXSYTWyYgEQEmISYqJiYSAAQmKEATBgAAAAAAAAAAAAAAAAAAAAABAAAAAgAAAF1dXVtbJhYmFyYYJhkmGitGBW9yZGVyJkYmHHsmGHsmGCYdJh4mL319XVsmIBEBJiEmKiYjWyYgEQEmISYwJiVAFAEEAAAAAAAAAF0mJVsmIBEBJiEmKiYmEgAEJidbQBABAQAAAF0mKEATAQQAAABdXV1bWyYWJhcmGCYdJhorRwpvdXRwdXR0eXBlJkcmHHt9XVsmIBEBJiEmKiYrWytIB3BvbHlnb24mSF0mE1smIBEBJiEmKiYmEgAEJidbQBABAQAAAF0mKEATAQAAAABdXV1bWyYWJhcmGCYZJhorSQtwaXZvdHJvdGF0ZSZJJhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYnW0AQAQEAAABdJihAGQMAAAAAAAAAAAAAAABdXV1bWyYWJhcmGCYZJhorSg5waXZvdHRyYW5zbGF0ZSZKJhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYoQBkSAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAzMxMP8zMzD0AAAAAXV1dW1smFiYXJhgmGSYaK0sIcGxhbmVubWwmSyYce31dWyYgEQMmISYiJiNbJiARASYhJiQmJUAaAQAAAAAAAAAAXSYlWyYgEQMmISYiJiYSAAQmJ1tAEAEBAAAAXSYoQBkDAAAAAAAAgD8AAAAAXV1dW1smFiYXJhgmGSYaK0wJcGxhbmVvcmlnJkwmHHt9XVsmIBEDJiEmIiYjWyYgEQEmISYkJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIiYmEgAEJidbQBABAQAAAF0mKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJhkmGitNBnJvdGF0ZSZNJhx7fV1bJiARAyYhJiImI1smIBEBJiEmJCYlQBoBAAAAAAAAAABdJiVbJiARAyYhJiImJhIABCYnW0AQAQEAAABdJihAGQMAAAAAAAAAAAAAAABdXV1bWyYWJhcmGCYdJhorTg5yb3VuZGNvcm5lcnB0cyZOJhx7fV1bJiARASYhJiomK1tdJhNbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwH/////XV1dW1smFiYXJhgmGSYaK08Rcm91bmRjb3JuZXJyYWRpdXMmTyYce31dWyYgEQEmISYiJiNbJiARASYhJiQmJUAaAQAAAAAAAAAAXSYlWyYgEQEmISYiJiYSAAQmJ1tAEAEBAAAAXSYoQBkBAAAAAF1dXVtbJhYmFyYYJhkmGitQBXNjYWxlJlAmHHt9XVsmIBEDJiEmIiYjWyYgEQEmISYkJiVAGgEAAAAAAADwP10mJVsmIBEDJiEmIiYmEgAEJidbQBABAQAAAF0mKEAZAwAAgD8AAIA/AACAP11dXVtbJhYmFyYYJhkmGitREnNlZ21lbnRiZXppZXJjbG9zZSZRJhx7Jhh7JhgmHSYeJi99fV1bJiARASYhJiomI1smIBEBJiEmMCYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEBAAAAXV1dW1smFiYXJhgmHSYaK1IJc21vb3RocHRzJlImHHt9XVsmIBEBJiEmKiYrWytTASomU10mE1smIBEBJiEmKiYmEgAEJidbQBABAQAAAF0mKEATAQAAAABdXV1bWyYWJhcmGCYZJhorVAl0cmFuc2xhdGUmVCYce31dWyYgEQMmISYiJiNbJiARASYhJiQmJUAaAQAAAAAAAAAAXSYlWyYgEQMmISYiJiYSAAQmKEAZEgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAADMzMw9AAAAAF1dXV0rVRBnbG9iYWxhdHRyaWJ1dGVzJlVbW1smFiYXJhgmHSYaK1YGdmFybWFwJlYmHHsrVw5ibG9iOnN0cmluZ3NldCZXeyYYK1gEYm9vbCZYJh4xfX1dWyYgER0mISYqJitbK1kQb3B0eXBlIC0+IE9QVFlQRSZZK1ocYWN0aXZlcG9pbnRzIC0+IEFDVElWRVBPSU5UUyZaK1skZ3JvdXBzaW5nbGVwb2ludCAtPiBHUk9VUFNJTkdMRVBPSU5UJlsrXBBhZGRwdHMgLT4gQUREUFRTJlwrXRhhY3RpdmVwcmltIC0+IEFDVElWRVBSSU0mXSteHm1haW50YWlucG9pbnQgLT4gTUFJTlRBSU5QT0lOVCZeK18mYXBwcm94ZW5kdGFuZ2VudHMgLT4gQVBQUk9YRU5EVEFOR0VOVFMmXytgGG91dHB1dHR5cGUgLT4gT1VUUFVUVFlQRSZgK2EOb3JkZXIgLT4gT1JERVImYStiJnJvdW5kY29ybmVycmFkaXVzIC0+IFJPVU5EQ09STkVSUkFESVVTJmIrYxZjb3JuZXJwdHMgLT4gQ09STkVSUFRTJmMrZBZzbW9vdGhwdHMgLT4gU01PT1RIUFRTJmQrZRJhdXRvcHRzIC0+IEFVVE9QVFMmZStmIHJvdW5kY29ybmVycHRzIC0+IFJPVU5EQ09STkVSUFRTJmYrZypjb25zdHJhaW5zdHJhaWdodGVuIC0+IENPTlNUUkFJTlNUUkFJR0hURU4mZytoHGludGVycG1ldGhvZCAtPiBJTlRFUlBNRVRIT0QmaCtpFnRyYW5zbGF0ZSAtPiBUUkFOU0xBVEUmaStqEHJvdGF0ZSAtPiBST1RBVEUmaitrDnNjYWxlIC0+IFNDQUxFJmsrbCBwaXZvdHRyYW5zbGF0ZSAtPiBQSVZPVFRSQU5TTEFURSZsK20acGl2b3Ryb3RhdGUgLT4gUElWT1RST1RBVEUmbStuFmhhbmRsZXB0cyAtPiBIQU5ETEVQVFMmbitvGmhhbmRsZXAwcG9zIC0+IEhBTkRMRVAwUE9TJm8rcBpoYW5kbGVwMXBvcyAtPiBIQU5ETEVQMVBPUyZwK3EaaGFuZGxlcDJwb3MgLT4gSEFORExFUDJQT1MmcStyFnBsYW5lb3JpZyAtPiBQTEFORU9SSUcmcitzFHBsYW5lbm1sIC0+IFBMQU5FTk1MJnMrdBhhdXRvYmV6aWVyIC0+IEFVVE9CRVpJRVImdCt1KHNlZ21lbnRiZXppZXJjbG9zZSAtPiBTRUdNRU5UQkVaSUVSQ0xPU0UmdV0mE1smIBEdJiEmKiYmEgAEJidbQBABAQAAAF0mKEATHQAAAAABAAAAAgAAAAMAAAAEAAAABQAAAAYAAAAHAAAACAAAAAkAAAAKAAAACwAAAAwAAAANAAAADgAAAA8AAAAQAAAAEQAAABIAAAATAAAAFAAAABUAAAAWAAAAFwAAABgAAAAZAAAAGgAAABsAAAAcAAAAXV1dXV0rdgpwcmltaXRpdmVzJnZbXScFaW5kZXhbJw5pbnRlZ2VyZW50cmllc3t9Jw1zdHJpbmdlbnRyaWVze30nEWludGVnZXJrZXllbnRpcmVze30nEHN0cmluZ2tleWVudHJpZXN7fV0nDWluZGV4cG9zaXRpb24UZgAAAAAAAABd · `stashid` = ; · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `activepoints` = 2 · `pivottransformfolder` = 0 · `pivottranslate` = 0.7999999523162842 0.19999998807907104 0 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/CreateDials/Dial_01/transform19` — `xform`
- inputs: 0 ← `curve1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` 0 0

#### `/CreateDials/Dial_01/transform20` — `xform`
- inputs: 0 ← `transform19`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = 0 -0.26 0

#### `/CreateDials/Dial_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform20`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = -0.001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateDials/Dial_01/reverse6` — `reverse`
- inputs: 0 ← `polyextrude1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateDials/Dial_01/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `reverse6`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateDials/Dial_01/color5` — `color`
- inputs: 0 ← `uvunwrap4`
- parms: `class` = 3 · `color` = 0.20000000298023224 0.20000000298023224 0.20000000298023224 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateDials/Dial_01/attribcreate4` — `attribcreate::2.0`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Dial01Arrow

#### `/CreateDials/Dial_01/normal2` — `normal`
- inputs: 0 ← `attribcreate4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 0 · `origifzero` = "on"

#### `/CreateDials/Dial_01/merge13` — `merge`
- inputs: 0 ← `transform17`; 1 ← `normal2`

#### `/CreateDials/Dial_01/transform16` — `xform`
- inputs: 0 ← `merge13`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateDials/Dial_01/transform18` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.3

#### `/CreateDials/Dial_01/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `transform18`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `expandpadding` = "on" · `packingadvanced` = 1 · `resolution` = "res5"

#### `/CreateDials/Dial_01/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `r` = 0 0 90 · `s` = 1 1 1

#### `/CreateDials/Dial_01/attribdelete2` — `attribdelete`
- inputs: 0 ← `uvtransform1`
- parms: `dtldel` = *

#### `/CreateDials/Dial_01/transform21` — `xform` [display, render]
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$ZMIN` · `addattrib` = "on"

#### `/CreateDials/Dial_01/output0` — `output`
- inputs: 0 ← `transform21`
- parms: `outputidx` = 0

### Network `/CreateToggles` (2 nodes, context Sop)


#### `/CreateToggles/Toggle_01` — `subnet` [display, render]

#### `/CreateToggles/output0` — `output`
- inputs: 0 ← `Toggle_01`
- parms: `outputidx` = 0

### Network `/CreateToggles/Toggle_01` (32 nodes, context Sop)


#### `/CreateToggles/Toggle_01/sphere1` — `sphere`
- parms: `type` = "nurbs" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/CreateToggles/Toggle_01/carve1` — `carve`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.107 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.2 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateToggles/Toggle_01/carve2` — `carve`
- inputs: 0 ← `sphere1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.107 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = ƒ`ch("../carve1/domainv1")` · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateToggles/Toggle_01/sphere2` — `sphere`
- parms: `type` = "nurbs" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `t` = 0 3 0 · `scale` = 0.9 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/CreateToggles/Toggle_01/carve3` — `carve`
- inputs: 0 ← `sphere2`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.107 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.2 · `secondv` = "on" · `domainv2` = 0.8 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateToggles/Toggle_01/carve4` — `carve`
- inputs: 0 ← `sphere2`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0.107 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "off" · `domainv1` = 0.2 · `secondv` = "on" · `domainv2` = 0.8 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/CreateToggles/Toggle_01/merge1` — `merge`
- inputs: 0 ← `carve2`; 1 ← `carve4`

#### `/CreateToggles/Toggle_01/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/CreateToggles/Toggle_01/merge2` — `merge`
- inputs: 0 ← `carve1`; 1 ← `skin1`; 2 ← `carve3`

#### `/CreateToggles/Toggle_01/join1` — `join`
- inputs: 0 ← `merge2`
- parms: `group` = "" · `blend` = "on" · `tolerance` = 1 · `bias` = 0.5 · `knotmult` = "off" · `proximity` = "on" · `dir` = "vjoin" · `joinop` = "all" · `inc` = 2 · `loop` = "off" · `prim` = "off" · `onlyconnected` = "off"

#### `/CreateToggles/Toggle_01/reverse1` — `reverse`
- inputs: 0 ← `join1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateToggles/Toggle_01/curve2` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "polygon" · `convertcurves` = "on" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIwLjUuMzcwJgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEKKwQLdmVydGV4Y291bnQmBBEKKwUOcHJpbWl0aXZlY291bnQmBREBKwYEaW5mbyYGeysHCGhvc3RuYW1lJgcrCAlBT0QtQVctMDEmCCsJBGRhdGUmCSsKEzIwMjQtMTEtMTEgMDc6MzM6MzcmCisLBmFydGlzdCYLKwwFam9yZGEmDCsNCHNvZnR3YXJlJg0rDhBIb3VkaW5pIDIwLjUuMzcwJg4rDwZib3VuZHMmD0AZBgAAAACZmdk/zMwMvwOMVD0AAAAAAAAAACsQEXByaW1jb3VudF9zdW1tYXJ5JhAnFCAgICAgICAgICAxIFBvbHlnb24KKxERYXR0cmlidXRlX3N1bW1hcnkmESe4ICAgICA0IHBvaW50IGF0dHJpYnV0ZXM6CV9fcHRwcmltaWR4LCBQLCBfX2ludGVybmFsX3B0bnVtLCBfX3B0aWR4aW5wcmltCiAgICAgMiBwcmltaXRpdmUgYXR0cmlidXRlczoJX19wcmltX2xhc3RwdGlkeCwgX19pbnRlcm5hbF9wcmltbnVtCiAgICAgMSBnbG9iYWwgYXR0cmlidXRlczoJX19yb3VuZGVkY29ybmVycHRzCisSDWdyb3VwX3N1bW1hcnkmEidZICAgICAyIHBvaW50IGdyb3VwczoJCV9fYW5jaG9yX3BvaW50cwoJX19hdXRvX3B0cwogICAgIDEgcHJpbWl0aXZlIGdyb3VwczoJX19pbnB1dF9wcmltcwp9KxMIdG9wb2xvZ3kmE1srFAhwb2ludHJlZiYUWysVB2luZGljZXMmFUASCgAAAQACAAMABAAFAAYABwAIAAkAXV0rFgphdHRyaWJ1dGVzJhZbKxcPcG9pbnRhdHRyaWJ1dGVzJhdbW1srGAVzY29wZSYYKxkGcHVibGljJhkrGgR0eXBlJhorGwdudW1lcmljJhsrHARuYW1lJhwrHQFQJh0rHgdvcHRpb25zJh57Jhp7JhorHwZzdHJpbmcmHysgBXZhbHVlJiArIQVwb2ludCYhfX1dWysiBHNpemUmIhEDKyMHc3RvcmFnZSYjKyQIZnByZWFsMzImJCslCGRlZmF1bHRzJiVbJiIRASYjKyYIZnByZWFsNjQmJisnBnZhbHVlcyYnQBoBAAAAAAAAAABdJidbJiIRAyYjJiQrKAhwYWdlc2l6ZSYoEgAEKykLcmF3cGFnZWRhdGEmKUAZHgwSCD8DjFQ9AAAAAMzMTD/MzEw9AAAAAMzMTD/MzMy9AAAAAGZmhj/MzMy9AAAAAGZmhj8yM7O+AAAAAJmZ2T8yM7O+AAAAAJmZ2T/MzAy/AAAAAAAAAADMzAy/AAAAAAAAAAD///++AAAAAGZm5j7///++AAAAAF1dXVtbJhgmGSYaJhsmHCsqEF9faW50ZXJuYWxfcHRudW0mKiYeeyYaeyYaJh8mICsrFW5vbmFyaXRobWV0aWNfaW50ZWdlciYrfX1dWyYiEQEmIyssBWludDMyJiwmJVsmIhEBJiMrLQVpbnQ2NCYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEJilAEwoAAAAAAQAAAAIAAAADAAAABAAAAAUAAAAGAAAABwAAAAgAAAAJAAAAXV1dW1smGCYZJhomGyYcKy4NX19wdGlkeGlucHJpbSYuJh57Jhp7JhomHyYgJit9fV1bJiIRASYjJiwmJVsmIhEBJiMmLSYnQBQB//////////9dJidbJiIRASYjJiwmKBIABCYpQBMKAAAAAAEAAAACAAAAAwAAAAQAAAAFAAAABgAAAAcAAAAIAAAACQAAAF1dXVtbJhgmGSYaJhsmHCsvC19fcHRwcmltaWR4Ji8mHnsmGnsmGiYfJiAmK319XVsmIhEBJiMmLCYlWyYiEQEmIyYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEKzARY29uc3RhbnRwYWdlZmxhZ3MmMFtAEAEBAAAAXSYpQBMBAAAAAF1dXV0rMRNwcmltaXRpdmVhdHRyaWJ1dGVzJjFbW1smGCYZJhomGyYcKzISX19pbnRlcm5hbF9wcmltbnVtJjImHnsmGnsmGiYfJiAmK319XVsmIhEBJiMmLCYlWyYiEQEmIyYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEJjBbQBABAQAAAF0mKUATAQAAAABdXV1bWyYYJhkmGiYbJhwrMxBfX3ByaW1fbGFzdHB0aWR4JjMmHnsmGnsmGiYfJiAmK319XVsmIhEBJiMmLCYlWyYiEQEmIyYtJidAFAH//////////10mJ1smIhEBJiMmLCYoEgAEJjBbQBABAQAAAF0mKUATAQkAAABdXV1dKzQQZ2xvYmFsYXR0cmlidXRlcyY0W1tbJhgmGSYaJh8mHCs1El9fcm91bmRlZGNvcm5lcnB0cyY1Jh57fV1bJiIRASYjJiwrNgdzdHJpbmdzJjZbXSYVWyYiEQEmIyYsJigSAAQmMFtAEAEBAAAAXSYpQBMB/////11dXV1dKzcKcHJpbWl0aXZlcyY3W1tbJhorOANwX3ImOF1bKzkDc192JjkRACs6A25fcCY6EQErOwNuX3YmO0ARAQpdXV0rPAtwb2ludGdyb3VwcyY8W1tbJhwrPQ9fX2FuY2hvcl9wb2ludHMmPV1bKz4Jc2VsZWN0aW9uJj5bKz8JdW5vcmRlcmVkJj9bK0ACaTgmQEARCgEBAQEBAQEBAQFdXV1dW1smHCtBCl9fYXV0b19wdHMmQV1bJj5bJj9bJkBAEQoAAAAAAAAAAAAAXV1dXV0rQg9wcmltaXRpdmVncm91cHMmQltbWyYcK0MNX19pbnB1dF9wcmltcyZDXVsmPlsmP1smQEARAQFdXV1dXScFaW5kZXhbJw5pbnRlZ2VyZW50cmllc3t9Jw1zdHJpbmdlbnRyaWVze30nEWludGVnZXJrZXllbnRpcmVze30nEHN0cmluZ2tleWVudHJpZXN7fV0nDWluZGV4cG9zaXRpb24UZgAAAAAAAABd · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIwLjUuMzcwJgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEaKwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHCGhvc3RuYW1lJgcrCAlBT0QtQVctMDEmCCsJBGRhdGUmCSsKEzIwMjQtMTEtMTEgMDc6MzM6MzcmCisLBmFydGlzdCYLKwwFam9yZGEmDCsNCHNvZnR3YXJlJg0rDhBIb3VkaW5pIDIwLjUuMzcwJg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8rABICAgIDMwIHBvaW50IGF0dHJpYnV0ZXM6CWFkZHB0cywgbWFpbnRhaW5wb2ludCwgaGFuZGxlcDBwb3MsIHRyYW5zbGF0ZSwgUCwgYWN0aXZlcHJpbSwgb3B0eXBlLCBwaXZvdHJvdGF0ZSwgaGFuZGxlcDFwb3MsIHJvdW5kY29ybmVycHRzLCBoYW5kbGVwMnBvcywgZ3JvdXBzaW5nbGVwb2ludCwgcm90YXRlLCBhdXRvYmV6aWVyLCBhY3RpdmVwb2ludHMsIG91dHB1dHR5cGUsIHBsYW5lbm1sLCBzY2FsZSwgYXV0b3B0cywgcGxhbmVvcmlnLCBjb25zdHJhaW5zdHJhaWdodGVuLCBhcHByb3hlbmR0YW5nZW50cywgcm91bmRjb3JuZXJyYWRpdXMsIHNlZ21lbnRiZXppZXJjbG9zZSwgaW50ZXJwbWV0aG9kLCBjb3JuZXJwdHMsIHBpdm90dHJhbnNsYXRlLCBzbW9vdGhwdHMsIGhhbmRsZXB0cywgb3JkZXIKICAgICAxIGdsb2JhbCBhdHRyaWJ1dGVzOgl2YXJtYXAKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5hbWUmGisbAVAmGyscB29wdGlvbnMmHHsmGHsmGCsdBnN0cmluZyYdKx4FdmFsdWUmHisfBXBvaW50Jh99fV1bKyAEc2l6ZSYgEQMrIQdzdG9yYWdlJiErIghmcHJlYWwzMiYiKyMIZGVmYXVsdHMmI1smIBEBJiErJAhmcHJlYWw2NCYkKyUGdmFsdWVzJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIismCHBhZ2VzaXplJiYSAAQrJxFjb25zdGFudHBhZ2VmbGFncyYnW0AQAQEAAABdKygLcmF3cGFnZWRhdGEmKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJh0mGispDGFjdGl2ZXBvaW50cyYpJhx7fV1bJiARASYhKyoFaW50MzImKisrB3N0cmluZ3MmK1srLAQwIDEyJiwrLQM0IDUmLSsuBTEgMiAzJi4rLwEyJi8rMAExJjArMQIxMSYxKzINMCAxIDIgMyA0IDUgNiYyKzMDMCAxJjMrNAE5JjQrNQEwJjUrNgE1JjZdJhNbJiARASYhJiomJhIABCYoQBMa////////////////////////////////////////////////////////////////AAAAAAEAAAACAAAAAwAAAAQAAAADAAAABQAAAAYAAAAHAAAACAAAAAkAAAAJAAAACgAAAAEAAABdXV1bWyYWJhcmGCYZJhorNwphY3RpdmVwcmltJjcmHHsmGHsmGCYdJh4rOBVub25hcml0aG1ldGljX2ludGVnZXImOH19XVsmIBEBJiEmKiYjWyYgEQEmISs5BWludDY0JjkmJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJh0mGis6BmFkZHB0cyY6Jhx7fV1bJiARASYhJiomK1srO0YwLjU0OTk5OTk1MjMxNjI4NDIsMC4wLDAuMCAwLjM5OTk5OTk3NjE1ODE0MjEsMC4zNDk5OTk5NjQyMzcyMTMxMywwLjAgJjsrPCowLjM5OTk5OTk3NjE1ODE0MjEsMC40OTk5OTk5NzAxOTc2Nzc2LDAuMCAmPCs9KjAuNzk5OTk5OTUyMzE2Mjg0MiwwLjQ5OTk5OTk3MDE5NzY3NzYsMC4wICY9Kz4qMC43OTk5OTk5NTIzMTYyODQyLDAuMjQ5OTk5OTg1MDk4ODM4OCwwLjAgJj4rPyoxLjA0OTk5OTk1MjMxNjI4NDIsMC4yNDk5OTk5ODUwOTg4Mzg4LDAuMCAmPytAGzEuMDQ5OTk5OTUyMzE2Mjg0MiwwLjAsMC4wICZAK0EbMS42OTk5OTk5Mjg0NzQ0MjYzLDAuMCwwLjAgJkErQisxLjY5OTk5OTkyODQ3NDQyNjMsLTAuNTQ5OTk5OTUyMzE2Mjg0MiwwLjAgJkIrQxwwLjAsLTAuNTQ5OTk5OTUyMzE2Mjg0MiwwLjAgJkMrRBwwLjAsLTAuNDk5OTk5OTcwMTk3Njc3NiwwLjAgJkQrRSwwLjI5OTk5OTk4MjExODYwNjU3LC0wLjQ5OTk5OTk3MDE5NzY3NzYsMC4wICZFK0YbMC41NDk5OTk5NTIzMTYyODQyLDAuMCwwLjAgJkZdJhNbJiARASYhJiomJhIABCYoQBMaAAAAAAEAAAACAAAAAwAAAAQAAAAFAAAABgAAAAcAAAAIAAAACQAAAAoAAAALAAAA//////////////////////////////////////////////////////////////////////////9dXV1bWyYWJhcmGCYZJhorRxFhcHByb3hlbmR0YW5nZW50cyZHJhx7Jhh7JhgmHSYeJjh9fV1bJiARASYhJiomI1smIBEBJiEmOSYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmGSYaK0gKYXV0b2JlemllciZIJhx7Jhh7JhgmHSYeJjh9fV1bJiARASYhJiomI1smIBEBJiEmOSYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmHSYaK0kHYXV0b3B0cyZJJhx7fV1bJiARASYhJiomK1tdJhNbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwH/////XV1dW1smFiYXJhgmGSYaK0oTY29uc3RyYWluc3RyYWlnaHRlbiZKJhx7Jhh7JhgmHSYeJjh9fV1bJiARASYhJiomI1smIBEBJiEmOSYlQBQBAAAAAAAAAABdJiVbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwEAAAAAXV1dW1smFiYXJhgmHSYaK0sJY29ybmVycHRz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dHMgLT4gQ09STkVSUFRTJnUrdhZzbW9vdGhwdHMgLT4gU01PT1RIUFRTJnYrdxJhdXRvcHRzIC0+IEFVVE9QVFMmdyt4IHJvdW5kY29ybmVycHRzIC0+IFJPVU5EQ09STkVSUFRTJngreSpjb25zdHJhaW5zdHJhaWdodGVuIC0+IENPTlNUUkFJTlNUUkFJR0hURU4meSt6HGludGVycG1ldGhvZCAtPiBJTlRFUlBNRVRIT0Qmeit7FnRyYW5zbGF0ZSAtPiBUUkFOU0xBVEUmeyt8EHJvdGF0ZSAtPiBST1RBVEUmfCt9DnNjYWxlIC0+IFNDQUxFJn0rfiBwaXZvdHRyYW5zbGF0ZSAtPiBQSVZPVFRSQU5TTEFURSZ+K38acGl2b3Ryb3RhdGUgLT4gUElWT1RST1RBVEUmfyuAFmhhbmRsZXB0cyAtPiBIQU5ETEVQVFMmgCuBGmhhbmRsZXAwcG9zIC0+IEhBTkRMRVAwUE9TJoErghpoYW5kbGVwMXBvcyAtPiBIQU5ETEVQMVBPUyaCK4MaaGFuZGxlcDJwb3MgLT4gSEFORExFUDJQT1MmgyuEFnBsYW5lb3JpZyAtPiBQTEFORU9SSUcmhCuFFHBsYW5lbm1sIC0+IFBMQU5FTk1MJoUrhhhhdXRvYmV6aWVyIC0+IEFVVE9CRVpJRVImhiuHKHNlZ21lbnRiZXppZXJjbG9zZSAtPiBTRUdNRU5UQkVaSUVSQ0xPU0Umh10mE1smIBEdJiEmKiYmEgAEJidbQBABAQAAAF0mKEATHQAAAAABAAAAAgAAAAMAAAAEAAAABQAAAAYAAAAHAAAACAAAAAkAAAAKAAAACwAAAAwAAAANAAAADgAAAA8AAAAQAAAAEQAAABIAAAATAAAAFAAAABUAAAAWAAAAFwAAABgAAAAZAAAAGgAAABsAAAAcAAAAXV1dXV0riApwcmltaXRpdmVzJohbXScFaW5kZXhbJw5pbnRlZ2VyZW50cmllc3t9Jw1zdHJpbmdlbnRyaWVze30nEWludGVnZXJrZXllbnRpcmVze30nEHN0cmluZ2tleWVudHJpZXN7fV0nDWluZGV4cG9zaXRpb24UZgAAAAAAAABd · `stashid` = ; · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `pivottransformfolder` = 0 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/CreateToggles/Toggle_01/revolve1` — `revolve::2.0`
- inputs: 0 ← `curve2`
- parms: `sepparm3` =  · `divs` = 24 · `sepparm` =  · `sepparm2` =  · `uv_folder` = 1

#### `/CreateToggles/Toggle_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `revolve1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreateToggles/Toggle_01/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 1

#### `/CreateToggles/Toggle_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateToggles/Toggle_01/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = ToggleBase

#### `/CreateToggles/Toggle_01/transform1` — `xform`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateToggles/Toggle_01/uvtexture1` — `texture`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "sarclen" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateToggles/Toggle_01/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 1 · `divv` = 1 · `orderu` = 4

#### `/CreateToggles/Toggle_01/transform6` — `xform`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 ƒ`ch("../../../ToggleRotate")` · `s` = 1 1 1 · `scale` = 1

#### `/CreateToggles/Toggle_01/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `transform6`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = ToggleSwitch

#### `/CreateToggles/Toggle_01/merge3` — `merge`
- inputs: 0 ← `attribcreate2`; 1 ← `attribcreate1`

#### `/CreateToggles/Toggle_01/transform3` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = ƒ`1/$SIZEX` ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/CreateToggles/Toggle_01/transform2` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/CreateToggles/Toggle_01/transform4` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateToggles/Toggle_01/transform5` — `xform`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../../../ToggleScale")`

#### `/CreateToggles/Toggle_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `transform5`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreateToggles/Toggle_01/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `dtldel` = xform

#### `/CreateToggles/Toggle_01/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateToggles/Toggle_01/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `class` = 3 · `color` = ƒ`ch("../../../colorr")` ƒ`ch("../../../colorg")` ƒ`ch("../../../colorb")` · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreateToggles/Toggle_01/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/CreateInputs` (26 nodes, context Sop)


#### `/CreateInputs/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 180 0 · `scale` = 0.01 · `order` = 4 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/CreateInputs/MasterCurveOut` — `null`
- inputs: 0 ← `circle1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/CreateInputs/transform17` — `xform`
- inputs: 0 ← `MasterCurveOut`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0.03506512544117868 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/CreateInputs/transform18` — `xform`
- inputs: 0 ← `transform17`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.186 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateInputs/transform19` — `xform`
- inputs: 0 ← `transform18`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.0008569695055484772 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateInputs/transform20` — `xform`
- inputs: 0 ← `transform19`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.001 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.4 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateInputs/transform21` — `xform`
- inputs: 0 ← `transform20`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.0009037330746650696 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateInputs/transform24` — `xform`
- inputs: 0 ← `transform21`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.51 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateInputs/transform22` — `xform`
- inputs: 0 ← `transform24`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 -0.001179758459329605 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateInputs/merge10` — `merge`
- inputs: 0 ← `MasterCurveOut`; 1 ← `transform17`; 2 ← `transform18`; 3 ← `transform19`; 4 ← `transform20`; 5 ← `transform21`; 6 ← `transform24`; 7 ← `transform22`

#### `/CreateInputs/skin1` — `skin`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/CreateInputs/reverse3` — `reverse`
- inputs: 0 ← `skin1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/CreateInputs/uvtexture1` — `texture`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/CreateInputs/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/CreateInputs/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MasterCurveOut

#### `/CreateInputs/convert2` — `convert`
- inputs: 0 ← `object_merge1`
- comment: Referenced from convert1
- parms [defaults: consensus(n=785)]: `group` = ƒ`chs("../convert1/group")` · `fromtype` = ƒ`ch("../convert1/fromtype")` · `totype` = ƒ`ch("../convert1/totype")` · `surftype` = ƒ`ch("../convert1/surftype")` · `lodu` = ƒ`ch("../convert1/lodu")` · `lodv` = ƒ`ch("../convert1/lodv")` · `lodtrim` = ƒ`ch("../convert1/lodtrim")` · `divu` = ƒ`ch("../convert1/divu")` · `divv` = ƒ`ch("../convert1/divv")` · `divtrim` = ƒ`ch("../convert1/divtrim")` · `orderu` = ƒ`ch("../convert1/orderu")` · `orderv` = ƒ`ch("../convert1/orderv")` · `pastecoord` = ƒ`ch("../convert1/pastecoord")` · `pasteattrib` = ƒ`ch("../convert1/pasteattrib")` · `new` = ƒ`ch("../convert1/new")` · `interphull` = ƒ`ch("../convert1/interphull")` · `offset` = ƒ`ch("../convert1/offset")`

#### `/CreateInputs/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreateInputs/merge1` — `merge`
- inputs: 0 ← `convert1`; 1 ← `uvunwrap1`

#### `/CreateInputs/normal1` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/CreateInputs/attribdelete1` — `attribdelete`
- inputs: 0 ← `normal1`

#### `/CreateInputs/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = InputJack_01

#### `/CreateInputs/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 1 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/CreateInputs/transform1` — `xform`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/CreateInputs/output0` — `output`
- inputs: 0 ← `attribcreate1`
- parms: `outputidx` = 0

#### `/CreateInputs/attribcreate2` — `attribcreate::2.0` [display, render]
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = Cutter

#### `/CreateInputs/output1` — `output`
- inputs: 0 ← `attribcreate2`
- parms: `outputidx` = 1

### Network `/CreatePowerLights` (21 nodes, context Sop)


#### `/CreatePowerLights/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "z" · `cap` = "on" · `t` = 0 0 0 · `rad` = 0.5 0.5 · `radscale` = 1 · `height` = 0.1 · `cols` = 24

#### `/CreatePowerLights/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `tube1`

#### `/CreatePowerLights/delete1` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePowerLights/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.134 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePowerLights/delete2` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/CreatePowerLights/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.67 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/CreatePowerLights/delete3` — `delete`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePowerLights/EdgeBev1` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on"

#### `/CreatePowerLights/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.159 · `filletshape` = "round" · `divisions` = 6

#### `/CreatePowerLights/delete4` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = z1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/CreatePowerLights/merge1` — `merge`
- inputs: 0 ← `delete4`; 1 ← `delete3`

#### `/CreatePowerLights/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PowerLightEmit

#### `/CreatePowerLights/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = PowerLightBase

#### `/CreatePowerLights/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `attribcreate2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreatePowerLights/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `attribcreate1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/CreatePowerLights/color1` — `color`
- inputs: 0 ← `uvunwrap1`
- parms: `class` = 3 · `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePowerLights/color2` — `color`
- inputs: 0 ← `uvunwrap2`
- parms: `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/CreatePowerLights/merge2` — `merge`
- inputs: 0 ← `color1`; 1 ← `color2`

#### `/CreatePowerLights/transform1` — `xform`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 ƒ`-$ZMIN` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.1 · `p` = 0 0 ƒ`$ZMIN`

#### `/CreatePowerLights/groupdelete1` — `groupdelete` [display, render]
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/CreatePowerLights/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

## Code (wrangles, Python, multi-line strings) in full
