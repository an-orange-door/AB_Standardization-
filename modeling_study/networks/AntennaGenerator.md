# AntennaGenerator 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/BuildingProps/AB.AntennaGenerator.1.0.hda`
- extracted: `C:/abtmp/mx/AntennaGenerator_1.0/AB_8_8Sop_1AntennaGenerator_8_83.0`
- operator: `AB::AntennaGenerator::3.0` label "AB Antenna Generator"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 24
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` Unity
- `PropTypeToolMode` "Prop Type" integer · default `0` · range `0! 10` · hidewhen `{ ToolModeOn != 1 }`
- `ToolModeOn` "Tool Mode On" toggle · default `0`
- `uv_layout_on` "UV Layout" toggle · default `0`
- `light_map_uvs` "Light Maps On" toggle · default `0`
- `vis_uvs` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`

## Node type census

`polyextrude::2.0` 5, `switch` 2, `delete` 2, `groupcreate` 2, `output` 1, `uvquickshade` 1, `attribdelete` 1, `subnet` 1, `tube` 1, `xform` 1, `polyfill` 1, `groupdelete` 1, `merge` 1, `uvunwrap` 1, `normal` 1, `null` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (7 nodes, context Sop)


#### `/RoofAntenna_01` — `subnet`

#### `/RoofAntennaOut_01` — `null`
- inputs: 0 ← `RoofAntenna_01`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `RoofAntennaOut_01`
- parms: `g0` = 0

#### `/vis_uv` — `switch`
- inputs: 0 ← `RoofAntennaOut_01`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vis_uvs")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `vis_uv`
- parms: `vtxdel` = Cd

#### `/switch3` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `vis_uv`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../use_color")`

#### `/output0` — `output` [display, render]
- inputs: 0 ← `switch3`
- parms: `outputidx` = 0

### Network `/RoofAntenna_01` (16 nodes, context Sop)


#### `/RoofAntenna_01/tube1` — `tube`
- parms [defaults: consensus(n=80)]: `type` = "poly" · `orient` = "y" · `cap` = "off" · `t` = 0 0 0 · `rad` = 0.5 0.5 · `radscale` = 0.5 · `height` = 4 · `cols` = 12

#### `/RoofAntenna_01/transform1` — `xform`
- inputs: 0 ← `tube1`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`-$YMIN` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/RoofAntenna_01/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `transform1`
- parms [defaults: consensus(n=2149)]: `group` = p11-0-1-2-3-4-5-6-7-8-9-10-11 · `dist` = 0.5 · `inset` = 0.20000000000000001 · `xformfront` = "on" · `xformspace` = "local" · `translate` = 0 0 0 · `scale` = 0.5 0.5 0.5 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RoofAntenna_01/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = "p25-24 p26-25 p27-26 p28-27 p29-28 p30-29 p31-30 p32-31 p33-32 p34-33 p35-34 p24-35" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 2 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RoofAntenna_01/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = "p37-36 p38-37 p39-38 p40-39 p41-40 p42-41 p43-42 p44-43 p45-44 p46-45 p47-46 p36-47" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.5 0 · `scale` = 0.5 1 0.5 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RoofAntenna_01/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=2149)]: `group` = "p49-48 p50-49 p51-50 p52-51 p53-52 p54-53 p55-54 p56-55 p57-56 p58-57 p59-58 p48-59" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 1 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/RoofAntenna_01/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = "p61-60 p62-61 p63-62 p64-63 p65-64 p66-65 p67-66 p68-67 p69-68 p70-69 p71-70 p60-71" · `dist` = 0.40000000000000002 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "on" · `sidegrp` = AntenaeGlow

#### `/RoofAntenna_01/polyfill1` — `polyfill`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=158)]: `group` = p75-74-73-72-83-82-81-80-79-78-77-76-75 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/RoofAntenna_01/delete1` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = "AntenaeGlow patch" · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/RoofAntenna_01/delete2` — `delete`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=3347)]: `group` = "AntenaeGlow patch" · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/RoofAntenna_01/RoofAntennaMetal` — `groupcreate`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/RoofAntenna_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/RoofAntenna_01/RoofAntennaGlow` — `groupcreate`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/RoofAntenna_01/merge1` — `merge`
- inputs: 0 ← `RoofAntennaMetal`; 1 ← `RoofAntennaGlow`

#### `/RoofAntenna_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=702)]: `spacing` = 0.10000000000000001

#### `/RoofAntenna_01/normal1` — `normal` [display, render]
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 33 · `origifzero` = "on"

## Code (wrangles, Python, multi-line strings) in full
