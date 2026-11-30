# ModernLightGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.ModernLightGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/ModernLightGenerator_1.0/AB_8_8Sop_1ModernLightGenerator_8_81.0`
- operator: `AB::ModernLightGenerator::1.0` label "AB Modern Light"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 112
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `LightStyle` "Light Style" ordinal · default `0` · menu: 0 `0` Table Lights
- `MaterialStyle` "Material Style" ordinal · default `1` · menu: 0 `0` Principled, 1 `1` Unreal
- `TableLightStyle` "Table Light Style" integer · default `0` · range `0 10`

## Node type census

`attribcreate::2.0` 12, `convert` 6, `carve` 6, `uvflatten::3.0` 6, `fuse::2.0` 6, `color` 6, `null` 6, `output` 5, `switch` 5, `uvtransform::2.0` 5, `subnet` 4, `merge` 4, `xform` 4, `attribdelete` 4, `rop_fbx` 4, `object_merge` 3, `curve::2.0` 3, `revolve::2.0` 3, `normal` 3, `reverse` 3, `matchsize` 3, `texture` 3, `material` 3, `uvlayout::3.0` 2, `matnet` 1, `principledshader::2.0` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (3 nodes, context Sop)


#### `/TableLights` — `subnet` [display, render]

#### `/switch1` — `switch`
- inputs: 0 ← `TableLights`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../LightStyle")`

#### `/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

### Network `/TableLights` (27 nodes, context Sop)

- dots: __dot1 ← transform5 0 1; __dot2 ← transform4 0 1; __dot3 ← transform3 0 1

#### `/TableLights/object_merge5` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TableLightOut_001

#### `/TableLights/object_merge6` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TableLightOut_002

#### `/TableLights/object_merge7` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TableLightOut_003

#### `/TableLights/switch1` — `switch`
- inputs: 0 ← `object_merge5`; 1 ← `object_merge6`; 2 ← `object_merge7`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../TableLightStyle")`

#### `/TableLights/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/TableLights/CreateTableLight_001` — `subnet`

#### `/TableLights/TableLightOut_001` — `null`
- inputs: 0 ← `CreateTableLight_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TableLights/CreateTableLight_002` — `subnet`

#### `/TableLights/TableLightOut_002` — `null`
- inputs: 0 ← `CreateTableLight_002`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TableLights/CreateTableLight_003` — `subnet`

#### `/TableLights/TableLightOut_003` — `null`
- inputs: 0 ← `CreateTableLight_003`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TableLights/mats` — `matnet`

#### `/TableLights/merge1` — `merge`
- inputs: 0 ← `(__dot3)`; 1 ← `(__dot2)`; 2 ← `(__dot1)`

#### `/TableLights/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `object_merge6`
- parms [defaults: consensus(n=301)]: `t` = 2 0 0 · `s` = 1 1 1

#### `/TableLights/uvtransform2` — `uvtransform::2.0`
- inputs: 0 ← `object_merge7`
- parms [defaults: consensus(n=301)]: `t` = 4 0 0 · `s` = 1 1 1

#### `/TableLights/transform3` — `xform`
- inputs: 0 ← `object_merge5`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 100 · `p` = 0 ƒ`$YMIN` 0

#### `/TableLights/transform4` — `xform`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 100 · `p` = 0 ƒ`$YMIN` 0

#### `/TableLights/transform5` — `xform`
- inputs: 0 ← `uvtransform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 100 · `p` = 0 ƒ`$YMIN` 0

#### `/TableLights/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `ptdel` = Cd · `vtxdel` = uv1 · `primdel` = unreal_material

#### `/TableLights/transform1` — `xform` [display, render]
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/TableLights/PH_TableLights_FP_v001` — `rop_fbx`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=21)]: `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/fbx/SetDressing/$OS.fbx

#### `/TableLights/attribdelete2` — `attribdelete`
- inputs: 0 ← `(__dot3)`
- parms: `ptdel` = Cd · `vtxdel` = uv1 · `primdel` = unreal_material

#### `/TableLights/FT_TableLights_001` — `rop_fbx`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=21)]: `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/fbx/SetDressing/$OS.fbx

#### `/TableLights/attribdelete3` — `attribdelete`
- inputs: 0 ← `(__dot2)`
- parms: `ptdel` = Cd · `vtxdel` = uv1 · `primdel` = unreal_material

#### `/TableLights/FT_TableLights_002` — `rop_fbx`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=21)]: `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/fbx/SetDressing/$OS.fbx

#### `/TableLights/attribdelete4` — `attribdelete`
- inputs: 0 ← `(__dot1)`
- parms: `ptdel` = Cd · `vtxdel` = uv1 · `primdel` = unreal_material

#### `/TableLights/FT_TableLights_003` — `rop_fbx`
- inputs: 0 ← `attribdelete4`
- parms [defaults: consensus(n=21)]: `f` = ƒ`$FSTART` ƒ`$FEND` 1 · `sopoutput` = $JOB/fbx/SetDressing/$OS.fbx

### Network `/TableLights/CreateTableLight_001` (26 nodes, context Sop)


#### `/TableLights/CreateTableLight_001/curve1` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "bezier" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_draw" · `interpmethod` = "smoothcurvature" · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry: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 · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIwLjUuNTUwJgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEKKwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHCGhvc3RuYW1lJgcrCAlBT0QtQVctMDEmCCsJBGRhdGUmCSsKEzIwMjUtMDctMDEgMDY6MjQ6MTYmCisLBmFydGlzdCYLKwwFam9yZGEmDCsNCHNvZnR3YXJlJg0rDhBIb3VkaW5pIDIwLjUuNTUwJg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8s4BICAgIDMyIHBvaW50IGF0dHJpYnV0ZXM6CWFkZHB0cywgbWFpbnRhaW5wb2ludCwgaGFuZGxlcDBwb3MsIHRyYW5zbGF0ZSwgUCwgc29mdHRyYW5zZm9ybXJhZCwgYWN0aXZlcHJpbSwgb3B0eXBlLCBwaXZvdHJvdGF0ZSwgaGFuZGxlcDFwb3MsIHJvdW5kY29ybmVycHRzLCBzb2Z0dHJhbnNmb3JtLCBoYW5kbGVwMnBvcywgcm90YXRlLCBhdXRvYmV6aWVyLCBhY3RpdmVwb2ludHMsIG91dHB1dHR5cGUsIHBsYW5lbm1sLCBzY2FsZSwgYXV0b3B0cywgcGxhbmVvcmlnLCBjb25zdHJhaW5zdHJhaWdodGVuLCBhcHByb3hlbmR0YW5nZW50cywgcm91bmRjb3JuZXJyYWRpdXMsIHNlZ21lbnRiZXppZXJjbG9zZSwgaW50ZXJwbWV0aG9kLCBjb3JuZXJwdHMsIHBpdm90dHJhbnNsYXRlLCBzbW9vdGhwdHMsIGNvbnZlcnRjdXJ2ZXMsIGhhbmRsZXB0cywgb3JkZXIKICAgICAxIGdsb2JhbCBhdHRyaWJ1dGVzOgl2YXJtYXAKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5hbWUmGisbAVAmGyscB29wdGlvbnMmHHsmGHsmGCsdBnN0cmluZyYdKx4FdmFsdWUmHisfBXBvaW50Jh99fV1bKyAEc2l6ZSYgEQMrIQdzdG9yYWdlJiErIghmcHJlYWwzMiYiKyMIZGVmYXVsdHMmI1smIBEBJiErJAhmcHJlYWw2NCYkKyUGdmFsdWVzJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIismCHBhZ2VzaXplJiYSAAQrJxFjb25zdGFudHBhZ2VmbGFncyYnW0AQAQEAAABdKygLcmF3cGFnZWRhdGEmKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJh0mGispDGFjdGl2ZXBvaW50cyYpJhx7fV1bJiARASYhKyoFaW50MzImKisrB3N0cmluZ3MmK1tdJhNbJiARASYhJiomJhIABCYnW0AQAQEAAABdJihAEwH/////XV1dW1smFiYXJhgmGSYaKywKYWN0aXZlcHJpbSYsJhx7Jhh7JhgmHSYeKy0Vbm9uYXJpdGhtZXRpY19pbnRlZ2VyJi19fV1bJiARASYhJiomI1smIBEBJiErLgVpbnQ2NCYuJiVAFAEAAAAAAAAAAF0mJVsmIBEBJiEmKiYmEgAEJidbQBABAQAAAF0mKEATAQAAAABdXV1bWyYWJhcmGCYdJhorLwZhZGRwdHMmLyYce31dWyYgEQEmISYqJitbKzByMC4wLDAuMCwwLjAgMC4wLDAuMCwwLjAgMS4yMzcyNjAwMzM0Mzc2MjE0ZS0xNywwLjAsMS40MjIzOTk4Nzg1MDE4OTIgOS41NTI2MzI0MzgzNDIwODZlLTE4LDAuMCwxLjUyMzk5OTkyOTQyODEwMDYgJjArMag2LjczMjY2NDU0MjMwNzk1OGUtMTgsMC4wLDEuNjI1NTk5OTgwMzU0MzA5IC0yLjA3ODQwNzA5NDMyNTIzOTVlLTE5LDAuMTAxNTk5OTk4NzcyMTQ0MzIsMS42MjU1OTk5ODAzNTQzMDkgLTIuMDc4NDA3MDk0MzI1MjM5NWUtMTksMC4xMDE1OTk5OTg3NzIxNDQzMiwxLjYyNTU5OTk4MDM1NDMwOSAmMSsyvC0yLjA3ODQwNzA5NDMyNTIzOTVlLTE5LDAuMTAxNTk5OTk4NzcyMTQ0MzIsMS42MjU1OTk5ODAzNTQzMDkgLTEuMDExNjYxNzQxNDg3MDU0MWUtMTgsMC4yMDMxOTk5OTc1NDQyODg2NCwxLjYyNTYwMDA5OTU2MzU5ODYgLTQuNDAyNTg2MDkyMjUyMjM0NWUtMTksMC4yMDMxOTk5OTc1NDQyODg2NCwxLjcyNzIwMDAzMTI4MDUxNzYgJjIrM7YxLjMxMTQ0NTIzMDM2NjA3MjJlLTE5LDAuMjAzMTk5OTk3NTQ0Mjg4NjQsMS44Mjg3OTk5NjI5OTc0MzY1IDkuNDYwOTYwOTc0MTM2NTA5ZS0yMCwwLjMzMDE5OTk4NjY5NjI0MzMsMS44Mjg3OTk5NjI5OTc0MzY1IDkuNDYwOTYwOTc0MTM2NTA5ZS0yMCwwLjMzMDE5OTk4NjY5NjI0MzMsMS44Mjg3OTk5NjI5OTc0MzY1ICYzKzS4OS40NjA5NjA5NzQxMzY1MDllLTIwLDAuMzMwMTk5OTg2Njk2MjQzMywxLjgyODc5OTk2Mjk5NzQzNjUgLTIuODk1OTI2ODY1OTgwOTEzM2UtMTYsMC42MDk2MDAwMDc1MzQwMjcxLDEuODI4Nzk5OTYyOTk3NDM2NSAtMi44OTU5MjY4NjU5ODA5MTMzZS0xNiwwLjYwOTYwMDAwNzUzNDAyNzEsMS44Mjg3OTk5NjI5OTc0MzY1ICY0KzW0LTIuODk1OTI2ODY1OTgwOTEzM2UtMTYsMC42MDk2MDAwMDc1MzQwMjcxLDEuODI4Nzk5OTYyOTk3NDM2NSAyLjExMDUzNDc4OTMxNjc5OWUtMTksMC42MDk2MDAwMDc1MzQwMjcxLDEuNzc3OTk5OTk3MTM4OTc3IDIuMTEwNTM0Nzg5MzE2Nzk5ZS0xOSwwLjYwOTYwMDAwNzUzNDAyNzEsMS43Nzc5OTk5OTcxMzg5NzcgJjUrNrMyLjExMDUzNDc4OTMxNjc5OWUtMTksMC42MDk2MDAwMDc1MzQwMjcxLDEuNzc3OTk5OTk3MTM4OTc3IC02LjkxNTIyOTkyMDk0MzMxMWUtMjEsMC42NjAzOTk5NzMzOTI0ODY2LDEuNzc3OTk5OTk3MTM4OTc3IC02LjkxNTIyOTkyMDk0MzMxMWUtMjEsMC42NjAzOTk5NzMzOTI0ODY2LDEuNzc3OTk5OTk3MTM4OTc3ICY2Kze2LTYuOTE1MjI5OTIwOTQzMzExZS0yMSwwLjY2MDM5OTk3MzM5MjQ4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K3gkc29mdHRyYW5zZm9ybXJhZCAtPiBTT0ZUVFJBTlNGT1JNUkFEJngreRZ0cmFuc2xhdGUgLT4gVFJBTlNMQVRFJnkrehByb3RhdGUgLT4gUk9UQVRFJnorew5zY2FsZSAtPiBTQ0FMRSZ7K3wgcGl2b3R0cmFuc2xhdGUgLT4gUElWT1RUUkFOU0xBVEUmfCt9GnBpdm90cm90YXRlIC0+IFBJVk9UUk9UQVRFJn0rfhZoYW5kbGVwdHMgLT4gSEFORExFUFRTJn4rfxpoYW5kbGVwMHBvcyAtPiBIQU5ETEVQMFBPUyZ/K4AaaGFuZGxlcDFwb3MgLT4gSEFORExFUDFQT1MmgCuBGmhhbmRsZXAycG9zIC0+IEhBTkRMRVAyUE9TJoErghZwbGFuZW9yaWcgLT4gUExBTkVPUklHJoIrgxRwbGFuZW5tbCAtPiBQTEFORU5NTCaDK4QYYXV0b2JlemllciAtPiBBVVRPQkVaSUVSJoQrhShzZWdtZW50YmV6aWVyY2xvc2UgLT4gU0VHTUVOVEJFWklFUkNMT1NFJoVdJhNbJiARHyYhJiomJhIABCYnW0AQAQEAAABdJihAEx8AAAAAAQAAAAIAAAADAAAABAAAAAUAAAAGAAAABwAAAAgAAAAJAAAACgAAAAsAAAAMAAAADQAAAA4AAAAPAAAAEAAAABEAAAASAAAAEwAAABQAAAAVAAAAFgAAABcAAAAYAAAAGQAAABoAAAAbAAAAHAAAAB0AAAAeAAAAXV1dXV0rhgpwcmltaXRpdmVzJoZbXScFaW5kZXhbJw5pbnRlZ2VyZW50cmllc3t9Jw1zdHJpbmdlbnRyaWVze30nEWludGVnZXJrZXllbnRpcmVze30nEHN0cmluZ2tleWVudHJpZXN7fV0nDWluZGV4cG9zaXRpb24UZgAAAAAAAABd · `stashid` = ; · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "appendpoint" · `cornerpts` = "0 6 12 15 18 21 24 27" · `smoothpts` = "3 9 30" · `pivottransformfolder` = 0 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/TableLights/CreateTableLight_001/revolve3` — `revolve::2.0`
- inputs: 0 ← `curve1`
- parms: `sepparm3` =  · `divs` = 100 · `sepparm` =  · `sepparm2` =  · `unrollclosedrowcol` = "on" · `uv_folder` = 1

#### `/TableLights/CreateTableLight_001/carve2` — `carve`
- inputs: 0 ← `revolve3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 0.9 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TableLights/CreateTableLight_001/convert1` — `convert`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 10 · `orderu` = 4

#### `/TableLights/CreateTableLight_001/carve3` — `carve`
- inputs: 0 ← `revolve3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.9 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TableLights/CreateTableLight_001/convert5` — `convert`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 10 · `orderu` = 4

#### `/TableLights/CreateTableLight_001/fuse18` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/TableLights/CreateTableLight_001/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `fuse18`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/TableLights/CreateTableLight_001/uvtexture1` — `texture`
- inputs: 0 ← `uvflatten3`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv1 · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/TableLights/CreateTableLight_001/color19` — `color`
- inputs: 0 ← `uvtexture1`
- parms: `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TableLights/CreateTableLight_001/attribcreate27` — `attribcreate::2.0`
- inputs: 0 ← `color19`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightSmall_001_Body

#### `/TableLights/CreateTableLight_001/fuse19` — `fuse::2.0`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/TableLights/CreateTableLight_001/uvflatten4` — `uvflatten::3.0`
- inputs: 0 ← `fuse19`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/TableLights/CreateTableLight_001/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `uvflatten4`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/TableLights/CreateTableLight_001/color20` — `color`
- inputs: 0 ← `uvtransform1`
- parms: `color` = 1 0.8204529881477356 0.7089999914169312 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TableLights/CreateTableLight_001/attribcreate28` — `attribcreate::2.0`
- inputs: 0 ← `color20`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightSmall_001_Emit

#### `/TableLights/CreateTableLight_001/merge43` — `merge` [display, render]
- inputs: 0 ← `attribcreate27`; 1 ← `attribcreate28`

#### `/TableLights/CreateTableLight_001/reverse13` — `reverse`
- inputs: 0 ← `merge43`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/TableLights/CreateTableLight_001/normal21` — `normal`
- inputs: 0 ← `reverse13`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/TableLights/CreateTableLight_001/matchsize1` — `matchsize`
- inputs: 0 ← `normal21`
- parms: `sepparm` =  · `goal_x` = "same" · `goal_y` = "same" · `goal_z` = "same" · `doscale` = "on"

#### `/TableLights/CreateTableLight_001/LightOut` — `null`
- inputs: 0 ← `matchsize1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TableLights/CreateTableLight_001/material1` — `material`
- inputs: 0 ← `LightOut`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/TableLights/CreateTableLight_001/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `LightOut`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightSmall_001_Emit · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Geo/SetDRessing/Lights/TableLightEmit_01.TableLightEmit_01'

#### `/TableLights/CreateTableLight_001/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightSmall_001_Body · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Geo/SetDRessing/Lights/Lights_Metal_01.Lights_Metal_01'

#### `/TableLights/CreateTableLight_001/switch_MAT_STYLE` — `switch`
- inputs: 0 ← `material1`; 1 ← `unreal_material1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

#### `/TableLights/CreateTableLight_001/output0` — `output`
- inputs: 0 ← `switch_MAT_STYLE`
- parms: `outputidx` = 0

### Network `/TableLights/CreateTableLight_002` (27 nodes, context Sop)


#### `/TableLights/CreateTableLight_002/curve1` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "bezier" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry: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 · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIwLjUuNTUwJgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxENKwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHCGhvc3RuYW1lJgcrCAlBT0QtQVctMDEmCCsJBGRhdGUmCSsKEzIwMjUtMDctMDEgMDY6MjQ6MTYmCisLBmFydGlzdCYLKwwFam9yZGEmDCsNCHNvZnR3YXJlJg0rDhBIb3VkaW5pIDIwLjUuNTUwJg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8s4BICAgIDMyIHBvaW50IGF0dHJpYnV0ZXM6CWFkZHB0cywgbWFpbnRhaW5wb2ludCwgaGFuZGxlcDBwb3MsIHRyYW5zbGF0ZSwgUCwgc29mdHRyYW5zZm9ybXJhZCwgYWN0aXZlcHJpbSwgb3B0eXBlLCBwaXZvdHJvdGF0ZSwgaGFuZGxlcDFwb3MsIHJvdW5kY29ybmVycHRzLCBzb2Z0dHJhbnNmb3JtLCBoYW5kbGVwMnBvcywgcm90YXRlLCBhdXRvYmV6aWVyLCBhY3RpdmVwb2ludHMsIG91dHB1dHR5cGUsIHBsYW5lbm1sLCBzY2FsZSwgYXV0b3B0cywgcGxhbmVvcmlnLCBjb25zdHJhaW5zdHJhaWdodGVuLCBhcHByb3hlbmR0YW5nZW50cywgcm91bmRjb3JuZXJyYWRpdXMsIHNlZ21lbnRiZXppZXJjbG9zZSwgaW50ZXJwbWV0aG9kLCBjb3JuZXJwdHMsIHBpdm90dHJhbnNsYXRlLCBzbW9vdGhwdHMsIGNvbnZlcnRjdXJ2ZXMsIGhhbmRsZXB0cywgb3JkZXIKICAgICAxIGdsb2JhbCBhdHRyaWJ1dGVzOgl2YXJtYXAKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5hbWUmGisbAVAmGyscB29wdGlvbnMmHHsmGHsmGCsdBnN0cmluZyYdKx4FdmFsdWUmHisfBXBvaW50Jh99fV1bKyAEc2l6ZSYgEQMrIQdzdG9yYWdlJiErIghmcHJlYWwzMiYiKyMIZGVmYXVsdHMmI1smIBEBJiErJAhmcHJlYWw2NCYkKyUGdmFsdWVzJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIismCHBhZ2VzaXplJiYSAAQrJxFjb25zdGFudHBhZ2VmbGFncyYnW0AQAQEAAABdKygLcmF3cGFnZWRhdGEmKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJh0mGispDGFjdGl2ZXBvaW50cyYpJhx7fV1bJiARASYhKyoFaW50MzImKisrB3N0cmluZ3MmK1srLAIzMCYsXSYTWyYgEQEmISYqJiYSAAQmKEATDf////////////////////////////////////////////////////8AAAAAAAAAAAAAAABdXV1bWyYWJhcmGCYZJhorLQphY3RpdmVwcmltJi0mHHsmGHsmGCYdJh4rLhVub25hcml0aG1ldGljX2ludGVnZXImLn19XVsmIBEBJiEmKiYjWyYgEQEmISsvBWludDY0Ji8mJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJh0mGiswBmFkZHB0cyYwJhx7fV1bJiARASYhJiomK1srMXIwLjAsMC4wLDAuMCAwLjAsMC4wLDAuMCAxLjIzNzI2MDAzMzQzNzYyMTRlLTE3LDAuMCwxLjQyMjM5OTg3ODUwMTg5MiA5LjU1MjYzMjQzODM0MjA4NmUtMTgsMC4wLDEuNTIzOTk5OTI5NDI4MTAwNiAmMSsyqDYuNzMyNjY0NTQyMzA3OTU4ZS0xOCwwLjAsMS42MjU1OTk5ODAzNTQzMDkgLTIuMDc4NDA3MDk0MzI1MjM5NWUtMTksMC4xMDE1OTk5OTg3NzIxNDQzMiwxLjYyNTU5OTk4MDM1NDMwOSAtMi4wNzg0MDcwOTQzMjUyMzk1ZS0xOSwwLjEwMTU5OTk5ODc3MjE0NDMyLDEuNjI1NTk5OTgwMzU0MzA5ICYyKzO8LTIuMDc4NDA3MDk0MzI1MjM5NWUtMTksMC4xMDE1OTk5OTg3NzIxNDQzMiwxLjYyNTU5OTk4MDM1NDMwOSAtMS4wMTE2NjE3NDE0ODcwNTQxZS0xOCwwLjIwMzE5OTk5NzU0NDI4ODY0LDEuNjI1NjAwMDk5NTYzNTk4NiAtNC40MDI1ODYwOTIyNTIyMzQ1ZS0xOSwwLjIwMzE5OTk5NzU0NDI4ODY0LDEuNzI3MjAwMDMxMjgwNTE3NiAmMys0tjEuMzExNDQ1MjMwMzY2MDcyMmUtMTksMC4yMDMxOTk5OTc1NDQyODg2NCwxLjgyODc5OTk2Mjk5NzQzNjUgOS40NjA5NjA5NzQxMzY1MDllLTIwLDAuMzMwMTk5OTg2Njk2MjQzMywxLjgyODc5OTk2Mjk5NzQzNjUgOS40NjA5NjA5NzQxMzY1MDllLTIwLDAuMzMwMTk5OTg2Njk2MjQzMywxLjgyODc5OTk2Mjk5NzQzNjUgJjQrNbg5LjQ2MDk2MDk3NDEzNjUwOWUtMjAsMC4zMzAxOTk5ODY2OTYyNDMzLDEuODI4Nzk5OTYyOTk3NDM2NSAtMi44OTU5MjY4NjU5ODA5MTMzZS0xNiwwLjYwOTYwMDAwNzUzNDAyNzEsMS44Mjg3OTk5NjI5OTc0MzY1IC0yLjg5NTkyNjg2NTk4MDkxMzNlLTE2LDAuNjA5NjAwMDA3NTM0MDI3MSwxLjgyODc5OTk2Mjk5NzQzNjUgJjUrNrQtMi44OTU5MjY4NjU5ODA5MTMzZS0xNiwwLjYwOTYwMDAwNzUzNDAyNzEsMS44Mjg3OTk5NjI5OTc0MzY1IDIuMTEwNTM0Nzg5MzE2Nzk5ZS0xOSwwLjYwOTYwMDAwNzUzNDAyNzEsMS43Nzc5OTk5OTcxMzg5NzcgMi4xMTA1MzQ3ODkzMTY3OTllLTE5LDAuNjA5NjAwMDA3NTM0MDI3MSwxLjc3Nzk5OTk5NzEzODk3NyAmNis3szIuMTEwNTM0Nzg5MzE2Nzk5ZS0xOSwwLjYwOTYwMDAwNzUzNDAyNzEsMS43Nzc5OTk5OTcxMzg5NzcgLTYuOTE1MjI5OTIwOTQzMzExZS0yMSwwLjY2MDM5OTk3MzM5MjQ4NjYsMS43Nzc5OTk5OTcxMzg5NzcgLTYuOTE1MjI5OTIwOTQzMzExZS0yMSwwLjY2MDM5OTk3MzM5MjQ4NjYsMS43Nzc5OTk5OTcxMzg5Nzcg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QUNUSVZFUFJJTSZtK24ebWFpbnRhaW5wb2ludCAtPiBNQUlOVEFJTlBPSU5UJm4rbyZhcHByb3hlbmR0YW5nZW50cyAtPiBBUFBST1hFTkRUQU5HRU5UUyZvK3AYb3V0cHV0dHlwZSAtPiBPVVRQVVRUWVBFJnArcQ5vcmRlciAtPiBPUkRFUiZxK3Imcm91bmRjb3JuZXJyYWRpdXMgLT4gUk9VTkRDT1JORVJSQURJVVMmcitzFmNvcm5lcnB0cyAtPiBDT1JORVJQVFMmcyt0FnNtb290aHB0cyAtPiBTTU9PVEhQVFMmdCt1EmF1dG9wdHMgLT4gQVVUT1BUUyZ1K3Ygcm91bmRjb3JuZXJwdHMgLT4gUk9VTkRDT1JORVJQVFMmdit3KmNvbnN0cmFpbnN0cmFpZ2h0ZW4gLT4gQ09OU1RSQUlOU1RSQUlHSFRFTiZ3K3gcaW50ZXJwbWV0aG9kIC0+IElOVEVSUE1FVEhPRCZ4K3keY29udmVydGN1cnZlcyAtPiBDT05WRVJUQ1VSVkVTJnkreh5zb2Z0dHJhbnNmb3JtIC0+IFNPRlRUUkFOU0ZPUk0meit7JHNvZnR0cmFuc2Zvcm1yYWQgLT4gU09GVFRSQU5TRk9STVJBRCZ7K3wWdHJhbnNsYXRlIC0+IFRSQU5TTEFURSZ8K30Qcm90YXRlIC0+IFJPVEFURSZ9K34Oc2NhbGUgLT4gU0NBTEUmfit/IHBpdm90dHJhbnNsYXRlIC0+IFBJVk9UVFJBTlNMQVRFJn8rgBpwaXZvdHJvdGF0ZSAtPiBQSVZPVFJPVEFURSaAK4EWaGFuZGxlcHRzIC0+IEhBTkRMRVBUUyaBK4IaaGFuZGxlcDBwb3MgLT4gSEFORExFUDBQT1MmgiuDGmhhbmRsZXAxcG9zIC0+IEhBTkRMRVAxUE9TJoMrhBpoYW5kbGVwMnBvcyAtPiBIQU5ETEVQMlBPUyaEK4UWcGxhbmVvcmlnIC0+IFBMQU5FT1JJRyaFK4YUcGxhbmVubWwgLT4gUExBTkVOTUwmhiuHGGF1dG9iZXppZXIgLT4gQVVUT0JFWklFUiaHK4goc2VnbWVudGJlemllcmNsb3NlIC0+IFNFR01FTlRCRVpJRVJDTE9TRSaIXSYTWyYgER8mISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMfAAAAAAEAAAACAAAAAwAAAAQAAAAFAAAABgAAAAcAAAAIAAAACQAAAAoAAAALAAAADAAAAA0AAAAOAAAADwAAABAAAAARAAAAEgAAABMAAAAUAAAAFQAAABYAAAAXAAAAGAAAABkAAAAaAAAAGwAAABwAAAAdAAAAHgAAAF1dXV1dK4kKcHJpbWl0aXZlcyaJW10nBWluZGV4WycOaW50ZWdlcmVudHJpZXN7fScNc3RyaW5nZW50cmllc3t9JxFpbnRlZ2Vya2V5ZW50aXJlc3t9JxBzdHJpbmdrZXllbnRyaWVze31dJw1pbmRleHBvc2l0aW9uFGYAAAAAAAAAXQ== · `stashid` = ; · `softtransformrad` = 0.8052550000000004 · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `cornerpts` = "0 6 12 15 18 21 24 27" · `smoothpts` = "3 9 30" · `pivottransformfolder` = 0 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/TableLights/CreateTableLight_002/revolve3` — `revolve::2.0`
- inputs: 0 ← `curve1`
- parms: `sepparm3` =  · `divs` = 100 · `sepparm` =  · `sepparm2` =  · `unrollclosedrowcol` = "on" · `uv_folder` = 1

#### `/TableLights/CreateTableLight_002/carve2` — `carve`
- inputs: 0 ← `revolve3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 0.9 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TableLights/CreateTableLight_002/convert1` — `convert`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 10 · `orderu` = 4

#### `/TableLights/CreateTableLight_002/carve3` — `carve`
- inputs: 0 ← `revolve3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.9 · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TableLights/CreateTableLight_002/convert5` — `convert`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 10 · `orderu` = 4

#### `/TableLights/CreateTableLight_002/fuse18` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/TableLights/CreateTableLight_002/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `fuse18`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/TableLights/CreateTableLight_002/color19` — `color`
- inputs: 0 ← `uvflatten3`
- parms: `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TableLights/CreateTableLight_002/uvtexture1` — `texture`
- inputs: 0 ← `color19`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv1 · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/TableLights/CreateTableLight_002/attribcreate27` — `attribcreate::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightSmall_001_Body

#### `/TableLights/CreateTableLight_002/fuse19` — `fuse::2.0`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/TableLights/CreateTableLight_002/uvflatten4` — `uvflatten::3.0`
- inputs: 0 ← `fuse19`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/TableLights/CreateTableLight_002/color20` — `color`
- inputs: 0 ← `uvflatten4`
- parms: `color` = 1 0.8204529881477356 0.7089999914169312 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TableLights/CreateTableLight_002/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `color20`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/TableLights/CreateTableLight_002/attribcreate28` — `attribcreate::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightSmall_001_Emit

#### `/TableLights/CreateTableLight_002/merge43` — `merge`
- inputs: 0 ← `attribcreate27`; 1 ← `attribcreate28`

#### `/TableLights/CreateTableLight_002/reverse13` — `reverse`
- inputs: 0 ← `merge43`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/TableLights/CreateTableLight_002/normal21` — `normal`
- inputs: 0 ← `reverse13`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

#### `/TableLights/CreateTableLight_002/matchsize1` — `matchsize`
- inputs: 0 ← `normal21`
- parms: `sepparm` =  · `goal_x` = "same" · `goal_y` = "same" · `goal_z` = "same" · `doscale` = "on"

#### `/TableLights/CreateTableLight_002/LightOut` — `null`
- inputs: 0 ← `matchsize1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TableLights/CreateTableLight_002/material1` — `material`
- inputs: 0 ← `LightOut`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/TableLights/CreateTableLight_002/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `LightOut`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightSmall_001_Emit · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Geo/SetDRessing/Lights/TableLightEmit_01.TableLightEmit_01'

#### `/TableLights/CreateTableLight_002/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightSmall_001_Body · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Geo/SetDRessing/Lights/Lights_Metal_01.Lights_Metal_01'

#### `/TableLights/CreateTableLight_002/switch_MAT_STYLE` — `switch` [display, render]
- inputs: 0 ← `material1`; 1 ← `unreal_material1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

#### `/TableLights/CreateTableLight_002/output0` — `output`
- inputs: 0 ← `switch_MAT_STYLE`
- parms: `outputidx` = 0

#### `/TableLights/CreateTableLight_002/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `matchsize1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

### Network `/TableLights/CreateTableLight_003` (27 nodes, context Sop)


#### `/TableLights/CreateTableLight_003/curve1` — `curve::2.0`
- parms: `sepparm3` =  · `outputtype` = "bezier" · `sepparm` =  · `mode` = "BUTTONS_curve_mode_select" · `interpmethod` = "smoothcurvature" · `sepparm4` =  · `sepparm5` =  · `caching` = 0 · `stashgeo` = "" · `savedstashgeo` = geometry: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 · `parmpoints` = geometry:f05TSmJbKwALZmlsZXZlcnNpb24mACsBCDIwLjUuNTUwJgErAghoYXNpbmRleCYCMSsDCnBvaW50Y291bnQmAxEQKwQLdmVydGV4Y291bnQmBBEAKwUOcHJpbWl0aXZlY291bnQmBREAKwYEaW5mbyYGeysHCGhvc3RuYW1lJgcrCAlBT0QtQVctMDEmCCsJBGRhdGUmCSsKEzIwMjUtMDctMDEgMDY6MjQ6MTYmCisLBmFydGlzdCYLKwwFam9yZGEmDCsNCHNvZnR3YXJlJg0rDhBIb3VkaW5pIDIwLjUuNTUwJg4rDwZib3VuZHMmD0AZBgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAACsQEWF0dHJpYnV0ZV9zdW1tYXJ5JhAn8s4BICAgIDMyIHBvaW50IGF0dHJpYnV0ZXM6CWFkZHB0cywgbWFpbnRhaW5wb2ludCwgaGFuZGxlcDBwb3MsIHRyYW5zbGF0ZSwgUCwgc29mdHRyYW5zZm9ybXJhZCwgYWN0aXZlcHJpbSwgb3B0eXBlLCBwaXZvdHJvdGF0ZSwgaGFuZGxlcDFwb3MsIHJvdW5kY29ybmVycHRzLCBzb2Z0dHJhbnNmb3JtLCBoYW5kbGVwMnBvcywgcm90YXRlLCBhdXRvYmV6aWVyLCBhY3RpdmVwb2ludHMsIG91dHB1dHR5cGUsIHBsYW5lbm1sLCBzY2FsZSwgYXV0b3B0cywgcGxhbmVvcmlnLCBjb25zdHJhaW5zdHJhaWdodGVuLCBhcHByb3hlbmR0YW5nZW50cywgcm91bmRjb3JuZXJyYWRpdXMsIHNlZ21lbnRiZXppZXJjbG9zZSwgaW50ZXJwbWV0aG9kLCBjb3JuZXJwdHMsIHBpdm90dHJhbnNsYXRlLCBzbW9vdGhwdHMsIGNvbnZlcnRjdXJ2ZXMsIGhhbmRsZXB0cywgb3JkZXIKICAgICAxIGdsb2JhbCBhdHRyaWJ1dGVzOgl2YXJtYXAKfSsRCHRvcG9sb2d5JhFbKxIIcG9pbnRyZWYmElsrEwdpbmRpY2VzJhNAEgBdXSsUCmF0dHJpYnV0ZXMmFFsrFQ9wb2ludGF0dHJpYnV0ZXMmFVtbWysWBXNjb3BlJhYrFwZwdWJsaWMmFysYBHR5cGUmGCsZB251bWVyaWMmGSsaBG5hbWUmGisbAVAmGyscB29wdGlvbnMmHHsmGHsmGCsdBnN0cmluZyYdKx4FdmFsdWUmHisfBXBvaW50Jh99fV1bKyAEc2l6ZSYgEQMrIQdzdG9yYWdlJiErIghmcHJlYWwzMiYiKyMIZGVmYXVsdHMmI1smIBEBJiErJAhmcHJlYWw2NCYkKyUGdmFsdWVzJiVAGgEAAAAAAAAAAF0mJVsmIBEDJiEmIismCHBhZ2VzaXplJiYSAAQrJxFjb25zdGFudHBhZ2VmbGFncyYnW0AQAQEAAABdKygLcmF3cGFnZWRhdGEmKEAZAwAAAAAAAAAAAAAAAF1dXVtbJhYmFyYYJh0mGispDGFjdGl2ZXBvaW50cyYpJhx7fV1bJiARASYhKyoFaW50MzImKisrB3N0cmluZ3MmK1srLAIzMCYsKy0XMyA2IDkgMTIgMTUgMTggMjEgMjQgMjcmLSsuAjI5Ji4rLwIyNyYvXSYTWyYgEQEmISYqJiYSAAQmKEATEP////////////////////////////////////////////////////8AAAAAAAAAAAAAAAABAAAAAgAAAAMAAABdXV1bWyYWJhcmGCYZJhorMAphY3RpdmVwcmltJjAmHHsmGHsmGCYdJh4rMRVub25hcml0aG1ldGljX2ludGVnZXImMX19XVsmIBEBJiEmKiYjWyYgEQEmISsyBWludDY0JjImJUAUAQAAAAAAAAAAXSYlWyYgEQEmISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMBAAAAAF1dXVtbJhYmFyYYJh0mGiszBmFkZHB0cyYzJhx7fV1bJiARASYhJiomK1srNHIwLjAsMC4wLDAuMCAwLjAsMC4wLDAuMCAxLjIzNzI2MDAzMzQzNzYyMTRlLTE3LDAuMCwxLjQyMjM5OTg3ODUwMTg5MiA5LjU1MjYzMjQzODM0MjA4NmUtMTgsMC4wLDEuNTIzOTk5OTI5NDI4MTAwNiAmNCs1qDYuNzMyNjY0NTQyMzA3OTU4ZS0xOCwwLjAsMS42MjU1OTk5ODAzNTQzMDkgLTIuMDc4NDA3MDk0MzI1MjM5NWUtMTksMC4xMDE1OTk5OTg3NzIxNDQzMiwxLjYyNTU5OTk4MDM1NDMwOSAtMi4wNzg0MDcwOTQzMjUyMzk1ZS0xOSwwLjEwMTU5OTk5ODc3MjE0NDMyLDEuNjI1NTk5OTgwMzU0MzA5ICY1Kza8LTIuMDc4NDA3MDk0MzI1MjM5NWUtMTksMC4xMDE1OTk5OTg3NzIxNDQzMiwxLjYyNTU5OTk4MDM1NDMwOSAtMS4wMTE2NjE3NDE0ODcwNTQxZS0xOCwwLjIwMzE5OTk5NzU0NDI4ODY0LDEuNjI1NjAwMDk5NTYzNTk4NiAtNC40MDI1ODYwOTIyNTIyMzQ1ZS0xOSwwLjIwMzE5OTk5NzU0NDI4ODY0LDEuNzI3MjAwMDMxMjgwNTE3NiAmNis3tjEuMzExNDQ1MjMwMzY2MDcyMmUtMTksMC4yMDMxOTk5OTc1NDQyODg2NCwxLjgyODc5OTk2Mjk5NzQzNjUgOS40NjA5NjA5NzQxMzY1MDllLTIwLDAuMzMwMTk5OTg2Njk2MjQzMywxLjgyODc5OTk2Mjk5NzQzNjUgOS40NjA5NjA5NzQxMzY1MDllLTIwLDAuMzMwMTk5OTg2Njk2MjQzMywxLjgyODc5OTk2Mjk5NzQzNjUgJjcrOLg5LjQ2MDk2MDk3NDEzNjUwOWUtMjAsMC4zMzAxOTk5ODY2OTYyNDMzLDEuODI4Nzk5OTYyOTk3NDM2NSAtMi44OTU5MjY4NjU5ODA5MTMzZS0xNiwwLjYwOTYwMDAwNzUzNDAyNzEsMS44Mjg3OTk5NjI5OTc0MzY1IC0yLjg5NTkyNjg2NTk4MDkxMzNlLTE2LDAuNjA5NjAwMDA3NTM0MDI3MSwxLjgyODc5OTk2Mjk5NzQzNjUgJjgrObQtMi44OTU5MjY4NjU5ODA5MTMzZS0xNiwwLjYwOTYwMDAwNzUzNDAyNzEsMS44Mjg3OTk5NjI5OTc0MzY1IDIuMTEwNTM0Nzg5MzE2Nzk5ZS0xOSwwLjYwOTYwMDAwNzUzNDAyNzEsMS43Nzc5OTk5OTcxMzg5NzcgMi4xMTA1MzQ3ODkzMTY3OTllLTE5LDAuNjA5NjAwMDA3NTM0MDI3MSwxLjc3Nzk5OTk5NzEzODk3NyAmOSs6szIuMTEwNTM0Nzg5MzE2Nzk5ZS0xOSwwLjYwOTYwMDAwNzUzNDAyNzEsMS43Nzc5OTk5OTcxMzg5NzcgLTYuOTE1MjI5OTIwOTQzMzExZS0yMSwwLjY2MDM5OTk3MzM5MjQ4NjYsMS43Nzc5OTk5OTcxMzg5NzcgLTYuOTE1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Z2xvYmFsYXR0cmlidXRlcyZpW1tbJhYmFyYYJh0mGitqBnZhcm1hcCZqJhx7K2sOYmxvYjpzdHJpbmdzZXQma3smGCtsBGJvb2wmbCYeMX19XVsmIBEfJiEmKiYrWyttEG9wdHlwZSAtPiBPUFRZUEUmbStuHGFjdGl2ZXBvaW50cyAtPiBBQ1RJVkVQT0lOVFMmbitvEGFkZHB0cyAtPiBBRERQVFMmbytwGGFjdGl2ZXByaW0gLT4gQUNUSVZFUFJJTSZwK3EebWFpbnRhaW5wb2ludCAtPiBNQUlOVEFJTlBPSU5UJnErciZhcHByb3hlbmR0YW5nZW50cyAtPiBBUFBST1hFTkRUQU5HRU5UUyZyK3MYb3V0cHV0dHlwZSAtPiBPVVRQVVRUWVBFJnMrdA5vcmRlciAtPiBPUkRFUiZ0K3Umcm91bmRjb3JuZXJyYWRpdXMgLT4gUk9VTkRDT1JORVJSQURJVVMmdSt2FmNvcm5lcnB0cyAtPiBDT1JORVJQVFMmdit3FnNtb290aHB0cyAtPiBTTU9PVEhQVFMmdyt4EmF1dG9wdHMgLT4gQVVUT1BUUyZ4K3kgcm91bmRjb3JuZXJwdHMgLT4gUk9VTkRDT1JORVJQVFMmeSt6KmNvbnN0cmFpbnN0cmFpZ2h0ZW4gLT4gQ09OU1RSQUlOU1RSQUlHSFRFTiZ6K3scaW50ZXJwbWV0aG9kIC0+IElOVEVSUE1FVEhPRCZ7K3weY29udmVydGN1cnZlcyAtPiBDT05WRVJUQ1VSVkVTJnwrfR5zb2Z0dHJhbnNmb3JtIC0+IFNPRlRUUkFOU0ZPUk0mfSt+JHNvZnR0cmFuc2Zvcm1yYWQgLT4gU09GVFRSQU5TRk9STVJBRCZ+K38WdHJhbnNsYXRlIC0+IFRSQU5TTEFURSZ/K4AQcm90YXRlIC0+IFJPVEFURSaAK4EOc2NhbGUgLT4gU0NBTEUmgSuCIHBpdm90dHJhbnNsYXRlIC0+IFBJVk9UVFJBTlNMQVRFJoIrgxpwaXZvdHJvdGF0ZSAtPiBQSVZPVFJPVEFURSaDK4QWaGFuZGxlcHRzIC0+IEhBTkRMRVBUUyaEK4UaaGFuZGxlcDBwb3MgLT4gSEFORExFUDBQT1MmhSuGGmhhbmRsZXAxcG9zIC0+IEhBTkRMRVAxUE9TJoYrhxpoYW5kbGVwMnBvcyAtPiBIQU5ETEVQMlBPUyaHK4gWcGxhbmVvcmlnIC0+IFBMQU5FT1JJRyaIK4kUcGxhbmVubWwgLT4gUExBTkVOTUwmiSuKGGF1dG9iZXppZXIgLT4gQVVUT0JFWklFUiaKK4soc2VnbWVudGJlemllcmNsb3NlIC0+IFNFR01FTlRCRVpJRVJDTE9TRSaLXSYTWyYgER8mISYqJiYSAAQmJ1tAEAEBAAAAXSYoQBMfAAAAAAEAAAACAAAAAwAAAAQAAAAFAAAABgAAAAcAAAAIAAAACQAAAAoAAAALAAAADAAAAA0AAAAOAAAADwAAABAAAAARAAAAEgAAABMAAAAUAAAAFQAAABYAAAAXAAAAGAAAABkAAAAaAAAAGwAAABwAAAAdAAAAHgAAAF1dXV1dK4wKcHJpbWl0aXZlcyaMW10nBWluZGV4WycOaW50ZWdlcmVudHJpZXN7fScNc3RyaW5nZW50cmllc3t9JxFpbnRlZ2Vya2V5ZW50aXJlc3t9JxBzdHJpbmdrZXllbnRyaWVze31dJw1pbmRleHBvc2l0aW9uFGYAAAAAAAAAXQ== · `stashid` = ; · `softtransformrad` = 1.4265583530550014 · `output` = 0 · `targetorients` = 0 · `curoperation` = 0 · `optype` = "transform" · `activepoints` = "21 24" · `cornerpts` = "0 6 12 15 18 21 24 27" · `smoothpts` = "3 9 30" · `pivottransformfolder` = 0 · `pivottranslate` = -1.3857928442077977e-18 0.6603999733924866 0.8890000581741333 · `roundedcornersfolder` = 0 · `editedgeops` = 0 · `handleparmsfolder` = 0

#### `/TableLights/CreateTableLight_003/revolve3` — `revolve::2.0`
- inputs: 0 ← `curve1`
- parms: `sepparm3` =  · `divs` = 100 · `sepparm` =  · `sepparm2` =  · `unrollclosedrowcol` = "on" · `uv_folder` = 1

#### `/TableLights/CreateTableLight_003/carve2` — `carve`
- inputs: 0 ← `revolve3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0 · `secondv` = "on" · `domainv2` = 0.822 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TableLights/CreateTableLight_003/convert1` — `convert`
- inputs: 0 ← `carve2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 10 · `orderu` = 4

#### `/TableLights/CreateTableLight_003/carve3` — `carve`
- inputs: 0 ← `revolve3`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = ƒ`ch("../carve2/domainv2")` · `secondv` = "on" · `domainv2` = 1 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/TableLights/CreateTableLight_003/convert5` — `convert`
- inputs: 0 ← `carve3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 10 · `orderu` = 4

#### `/TableLights/CreateTableLight_003/fuse18` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/TableLights/CreateTableLight_003/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `fuse18`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/TableLights/CreateTableLight_003/color19` — `color`
- inputs: 0 ← `uvflatten3`
- parms: `color` = 0.5 0.5 0.5 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TableLights/CreateTableLight_003/uvtexture1` — `texture`
- inputs: 0 ← `color19`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv1 · `type` = "texture" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/TableLights/CreateTableLight_003/attribcreate27` — `attribcreate::2.0`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightSmall_001_Body

#### `/TableLights/CreateTableLight_003/fuse19` — `fuse::2.0`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/TableLights/CreateTableLight_003/uvflatten4` — `uvflatten::3.0`
- inputs: 0 ← `fuse19`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = "" · `alignments` = 0 · `layoutseamgroup` = "" · `lalignments` = 0

#### `/TableLights/CreateTableLight_003/color20` — `color`
- inputs: 0 ← `uvflatten4`
- parms: `color` = 1 0.8204529881477356 0.7089999914169312 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/TableLights/CreateTableLight_003/uvtransform1` — `uvtransform::2.0`
- inputs: 0 ← `color20`
- parms [defaults: consensus(n=301)]: `t` = 1 0 0 · `s` = 1 1 1

#### `/TableLights/CreateTableLight_003/attribcreate28` — `attribcreate::2.0`
- inputs: 0 ← `uvtransform1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = LightSmall_001_Emit

#### `/TableLights/CreateTableLight_003/merge43` — `merge`
- inputs: 0 ← `attribcreate27`; 1 ← `attribcreate28`

#### `/TableLights/CreateTableLight_003/reverse13` — `reverse`
- inputs: 0 ← `merge43`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/TableLights/CreateTableLight_003/normal21` — `normal`
- inputs: 0 ← `reverse13`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 88 · `origifzero` = "on"

#### `/TableLights/CreateTableLight_003/matchsize1` — `matchsize`
- inputs: 0 ← `normal21`
- parms: `sepparm` =  · `goal_x` = "same" · `goal_y` = "same" · `goal_z` = "same" · `doscale` = "on"

#### `/TableLights/CreateTableLight_003/LightOut` — `null`
- inputs: 0 ← `matchsize1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/TableLights/CreateTableLight_003/material1` — `material`
- inputs: 0 ← `LightOut`
- parms [defaults: consensus(n=77)]: `num_materials` = 1 · `group1` = "" · `shop_materialpath1` = ""

#### `/TableLights/CreateTableLight_003/unreal_material` — `attribcreate::2.0`
- inputs: 0 ← `LightOut`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightSmall_001_Emit · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Geo/SetDRessing/Lights/TableLightEmit_01.TableLightEmit_01'

#### `/TableLights/CreateTableLight_003/unreal_material1` — `attribcreate::2.0`
- inputs: 0 ← `unreal_material`
- parms [defaults: consensus(n=1005)]: `group` = @name=LightSmall_001_Body · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Geo/SetDRessing/Lights/Lights_Metal_01.Lights_Metal_01'

#### `/TableLights/CreateTableLight_003/switch_MAT_STYLE` — `switch` [display, render]
- inputs: 0 ← `material1`; 1 ← `unreal_material1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

#### `/TableLights/CreateTableLight_003/output0` — `output`
- inputs: 0 ← `switch_MAT_STYLE`
- parms: `outputidx` = 0

#### `/TableLights/CreateTableLight_003/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `matchsize1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

### Network `/TableLights/mats` (1 nodes, context Vop)


#### `/TableLights/mats/EmitMaster` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

## Code (wrangles, Python, multi-line strings) in full
