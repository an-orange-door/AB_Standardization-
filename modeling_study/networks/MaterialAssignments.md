# MaterialAssignments 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Utilities/AB.MaterialAssignments.1.0.hda`
- extracted: `C:/abtmp/mx/MaterialAssignments_1.0/AB_8_8Sop_1MaterialAssignments_8_81.0`
- operator: `AB::MaterialAssignments::1.0` label "Material Assignments"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `InternalFileOptions`, `Contents.gz`, `CreateScript`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 12
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`attribcreate::2.0` 3, `principledshader::2.0` 2, `null` 2, `matnet` 1, `material` 1, `switch` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (9 nodes, context Sop)


#### `/mats` — `matnet`

#### `/null1` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/material1` — `material`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=77)]: `num_materials` = 2 · `group1` = "@name=RoadBottom @name=RoadSides" · `shop_materialpath1` = ../mats/Road_Concrete · `group2` = @name=RoadTop · `shop_materialpath2` = ../mats/Road_Asphalt

#### `/UE_MAT_RoadMain` — `attribcreate::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=1005)]: `group` = @name=RoadMain · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayAsphalt_Road.MI_FreewayAsphalt_Road'

#### `/UE_MAT_Concrete` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_RoadMain`
- parms [defaults: consensus(n=1005)]: `group` = "@name=RoadConcrete @name=RoadMainEnds @name=SideSupportPost @name=SupportBeam @name=SupportColumn" · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayConcrete_Under.MI_FreewayConcrete_Under'

#### `/UE_MAT_Concrete1` — `attribcreate::2.0`
- inputs: 0 ← `UE_MAT_Concrete`
- parms [defaults: consensus(n=1005)]: `group` = @name=RoadSides · `name1` = unreal_material · `type1` = "index" · `string1` = /Script/Engine.MaterialInstanceConstant'/Game/Material/MaterialInstances/MI_FreewayAsphalt_Shoulder.MI_FreewayAsphalt_Shoulder'

#### `/switch1` — `switch`
- inputs: 0 ← `material1`; 1 ← `UE_MAT_Concrete1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../../../MaterialStyle")`

#### `/null2` — `null`
- inputs: 0 ← `switch1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/output0` — `output` [display, render]
- inputs: 0 ← `null2`
- parms: `outputidx` = 0

### Network `/mats` (2 nodes, context Vop)


#### `/mats/Road_Concrete` — `principledshader::2.0`
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

#### `/mats/Road_Asphalt` — `principledshader::2.0` [display, render]
- parms: `specular_tint` = ƒ`(1-ch("metallic"))*ch("reflecttint")` · `emitint` = 1 · `emitcolor` = 0 0 0 · `diffuse_folder_14_3` = 0 · `shading_16` = 0 0 · `baseBump_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "bump") == 0` · `baseNormal_useTexture` = ƒ`ch("baseBumpAndNormal_enable") && strcmp(chs("baseBumpAndNormal_type"), "normal") == 0` · `shop_disable_displace_shader` = ƒ`!ch("dispInput_enable") && !ch("dispTex_enable") && !ch("dispNoise_enable")` · `vm_displacebound` = ƒ`1.01*ch("dispInput_enable")*ch("dispInput_max") + ch("dispTex_enable")*max(abs((1.0+ch("dispTex_offset"))*ch("dispTex_scale")), abs(ch("dispTex_offset")*ch("dispTex_scale"))) + ch("dispNoise_enable")*abs(ch("dispNoise_amp"))` · `vm_truedisplace` = "on"

## Code (wrangles, Python, multi-line strings) in full
