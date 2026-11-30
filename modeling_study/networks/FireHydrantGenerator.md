# FireHydrantGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityProps/AB.FireHydrantGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/FireHydrantGenerator_2.0/AB_8_8Sop_1FireHydrantGenerator_8_82.0`
- operator: `AB::FireHydrantGenerator::2.0` label "AB Fire Hydrants"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 1187
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `HydrantStyle` "Hydrant Style" ordinal · default `0` · menu: 0 `0` Style 01, 1 `1` Style 02, 2 `2` Style 03
- `HydrantHeight` "Hydrant Height" float · default `0.75` · range `0.5 1.2` · help: Overall height in metres. The hydrant is modelled 1 m tall and scaled uniformly to this height.
- `MaterialStyle` "Material Style" ordinal · default `0` · menu: 0 `0` Principled, 1 `1` Unreal, 2 `2` USD · help: Principled writes shop_materialpath. Unreal writes unreal_material. USD leaves only the zone names (s@name).
- `CoreCircleDivs` "Circle Divs" integer · default `48` · range `3! 100`
- `CoreBevelAmount` "Bevel Amount" float · default `0.003` · range `0 10`
- `CoreBevelDivs` "Bevel Divisions" integer · default `6` · range `0 10`
- **[groupcollapsible] Unreal Materials** (`AB_UnrealMaterials`) · hidewhen `{ MaterialStyle != 1 }`
  - `UE_MAT_Galvanized` "Galvanized" string · default `MaterialInstanceConstant'/Game/Materials/Metals/Metal_Galvanized_02.Metal_Galvanized_02'` · help: Unreal material assigned to: HW_Bolt, HW_Nut, HW_Washer
  - `UE_MAT_PaintedMetal` "PaintedMetal" string · default `` · help: Unreal material assigned to: FireHydrantBody

## Node type census

`xform` 350, `merge` 113, `skin` 64, `polybevel::2.0` 63, `convert` 62, `circle` 59, `fuse::2.0` 50, `polyfill` 47, `color` 36, `groupcreate` 34, `subnet` 33, `uvunwrap` 31, `edit` 23, `reverse` 22, `output` 19, `delete` 18, `polysplit::2.0` 17, `uvflatten::3.0` 17, `normal` 16, `polyextrude::2.0` 14, `attribdelete` 11, `texture` 9, `uvlayout::3.0` 8, `null` 8, `groupdelete` 7, `knife` 7, `divide` 6, `object_merge` 6, `blast` 5, `polybevel::3.0` 5, `AB::HardwareMaker::2.0` 3, `switch` 3, `box` 2, `dissolve::2.0` 2, `labs::measure_curvature::3.0` 2, `attribpromote` 2, `clean` 2, `mirror` 2, `name` 2, `carve` 1, `resample` 1, `attribwrangle` 1, `copytopoints::2.0` 1, `attribcreate::2.0` 1, `polybridge` 1

## Nested HDA types used

- `AB::HardwareMaker::2.0` ×3
- `labs::measure_curvature::3.0` ×2

## Networks

### Network `/ (asset root)` (11 nodes, context Sop)


#### `/FireHydrant_002` — `subnet`

#### `/FireHydrant_001` — `subnet` [display, render]

#### `/ZoneNames_002` — `name`
- inputs: 0 ← `FireHydrant_002`
- comment: Unnamed body polygons -> FireHydrantBody
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `group1` = @name="" · `name1` = FireHydrantBody

#### `/FireHydrant_003` — `subnet`

#### `/ZoneNames_003` — `name`
- inputs: 0 ← `FireHydrant_003`
- comment: Whole style is one zone -> FireHydrantBody
- parms [defaults: consensus(n=46)]: `donamefromgroup` = "off" · `namefromgroupmask` = piece* · `group1` = "" · `name1` = FireHydrantBody

#### `/switch1` — `switch`
- inputs: 0 ← `FireHydrant_001`; 1 ← `ZoneNames_002`; 2 ← `ZoneNames_003`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../HydrantStyle")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch1`
- parms: `vtxdel` = Cd

#### `/switch2` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `switch1`
- parms [defaults: consensus(n=1222)]: `input` = 1

#### `/ScaleToHeight` — `xform`
- inputs: 0 ← `switch2`
- comment: Modelled at 1 m; scaled uniformly to Hydrant Height
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = ƒ`ch("../HydrantHeight")`

#### `/output0` — `output`
- inputs: 0 ← `ScaleToHeight`
- parms: `outputidx` = 0

#### `/Parts` — `subnet`

### Network `/FireHydrant_002` (13 nodes, context Sop)


#### `/FireHydrant_002/subnet1` — `subnet`

#### `/FireHydrant_002/subnet2` — `subnet`

#### `/FireHydrant_002/subnet4` — `subnet`

#### `/FireHydrant_002/subnet7` — `subnet`

#### `/FireHydrant_002/merge1` — `merge`
- inputs: 0 ← `subnet4`; 1 ← `subnet1`; 2 ← `subnet2`; 3 ← `subnet7`

#### `/FireHydrant_002/uvlayout2` — `uvlayout::3.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `projoffset` = 1 · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 1 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/FireHydrant_002/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvlayout2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FireHydrant_002/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = Cd · `dtldel` = *

#### `/FireHydrant_002/transform1` — `xform`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` ƒ`ch("sy")` · `scale` = 1

#### `/FireHydrant_002/measure_curvature1` — `labs::measure_curvature::3.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `transform1`
- parms: `fd_curvaturevalues` = 0 · `fd_convexadjustment` = 0 · `fd_concaveadjustment` = 0 · `convexramp1pos` = 0 · `convexramp1value` = 0 · `convexramp1interp` = "linear" · `convexramp2pos` = 1 · `convexramp2value` = 1 · `convexramp2interp` = "linear" · `concaveramp1pos` = 0 · `concaveramp1value` = 0 · `concaveramp1interp` = "linear" · `concaveramp2pos` = 1 · `concaveramp2value` = 1 · `concaveramp2interp` = "linear"

#### `/FireHydrant_002/attribpromote1` — `attribpromote`
- inputs: 0 ← `measure_curvature1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

#### `/FireHydrant_002/attribdelete3` — `attribdelete` [display, render]
- inputs: 0 ← `attribpromote1`
- parms: `ptdel` = "concavity convexity"

#### `/FireHydrant_002/output0` — `output`
- inputs: 0 ← `attribdelete3`
- parms: `outputidx` = 0

### Network `/FireHydrant_002/subnet1` (53 nodes, context Sop)


#### `/FireHydrant_002/subnet1/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet1/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 0.9834288337564315 0.9834288337564315 0.9834288337564315 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.04383756220340729 0 · `r` = 0 0 0 · `s` = 0.9671205310195706 0.9671205310195706 0.9978239270108694 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform3` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.0554012656211853 0 · `r` = 0 0 0 · `s` = 0.7235988594403652 0.7235988594403652 0.7235988594403652 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform4` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.06615938246250153 0 · `r` = 0 0 0 · `s` = 0.7107347075934852 0.6749401082564305 0.7002245659474885 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform5` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.09003805369138718 0 · `r` = 0 0 0 · `s` = 0.6730938032724647 0.6730938032724647 0.6730938032724647 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform6` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.5351710245013237 0 · `r` = 0 0 0 · `s` = 0.7060777398450816 0.7060777398450816 0.7060777398450816 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform7` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.9206448718905449 0 · `r` = 0 0 0 · `s` = 0.7060777398450816 0.7060777398450816 0.7060777398450816 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform11` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.0548602268099785 0 · `r` = 0 0 0 · `s` = 0.7060777398450816 0.7060777398450816 0.7060777398450816 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform8` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.3474887534976006 0 · `r` = 0 0 0 · `s` = 0.7708130484445707 0.7708130484445707 0.7708130484445707 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform12` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.5567167922854424 0 · `r` = 0 0 0 · `s` = 0.6622097245921108 0.7169364042236454 0.7169364042236454 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform13` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.641847126185894 0 · `r` = 0 0 0 · `s` = 0.6622097245921108 0.7169364042236454 0.7169364042236454 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform9` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.6422570869326591 0 · `r` = 0 0 0 · `s` = 0.7825830600353186 0.7825830600353186 0.7825830600353186 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform10` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.7038409635424614 0 · `r` = 0 0 0 · `s` = 0.7825830600353186 0.7825830600353186 0.7825830600353186 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform14` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.706017605960369 0 · `r` = -0.5715680123658914 0 0 · `s` = 0.6248402953407635 0.6248402953407635 0.6248402953407635 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform2`; 2 ← `transform3`; 3 ← `transform4`; 4 ← `transform5`; 5 ← `transform6`; 6 ← `transform7`; 7 ← `transform11`; 8 ← `transform8`; 9 ← `transform12`; 10 ← `transform13`; 11 ← `transform9`; 12 ← `transform9`; 13 ← `transform10`; 14 ← `transform14`

#### `/FireHydrant_002/subnet1/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet1/convert1` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet1/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet1/transform15` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.706017605960369 0 · `r` = -0.5715680123658914 0 0 · `s` = 0.6248402953407635 0.6248402953407635 0.6248402953407635 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform16` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.7440957948565483 0 · `r` = -0.5715680123658914 0 0 · `s` = 0.4211053708565992 0.42110537085659916 0.42110537085659916 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform17` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.7596087381243706 0 · `r` = -0.5715680123658914 0 0 · `s` = 0.3293546036951945 0.3293546036951944 0.3293546036951944 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/merge2` — `merge`
- inputs: 0 ← `transform15`; 1 ← `transform16`; 2 ← `transform17`

#### `/FireHydrant_002/subnet1/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 4 · `polys` = "on"

#### `/FireHydrant_002/subnet1/convert2` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 3 · `orderu` = 4

#### `/FireHydrant_002/subnet1/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet1/transform18` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.7596087381243706 0 · `r` = -0.5715680123658914 0 0 · `s` = 0.3293546036951945 0.3293546036951944 0.3293546036951944 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform19` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.7691731378436089 0 · `r` = -0.5715680123658914 0 0 · `s` = 0.3293546036951945 0.3293546036951944 0.3293546036951944 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform20` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.7733522579073906 0 · `r` = -0.5715680123658914 0 0 · `s` = 0.24944772673276858 0.24944772673276852 0.24944772673276852 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform21` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.782334677875042 0 · `r` = -0.5715680123658914 0 0 · `s` = 0.24944772673276858 0.24944772673276852 0.24944772673276852 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/transform22` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.8001207038760185 0 · `r` = -0.5715680123658914 0 0 · `s` = 0.12809452595005902 0.12809452595005902 0.12809452595005902 · `scale` = 0.36

#### `/FireHydrant_002/subnet1/merge4` — `merge`
- inputs: 0 ← `transform18`; 1 ← `transform19`; 2 ← `transform20`; 3 ← `transform21`; 4 ← `transform22`

#### `/FireHydrant_002/subnet1/skin4` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet1/convert3` — `convert`
- inputs: 0 ← `skin4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet1/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "quadcut"

#### `/FireHydrant_002/subnet1/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "" · `pathtype` = "quadcut"

#### `/FireHydrant_002/subnet1/merge5` — `merge`
- inputs: 0 ← `convert1`; 1 ← `convert2`; 2 ← `polysplit2`

#### `/FireHydrant_002/subnet1/reverse1` — `reverse`
- inputs: 0 ← `merge5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_002/subnet1/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=744)]: `splitloc` = 200e0:0.252724 · `pathtype` = "quadcut"

#### `/FireHydrant_002/subnet1/edit1` — `edit`
- inputs: 0 ← `polysplit3`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = p935-900-901-902-903-904-905-906-907-908-909-910-911-912-913-914-915-916-917-918-919-920-921-922-923-924-925-926-927-928-929-930-931-932-933-934-935 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1.0056483837483106 1.0056483837483106 1.0056483837483106 · `p` = -0.03727825731039047 0.6325895190238953 0.039442405104637146 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_002/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_002/subnet1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = "p430-429-428-427-426-425-424-423-422-421-420-419-418-417-416-415-414-413-412-411-410-409-408-407-406-405-404-403-402-401-400-399-398-397-396-431-430 p466-465-464-463-462-461-460-459-458-457-456-455-454-453-452-451-450-449-448-447-446-445-444-443-442-441-440-439-438-437-436-435-434-433-432-467-466 p71-70-69-68-67-66-65-64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-47-46-45-44-43-42-41-40-39-38-37-36-71" · `grouptype` = "edges" · `offset` = 0.0075 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet1/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=259)]: `group` = "p680-679-678-677-676-675-674-673-672-671-670-669-668-667-666-665-664-663-662-661-660-659-658-657-656-655-654-653-652-651-650-649-648-683-682-681-680 p752-751-750-749-748-747-746-745-744-743-742-741-740-739-738-737-736-735-734-733-732-731-730-729-728-727-726-725-724-723-722-721-720-755-754-753-752" · `grouptype` = "edges" · `offset` = 0.0025 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet1/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_002/subnet1/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 1 · `t` = 0 0 0 · `scale` = 0.23 · `divrate` = 4 4 4

#### `/FireHydrant_002/subnet1/transform24` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = 0 1.8403474539518356 0 · `r` = 0 -13.162252494539077 0 · `s` = 0.7555584724452433 0.7555584724452433 0.7555584724452433 · `scale` = 0.601

#### `/FireHydrant_002/subnet1/edit2` — `edit`
- inputs: 0 ← `transform24`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 4-7 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 0.9490736131749148 0.9490736131749148 0.9490736131749148 · `p` = -0.002429969608783722 1.835909366607666 0.00454026460647583 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_002/subnet1/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = 0.006 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet1/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_002/subnet1/merge6` — `merge`
- inputs: 0 ← `uvunwrap2`; 1 ← `uvunwrap1`

#### `/FireHydrant_002/subnet1/normal1` — `normal`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/FireHydrant_002/subnet1/color1` — `color`
- inputs: 0 ← `normal1`
- parms: `color` = 0.5 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_002/subnet1/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/FireHydrant_002/subnet2` (101 nodes, context Sop)


#### `/FireHydrant_002/subnet2/circle4` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 5 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet2/transform1` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = 0.001292005181312561 1.3214635848999023 0.7024725675582886 · `r` = 0 0 -18 · `s` = 0.570692982719005 0.570692982719005 0.570692982719005 · `scale` = 0.1

#### `/FireHydrant_002/subnet2/transform3` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = 0.001292005181312561 1.3214635848999023 0.6309325695037842 · `r` = 0 0 -18 · `s` = 0.6443215144990897 0.6443215144990897 0.6443215144990898 · `scale` = 0.1

#### `/FireHydrant_002/subnet2/transform4` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = 0.001292005181312561 1.3214635848999023 0.6309325695037842 · `r` = 0 0 -18 · `s` = 0.7877267860163789 0.7877267860163789 0.7877267860163789 · `scale` = 0.1

#### `/FireHydrant_002/subnet2/transform5` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = 0.001292005181312561 1.3214635848999023 0.6094020009040833 · `r` = 0 0 -18 · `s` = 0.7877267860163789 0.7877267860163789 0.7877267860163789 · `scale` = 0.1

#### `/FireHydrant_002/subnet2/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform3`; 2 ← `transform4`; 3 ← `transform5`

#### `/FireHydrant_002/subnet2/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet2/convert1` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet2/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_002/subnet2/polyfill1` — `polyfill`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=158)]: `group` = p2-3-4-0-1-2 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet2/group1` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p1-0-4-3-2-1 p7-8-9-5-6-7 p12-13-14-10-11-12 p7-2 p17-12 p5-0 p4-9 p11-16 p15-10 p14-19 p3-8" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_002/subnet2/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=259)]: `group` = group1 · `grouptype` = 4 · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "off"

#### `/FireHydrant_002/subnet2/circle6` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet2/transform6` — `xform`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=3618)]: `t` = -0.0005943365395069122 1.3243638277053833 0.6094020009040833 · `r` = 0 0 38.25668194400172 · `s` = 0.6083975999876556 0.6083975999876556 0.6083975999876555 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform7` — `xform`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=3618)]: `t` = -0.0005943365395069122 1.3243638277053833 0.5839633941650391 · `r` = 0 0 38.25668194400172 · `s` = 0.6083975999876556 0.6083975999876556 0.6083975999876555 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/merge2` — `merge`
- inputs: 0 ← `transform6`; 1 ← `transform7`

#### `/FireHydrant_002/subnet2/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet2/convert2` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet2/fuse2` — `fuse::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_002/subnet2/polyfill2` — `polyfill`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=158)]: `group` = "p1-2-3-4-5-0-1 p8-7-6-11-10-9-8" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet2/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=259)]: `group` = "p7-1 p8-2 p9-3 p10-4 p0-6 p11-5" · `grouptype` = "edges" · `offset` = 0.005 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet2/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=259)]: `group` = "p21-16-40-1-41-17-32-56-0-57-33-36-60-5-61-37-28-52-4-53-29-22-46-3-47-23-20-44-2-45-21 p18-15-39-7-38-14-31-55-6-54-30-35-59-11-58-34-27-51-10-50-26-25-49-9-48-24-19-43-8-42-18" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet2/circle7` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet2/transform8` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -0.0005943365395069122 1.3243638277053833 0.5839633941650391 · `r` = 0 0 38.25668194400172 · `s` = 0.5473305308538988 0.5473305308538988 0.5473305308538988 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform9` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -0.0005943365395069122 1.3243638277053833 0.30897101759910583 · `r` = 0 0 38.25668194400172 · `s` = 0.675373091505359 0.675373091505359 0.6753730915053588 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform10` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -0.0005943365395069122 1.3243638277053833 0.30897101759910583 · `r` = 0 0 38.25668194400172 · `s` = 1.5091386458000846 1.5091386458000846 1.5091386458000846 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform11` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -0.0005943365395069122 1.3243638277053833 0.26527440547943115 · `r` = 0 0 38.25668194400172 · `s` = 1.5091386458000846 1.5091386458000846 1.5091386458000846 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform12` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -0.0005943365395069122 1.3243638277053833 0.2597370147705078 · `r` = 0 0 38.25668194400172 · `s` = 1.5677715635474214 1.5677715635474214 1.5677715635474219 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform13` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -0.0005943365395069122 1.3243638277053833 -0.002163514494895935 · `r` = 0 0 38.25668194400172 · `s` = 1.6296921950481145 1.6296921950481145 1.6296921950481145 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform14` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -0.0005943365395069122 1.3243638277053833 -0.12859738618135452 · `r` = 0 0 38.25668194400172 · `s` = 1.3618889519566082 1.3618889519566082 1.3618889519566084 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform15` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -0.004022365435957909 1.3243638277053833 -0.2035008743405342 · `r` = 0 0 38.25668194400172 · `s` = 1.2990755528558775 1.2990755528558775 1.2990755528558773 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform16` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -0.004022365435957909 1.3243638277053833 -0.2722780331969261 · `r` = 0 0 38.25668194400172 · `s` = 1.288378378169687 1.288378378169687 1.288378378169687 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform17` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -0.004022365435957909 1.3243638277053833 -0.2787869796156883 · `r` = 0 0 38.25668194400172 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/merge3` — `merge`
- inputs: 0 ← `transform8`; 1 ← `transform9`; 2 ← `transform10`; 3 ← `transform11`; 4 ← `transform12`; 5 ← `transform13`; 6 ← `transform14`; 7 ← `transform15`; 8 ← `transform16`; 9 ← `transform17`

#### `/FireHydrant_002/subnet2/skin3` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet2/convert3` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 4 · `divv` = 2 · `orderu` = 4

#### `/FireHydrant_002/subnet2/dissolve1` — `dissolve::2.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=160)]: `group` = "p179-150-151-152-153-154-155-156-157-158-159-160-161-162-163-164-165-166-167-168-169-170-171-172-173-174-175-176-177-178-179 p149-120-121-122-123-124-125-126-127-128-129-130-131-132-133-134-135-136-137-138-139-140-141-142-143-144-145-146-147-148-149 p89-60-61-62-63-64-65-66-67-68-69-70-71-72-73-74-75-76-77-78-79-80-81-82-83-84-85-86-87-88-89 p59-30-31-32-33-34-35-36-37-38-39-40-41-42-43-44-45-46-47-48-49-50-51-52-53-54-55-56-57-58-59 p237-238-239-210-211-212-213-214-215-216-217-218-219-220-221-222-223-224-225-226-227-228-229-230-231-232-233-234-235-236-237 p267-268-269-240-241-242-243-244-245-246-247-248-249-250-251-252-253-254-255-256-257-258-259-260-261-262-263-264-265-266-267 p779-750-751-752-753-754-755-756-757-758-759-760-761-762-763-764-765-766-767-768-769-770-771-772-773-774-775-776-777-778-779 p809-780-781-782-783-784-785-786-787-788-789-790-791-792-793-794-795-796-797-798-799-800-801-802-803-804-805-806-807-808-809"

#### `/FireHydrant_002/subnet2/dissolve2` — `dissolve::2.0`
- inputs: 0 ← `dissolve1`
- parms [defaults: consensus(n=160)]: `group` = "p178-179-150-151-152-153-154-155-156-157-158-159-160-161-162-163-164-165-166-167-168-169-170-171-172-173-174-175-176-177-178 p148-149-120-121-122-123-124-125-126-127-128-129-130-131-132-133-134-135-136-137-138-139-140-141-142-143-144-145-146-147-148"

#### `/FireHydrant_002/subnet2/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `dissolve2`
- parms [defaults: consensus(n=259)]: `group` = "p88-89-60-61-62-63-64-65-66-67-68-69-70-71-72-73-74-75-76-77-78-79-80-81-82-83-84-85-86-87-88 p508-509-480-481-482-483-484-485-486-487-488-489-490-491-492-493-494-495-496-497-498-499-500-501-502-503-504-505-506-507-508" · `grouptype` = "edges" · `offset` = 0.008 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet2/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=259)]: `group` = p147-146-145-144-143-142-141-140-139-138-137-136-135-134-133-132-131-130-129-128-127-126-125-124-123-122-121-120-149-148-147 · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet2/polybevel6` — `polybevel::2.0`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=259)]: `group` = p30-31-32-33-34-35-36-37-38-39-40-41-42-43-44-45-46-47-48-49-50-51-52-53-54-55-56-57-58-59-30 · `grouptype` = "edges" · `offset` = 0.007 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet2/polyfill3` — `polyfill`
- inputs: 0 ← `polybevel6`
- parms [defaults: consensus(n=158)]: `group` = p19-20-21-22-23-24-25-26-27-28-29-0-1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17-18-19 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet2/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_002/subnet2/polybevel7` — `polybevel::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=259)]: `group` = p12-11-10-9-8-7-6-5-4-3-2-1-0-29-28-27-26-25-24-23-22-21-20-19-18-17-16-15-14-13-12 · `grouptype` = "edges" · `offset` = 0.007 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet2/group2` — `groupcreate`
- inputs: 0 ← `polybevel7`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p499-591-711-469-730-610-439-409-379-349-319-289-259-229-199-169-139-773-833-848-788-109-531-651-79-670-550-889-949-49-972-912-998-1058-19-1103-1043 p888-889-890-891-892-893-894-895-896-897-898-899-870-871-872-873-874-875-876-877-878-879-880-881-882-883-884-885-886-887-888 p1042-1043-1044-1045-1046-1047-1048-1049-1020-1021-1022-1023-1024-1025-1026-1027-1028-1029-1030-1031-1032-1033-1034-1035-1036-1037-1038-1039-1040-1041-1042 p554-555-556-557-558-559-560-561-562-563-564-565-566-567-568-569-540-541-542-543-544-545-546-547-548-549-550-551-552-553-554 p584-585-586-587-588-589-590-591-592-593-594-595-596-597-598-599-570-571-572-573-574-575-576-577-578-579-580-581-582-583-584" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_002/subnet2/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `group2`
- extra files (locked/stashed data?): uvflatten1.data
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = group2 · `alignments` = 13 · `layoutseamgroup` = group2 · `lalignments` = 13 · `align_group0` = "0v2-3 1v2-3 2v2-3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v2-3 12v2-3 13v2-3 14v2-3 15v2-3 16v2-3 17v2-3 18v2-3 19v2-3 20v2-3 21v2-3 22v2-3 23v2-3 24v2-3 25v2-3 26v2-3 27v2-3 28v2-3 29v2-3 30v0-1 31v0-1 32v0-1 33v0-1 34v0-1 35v0-1 36v0-1 37v0-1 38v0-1 39v0-1 40v0-1 41v0-1 42v0-1 43v0-1 44v0-1 45v0-1 46v0-1 47v0-1 48v0-1 49v0-1 50v0-1 51v0-1 52v0-1 53v0-1 54v0-1 55v0-1 56v0-1 57v0-1 58v0-1 59v0-1 " · `align_axis0` = "uaxis" · `align_group1` = "90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v2-3 96v2-3 97v2-3 98v2-3 99v2-3 100v2-3 101v2-3 102v2-3 103v2-3 104v2-3 105v2-3 106v2-3 107v2-3 108v2-3 109v2-3 110v2-3 111v2-3 112v2-3 113v2-3 114v2-3 115v2-3 116v2-3 117v2-3 118v2-3 119v2-3 120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 142v0-1 143v0-1 144v0-1 145v0-1 146v0-1 147v0-1 148v0-1 149v0-1 " · `align_axis1` = "uaxis" · `align_group2` = "19v0 19v3 49v0 49v3 79v0 79v3 109v0 109v3 139v0 139v3 169v0 169v3 199v0 199v3 229v0 229v3 259v0 259v3 289v0 289v3 342v1-2 343v1-2 378v0 378v3 379v0 379v3 462v1-2 463v1-2 498v0 498v3 499v0 499v3 559v0 559v3 589v0 589v3 653v1-2 667v0 667v3 713v1-2 739v2-3 769v2-3 " · `align_axis2` = "vaxis" · `align_group3` = "2v1-2 3v0 3v3 32v1-2 33v0 33v3 62v1-2 63v0 63v3 92v1-2 93v0 93v3 122v1-2 123v0 123v3 152v1-2 153v0 153v3 182v1-2 183v0 183v3 212v1-2 213v0 213v3 242v1-2 243v0 243v3 272v1-2 273v0 273v3 308v0 308v3 309v0 309v3 310v1-2 311v1-2 410v0 410v3 411v0 411v3 412v1-2 413v1-2 428v0 428v3 429v0 429v3 430v1-2 431v1-2 530v0 530v3 531v0 531v3 532v1-2 533v1-2 542v1-2 543v0 543v3 572v0-1 573v2-3 636v0 636v3 637v1-2 683v0 683v3 684v1-2 696v0 696v3 697v1-2 722v0-1 723v2-3 752v1-2 753v2-3 " · `align_axis3` = "vaxis" · `align_group4` = "6v1-2 7v0 7v3 36v1-2 37v0 37v3 66v1-2 67v0 67v3 96v1-2 97v0 97v3 126v1-2 127v0 127v3 156v1-2 157v0 157v3 186v1-2 187v0 187v3 216v1-2 217v0 217v3 246v1-2 247v0 247v3 276v1-2 277v0 277v3 316v0 316v3 317v0 317v3 318v1-2 319v1-2 402v0 402v3 403v0 403v3 404v1-2 405v1-2 436v0 436v3 437v0 437v3 438v1-2 439v1-2 522v0 522v3 523v0 523v3 524v1-2 525v1-2 546v0-1 547v2-3 576v0-1 577v2-3 640v0 640v3 641v1-2 679v0 679v3 680v1-2 700v0 700v3 701v1-2 726v1-2 727v0 727v3 756v1-2 757v0 757v3 " · `align_axis4` = "vaxis" · `align_group5` = "10v1-2 11v0 11v3 40v1-2 41v0 41v3 70v1-2 71v0 71v3 100v1-2 101v0 101v3 130v1-2 131v0 131v3 160v1-2 161v0 161v3 190v1-2 191v0 191v3 220v1-2 221v0 221v3 250v1-2 251v0 251v3 280v1-2 281v0 281v3 324v0 324v3 325v0 325v3 326v1-2 327v1-2 394v0 394v3 395v0 395v3 396v1-2 397v1-2 444v0 444v3 445v0 445v3 446v1-2 447v1-2 514v0 514v3 515v0 515v3 516v1-2 517v1-2 550v0-1 551v2-3 580v0-1 581v2-3 644v0 644v3 645v1-2 675v0 675v3 676v1-2 704v0 704v3 705v1-2 730v1-2 731v0 731v3 760v1-2 761v0 761v3 " · `align_axis5` = "vaxis" · `align_group6` = "15v1-2 16v0 16v3 45v1-2 46v0 46v3 75v1-2 76v0 76v3 105v1-2 106v0 106v3 135v1-2 136v0 136v3 165v1-2 166v0 166v3 195v1-2 196v0 196v3 225v1-2 226v0 226v3 255v1-2 256v0 256v3 285v1-2 286v0 286v3 334v0 334v3 335v0 335v3 336v1-2 337v1-2 384v0 384v3 385v0 385v3 386v1-2 387v1-2 454v0 454v3 455v0 455v3 456v1-2 457v1-2 504v0 504v3 505v0 505v3 506v1-2 507v1-2 555v0-1 556v2-3 585v0-1 586v2-3 649v0 649v3 650v1-2 670v0 670v3 671v1-2 709v0 709v3 710v1-2 735v1-2 736v0 736v3 765v1-2 766v0 766v3 " · `align_axis6` = "vaxis" · `align_group7` = "18v1-2 48v1-2 78v1-2 108v1-2 138v1-2 168v1-2 198v1-2 228v1-2 258v1-2 288v1-2 340v0 340v3 341v0 341v3 380v1-2 381v1-2 460v0 460v3 461v0 461v3 500v1-2 501v1-2 558v1-2 588v0-1 652v0 652v3 668v1-2 712v0 712v3 738v0-1 768v0-1 " · `align_axis7` = "vaxis" · `align_group8` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 24v0-1 25v0-1 26v0-1 27v0-1 28v0-1 29v0-1 720v2-3 721v2-3 722v1-2 723v1-2 724v1-2 725v2-3 726v2-3 727v2-3 728v1-2 729v1-2 730v2-3 731v2-3 732v1-2 733v1-2 734v1-2 735v2-3 736v2-3 737v2-3 738v1-2 739v1-2 740v2-3 741v2-3 742v2-3 743v1-2 744v1-2 745v2-3 746v2-3 747v1-2 748v1-2 749v1-2 " · `align_axis8` = "uaxis" · `align_group9` = "822v0 822v3 823v0 823v3 824v1-2 825v1-2 856v0 856v3 857v0 857v3 858v1-2 859v1-2 950v0 950v3 951v0 951v3 952v1-2 953v1-2 1028v0 1028v3 1029v0 1029v3 1030v1-2 1031v1-2 1071v1-2 1072v1-2 " · `align_axis9` = "vaxis" · `align_group10` = "930v0-1 932v0-1 934v0-1 936v0-1 938v0-1 940v0-1 942v0-1 944v0-1 946v0-1 948v0-1 950v0-1 952v0-1 954v0-1 956v0-1 958v0-1 960v0-1 962v0-1 964v0-1 966v0-1 968v0-1 970v0-1 972v0-1 974v0-1 976v0-1 978v0-1 980v0-1 982v0-1 984v0-1 986v0-1 988v0-1 1050v0-1 1051v0-1 1052v0-1 1053v0 1053v3 1054v0 1054v3 1055v0-1 1056v0-1 1057v0-1 1058v0 1058v3 1059v0 1059v3 1060v0-1 1061v0-1 1062v0 1062v3 1063v0 1063v3 1064v0 1064v3 1065v0-1 1066v0-1 1067v0 1067v3 1068v0 1068v3 1069v0 1069v3 1070v0-1 1071v0-1 1072v2-3 1073v0 1073v3 1074v0 1074v3 1075v0-1 1076v0-1 1077v0-1 1078v0 1078v3 1079v0 1079v3 " · `align_axis10` = "uaxis" · `align_group11` = "840v0-1 842v0-1 844v0-1 846v0-1 848v0-1 850v0-1 852v0-1 854v0-1 856v0-1 858v0-1 860v0-1 862v0-1 864v0-1 866v0-1 868v0-1 870v0-1 872v0-1 874v0-1 876v0-1 878v0-1 880v0-1 882v0-1 884v0-1 886v0-1 888v0-1 890v0-1 892v0-1 894v0-1 896v0-1 898v0-1 1050v2-3 1051v2-3 1052v2-3 1053v1-2 1054v1-2 1055v2-3 1056v2-3 1057v2-3 1058v1-2 1059v1-2 1060v2-3 1061v2-3 1062v1-2 1063v1-2 1064v1-2 1065v2-3 1066v2-3 1067v1-2 1068v1-2 1069v1-2 1070v2-3 1071v2-3 1072v0-1 1073v1-2 1074v1-2 1075v2-3 1076v2-3 1077v2-3 1078v1-2 1079v1-2 " · `align_axis11` = "uaxis" · `align_group12` = "820v0 820v3 821v0 821v3 822v1-2 823v1-2 858v0 858v3 859v0 859v3 860v1-2 861v1-2 948v0 948v3 949v0 949v3 950v1-2 951v1-2 1030v0 1030v3 1031v0 1031v3 1032v1-2 1033v1-2 1070v1-2 1071v0 1071v3 " · `align_axis12` = "vaxis" · `lalign_group0` = "0v2-3 1v2-3 2v2-3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v2-3 12v2-3 13v2-3 14v2-3 15v2-3 16v2-3 17v2-3 18v2-3 19v2-3 20v2-3 21v2-3 22v2-3 23v2-3 24v2-3 25v2-3 26v2-3 27v2-3 28v2-3 29v2-3 30v0-1 31v0-1 32v0-1 33v0-1 34v0-1 35v0-1 36v0-1 37v0-1 38v0-1 39v0-1 40v0-1 41v0-1 42v0-1 43v0-1 44v0-1 45v0-1 46v0-1 47v0-1 48v0-1 49v0-1 50v0-1 51v0-1 52v0-1 53v0-1 54v0-1 55v0-1 56v0-1 57v0-1 58v0-1 59v0-1 " · `lalign_axis0` = "uaxis" · `lalign_group1` = "90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v2-3 96v2-3 97v2-3 98v2-3 99v2-3 100v2-3 101v2-3 102v2-3 103v2-3 104v2-3 105v2-3 106v2-3 107v2-3 108v2-3 109v2-3 110v2-3 111v2-3 112v2-3 113v2-3 114v2-3 115v2-3 116v2-3 117v2-3 118v2-3 119v2-3 120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 142v0-1 143v0-1 144v0-1 145v0-1 146v0-1 147v0-1 148v0-1 149v0-1 " · `lalign_axis1` = "uaxis" · `lalign_group2` = "19v0 19v3 49v0 49v3 79v0 79v3 109v0 109v3 139v0 139v3 169v0 169v3 199v0 199v3 229v0 229v3 259v0 259v3 289v0 289v3 342v1-2 343v1-2 378v0 378v3 379v0 379v3 462v1-2 463v1-2 498v0 498v3 499v0 499v3 559v0 559v3 589v0 589v3 653v1-2 667v0 667v3 713v1-2 739v2-3 769v2-3 " · `lalign_axis2` = "vaxis" · `lalign_group3` = "2v1-2 3v0 3v3 32v1-2 33v0 33v3 62v1-2 63v0 63v3 92v1-2 93v0 93v3 122v1-2 123v0 123v3 152v1-2 153v0 153v3 182v1-2 183v0 183v3 212v1-2 213v0 213v3 242v1-2 243v0 243v3 272v1-2 273v0 273v3 308v0 308v3 309v0 309v3 310v1-2 311v1-2 410v0 410v3 411v0 411v3 412v1-2 413v1-2 428v0 428v3 429v0 429v3 430v1-2 431v1-2 530v0 530v3 531v0 531v3 532v1-2 533v1-2 542v1-2 543v0 543v3 572v0-1 573v2-3 636v0 636v3 637v1-2 683v0 683v3 684v1-2 696v0 696v3 697v1-2 722v0-1 723v2-3 752v1-2 753v2-3 " · `lalign_axis3` = "vaxis" · `lalign_group4` = "6v1-2 7v0 7v3 36v1-2 37v0 37v3 66v1-2 67v0 67v3 96v1-2 97v0 97v3 126v1-2 127v0 127v3 156v1-2 157v0 157v3 186v1-2 187v0 187v3 216v1-2 217v0 217v3 246v1-2 247v0 247v3 276v1-2 277v0 277v3 316v0 316v3 317v0 317v3 318v1-2 319v1-2 402v0 402v3 403v0 403v3 404v1-2 405v1-2 436v0 436v3 437v0 437v3 438v1-2 439v1-2 522v0 522v3 523v0 523v3 524v1-2 525v1-2 546v0-1 547v2-3 576v0-1 577v2-3 640v0 640v3 641v1-2 679v0 679v3 680v1-2 700v0 700v3 701v1-2 726v1-2 727v0 727v3 756v1-2 757v0 757v3 " · `lalign_axis4` = "vaxis" · `lalign_group5` = "10v1-2 11v0 11v3 40v1-2 41v0 41v3 70v1-2 71v0 71v3 100v1-2 101v0 101v3 130v1-2 131v0 131v3 160v1-2 161v0 161v3 190v1-2 191v0 191v3 220v1-2 221v0 221v3 250v1-2 251v0 251v3 280v1-2 281v0 281v3 324v0 324v3 325v0 325v3 326v1-2 327v1-2 394v0 394v3 395v0 395v3 396v1-2 397v1-2 444v0 444v3 445v0 445v3 446v1-2 447v1-2 514v0 514v3 515v0 515v3 516v1-2 517v1-2 550v0-1 551v2-3 580v0-1 581v2-3 644v0 644v3 645v1-2 675v0 675v3 676v1-2 704v0 704v3 705v1-2 730v1-2 731v0 731v3 760v1-2 761v0 761v3 " · `lalign_axis5` = "vaxis" · `lalign_group6` = "15v1-2 16v0 16v3 45v1-2 46v0 46v3 75v1-2 76v0 76v3 105v1-2 106v0 106v3 135v1-2 136v0 136v3 165v1-2 166v0 166v3 195v1-2 196v0 196v3 225v1-2 226v0 226v3 255v1-2 256v0 256v3 285v1-2 286v0 286v3 334v0 334v3 335v0 335v3 336v1-2 337v1-2 384v0 384v3 385v0 385v3 386v1-2 387v1-2 454v0 454v3 455v0 455v3 456v1-2 457v1-2 504v0 504v3 505v0 505v3 506v1-2 507v1-2 555v0-1 556v2-3 585v0-1 586v2-3 649v0 649v3 650v1-2 670v0 670v3 671v1-2 709v0 709v3 710v1-2 735v1-2 736v0 736v3 765v1-2 766v0 766v3 " · `lalign_axis6` = "vaxis" · `lalign_group7` = "18v1-2 48v1-2 78v1-2 108v1-2 138v1-2 168v1-2 198v1-2 228v1-2 258v1-2 288v1-2 340v0 340v3 341v0 341v3 380v1-2 381v1-2 460v0 460v3 461v0 461v3 500v1-2 501v1-2 558v1-2 588v0-1 652v0 652v3 668v1-2 712v0 712v3 738v0-1 768v0-1 " · `lalign_axis7` = "vaxis" · `lalign_group8` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 24v0-1 25v0-1 26v0-1 27v0-1 28v0-1 29v0-1 720v2-3 721v2-3 722v1-2 723v1-2 724v1-2 725v2-3 726v2-3 727v2-3 728v1-2 729v1-2 730v2-3 731v2-3 732v1-2 733v1-2 734v1-2 735v2-3 736v2-3 737v2-3 738v1-2 739v1-2 740v2-3 741v2-3 742v2-3 743v1-2 744v1-2 745v2-3 746v2-3 747v1-2 748v1-2 749v1-2 " · `lalign_axis8` = "uaxis" · `lalign_group9` = "822v0 822v3 823v0 823v3 824v1-2 825v1-2 856v0 856v3 857v0 857v3 858v1-2 859v1-2 950v0 950v3 951v0 951v3 952v1-2 953v1-2 1028v0 1028v3 1029v0 1029v3 1030v1-2 1031v1-2 1071v1-2 1072v1-2 " · `lalign_axis9` = "vaxis" · `lalign_group10` = "930v0-1 932v0-1 934v0-1 936v0-1 938v0-1 940v0-1 942v0-1 944v0-1 946v0-1 948v0-1 950v0-1 952v0-1 954v0-1 956v0-1 958v0-1 960v0-1 962v0-1 964v0-1 966v0-1 968v0-1 970v0-1 972v0-1 974v0-1 976v0-1 978v0-1 980v0-1 982v0-1 984v0-1 986v0-1 988v0-1 1050v0-1 1051v0-1 1052v0-1 1053v0 1053v3 1054v0 1054v3 1055v0-1 1056v0-1 1057v0-1 1058v0 1058v3 1059v0 1059v3 1060v0-1 1061v0-1 1062v0 1062v3 1063v0 1063v3 1064v0 1064v3 1065v0-1 1066v0-1 1067v0 1067v3 1068v0 1068v3 1069v0 1069v3 1070v0-1 1071v0-1 1072v2-3 1073v0 1073v3 1074v0 1074v3 1075v0-1 1076v0-1 1077v0-1 1078v0 1078v3 1079v0 1079v3 " · `lalign_axis10` = "uaxis" · `lalign_group11` = "840v0-1 842v0-1 844v0-1 846v0-1 848v0-1 850v0-1 852v0-1 854v0-1 856v0-1 858v0-1 860v0-1 862v0-1 864v0-1 866v0-1 868v0-1 870v0-1 872v0-1 874v0-1 876v0-1 878v0-1 880v0-1 882v0-1 884v0-1 886v0-1 888v0-1 890v0-1 892v0-1 894v0-1 896v0-1 898v0-1 1050v2-3 1051v2-3 1052v2-3 1053v1-2 1054v1-2 1055v2-3 1056v2-3 1057v2-3 1058v1-2 1059v1-2 1060v2-3 1061v2-3 1062v1-2 1063v1-2 1064v1-2 1065v2-3 1066v2-3 1067v1-2 1068v1-2 1069v1-2 1070v2-3 1071v2-3 1072v0-1 1073v1-2 1074v1-2 1075v2-3 1076v2-3 1077v2-3 1078v1-2 1079v1-2 " · `lalign_axis11` = "uaxis" · `lalign_group12` = "820v0 820v3 821v0 821v3 822v1-2 823v1-2 858v0 858v3 859v0 859v3 860v1-2 861v1-2 948v0 948v3 949v0 949v3 950v1-2 951v1-2 1030v0 1030v3 1031v0 1031v3 1032v1-2 1033v1-2 1070v1-2 1071v0 1071v3 " · `lalign_axis12` = "vaxis"

#### `/FireHydrant_002/subnet2/group4` — `groupcreate`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p81-78-159-42-41-152-143-145-38-37-136-127-129-34-33-120-90-92-25-24-23-81 p30-26 p29-30 p26-27 p28-29 p27-28-106-104-107-4-132-128-127-130-9 p69-45-165-250 p126-250 p9-126 p69-226-263 p14-186 p263-186 p14-179-177-19 p43-44-45-46-47-43 p49-50-178-177-182-53-54-190-189-194-57-58-202-201-206-61-62-214-213-218-48-49" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_002/subnet2/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_002/subnet2/group3` — `groupcreate`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p117-118-119-120-121-92-93-94-95-96-97-98-99-100-101-102-103-104-105-106-107-108-109-110-111-112-113-114-115-116-117 p157-158-159-160-161-162-163-164-165-166-167-168-169-170-171-172-173-174-175-176-177-178-179-180-181-152-153-154-155-156-157 p180-7-125-90-1-95" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_002/subnet2/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = group3 · `alignments` = 0 · `layoutseamgroup` = group3 · `lalignments` = 0

#### `/FireHydrant_002/subnet2/circle8` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 5 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet2/transform18` — `xform`
- inputs: 0 ← `circle8`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.490580715239048 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform19` — `xform`
- inputs: 0 ← `circle8`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.4351342096924782 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/merge5` — `merge`
- inputs: 0 ← `transform18`; 1 ← `transform19`

#### `/FireHydrant_002/subnet2/skin5` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet2/convert4` — `convert`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet2/polyfill4` — `polyfill`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=158)]: `group` = "p4-0-1-2-3-4 p7-6-5-9-8-7" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet2/fuse4` — `fuse::2.0`
- inputs: 0 ← `polyfill4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_002/subnet2/polybevel8` — `polybevel::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "off"

#### `/FireHydrant_002/subnet2/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polybevel8`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_002/subnet2/circle9` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet2/transform21` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.4351342096924782 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.12

#### `/FireHydrant_002/subnet2/transform20` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.4351342096924782 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform22` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.4152998998761177 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.17

#### `/FireHydrant_002/subnet2/transform23` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.4152998998761177 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.153

#### `/FireHydrant_002/subnet2/transform24` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.40841779857873917 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.153

#### `/FireHydrant_002/subnet2/transform25` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.40841779857873917 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.153

#### `/FireHydrant_002/subnet2/transform26` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.40841779857873917 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.178

#### `/FireHydrant_002/subnet2/transform27` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.3980407193303108 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.178

#### `/FireHydrant_002/subnet2/transform28` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.3980407193303108 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.298

#### `/FireHydrant_002/subnet2/transform29` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.3344593122601509 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.298

#### `/FireHydrant_002/subnet2/transform30` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.3344593122601509 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.334

#### `/FireHydrant_002/subnet2/transform32` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.3184759095311165 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.334

#### `/FireHydrant_002/subnet2/merge6` — `merge`
- inputs: 0 ← `transform21`; 1 ← `transform20`; 2 ← `transform22`; 3 ← `transform23`; 4 ← `transform24`; 5 ← `transform25`; 6 ← `transform26`; 7 ← `transform27`; 8 ← `transform28`; 9 ← `transform29`; 10 ← `transform30`; 11 ← `transform32`

#### `/FireHydrant_002/subnet2/skin6` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet2/convert5` — `convert`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 5 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet2/polybevel9` — `polybevel::2.0`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=259)]: `group` = "p391-392-393-394-395-360-361-362-363-364-365-366-367-368-369-370-371-372-373-374-375-376-377-378-379-380-381-382-383-384-385-386-387-388-389-390-391 p320-321-322-323-288-289-290-291-292-293-294-295-296-297-298-299-300-301-302-303-304-305-306-307-308-309-310-311-312-313-314-315-316-317-318-319-320" · `grouptype` = "edges" · `offset` = 0.006 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet2/polybevel10` — `polybevel::2.0`
- inputs: 0 ← `polybevel9`
- parms [defaults: consensus(n=259)]: `group` = "p248-249-250-251-216-217-218-219-220-221-222-223-224-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245-246-247-248 p104-105-106-107-72-73-74-75-76-77-78-79-80-81-82-83-84-85-86-87-88-89-90-91-92-93-94-95-96-97-98-99-100-101-102-103-104 p68-69-70-71-36-37-38-39-40-41-42-43-44-45-46-47-48-49-50-51-52-53-54-55-56-57-58-59-60-61-62-63-64-65-66-67-68" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet2/polybevel11` — `polybevel::2.0`
- inputs: 0 ← `polybevel10`
- parms [defaults: consensus(n=259)]: `group` = p249-250-251-216-217-218-219-220-221-222-223-224-225-226-227-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245-246-247-248-249 · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet2/group5` — `groupcreate`
- inputs: 0 ← `polybevel11`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p291-332-476-255-533-389-1050-219-1111-403-547-183-606-462-147-619-835-894-678-111-75-39-691-907-966-750-763-979-1038-822-3 p219-218-217-216-251-250-249-248-247-246-245-244-243-242-241-240-239-238-237-236-235-234-233-232-231-230-229-228-227-226-225-224-223-222-221-220-219 p821-822-823-824-825-826-827-792-793-794-795-796-797-798-799-800-801-802-803-804-805-806-807-808-809-810-811-812-813-814-815-816-817-818-819-820-821" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_002/subnet2/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `group5`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = group5 · `alignments` = 0 · `straightenings` = 1 · `layoutseamgroup` = group5 · `lalignments` = 0 · `bboxsize` = 0.9995833410066552 1

#### `/FireHydrant_002/subnet2/circle10` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet2/transform33` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.3184759095311165 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.334

#### `/FireHydrant_002/subnet2/transform34` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.3184759095311165 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.409

#### `/FireHydrant_002/subnet2/transform35` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.27325979620218277 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.409

#### `/FireHydrant_002/subnet2/merge8` — `merge`
- inputs: 0 ← `transform33`; 1 ← `transform34`; 2 ← `transform35`

#### `/FireHydrant_002/subnet2/skin7` — `skin`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet2/convert6` — `convert`
- inputs: 0 ← `skin7`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet2/polyfill5` — `polyfill`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=158)]: `group` = p13-12-17-16-15-14-13 · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet2/fuse5` — `fuse::2.0`
- inputs: 0 ← `polyfill5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_002/subnet2/polybevel12` — `polybevel::2.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=259)]: `group` = "p7-6-11-10-9-8-7 p17-12-13" · `grouptype` = "edges" · `offset` = 0.006 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet2/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `polybevel12`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_002/subnet2/merge7` — `merge`
- inputs: 0 ← `uvunwrap2`; 1 ← `uvflatten3`; 2 ← `uvunwrap3`

#### `/FireHydrant_002/subnet2/reverse1` — `reverse`
- inputs: 0 ← `merge7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_002/subnet2/merge4` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvflatten2`; 2 ← `uvflatten1`; 3 ← `reverse1`

#### `/FireHydrant_002/subnet2/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/FireHydrant_002/subnet2/color1` — `color`
- inputs: 0 ← `uvlayout1`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_002/subnet2/normal1` — `normal`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/FireHydrant_002/subnet2/groupdelete1` — `groupdelete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FireHydrant_002/subnet2/transform31` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.008206767961382866 1.3243638277053833 -0.3344593122601509 · `r` = 0 0 61.66999831683788 · `s` = 0.35764440229882516 0.35764440229882516 0.3576444022988251 · `scale` = 0.334

#### `/FireHydrant_002/subnet2/output0` — `output` [display, render]
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/FireHydrant_002/subnet4` (117 nodes, context Sop)


#### `/FireHydrant_002/subnet4/circle6` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 5 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet4/transform16` — `xform`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=3618)]: `t` = 0.8057251572608948 0.916585385799408 -0.003795858472585678 · `r` = 30.61273973876079 0 0 · `s` = 1 1 1 · `scale` = 0.06

#### `/FireHydrant_002/subnet4/transform18` — `xform`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=3618)]: `t` = 0.7379382252693176 0.916585385799408 -0.003795858472585678 · `r` = 30.61273973876079 0 0 · `s` = 1.1106247220573022 1.1106247220573022 1.1106247220573022 · `scale` = 0.06

#### `/FireHydrant_002/subnet4/transform19` — `xform`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=3618)]: `t` = 0.7305328845977783 0.916585385799408 -0.003795858472585678 · `r` = 30.61273973876079 0 0 · `s` = 1.3393860773783735 1.3393860773783732 1.3393860773783732 · `scale` = 0.06

#### `/FireHydrant_002/subnet4/transform20` — `xform`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=3618)]: `t` = 0.7166718244552612 0.916585385799408 -0.003795858472585678 · `r` = 30.61273973876079 0 0 · `s` = 1.3393860773783735 1.3393860773783732 1.3393860773783732 · `scale` = 0.06

#### `/FireHydrant_002/subnet4/merge4` — `merge`
- inputs: 0 ← `transform16`; 1 ← `transform18`; 2 ← `transform19`; 3 ← `transform20`

#### `/FireHydrant_002/subnet4/skin1` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet4/circle8` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet4/transform22` — `xform`
- inputs: 0 ← `circle8`
- parms [defaults: consensus(n=3618)]: `t` = 0.8184983730316162 0.9178168177604675 -0.0027978867292404175 · `r` = -61.95169400259029 0 0 · `s` = 0.9523292648360654 0.9523292648360654 0.9523292648360654 · `scale` = 0.02

#### `/FireHydrant_002/subnet4/transform23` — `xform`
- inputs: 0 ← `circle8`
- parms [defaults: consensus(n=3618)]: `t` = 0.8052690029144287 0.9178168177604675 -0.0027978867292404175 · `r` = -61.95169400259029 0 0 · `s` = 0.9523292648360654 0.9523292648360654 0.9523292648360654 · `scale` = 0.02

#### `/FireHydrant_002/subnet4/merge5` — `merge`
- inputs: 0 ← `transform22`; 1 ← `transform23`

#### `/FireHydrant_002/subnet4/convert1` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet4/polyfill1` — `polyfill`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=158)]: `group` = "p1-2-3-4-0-1 p17-16-15-19-18-17" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet4/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=259)]: `group` = "p1-0-4-3-2-1 p15-16-17-18-19-15 p1-6 p5-0 p2-7 p3-8 p4-9 p6-7-8-9-5-6 p11-12-13-14-10-11 p12-17 p13-18 p14-19 p11-16 p15-10" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "off"

#### `/FireHydrant_002/subnet4/subnet3` — `subnet`
- inputs: 0 ← `merge5`

#### `/FireHydrant_002/subnet4/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_002/subnet4/merge6` — `merge`
- inputs: 0 ← `subnet3`; 1 ← `uvunwrap1`

#### `/FireHydrant_002/subnet4/normal1` — `normal`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/FireHydrant_002/subnet4/circle9` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet4/circle10` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet4/transform25` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = 0.6549362540245056 0.916585385799408 -0.0060300640761852264 · `r` = 39.19886418451055 0 0 · `s` = 1.8241608702714438 1.8241608702714438 1.8241608702714438 · `scale` = 0.06

#### `/FireHydrant_002/subnet4/transform26` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = 0.6308519840240479 0.916585385799408 -0.0060300640761852264 · `r` = 39.19886418451055 0 0 · `s` = 1.8241608702714438 1.8241608702714438 1.8241608702714438 · `scale` = 0.06

#### `/FireHydrant_002/subnet4/merge7` — `merge`
- inputs: 0 ← `transform25`; 1 ← `transform26`

#### `/FireHydrant_002/subnet4/skin2` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet4/transform27` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.6308519840240479 0.916585385799408 -0.0060300640761852264 · `r` = -142.17676579887578 0 0 · `s` = -0.7134169852113236 -1.849416433729281 -1.8290586932217683 · `shear` = 0 0 -0.04829505253900444 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/transform28` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.33599039912223816 0.916585385799408 -0.0060300640761852264 · `r` = -140.80113581548946 0 0 · `s` = -0.8526116945786203 -2.1445561620842843 -2.1445561620842843 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/transform29` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.33599039912223816 0.916585385799408 -0.0060300640761852264 · `r` = -140.80113581548946 0 0 · `s` = -2.2081115956499535 -5.554016533910105 -5.554016533910105 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/transform30` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.2845325469970703 0.916585385799408 -0.0060300640761852264 · `r` = -140.80113581548946 0 0 · `s` = -2.2081115956499535 -5.554016533910105 -5.554016533910105 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/transform31` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.2024262547492981 0.916585385799408 -0.0060300640761852264 · `r` = -140.80113581548946 0 0 · `s` = -2.2081115956499535 -5.554016533910105 -5.554016533910105 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/transform32` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.18307071924209595 0.916585385799408 -0.0060300640761852264 · `r` = -140.80113581548946 0 0 · `s` = -1.9482830714581199 -4.900475084493048 -4.900475084493048 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/transform33` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -0.000597730278968811 0.916585385799408 -0.0060300640761852264 · `r` = -140.80113581548946 0 0 · `s` = -1.8946176732468196 -4.765491740257949 -4.765491740257949 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/merge8` — `merge`
- inputs: 0 ← `transform27`; 1 ← `transform28`; 2 ← `transform29`; 3 ← `transform30`; 4 ← `transform31`; 5 ← `transform32`; 6 ← `transform33`

#### `/FireHydrant_002/subnet4/skin3` — `skin`
- inputs: 0 ← `merge8`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet4/convert2` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 6 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet4/polyfill2` — `polyfill`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=158)]: `group` = p10-11-12-13-14-15-16-17-18-19-20-21-22-23-24-25-26-27-28-29-30-31-32-33-34-35-36-37-38-39-40-41-0-1-2-3-4-5-6-7-8-9-10 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet4/polyfill3` — `polyfill`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=158)]: `group` = p1-0-41-40-39-38-37-36-35-34-33-32-31-30-29-28-27-26-25-24-23-22-21-20-19-18-17-16-15-14-13-12-11-10-9-8-7-6-5-4-3-2-1 · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet4/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=2149)]: `group` = 252 · `dist` = 0 · `inset` = 0.04 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FireHydrant_002/subnet4/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_002/subnet4/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = p16-15-14-13-12-11-10-9-8-7-6-5-4-3-2-1-0-41-40-39-38-37-36-35-34-33-32-31-30-29-28-27-26-25-24-23-22-21-20-19-18-17-16 · `grouptype` = "edges" · `offset` = 0.006 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet4/fuse2` — `fuse::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_002/subnet4/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=259)]: `group` = p97-98-99-100-101-102-103-104-105-106-107-108-109-110-111-112-113-114-115-116-117-118-119-120-121-122-123-124-125-84-85-86-87-88-89-90-91-92-93-94-95-96-97 · `grouptype` = "edges" · `offset` = 0.005 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet4/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=259)]: `group` = p54-55-56-57-58-59-60-61-62-63-64-65-66-67-68-69-70-71-72-73-74-75-76-77-78-79-80-81-82-83-42-43-44-45-46-47-48-49-50-51-52-53-54 · `grouptype` = "edges" · `offset` = 0.007 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet4/normal2` — `normal`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/FireHydrant_002/subnet4/convert3` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet4/polyfill4` — `polyfill`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=158)]: `group` = "p11-10-9-8-7-6-11 p5-0-1-2-3-4-5" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet4/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `polyfill4`
- parms [defaults: consensus(n=259)]: `group` = "p7-1 p8-2 p9-3 p10-4 p0-6 p11-5" · `grouptype` = "edges" · `offset` = 0.006 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet4/polybevel6` — `polybevel::2.0`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=259)]: `group` = "p15-39 p40-16 p39-7 p1-40 p17-41 p38-14 p41-1 p7-38 p19-43 p44-20 p43-8 p2-44 p21-45 p42-18 p45-2 p8-42 p23-47 p48-24 p47-3 p9-48 p25-49 p46-22 p49-9 p3-46 p27-51 p52-28 p51-10 p4-52 p29-53 p50-26 p53-4 p10-50 p31-55 p56-32 p55-6 p0-56 p33-57 p54-30 p57-0 p6-54 p35-59 p60-36 p59-11 p5-60 p37-61 p58-34 p61-5 p11-58 p21-16 p17-32 p33-36 p37-28 p29-22 p23-20 p18-15 p14-31 p30-35 p34-27 p26-25 p24-19" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet4/blast1` — `blast`
- inputs: 0 ← `polybevel6`
- parms [defaults: consensus(n=1024)]: `group` = 90-95 · `negate` = "off"

#### `/FireHydrant_002/subnet4/fuse3` — `fuse::2.0`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_002/subnet4/polyfill5` — `polyfill`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=158)]: `group` = "p17-16-15-14-13-12-11-10-9-8-7-6-5-4-3-2-1-0-29-28-27-26-25-24-23-22-21-20-19-18-17 p95-94-93-92-91-90-119-118-117-116-115-114-113-112-111-110-109-108-107-106-105-104-103-102-101-100-99-98-97-96-95" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet4/divide1` — `divide`
- inputs: 0 ← `polyfill5`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `planar` = "off" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/FireHydrant_002/subnet4/normal3` — `normal`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/FireHydrant_002/subnet4/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_002/subnet4/group1` — `groupcreate`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p331-388-6-369-595-679-48-750-666-470-554-90-539-455-132-174-216-258 p666-667-668-669-670-671-630-631-632-633-634-635-636-637-638-639-640-641-642-643-644-645-646-647-648-649-650-651-652-653-654-655-656-657-658-659-660-661-662-663-664-665-666 p368-369-370-371-372-373-374-375-376-377-336-337-338-339-340-341-342-343-344-345-346-347-348-349-350-351-352-353-354-355-356-357-358-359-360-361-362-363-364-365-366-367-368" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_002/subnet4/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = group1 · `alignments` = 15 · `layoutseamgroup` = group1 · `lalignments` = 15 · `align_group0` = "42v2-3 43v2-3 44v2-3 45v2-3 46v2-3 47v2-3 48v2-3 49v2-3 50v2-3 51v2-3 52v2-3 53v2-3 54v2-3 55v2-3 56v2-3 57v2-3 58v2-3 59v2-3 60v2-3 61v2-3 62v2-3 63v2-3 64v2-3 65v2-3 66v2-3 67v2-3 68v2-3 69v2-3 70v2-3 71v2-3 72v2-3 73v2-3 74v2-3 75v2-3 76v2-3 77v2-3 78v2-3 79v2-3 80v2-3 81v2-3 82v2-3 83v2-3 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0-1 92v0-1 93v0-1 94v0-1 95v0-1 96v0-1 97v0-1 98v0-1 99v0-1 100v0-1 101v0-1 102v0-1 103v0-1 104v0-1 105v0-1 106v0-1 107v0-1 108v0-1 109v0-1 110v0-1 111v0-1 112v0-1 113v0-1 114v0-1 115v0-1 116v0-1 117v0-1 118v0-1 119v0-1 120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 " · `align_axis0` = "uaxis" · `align_group1` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 24v0-1 25v0-1 26v0-1 27v0-1 28v0-1 29v0-1 30v0-1 31v0-1 32v0-1 33v0-1 34v0-1 35v0-1 36v0-1 37v0-1 38v0-1 39v0-1 40v0-1 41v0-1 420v2-3 421v2-3 422v1-2 423v2-3 424v1-2 425v1-2 426v1-2 427v2-3 428v2-3 429v1-2 430v1-2 431v2-3 432v1-2 433v2-3 434v1-2 435v1-2 436v1-2 437v2-3 438v1-2 439v2-3 440v1-2 441v2-3 442v1-2 443v2-3 444v1-2 445v1-2 446v1-2 447v2-3 448v1-2 449v2-3 450v1-2 451v2-3 452v1-2 453v2-3 454v1-2 455v1-2 456v2-3 457v1-2 458v1-2 459v1-2 460v2-3 461v1-2 " · `align_axis1` = "uaxis" · `align_group2` = "630v0-1 631v0-1 632v0-1 633v0-1 634v0-1 635v0-1 636v0 636v3 637v0 637v3 638v0 638v3 639v0 639v3 640v0 640v3 641v0 641v3 642v0 642v3 643v0 643v3 644v0 644v3 645v0 645v3 646v0-1 647v0-1 648v0-1 649v0-1 650v0-1 651v0-1 652v0-1 653v0-1 654v0-1 655v0-1 656v0-1 657v0 657v3 658v0 658v3 659v0 659v3 660v0 660v3 661v0 661v3 662v0 662v3 663v0 663v3 664v0 664v3 665v0 665v3 666v0 666v3 667v0-1 668v0-1 669v0-1 670v0-1 671v0-1 " · `align_axis2` = "uaxis" · `align_group3` = "5v1-2 47v1-2 89v1-2 320v0 320v3 321v0 321v3 352v1-2 353v1-2 425v0-1 677v0-1 " · `align_axis3` = "vaxis" · `align_group4` = "84v2-3 85v2-3 86v2-3 87v2-3 88v2-3 89v2-3 90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v2-3 96v2-3 97v2-3 98v2-3 99v2-3 100v2-3 101v2-3 102v2-3 103v2-3 104v2-3 105v2-3 106v2-3 107v2-3 108v2-3 109v2-3 110v2-3 111v2-3 112v2-3 113v2-3 114v2-3 115v2-3 116v2-3 117v2-3 118v2-3 119v2-3 120v2-3 121v2-3 122v2-3 123v2-3 124v2-3 125v2-3 " · `align_axis4` = "uaxis" · `align_group5` = "12v1-2 13v0 13v3 54v1-2 55v0 55v3 96v1-2 97v0 97v3 252v1-2 253v1-2 334v0 334v3 335v0 335v3 336v0 336v3 337v0 337v3 338v1-2 339v1-2 432v0-1 433v0 433v3 684v0-1 685v2-3 " · `align_axis5` = "vaxis" · `align_group6` = "7v1-2 8v0 8v3 49v1-2 50v0 50v3 91v1-2 92v0 92v3 324v0 324v3 325v0 325v3 326v1-2 327v1-2 346v0 346v3 347v0 347v3 348v1-2 349v1-2 427v1-2 428v0 428v3 679v1-2 680v0 680v3 " · `align_axis6` = "vaxis" · `align_group7` = "6v1-2 7v0 7v3 48v1-2 49v0 49v3 90v1-2 91v0 91v3 322v0 322v3 323v0 323v3 324v1-2 325v1-2 348v0 348v3 349v0 349v3 350v1-2 351v1-2 426v0-1 427v0 427v3 678v0-1 679v0 679v3 " · `align_axis7` = "vaxis" · `align_group8` = "6v0 6v3 48v0 48v3 90v0 90v3 322v1-2 323v1-2 350v0 350v3 351v0 351v3 426v2-3 678v2-3 " · `align_axis8` = "vaxis" · `align_group9` = "672v0-1 673v0-1 674v0-1 675v0 675v3 676v0 676v3 677v0 677v3 678v0 678v3 679v0-1 680v0-1 681v0-1 682v0-1 683v0 683v3 684v0 684v3 685v0 685v3 686v0-1 687v0-1 688v0-1 689v0 689v3 690v0 690v3 691v0 691v3 692v0 692v3 693v0-1 694v0-1 695v0-1 696v0 696v3 697v0 697v3 698v0 698v3 699v0 699v3 700v0-1 701v0-1 702v0-1 703v0-1 704v0 704v3 705v0 705v3 706v0 706v3 707v0-1 708v0-1 709v0-1 710v0 710v3 711v0 711v3 712v0 712v3 713v0 713v3 " · `align_axis9` = "uaxis" · `align_group10` = "466v0 466v3 467v0 467v3 468v1-2 469v1-2 624v0 624v3 625v0 625v3 626v1-2 627v1-2 639v0-1 640v2-3 " · `align_axis10` = "vaxis" · `align_group11` = "486v0 486v3 487v0 487v3 488v1-2 489v1-2 604v0 604v3 605v0 605v3 606v1-2 607v1-2 630v0 630v3 671v1-2 " · `align_axis11` = "vaxis" · `align_group12` = "476v1-2 477v1-2 616v0 616v3 617v0 617v3 635v1-2 " · `align_axis12` = "vaxis" · `align_group13` = "474v0 474v3 475v0 475v3 618v1-2 619v1-2 636v2-3 " · `align_axis13` = "vaxis" · `align_group14` = "336v0-1 338v0-1 340v0-1 342v0-1 344v0-1 346v0-1 348v0-1 350v0-1 352v0-1 354v0-1 356v0-1 358v0-1 360v0-1 362v0-1 364v0-1 366v0-1 368v0-1 370v0-1 372v0-1 374v0-1 376v0-1 378v0-1 380v0-1 382v0-1 384v0-1 386v0-1 388v0-1 390v0-1 392v0-1 394v0-1 396v0-1 398v0-1 400v0-1 402v0-1 404v0-1 406v0-1 408v0-1 410v0-1 412v0-1 414v0-1 416v0-1 418v0-1 672v2-3 673v2-3 674v2-3 675v1-2 676v1-2 677v1-2 678v1-2 679v2-3 680v2-3 681v2-3 682v2-3 683v1-2 684v1-2 685v1-2 686v2-3 687v2-3 688v2-3 689v1-2 690v1-2 691v1-2 692v1-2 693v2-3 694v2-3 695v2-3 696v1-2 697v1-2 698v1-2 699v1-2 700v2-3 701v2-3 702v2-3 703v2-3 704v1-2 705v1-2 706v1-2 707v2-3 708v2-3 709v2-3 710v1-2 711v1-2 712v1-2 713v1-2 " · `align_axis14` = "uaxis" · `lalign_group0` = "42v2-3 43v2-3 44v2-3 45v2-3 46v2-3 47v2-3 48v2-3 49v2-3 50v2-3 51v2-3 52v2-3 53v2-3 54v2-3 55v2-3 56v2-3 57v2-3 58v2-3 59v2-3 60v2-3 61v2-3 62v2-3 63v2-3 64v2-3 65v2-3 66v2-3 67v2-3 68v2-3 69v2-3 70v2-3 71v2-3 72v2-3 73v2-3 74v2-3 75v2-3 76v2-3 77v2-3 78v2-3 79v2-3 80v2-3 81v2-3 82v2-3 83v2-3 84v0-1 85v0-1 86v0-1 87v0-1 88v0-1 89v0-1 90v0-1 91v0-1 92v0-1 93v0-1 94v0-1 95v0-1 96v0-1 97v0-1 98v0-1 99v0-1 100v0-1 101v0-1 102v0-1 103v0-1 104v0-1 105v0-1 106v0-1 107v0-1 108v0-1 109v0-1 110v0-1 111v0-1 112v0-1 113v0-1 114v0-1 115v0-1 116v0-1 117v0-1 118v0-1 119v0-1 120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 " · `lalign_axis0` = "uaxis" · `lalign_group1` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 24v0-1 25v0-1 26v0-1 27v0-1 28v0-1 29v0-1 30v0-1 31v0-1 32v0-1 33v0-1 34v0-1 35v0-1 36v0-1 37v0-1 38v0-1 39v0-1 40v0-1 41v0-1 420v2-3 421v2-3 422v1-2 423v2-3 424v1-2 425v1-2 426v1-2 427v2-3 428v2-3 429v1-2 430v1-2 431v2-3 432v1-2 433v2-3 434v1-2 435v1-2 436v1-2 437v2-3 438v1-2 439v2-3 440v1-2 441v2-3 442v1-2 443v2-3 444v1-2 445v1-2 446v1-2 447v2-3 448v1-2 449v2-3 450v1-2 451v2-3 452v1-2 453v2-3 454v1-2 455v1-2 456v2-3 457v1-2 458v1-2 459v1-2 460v2-3 461v1-2 " · `lalign_axis1` = "uaxis" · `lalign_group2` = "630v0-1 631v0-1 632v0-1 633v0-1 634v0-1 635v0-1 636v0 636v3 637v0 637v3 638v0 638v3 639v0 639v3 640v0 640v3 641v0 641v3 642v0 642v3 643v0 643v3 644v0 644v3 645v0 645v3 646v0-1 647v0-1 648v0-1 649v0-1 650v0-1 651v0-1 652v0-1 653v0-1 654v0-1 655v0-1 656v0-1 657v0 657v3 658v0 658v3 659v0 659v3 660v0 660v3 661v0 661v3 662v0 662v3 663v0 663v3 664v0 664v3 665v0 665v3 666v0 666v3 667v0-1 668v0-1 669v0-1 670v0-1 671v0-1 " · `lalign_axis2` = "uaxis" · `lalign_group3` = "5v1-2 47v1-2 89v1-2 320v0 320v3 321v0 321v3 352v1-2 353v1-2 425v0-1 677v0-1 " · `lalign_axis3` = "vaxis" · `lalign_group4` = "84v2-3 85v2-3 86v2-3 87v2-3 88v2-3 89v2-3 90v2-3 91v2-3 92v2-3 93v2-3 94v2-3 95v2-3 96v2-3 97v2-3 98v2-3 99v2-3 100v2-3 101v2-3 102v2-3 103v2-3 104v2-3 105v2-3 106v2-3 107v2-3 108v2-3 109v2-3 110v2-3 111v2-3 112v2-3 113v2-3 114v2-3 115v2-3 116v2-3 117v2-3 118v2-3 119v2-3 120v2-3 121v2-3 122v2-3 123v2-3 124v2-3 125v2-3 " · `lalign_axis4` = "uaxis" · `lalign_group5` = "12v1-2 13v0 13v3 54v1-2 55v0 55v3 96v1-2 97v0 97v3 252v1-2 253v1-2 334v0 334v3 335v0 335v3 336v0 336v3 337v0 337v3 338v1-2 339v1-2 432v0-1 433v0 433v3 684v0-1 685v2-3 " · `lalign_axis5` = "vaxis" · `lalign_group6` = "7v1-2 8v0 8v3 49v1-2 50v0 50v3 91v1-2 92v0 92v3 324v0 324v3 325v0 325v3 326v1-2 327v1-2 346v0 346v3 347v0 347v3 348v1-2 349v1-2 427v1-2 428v0 428v3 679v1-2 680v0 680v3 " · `lalign_axis6` = "vaxis" · `lalign_group7` = "6v1-2 7v0 7v3 48v1-2 49v0 49v3 90v1-2 91v0 91v3 322v0 322v3 323v0 323v3 324v1-2 325v1-2 348v0 348v3 349v0 349v3 350v1-2 351v1-2 426v0-1 427v0 427v3 678v0-1 679v0 679v3 " · `lalign_axis7` = "vaxis" · `lalign_group8` = "6v0 6v3 48v0 48v3 90v0 90v3 322v1-2 323v1-2 350v0 350v3 351v0 351v3 426v2-3 678v2-3 " · `lalign_axis8` = "vaxis" · `lalign_group9` = "672v0-1 673v0-1 674v0-1 675v0 675v3 676v0 676v3 677v0 677v3 678v0 678v3 679v0-1 680v0-1 681v0-1 682v0-1 683v0 683v3 684v0 684v3 685v0 685v3 686v0-1 687v0-1 688v0-1 689v0 689v3 690v0 690v3 691v0 691v3 692v0 692v3 693v0-1 694v0-1 695v0-1 696v0 696v3 697v0 697v3 698v0 698v3 699v0 699v3 700v0-1 701v0-1 702v0-1 703v0-1 704v0 704v3 705v0 705v3 706v0 706v3 707v0-1 708v0-1 709v0-1 710v0 710v3 711v0 711v3 712v0 712v3 713v0 713v3 " · `lalign_axis9` = "uaxis" · `lalign_group10` = "466v0 466v3 467v0 467v3 468v1-2 469v1-2 624v0 624v3 625v0 625v3 626v1-2 627v1-2 639v0-1 640v2-3 " · `lalign_axis10` = "vaxis" · `lalign_group11` = "486v0 486v3 487v0 487v3 488v1-2 489v1-2 604v0 604v3 605v0 605v3 606v1-2 607v1-2 630v0 630v3 671v1-2 " · `lalign_axis11` = "vaxis" · `lalign_group12` = "476v1-2 477v1-2 616v0 616v3 617v0 617v3 635v1-2 " · `lalign_axis12` = "vaxis" · `lalign_group13` = "474v0 474v3 475v0 475v3 618v1-2 619v1-2 636v2-3 " · `lalign_axis13` = "vaxis" · `lalign_group14` = "336v0-1 338v0-1 340v0-1 342v0-1 344v0-1 346v0-1 348v0-1 350v0-1 352v0-1 354v0-1 356v0-1 358v0-1 360v0-1 362v0-1 364v0-1 366v0-1 368v0-1 370v0-1 372v0-1 374v0-1 376v0-1 378v0-1 380v0-1 382v0-1 384v0-1 386v0-1 388v0-1 390v0-1 392v0-1 394v0-1 396v0-1 398v0-1 400v0-1 402v0-1 404v0-1 406v0-1 408v0-1 410v0-1 412v0-1 414v0-1 416v0-1 418v0-1 672v2-3 673v2-3 674v2-3 675v1-2 676v1-2 677v1-2 678v1-2 679v2-3 680v2-3 681v2-3 682v2-3 683v1-2 684v1-2 685v1-2 686v2-3 687v2-3 688v2-3 689v1-2 690v1-2 691v1-2 692v1-2 693v2-3 694v2-3 695v2-3 696v1-2 697v1-2 698v1-2 699v1-2 700v2-3 701v2-3 702v2-3 703v2-3 704v1-2 705v1-2 706v1-2 707v2-3 708v2-3 709v2-3 710v1-2 711v1-2 712v1-2 713v1-2 " · `lalign_axis14` = "uaxis"

#### `/FireHydrant_002/subnet4/circle11` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet4/transform34` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = 0.6492230668663979 0.916585385799408 -0.002786746248602867 · `r` = -140.80113581548946 0 0 · `s` = -1.4857183953330033 -3.7369960325648375 -3.7369960325648375 · `scale` = 0.01

#### `/FireHydrant_002/subnet4/transform35` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = 0.7178572192788124 0.916585385799408 -0.002786746248602867 · `r` = -140.80113581548946 0 0 · `s` = -1.4857183953330033 -3.7369960325648375 -3.7369960325648375 · `scale` = 0.01

#### `/FireHydrant_002/subnet4/merge10` — `merge`
- inputs: 0 ← `transform34`; 1 ← `transform35`

#### `/FireHydrant_002/subnet4/skin4` — `skin`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet4/convert4` — `convert`
- inputs: 0 ← `skin4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet4/group2` — `groupcreate`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = p30-12 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_002/subnet4/reverse1` — `reverse`
- inputs: 0 ← `group2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_002/subnet4/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = group2 · `alignments` = 0 · `layoutseamgroup` = group2 · `lalignments` = 0

#### `/FireHydrant_002/subnet4/circle12` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet4/transform36` — `xform`
- inputs: 0 ← `circle12`
- parms [defaults: consensus(n=3618)]: `t` = -0.000597730278968811 0.916585385799408 -0.0060300640761852264 · `r` = -140.80113581548946 0 0 · `s` = -1.8946176732468196 -4.765491740257949 -4.765491740257949 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/transform37` — `xform`
- inputs: 0 ← `circle12`
- parms [defaults: consensus(n=3618)]: `t` = -0.2833535000681877 0.916585385799408 -0.0060300640761852264 · `r` = -140.80113581548946 0 0 · `s` = -1.8946176732468196 -4.765491740257949 -4.765491740257949 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/merge1` — `merge`
- inputs: 0 ← `transform36`; 1 ← `transform37`

#### `/FireHydrant_002/subnet4/skin5` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet4/convert5` — `convert`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 6 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet4/polyfill6` — `polyfill`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=158)]: `group` = p68-67-66-65-64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-47-46-45-44-43-42-83-82-81-80-79-78-77-76-75-74-73-72-71-70-69-68 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet4/fuse4` — `fuse::2.0`
- inputs: 0 ← `polyfill6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_002/subnet4/polybevel9` — `polybevel::2.0`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=259)]: `group` = p79-80-81-82-83-42-43-44-45-46-47-48-49-50-51-52-53-54-55-56-57-58-59-60-61-62-63-64-65-66-67-68-69-70-71-72-73-74-75-76-77-78-79 · `grouptype` = "edges" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet4/group4` — `groupcreate`
- inputs: 0 ← `polybevel9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p95-179-48-242-158-6 p94-95-96-97-98-99-100-101-102-103-104-105-106-107-108-109-110-111-112-113-114-115-116-117-118-119-120-121-122-123-124-125-84-85-86-87-88-89-90-91-92-93-94" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_002/subnet4/uvflatten4` — `uvflatten::3.0`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = group4 · `alignments` = 0 · `layoutseamgroup` = group4 · `lalignments` = 0

#### `/FireHydrant_002/subnet4/circle13` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet4/transform38` — `xform`
- inputs: 0 ← `circle13`
- parms [defaults: consensus(n=3618)]: `t` = -0.2984316721558571 0.9274346232414246 0.0017193917883560061 · `r` = -161.4925786675613 0 0 · `s` = -1.6388196810982485 -4.122088539205193 -4.122088539205193 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/transform39` — `xform`
- inputs: 0 ← `circle13`
- parms [defaults: consensus(n=3618)]: `t` = -0.33808090537786484 0.9274346232414246 0.0017193917883560061 · `r` = -161.4925786675613 0 0 · `s` = -1.6388196810982485 -4.122088539205193 -4.122088539205193 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/transform40` — `xform`
- inputs: 0 ← `circle13`
- parms [defaults: consensus(n=3618)]: `t` = -0.3483273610472679 0.9274346232414246 0.0017193917883560061 · `r` = -161.4925786675613 0 0 · `s` = -1.0613383881551344 -2.6695621598843493 -2.6695621598843493 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/merge11` — `merge`
- inputs: 0 ← `transform38`; 1 ← `transform39`; 2 ← `transform40`

#### `/FireHydrant_002/subnet4/skin6` — `skin`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet4/convert6` — `convert`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet4/polyfill7` — `polyfill`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=158)]: `group` = p1-2-3-4-5-0-1 · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet4/fuse5` — `fuse::2.0`
- inputs: 0 ← `polyfill7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_002/subnet4/polybevel7` — `polybevel::2.0`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=259)]: `group` = "p6-7-8-9-10-11-6 p0-1-2-3-4-5-0" · `grouptype` = "edges" · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet4/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `polybevel7`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_002/subnet4/circle14` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet4/transform41` — `xform`
- inputs: 0 ← `circle14`
- parms [defaults: consensus(n=3618)]: `t` = -0.3483273610472679 0.9274346232414246 0.0017193917883560061 · `r` = -161.4925786675613 0 0 · `s` = -1.2985776200674863 -3.266284932692154 -3.266284932692154 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/transform42` — `xform`
- inputs: 0 ← `circle14`
- parms [defaults: consensus(n=3618)]: `t` = -0.36242949217557907 0.9274346232414246 0.0017193917883560061 · `r` = -161.4925786675613 0 0 · `s` = -1.2191334894628205 -3.066460862918081 -3.066460862918081 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/transform43` — `xform`
- inputs: 0 ← `circle14`
- parms [defaults: consensus(n=3618)]: `t` = -0.4440844878554344 0.9274346232414246 0.0017193917883560061 · `r` = -161.4925786675613 0 0 · `s` = -1.2191334894628205 -3.066460862918081 -3.066460862918081 · `scale` = 0.054

#### `/FireHydrant_002/subnet4/transform44` — `xform`
- inputs: 0 ← `circle14`
- parms [defaults: consensus(n=3618)]: `t` = -0.4440844878554344 0.9325323104858398 0.002635851502418518 · `r` = -161.4925786675613 0 0 · `s` = -0.8970000852918769 -2.2562054214478517 -2.2562054214478517 · `scale` = 0.02

#### `/FireHydrant_002/subnet4/merge12` — `merge`
- inputs: 0 ← `transform41`; 1 ← `transform42`; 2 ← `transform43`; 3 ← `transform44`

#### `/FireHydrant_002/subnet4/skin7` — `skin`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet4/convert7` — `convert`
- inputs: 0 ← `skin7`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 3 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet4/polybevel10` — `polybevel::2.0`
- inputs: 0 ← `convert7`
- parms [defaults: consensus(n=259)]: `group` = p48-49-50-51-52-53-54-55-56-57-58-59-60-61-62-63-64-65-66-67-68-69-70-71-48 · `grouptype` = "edges" · `offset` = 0.01 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet4/polybevel11` — `polybevel::2.0`
- inputs: 0 ← `polybevel10`
- parms [defaults: consensus(n=259)]: `group` = p47-24-25-26-27-28-29-30-31-32-33-34-35-36-37-38-39-40-41-42-43-44-45-46-47 · `grouptype` = "edges" · `offset` = 0.005 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet4/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polybevel11`
- parms [defaults: consensus(n=2149)]: `group` = p1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-0-1 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.010070502758026123 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FireHydrant_002/subnet4/group3` — `groupcreate`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = p77-101-149-53-188-140-198-246-29-283-235-5-307 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_002/subnet4/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = group3 · `alignments` = 6 · `layoutseamgroup` = "" · `lalignments` = 0 · `align_group0` = "48v0-1 50v0-1 52v0-1 54v0-1 56v0-1 58v0-1 60v0-1 62v0-1 64v0-1 66v0-1 68v0-1 70v0-1 72v0-1 74v0-1 76v0-1 78v0-1 80v0-1 82v0-1 84v0-1 86v0-1 88v0-1 90v0-1 92v0-1 94v0-1 240v1-2 241v2-3 242v2-3 243v0-1 244v0-1 245v1-2 246v2-3 247v1-2 248v1-2 249v2-3 250v1-2 251v2-3 252v1-2 253v0-1 254v2-3 255v1-2 256v2-3 257v0-1 258v1-2 259v2-3 260v0-1 261v1-2 262v2-3 263v1-2 " · `align_axis0` = "uaxis" · `align_group1` = "264v2-3 265v2-3 266v2-3 267v2-3 268v2-3 269v2-3 270v2-3 271v2-3 272v2-3 273v2-3 274v2-3 275v2-3 276v2-3 277v2-3 278v2-3 279v2-3 280v2-3 281v2-3 282v2-3 283v2-3 284v2-3 285v2-3 286v2-3 287v2-3 " · `align_axis1` = "uaxis" · `align_group2` = "12v0 12v3 13v0 13v3 14v1-2 15v1-2 82v0 82v3 83v0 83v3 84v1-2 85v1-2 102v1-2 103v0 103v3 134v0 134v3 135v0 135v3 136v1-2 137v1-2 200v0 200v3 201v0 201v3 202v1-2 203v1-2 222v1-2 223v0 223v3 246v1-2 247v2-3 280v1-2 281v0 281v3 " · `align_axis2` = "vaxis" · `align_group3` = "4v0 4v3 5v0 5v3 6v1-2 7v1-2 90v0 90v3 91v0 91v3 92v1-2 93v1-2 98v0-1 99v2-3 126v0 126v3 127v0 127v3 128v1-2 129v1-2 208v0 208v3 209v0 209v3 210v1-2 211v1-2 218v1-2 219v0 219v3 242v1-2 243v1-2 284v1-2 285v0 285v3 " · `align_axis3` = "vaxis" · `align_group4` = "10v1-2 11v1-2 86v0 86v3 87v0 87v3 101v2-3 132v1-2 133v1-2 204v0 204v3 205v0 205v3 221v2-3 245v2-3 282v1-2 " · `align_axis4` = "vaxis" · `align_group5` = "8v0 8v3 9v0 9v3 88v1-2 89v1-2 100v0-1 130v0 130v3 131v0 131v3 206v1-2 207v1-2 220v0-1 244v0 244v3 283v0 283v3 " · `align_axis5` = "vaxis"

#### `/FireHydrant_002/subnet4/circle15` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 5 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_002/subnet4/transform45` — `xform`
- inputs: 0 ← `circle15`
- parms [defaults: consensus(n=3618)]: `t` = -0.4440844878554344 0.9332281351089478 0.005072246305644512 · `r` = -201.4545777370366 0 0 · `s` = -1.1870127679535343 -2.9856681862143843 -2.9856681862143843 · `scale` = 0.02

#### `/FireHydrant_002/subnet4/transform46` — `xform`
- inputs: 0 ← `circle15`
- parms [defaults: consensus(n=3618)]: `t` = -0.5352004691958427 0.9332281351089478 0.005072246305644512 · `r` = -201.4545777370366 0 0 · `s` = -1.1870127679535343 -2.9856681862143843 -2.9856681862143843 · `scale` = 0.02

#### `/FireHydrant_002/subnet4/merge13` — `merge`
- inputs: 0 ← `transform45`; 1 ← `transform46`

#### `/FireHydrant_002/subnet4/skin8` — `skin`
- inputs: 0 ← `merge13`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet4/convert8` — `convert`
- inputs: 0 ← `skin8`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet4/polyfill8` — `polyfill`
- inputs: 0 ← `convert8`
- parms [defaults: consensus(n=158)]: `group` = "p0-1-2-3-4-0 p6-5-9-8-7-6" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet4/fuse6` — `fuse::2.0`
- inputs: 0 ← `polyfill8`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_002/subnet4/polybevel8` — `polybevel::2.0`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = 0.005 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet4/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `polybevel8`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_002/subnet4/merge15` — `merge`
- inputs: 0 ← `uvunwrap4`; 1 ← `uvflatten3`; 2 ← `uvunwrap3`

#### `/FireHydrant_002/subnet4/transform1` — `xform`
- inputs: 0 ← `merge15`
- parms [defaults: consensus(n=3618)]: `t` = 0.01639658212661743 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$XMAX` ƒ`$CEY` ƒ`$CEZ`

#### `/FireHydrant_002/subnet4/merge14` — `merge`
- inputs: 0 ← `uvflatten4`; 1 ← `transform1`

#### `/FireHydrant_002/subnet4/merge9` — `merge`
- inputs: 0 ← `normal1`; 1 ← `uvunwrap2`; 2 ← `uvflatten1`; 3 ← `uvflatten2`; 4 ← `merge14`

#### `/FireHydrant_002/subnet4/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge9`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 1 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/FireHydrant_002/subnet4/normal4` — `normal`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/FireHydrant_002/subnet4/color1` — `color`
- inputs: 0 ← `normal4`
- parms: `color` = 1 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_002/subnet4/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/FireHydrant_002/subnet4/subnet3` (18 nodes, context Sop)


#### `/FireHydrant_002/subnet4/subnet3/skin2` — `skin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_002/subnet4/subnet3/convert2` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_002/subnet4/subnet3/polyfill2` — `polyfill`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=158)]: `group` = p4-5-0-1-2-3-4 · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet4/subnet3/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=259)]: `group` = p2-1-0-5-4-3-2 · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/FireHydrant_002/subnet4/subnet3/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=259)]: `group` = "p10-16-4-23-12 p9-15-3-24 p8-14-2-19-12 p7-13-1-20 p12-21-0-18-6 p11-17-5-22" · `grouptype` = "edges" · `offset` = 0.001 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "off"

#### `/FireHydrant_002/subnet4/subnet3/blast1` — `blast`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=1024)]: `group` = "4-6 13-15 22-24 46-47 54-57 69 88-90" · `negate` = "off"

#### `/FireHydrant_002/subnet4/subnet3/polyfill3` — `polyfill`
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=158)]: `group` = p29-22-70-53-5-46-94-93-45-6-54-61-13-38-86-85-37-14-62-69-21-30-78-77-29 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_002/subnet4/subnet3/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=744)]: `splitloc` = "72v4 72v11" · `pathtype` = "shortest"

#### `/FireHydrant_002/subnet4/subnet3/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = "72v1 72v6" · `pathtype` = "shortest"

#### `/FireHydrant_002/subnet4/subnet3/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = "73v1 73v4" · `pathtype` = "shortest"

#### `/FireHydrant_002/subnet4/subnet3/polysplit4` — `polysplit::2.0`
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = "72v16 72v1" · `pathtype` = "shortest"

#### `/FireHydrant_002/subnet4/subnet3/polysplit5` — `polysplit::2.0`
- inputs: 0 ← `polysplit4`
- parms [defaults: consensus(n=744)]: `splitloc` = "75e13:0.781310 75v1" · `pathtype` = "shortest"

#### `/FireHydrant_002/subnet4/subnet3/polysplit6` — `polysplit::2.0`
- inputs: 0 ← `polysplit5`
- parms [defaults: consensus(n=744)]: `splitloc` = "76v12 76v1" · `pathtype` = "shortest"

#### `/FireHydrant_002/subnet4/subnet3/polysplit7` — `polysplit::2.0`
- inputs: 0 ← `polysplit6`
- parms [defaults: consensus(n=744)]: `splitloc` = "77v10 77v1" · `pathtype` = "shortest"

#### `/FireHydrant_002/subnet4/subnet3/polysplit8` — `polysplit::2.0`
- inputs: 0 ← `polysplit7`
- parms [defaults: consensus(n=744)]: `splitloc` = "78v8 78v1" · `pathtype` = "shortest"

#### `/FireHydrant_002/subnet4/subnet3/polysplit9` — `polysplit::2.0`
- inputs: 0 ← `polysplit8`
- parms [defaults: consensus(n=744)]: `splitloc` = "79v6 79v1" · `pathtype` = "shortest"

#### `/FireHydrant_002/subnet4/subnet3/polysplit10` — `polysplit::2.0`
- inputs: 0 ← `polysplit9`
- parms [defaults: consensus(n=744)]: `splitloc` = "80e3:0.832607 80v1" · `pathtype` = "shortest"

#### `/FireHydrant_002/subnet4/subnet3/uvunwrap1` — `uvunwrap` [display, render]
- inputs: 0 ← `polysplit10`
- parms [defaults: consensus(n=702)]: `spacing` = 2

### Network `/FireHydrant_002/subnet7` (26 nodes, context Sop)


#### `/FireHydrant_002/subnet7/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `ForwardAxis` = "1" · `FinalScale` = 0.1 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/FireHydrant_002/subnet7/null1` — `null`
- inputs: 0 ← `HardwareMaker2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FireHydrant_002/subnet7/transform1` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.2685297131538391 0.04537136107683182 0.08018012344837189 · `r` = 0 -20.151058910382947 0 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform3` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.3213367760181427 0.9230247735977173 0.2464568167924881 · `r` = 0 -23.780884183606023 -90 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform4` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.3213367760181427 1.138535499572754 0.1226256862282753 · `r` = 0 0.4735813961177893 -90 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform5` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.3213367760181427 1.1387169361114502 -0.12335710227489471 · `r` = 0 -29.491360871807473 -90 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform6` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.3213367760181427 0.9251889586448669 -0.24666494131088257 · `r` = 0 -45.71380623371041 -90 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform7` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.3213367760181427 0.7115055918693542 -0.1234828308224678 · `r` = 0 -40.238538044885985 -90 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform8` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.3213367760181427 0.7112250924110413 0.12299022078514099 · `r` = 0 -68.09510918862746 -90 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/merge2` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform4`; 2 ← `transform5`; 3 ← `transform6`; 4 ← `transform7`; 5 ← `transform8`

#### `/FireHydrant_002/subnet7/transform10` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.2063528597354889 1.3213720321655273 0.302094042301178 · `r` = 90 0 -138.06564361403258 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform11` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.103432297706604 1.502444863319397 0.302094042301178 · `r` = 90 0 -152.3428279949678 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform12` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = -0.10428578406572342 1.5046311616897583 0.302094042301178 · `r` = 90 0 -152.3428279949678 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform13` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = -0.2114365558257848 1.3265478004583569 0.3050135661730021 · `r` = 90 0 -143.4133815517361 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform14` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = -0.10728425636203587 1.1444367756017895 0.30305820599882305 · `r` = 90 0 -105.09702577673933 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform15` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.10150824383585155 1.1430340398916454 0.30305820599882305 · `r` = 90 0 -92.1443551488576 · `s` = 1.433061382563683 1.4330613825636829 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/merge3` — `merge`
- inputs: 0 ← `transform10`; 1 ← `transform11`; 2 ← `transform12`; 3 ← `transform13`; 4 ← `transform14`; 5 ← `transform15`

#### `/FireHydrant_002/subnet7/transform16` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.20279796421527863 0.04537136107683182 -0.20387090742588043 · `r` = 0 -20.151058910382947 0 · `s` = 1.433061382563683 1.663125509512432 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform17` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = -0.07858159393072128 0.04537136107683182 -0.291842058300972 · `r` = 0 7.736649313809436 0 · `s` = 1.433061382563683 1.663125509512432 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform18` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = -0.2946701683104038 0.04537136107683182 -0.09066677838563919 · `r` = 0 -8.09227365764609 0 · `s` = 1.433061382563683 1.663125509512432 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform19` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = -0.22909891977906227 0.04537136107683182 0.19689099118113518 · `r` = 0 -35.568765007686686 0 · `s` = 1.433061382563683 1.663125509512432 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/transform20` — `xform`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=3618)]: `t` = 0.060305362567305565 0.04537136107683182 0.27822407707571983 · `r` = 0 -35.568765007686686 0 · `s` = 1.433061382563683 1.663125509512432 1.433061382563683 · `scale` = 1

#### `/FireHydrant_002/subnet7/merge1` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform16`; 2 ← `transform17`; 3 ← `transform18`; 4 ← `transform19`; 5 ← `transform20`

#### `/FireHydrant_002/subnet7/merge4` — `merge`
- inputs: 0 ← `merge1`; 1 ← `merge2`; 2 ← `merge3`

#### `/FireHydrant_002/subnet7/color1` — `color`
- inputs: 0 ← `merge4`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_002/subnet7/output0` — `output` [display, render]
- inputs: 0 ← `color1`
- parms: `outputidx` = 0

### Network `/FireHydrant_001` (21 nodes, context Sop)


#### `/FireHydrant_001/CreateMainStem` — `subnet`

#### `/FireHydrant_001/CreateArm_01` — `subnet`

#### `/FireHydrant_001/CreateArm_02` — `subnet`

#### `/FireHydrant_001/CreateArm_03` — `subnet`

#### `/FireHydrant_001/merge1` — `merge`
- inputs: 0 ← `CreateArm_01`; 1 ← `CreateMainStem`; 2 ← `CreateArm_02`; 3 ← `CreateArm_03`

#### `/FireHydrant_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `ptdel` = Cd · `vtxdel` = Cd

#### `/FireHydrant_001/color1` — `color`
- inputs: 0 ← `attribdelete1`
- parms: `class` = 3 · `color` = 0.5 0.25 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FireHydrant_001/FireHydrantBody` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = name · `type1` = "index" · `string1` = `opname(".")

#### `/FireHydrant_001/CreateNutsAndBolts` — `subnet`

#### `/FireHydrant_001/merge2` — `merge`
- inputs: 0 ← `FireHydrantBody`; 1 ← `CreateNutsAndBolts`

#### `/FireHydrant_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `connectivityoverrides` = 1 · `targetassignment` = 1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/FireHydrant_001/fuse1` — `fuse::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/divide1` — `divide`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `noslivers` = "on" · `avoidsmallangles` = "on" · `brick` = "on" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/FireHydrant_001/attribdelete2` — `attribdelete`
- inputs: 0 ← `divide1`
- parms: `dtldel` = "coverage numnonpacked"

#### `/FireHydrant_001/transform1` — `xform`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` ƒ`ch("sy")` · `scale` = 1

#### `/FireHydrant_001/measure_curvature1` — `labs::measure_curvature::3.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `transform1`
- parms: `fd_curvaturevalues` = 0 · `viscolor` = "off" · `fd_convexadjustment` = 0 · `fd_concaveadjustment` = 0 · `convexramp1pos` = 0 · `convexramp1value` = 0 · `convexramp1interp` = "linear" · `convexramp2pos` = 1 · `convexramp2value` = 1 · `convexramp2interp` = "linear" · `concaveramp1pos` = 0 · `concaveramp1value` = 0 · `concaveramp1interp` = "linear" · `concaveramp2pos` = 1 · `concaveramp2value` = 1 · `concaveramp2interp` = "linear"

#### `/FireHydrant_001/attribdelete3` — `attribdelete`
- inputs: 0 ← `measure_curvature1`
- parms: `ptdel` = "concavity convexity"

#### `/FireHydrant_001/clean1` — `clean`
- inputs: 0 ← `attribdelete3`
- parms: `fusepts` = "on" · `fixoverlap` = "on" · `make_manifold` = "on"

#### `/FireHydrant_001/output0` — `output` [display, render]
- inputs: 0 ← `clean1`
- parms: `outputidx` = 0

#### `/FireHydrant_001/attribpromote1` — `attribpromote`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "vertex" · `method` = "mean"

### Network `/FireHydrant_001/CreateMainStem` (43 nodes, context Sop)


#### `/FireHydrant_001/CreateMainStem/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.15 · `order` = 4 · `divs` = ƒ`ch("../../../CoreCircleDivs")` · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateMainStem/transform23` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.026269404217600822 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.007354356348514557 0.07880050502717495 -0.003339271992444992 · `r` = 0 0 0 · `s` = 1.4910077935453991 1.4910077935453991 1.4910077935453991 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform3` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.007354356348514557 0.12287886999547482 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.488352313415937 1.488352313415937 1.488352313415937 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform4` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.007354356348514557 0.14389131031930447 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.468415300310026 1.468415300310026 1.468415300310026 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/BaseCurve_01` — `null`
- inputs: 0 ← `transform4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FireHydrant_001/CreateMainStem/transform5` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.007354356348514557 0.14818558655679226 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.0198120132451691 1.0198120132451691 1.0198120132451691 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/BaseCurve_02` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FireHydrant_001/CreateMainStem/transform6` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.007354356348514557 0.15808423422276974 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.9732239754333717 0.9732239754333717 0.9732239754333717 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform7` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.41834854148328304 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.9732239754333717 0.9732239754333717 0.9732239754333717 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform8` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.41834854148328304 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.9732239754333717 0.9732239754333717 0.9732239754333717 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform9` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.4466517176479101 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.0868695937304549 1.0868695937304549 1.0868695937304549 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform10` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.49397127889096737 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.0868695937304549 1.0868695937304549 1.0868695937304549 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform11` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.5101714041084051 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.0761967324087565 1.0761967324087565 1.0761967324087565 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform12` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.521313002333045 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.034534695546557 1.034534695546557 1.034534695546557 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform13` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.5466177370399237 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.9991741523392937 0.9991741523392937 0.9991741523392937 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform14` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.5571927931159735 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.9597387184617567 0.9597387184617567 0.9597387184617567 · `scale` = 1

#### `/FireHydrant_001/CreateMainStem/transform15` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -0.0010742079466581345 0.9737023022025824 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.6518068412103472 0.6518068412103472 0.6518068412103472 · `scale` = 1.07

#### `/FireHydrant_001/CreateMainStem/merge1` — `merge`
- inputs: 0 ← `transform23`; 1 ← `transform1`; 2 ← `transform2`; 3 ← `transform3`; 4 ← `BaseCurve_01`; 5 ← `BaseCurve_02`; 6 ← `transform6`; 7 ← `transform7`; 8 ← `transform8`; 9 ← `transform9`; 10 ← `transform10`; 11 ← `transform11`; 12 ← `transform12`; 13 ← `transform13`; 14 ← `transform14`; 15 ← `transform15`

#### `/FireHydrant_001/CreateMainStem/color1` — `color`
- inputs: 0 ← `merge1`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateMainStem/skin1` — `skin` [display, render]
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateMainStem/transform16` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -0.0010742079466581345 0.9737023022025824 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.6518068412103472 0.6518068412103472 0.6518068412103472 · `scale` = 1.07

#### `/FireHydrant_001/CreateMainStem/transform17` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -0.0010742079466581345 0.9859135057777166 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.6056719986498935 0.6056719986498935 0.6056719986498935 · `scale` = 1.03

#### `/FireHydrant_001/CreateMainStem/transform19` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -0.0010742079466581345 0.9941924717277288 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.6056719986498935 0.6056719986498935 0.6056719986498935 · `scale` = 0.68

#### `/FireHydrant_001/CreateMainStem/transform18` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -0.0010742079466581345 1.000917186960578 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0

#### `/FireHydrant_001/CreateMainStem/merge2` — `merge`
- inputs: 0 ← `transform16`; 1 ← `transform17`; 2 ← `transform19`; 3 ← `transform18`

#### `/FireHydrant_001/CreateMainStem/color2` — `color`
- inputs: 0 ← `merge2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateMainStem/skin2` — `skin`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateMainStem/merge3` — `merge`
- inputs: 0 ← `skin1`; 1 ← `skin2`

#### `/FireHydrant_001/CreateMainStem/reverse1` — `reverse`
- inputs: 0 ← `merge3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_001/CreateMainStem/uvtexture1` — `texture`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/FireHydrant_001/CreateMainStem/NURBS_OUT` — `null`
- inputs: 0 ← `uvtexture1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FireHydrant_001/CreateMainStem/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../NURBS_OUT

#### `/FireHydrant_001/CreateMainStem/convert1` — `convert`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateMainStem/fuse1` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateMainStem/clean1` — `clean`
- inputs: 0 ← `fuse1`
- parms: `fusepts` = "on" · `fixoverlap` = "on" · `make_manifold` = "on"

#### `/FireHydrant_001/CreateMainStem/EdgeBev1` — `groupcreate`
- inputs: 0 ← `clean1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 65 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/FireHydrant_001/CreateMainStem/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "guess" · `offset` = 0.006 · `filletshape` = "round" · `divisions` = 1

#### `/FireHydrant_001/CreateMainStem/attribdelete1` — `attribdelete`
- inputs: 0 ← `polybevel1`
- parms: `ptdel` = Cd

#### `/FireHydrant_001/CreateMainStem/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/FireHydrant_001/CreateMainStem/color3` — `color`
- inputs: 0 ← `normal1`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateMainStem/output0` — `output`
- inputs: 0 ← `color3`
- parms: `outputidx` = 0

### Network `/FireHydrant_001/CreateArm_01` (38 nodes, context Sop)


#### `/FireHydrant_001/CreateArm_01/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = ƒ`ch("../../../CoreCircleDivs")` · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateArm_01/transform18` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.24639791250228882 0.6862603425979614 -0.006351560354232788 · `r` = 0 0 0 · `s` = 0.02402436413930694 ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1.59 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/FireHydrant_001/CreateArm_01/transform19` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.23203 0.6862603425979614 -0.006351560354232788 · `r` = 0 0 0 · `s` = 0.02318951797065284 0.023189517970652843 0.023189517970652843 · `scale` = 1.59

#### `/FireHydrant_001/CreateArm_01/transform20` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.22645938396453857 0.6862603425979614 -0.006351560354232788 · `r` = 0 0 0 · `s` = 0.0247170904206484 0.0247170904206484 0.0247170904206484 · `scale` = 1.59

#### `/FireHydrant_001/CreateArm_01/transform21` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.22645938396453857 0.6862603425979614 -0.006351560354232788 · `r` = 0 0 0 · `s` = 0.0590213 0.0590213 0.0590213 · `scale` = 1.59

#### `/FireHydrant_001/CreateArm_01/transform22` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.19284872710704803 0.6862603425979614 -0.006351560354232788 · `r` = 0 0 0 · `s` = 0.0686184954090264 0.0686184954090264 0.0686184954090264 · `scale` = 1.59

#### `/FireHydrant_001/CreateArm_01/transform24` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.16276860982179642 0.6862603425979614 -0.006351560354232788 · `r` = 0 0 0 · `s` = 0.0686184954090264 0.0686184954090264 0.0686184954090264 · `scale` = 1.59

#### `/FireHydrant_001/CreateArm_01/transform25` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.1581706777215004 0.6862603425979614 -0.006351560354232788 · `r` = 0 0 0 · `s` = 0.0706185 0.0706185 0.0706185 · `scale` = 1.39

#### `/FireHydrant_001/CreateArm_01/transform26` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.143754 0.6862603425979614 -0.006351560354232788 · `r` = 0 0 0 · `s` = 0.070324178495345 0.070324178495345 0.070324178495345 · `scale` = 1.39 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/FireHydrant_001/CreateArm_01/transform27` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.13884328305721283 0.6862603425979614 -0.006351560354232788 · `r` = 0 0 0 · `s` = 0.070324178495345 0.070324178495345 0.070324178495345 · `scale` = 1.45

#### `/FireHydrant_001/CreateArm_01/transform28` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.13884328305721283 0.6862603425979614 -0.006351560354232788 · `r` = 0 0 0 · `s` = 0.070324178495345 0.070324178495345 0.070324178495345 · `scale` = 1.64

#### `/FireHydrant_001/CreateArm_01/transform29` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.01855752244591713 0.68626 -0.006256729364395142 · `r` = 0 0 0 · `s` = 0.07 ƒ`ch("sx")` ƒ`ch("sx")` · `scale` = 1.76

#### `/FireHydrant_001/CreateArm_01/merge3` — `merge`
- inputs: 0 ← `transform18`; 1 ← `transform19`; 2 ← `transform20`; 3 ← `transform21`; 4 ← `transform22`; 5 ← `transform24`; 6 ← `transform25`; 7 ← `transform26`; 8 ← `transform27`; 9 ← `transform28`; 10 ← `transform29`

#### `/FireHydrant_001/CreateArm_01/color2` — `color`
- inputs: 0 ← `merge3`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateArm_01/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 5 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateArm_01/transform16` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = -0.27488788962364197 0.6862603425979614 -0.006351560354232788 · `r` = -18.3 0 0 · `s` = 0.02402436413930694 0.024024364139306937 0.024024364139306937 · `scale` = 1

#### `/FireHydrant_001/CreateArm_01/transform17` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = -0.24639791250228882 0.6862603425979614 -0.006351560354232788 · `r` = -18.3 0 0 · `s` = 0.02402436413930694 0.024024364139306937 0.024024364139306937 · `scale` = 1

#### `/FireHydrant_001/CreateArm_01/merge2` — `merge`
- inputs: 0 ← `transform16`; 1 ← `transform17`

#### `/FireHydrant_001/CreateArm_01/color3` — `color`
- inputs: 0 ← `merge2`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateArm_01/skin2` — `skin`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_01/skin3` — `skin`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_01/convert1` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_01/polyfill1` — `polyfill`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/FireHydrant_001/CreateArm_01/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_01/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.001 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/FireHydrant_001/CreateArm_01/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_001/CreateArm_01/convert2` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = ƒ`ch("../convert1/divu")` · `divv` = ƒ`ch("../convert1/divv")` · `orderu` = 4

#### `/FireHydrant_001/CreateArm_01/polyfill3` — `polyfill`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/FireHydrant_001/CreateArm_01/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_01/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 62.3 · `domaxedgeangle` = "on" · `maxedgeangle` = 99.2

#### `/FireHydrant_001/CreateArm_01/polybevel1` — `polybevel::2.0` [display, render]
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=259)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = ƒ`ch("../../../CoreBevelAmount")` · `filletshape` = "round" · `divisions` = ƒ`ch("../../../CoreBevelDivs")` · `allowvertexsplits` = "on"

#### `/FireHydrant_001/CreateArm_01/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_001/CreateArm_01/merge4` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `uvunwrap2`

#### `/FireHydrant_001/CreateArm_01/reverse1` — `reverse`
- inputs: 0 ← `merge4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_001/CreateArm_01/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/FireHydrant_001/CreateArm_01/divide1` — `divide`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `planar` = "off" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/FireHydrant_001/CreateArm_01/groupdelete1` — `groupdelete`
- inputs: 0 ← `divide1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FireHydrant_001/CreateArm_01/output0` — `output`
- inputs: 0 ← `groupdelete1`
- parms: `outputidx` = 0

### Network `/FireHydrant_001/CreateArm_02` (71 nodes, context Sop)

- dots: __dot1 ← delete4 0 1; __dot2 ← uvunwrap1 0 1; __dot3 ← merge8 0 1; __dot4 ← merge1 0 1; __dot5 ← uvunwrap2 0 1

#### `/FireHydrant_001/CreateArm_02/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = ƒ`ch("../../../CoreCircleDivs")` · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateArm_02/transform31` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0.26067405939102173 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.027327948903891345 0.02732794890389135 0.02732794890389135 · `scale` = 1

#### `/FireHydrant_001/CreateArm_02/transform32` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0.23891466856002808 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.027327948903891345 0.02732794890389135 0.02732794890389135 · `scale` = 1

#### `/FireHydrant_001/CreateArm_02/transform33` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0.23332323133945465 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.027327948903891345 0.02732794890389135 0.02732794890389135 · `scale` = 0.74

#### `/FireHydrant_001/CreateArm_02/transform34` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0.21772129833698273 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.027327948903891345 0.02732794890389135 0.02732794890389135 · `scale` = 0.74

#### `/FireHydrant_001/CreateArm_02/transform35` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0.21772129833698273 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.027327948903891345 0.02732794890389135 0.02732794890389135 · `scale` = 1.04

#### `/FireHydrant_001/CreateArm_02/transform36` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0.17740878462791443 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.03597628614992553 0.03597628614992553 0.03597628614992553 · `scale` = 1.04

#### `/FireHydrant_001/CreateArm_02/merge3` — `merge`
- inputs: 0 ← `transform31`; 1 ← `transform32`; 2 ← `transform33`; 3 ← `transform34`; 4 ← `transform35`; 5 ← `transform36`

#### `/FireHydrant_001/CreateArm_02/color2` — `color`
- inputs: 0 ← `merge3`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateArm_02/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 5 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateArm_02/transform16` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0.2995629608631134 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.02402436413930694 0.024024364139306937 0.024024364139306937 · `scale` = 1

#### `/FireHydrant_001/CreateArm_02/transform30` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0.26067405939102173 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.027327948903891345 0.02732794890389135 0.02732794890389135 · `scale` = 1

#### `/FireHydrant_001/CreateArm_02/merge2` — `merge`
- inputs: 0 ← `transform16`; 1 ← `transform30`

#### `/FireHydrant_001/CreateArm_02/color3` — `color`
- inputs: 0 ← `merge2`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateArm_02/skin2` — `skin`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_02/skin3` — `skin`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_02/merge4` — `merge`
- inputs: 0 ← `(__dot2)`; 1 ← `(__dot4)`; 2 ← `(__dot5)`; 3 ← `(__dot3)`

#### `/FireHydrant_001/CreateArm_02/circle4` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateArm_02/transform37` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = 0.17339687049388885 0.6902859807014465 -0.009508021175861359 · `r` = -36.175830706802955 0 0 · `s` = 0.03855126117921132 0.03855126117921132 0.03855126117921132 · `scale` = 0.88

#### `/FireHydrant_001/CreateArm_02/transform38` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = 0.16755050420761108 0.6902859807014465 -0.009508021175861359 · `r` = -35.022832051108736 0 0 · `s` = 0.03855126117921132 0.03855126117921132 0.03855126117921132 · `scale` = 1.72

#### `/FireHydrant_001/CreateArm_02/transform39` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = 0.14862141013145447 0.6895232796669006 -0.009508021175861359 · `r` = -35.022832051108736 0 0 · `s` = 0.03855126117921132 0.03855126117921132 0.03855126117921132 · `scale` = 1.72

#### `/FireHydrant_001/CreateArm_02/merge5` — `merge`
- inputs: 0 ← `transform37`; 1 ← `transform38`; 2 ← `transform39`

#### `/FireHydrant_001/CreateArm_02/color4` — `color`
- inputs: 0 ← `merge5`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateArm_02/skin4` — `skin`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_02/circle5` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 3 · `divs` = ƒ`ch("../../../CoreCircleDivs")` · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateArm_02/transform41` — `xform`
- inputs: 0 ← `circle5`
- parms [defaults: consensus(n=3618)]: `t` = 0.14862141013145447 0.6895232796669006 -0.009508021175861359 · `r` = -35.022832051108736 0 0 · `s` = 0.038333807274956264 0.038333807274956264 0.038333807274956264 · `scale` = 1.72

#### `/FireHydrant_001/CreateArm_02/transform42` — `xform`
- inputs: 0 ← `circle5`
- parms [defaults: consensus(n=3618)]: `t` = 0.14321015775203705 0.6895232796669006 -0.009508021175861359 · `r` = -35.022832051108736 0 0 · `s` = 0.038333807274956264 0.038333807274956264 0.038333807274956264 · `scale` = 1.72

#### `/FireHydrant_001/CreateArm_02/transform43` — `xform`
- inputs: 0 ← `circle5`
- parms [defaults: consensus(n=3618)]: `t` = 0.14179565012454987 0.6895232796669006 -0.009508021175861359 · `r` = -35.022832051108736 0 0 · `s` = 0.038333807274956264 0.038333807274956264 0.038333807274956264 · `scale` = 2.24

#### `/FireHydrant_001/CreateArm_02/transform44` — `xform`
- inputs: 0 ← `circle5`
- parms [defaults: consensus(n=3618)]: `t` = 0.0943157970905304 0.6895232796669006 -0.009508021175861359 · `r` = -35.022832051108736 0 0 · `s` = 0.038333807274956264 0.038333807274956264 0.038333807274956264 · `scale` = 2.56

#### `/FireHydrant_001/CreateArm_02/merge6` — `merge`
- inputs: 0 ← `transform41`; 1 ← `transform42`; 2 ← `transform43`; 3 ← `transform44`

#### `/FireHydrant_001/CreateArm_02/color5` — `color`
- inputs: 0 ← `merge6`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateArm_02/skin5` — `skin`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_02/convert1` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_02/fuse4` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_02/convert4` — `convert`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_02/reverse1` — `reverse`
- inputs: 0 ← `convert4`
- parms: `group` = 0 · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_001/CreateArm_02/merge7` — `merge`
- inputs: 0 ← `fuse4`; 1 ← `reverse1`

#### `/FireHydrant_001/CreateArm_02/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_02/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = 0.0012 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/FireHydrant_001/CreateArm_02/convert2` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 1 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_02/polyfill2` — `polyfill`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/FireHydrant_001/CreateArm_02/group4` — `groupcreate`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/FireHydrant_001/CreateArm_02/delete3` — `delete`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=3347)]: `group` = group4 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_02/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 22 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/FireHydrant_001/CreateArm_02/polybevel5` — `polybevel::3.0` [display, render]
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = ƒ`ch("../../../CoreBevelAmount")` · `filletshape` = "round" · `divisions` = ƒ`ch("../../../CoreBevelDivs")`

#### `/FireHydrant_001/CreateArm_02/fuse2` — `fuse::2.0`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_02/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_001/CreateArm_02/subnet1` — `subnet`
- inputs: 0 ← `skin4`

#### `/FireHydrant_001/CreateArm_02/fuse3` — `fuse::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_02/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/FireHydrant_001/CreateArm_02/uvtexture1` — `texture`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/FireHydrant_001/CreateArm_02/convert3` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_02/fuse5` — `fuse::2.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_02/polyfill1` — `polyfill`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/FireHydrant_001/CreateArm_02/EdgeBev2` — `groupcreate`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/FireHydrant_001/CreateArm_02/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=259)]: `group` = EdgeBev2 · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_001/CreateArm_02/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_001/CreateArm_02/group2` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p141-152-296-117-329-185-93-69-202-346-45-375-231-250-394-21-423-279 p278-279-280-281-282-283-284-285-286-287-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278 p91-92-93-94-95-72-73-74-75-76-77-78-79-80-81-82-83-84-85-86-87-88-89-90-91 p69-68-67-66-65-64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-71-70-69 p187-188-189-190-191-168-169-170-171-172-173-174-175-176-177-178-179-180-181-182-183-184-185-186-187 p149-150-151-152-153-154-155-156-157-158-159-160-161-162-163-164-165-166-167-144-145-146-147-148-149 p134-133-132-131-130-129-128-127-126-125-124-123-122-121-120-143-142-141-140-139-138-137-136-135-134" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_001/CreateArm_02/normal1` — `normal`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/FireHydrant_001/CreateArm_02/delete1` — `delete`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_02/delete2` — `delete`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_02/group3` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/FireHydrant_001/CreateArm_02/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2149)]: `group` = group3 · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FireHydrant_001/CreateArm_02/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.01 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FireHydrant_001/CreateArm_02/merge1` — `merge`
- inputs: 0 ← `group2`; 1 ← `polyextrude2`

#### `/FireHydrant_001/CreateArm_02/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_001/CreateArm_02/merge8` — `merge`
- inputs: 0 ← `(__dot1)`; 1 ← `uvunwrap3`

#### `/FireHydrant_001/CreateArm_02/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/FireHydrant_001/CreateArm_02/switch1` — `switch`
- inputs: 0 ← `normal1`; 1 ← `uvlayout1`
- parms [defaults: consensus(n=1222)]: `input` = 0

#### `/FireHydrant_001/CreateArm_02/output0` — `output`
- inputs: 0 ← `switch1`
- parms: `outputidx` = 0

#### `/FireHydrant_001/CreateArm_02/delete4` — `delete`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

### Network `/FireHydrant_001/CreateArm_02/subnet1` (6 nodes, context Sop)


#### `/FireHydrant_001/CreateArm_02/subnet1/convert3` — `convert`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_02/subnet1/polyfill3` — `polyfill`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=158)]: `group` = p16-15-14-13-12-17-16 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_001/CreateArm_02/subnet1/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_02/subnet1/fuse4` — `fuse::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_02/subnet1/blast1` — `blast`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=1024)]: `group` = 0-5 · `negate` = "off"

#### `/FireHydrant_001/CreateArm_02/subnet1/polyfill4` — `polyfill` [display, render]
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=158)]: `group` = p2-3-4-5-0-1-2 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

### Network `/FireHydrant_001/CreateArm_03` (141 nodes, context Sop)

- network boxes: `__netbox1`, `__netbox2`

#### `/FireHydrant_001/CreateArm_03/circle6` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 2 · `divs` = ƒ`ch("../../../CoreCircleDivs")` · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateArm_03/transform42` — `xform`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.2522335946559906 · `r` = 0 0 0 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.72

#### `/FireHydrant_001/CreateArm_03/transform43` — `xform`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.22490639984607697 · `r` = 0 0 0 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.72

#### `/FireHydrant_001/CreateArm_03/merge7` — `merge`
- inputs: 0 ← `transform42`; 1 ← `transform43`

#### `/FireHydrant_001/CreateArm_03/color6` — `color`
- inputs: 0 ← `merge7`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateArm_03/circle7` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 2 · `divs` = ƒ`ch("../../../CoreCircleDivs")` · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateArm_03/transform44` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.22490639984607697 · `r` = 0 0 0 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.72

#### `/FireHydrant_001/CreateArm_03/transform45` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.22490639984607697 · `r` = 0 0 0 · `s` = 0.016693619091757157 0.016693619091757157 0.016693619091757157 · `scale` = 1.98

#### `/FireHydrant_001/CreateArm_03/transform46` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.2123594582080841 · `r` = 0 0 0 · `s` = 0.016693619091757157 0.016693619091757157 0.016693619091757157 · `scale` = 1.98

#### `/FireHydrant_001/CreateArm_03/transform47` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.20995694398880005 · `r` = 0 0 0 · `s` = 0.016693619091757157 0.016693619091757157 0.016693619091757157 · `scale` = 2.47

#### `/FireHydrant_001/CreateArm_03/transform48` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.20754380524158478 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 2.47

#### `/FireHydrant_001/CreateArm_03/transform49` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.21041595935821533 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 2.73

#### `/FireHydrant_001/CreateArm_03/transform50` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.20597581565380096 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 2.89

#### `/FireHydrant_001/CreateArm_03/transform51` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.16697987914085388 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 3.319

#### `/FireHydrant_001/CreateArm_03/transform52` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.13808201998472214 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 3.72

#### `/FireHydrant_001/CreateArm_03/transform53` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.1338597759604454 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 3.35

#### `/FireHydrant_001/CreateArm_03/transform54` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.13256049901247025 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 3.35

#### `/FireHydrant_001/CreateArm_03/transform55` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.13256049901247025 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 3.73

#### `/FireHydrant_001/CreateArm_03/transform56` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.10272880829870701 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 4.05

#### `/FireHydrant_001/CreateArm_03/transform57` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.03957540541887283 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 4.61

#### `/FireHydrant_001/CreateArm_03/merge8` — `merge`
- inputs: 0 ← `transform44`; 1 ← `transform45`; 2 ← `transform46`; 3 ← `transform47`; 4 ← `transform48`; 5 ← `transform49`; 6 ← `transform50`; 7 ← `transform51`; 8 ← `transform52`; 9 ← `transform53`; 10 ← `transform54`; 11 ← `transform55`; 12 ← `transform56`; 13 ← `transform57`

#### `/FireHydrant_001/CreateArm_03/color7` — `color`
- inputs: 0 ← `merge8`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateArm_03/skin6` — `skin`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_03/skin7` — `skin`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_03/uvtexture1` — `texture`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/FireHydrant_001/CreateArm_03/convert1` — `convert`
- inputs: 0 ← `uvtexture1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_03/polyfill1` — `polyfill`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/FireHydrant_001/CreateArm_03/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_03/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 88 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/FireHydrant_001/CreateArm_03/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=259)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/FireHydrant_001/CreateArm_03/delete1` — `delete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_03/delete2` — `delete`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_03/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/FireHydrant_001/CreateArm_03/merge4` — `merge`
- inputs: 0 ← `delete1`; 1 ← `uvunwrap4`

#### `/FireHydrant_001/CreateArm_03/reverse3` — `reverse`
- inputs: 0 ← `merge4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_001/CreateArm_03/uvtexture2` — `texture`
- inputs: 0 ← `skin7`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1

#### `/FireHydrant_001/CreateArm_03/convert2` — `convert`
- inputs: 0 ← `uvtexture2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_03/EdgeBev2` — `groupcreate`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 65 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/FireHydrant_001/CreateArm_03/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=259)]: `group` = EdgeBev2 · `grouptype` = "edges" · `offset` = 0.0032 · `filletshape` = "round" · `divisions` = 5 · `allowvertexsplits` = "on"

#### `/FireHydrant_001/CreateArm_03/reverse1` — `reverse`
- inputs: 0 ← `polybevel2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_001/CreateArm_03/fuse2` — `fuse::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_03/polyfill6` — `polyfill`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/FireHydrant_001/CreateArm_03/delete3` — `delete`
- inputs: 0 ← `polyfill6`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_03/delete4` — `delete`
- inputs: 0 ← `polyfill6`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_03/uvunwrap5` — `uvunwrap`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/FireHydrant_001/CreateArm_03/merge14` — `merge`
- inputs: 0 ← `delete3`; 1 ← `uvunwrap5`

#### `/FireHydrant_001/CreateArm_03/merge2` — `merge`
- inputs: 0 ← `reverse3`; 1 ← `merge14`

#### `/FireHydrant_001/CreateArm_03/circle8` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 2 · `divs` = ƒ`ch("../../../CoreCircleDivs")` · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateArm_03/transform58` — `xform`
- inputs: 0 ← `circle8`
- parms [defaults: consensus(n=3618)]: `t` = 0.001412330660969019 0.87253338098526 0.2525961101055145 · `r` = 0 0 -14.69906084209582 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.16

#### `/FireHydrant_001/CreateArm_03/transform59` — `xform`
- inputs: 0 ← `circle8`
- parms [defaults: consensus(n=3618)]: `t` = 0.001412330660969019 0.87253338098526 0.24788102507591248 · `r` = 0 0 -14.69906084209582 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.23

#### `/FireHydrant_001/CreateArm_03/merge9` — `merge`
- inputs: 0 ← `transform58`; 1 ← `transform59`

#### `/FireHydrant_001/CreateArm_03/color8` — `color`
- inputs: 0 ← `merge9`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateArm_03/skin8` — `skin`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_03/transform60` — `xform`
- inputs: 0 ← `circle8`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.2461930811405182 · `r` = 0 0 -6.763271291947111 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.62

#### `/FireHydrant_001/CreateArm_03/transform61` — `xform`
- inputs: 0 ← `circle8`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.20860528945922852 · `r` = 0 0 -6.763271291947111 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.79

#### `/FireHydrant_001/CreateArm_03/merge10` — `merge`
- inputs: 0 ← `transform60`; 1 ← `transform61`

#### `/FireHydrant_001/CreateArm_03/color9` — `color`
- inputs: 0 ← `merge10`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateArm_03/skin9` — `skin`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_03/circle9` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 4 · `divs` = ƒ`ch("../../../CoreCircleDivs")` · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateArm_03/transform62` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.20860528945922852 · `r` = 0 0 -6.763271291947111 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.79

#### `/FireHydrant_001/CreateArm_03/transform63` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.2059011161327362 · `r` = 0 0 -6.763271291947111 · `s` = 0.017901028918171098 0.017901028918171098 0.017901028918171098 · `scale` = 1.79

#### `/FireHydrant_001/CreateArm_03/transform64` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.18323521316051483 · `r` = 0 0 -6.763271291947111 · `s` = 0.017901028918171098 0.017901028918171098 0.017901028918171098 · `scale` = 1.79

#### `/FireHydrant_001/CreateArm_03/transform65` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.1784786581993103 · `r` = 0 0 -6.763271291947111 · `s` = 0.013331522132705189 0.013331522132705189 0.013331522132705187 · `scale` = 1.79

#### `/FireHydrant_001/CreateArm_03/transform66` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.15346549451351166 · `r` = 0 0 -6.763271291947111 · `s` = 0.013331522132705189 0.013331522132705189 0.013331522132705187 · `scale` = 1.79

#### `/FireHydrant_001/CreateArm_03/transform67` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.15346549451351166 · `r` = 0 0 -6.763271291947111 · `s` = 0.013331522132705189 0.013331522132705189 0.013331522132705187 · `scale` = 1.93

#### `/FireHydrant_001/CreateArm_03/transform68` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.15609094500541687 · `r` = 0 0 -6.763271291947111 · `s` = 0.013331522132705189 0.013331522132705189 0.013331522132705187 · `scale` = 1.93

#### `/FireHydrant_001/CreateArm_03/transform69` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.15609094500541687 · `r` = 0 0 -6.763271291947111 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 1.93

#### `/FireHydrant_001/CreateArm_03/transform70` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.14747324585914612 · `r` = 0 0 -6.763271291947111 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 2.27

#### `/FireHydrant_001/CreateArm_03/merge11` — `merge`
- inputs: 0 ← `transform62`; 1 ← `transform63`; 2 ← `transform64`; 3 ← `transform65`; 4 ← `transform66`; 5 ← `transform67`; 6 ← `transform68`; 7 ← `transform69`; 8 ← `transform70`

#### `/FireHydrant_001/CreateArm_03/skin10` — `skin`
- inputs: 0 ← `merge11`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_03/uvtexture3` — `texture`
- inputs: 0 ← `skin8`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/FireHydrant_001/CreateArm_03/convert3` — `convert`
- inputs: 0 ← `uvtexture3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_03/fuse4` — `fuse::2.0`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_03/polyfill2` — `polyfill`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/FireHydrant_001/CreateArm_03/delete5` — `delete`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_03/delete6` — `delete`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_03/uvunwrap6` — `uvunwrap`
- inputs: 0 ← `delete6`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/FireHydrant_001/CreateArm_03/merge15` — `merge`
- inputs: 0 ← `delete5`; 1 ← `uvunwrap6`

#### `/FireHydrant_001/CreateArm_03/uvtexture4` — `texture`
- inputs: 0 ← `skin9`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/FireHydrant_001/CreateArm_03/convert4` — `convert`
- inputs: 0 ← `uvtexture4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_03/fuse3` — `fuse::2.0`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_03/polyfill7` — `polyfill`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/FireHydrant_001/CreateArm_03/fuse5` — `fuse::2.0`
- inputs: 0 ← `polyfill7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_03/EdgeBev3` — `groupcreate`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 25 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/FireHydrant_001/CreateArm_03/uvtexture5` — `texture`
- inputs: 0 ← `skin10`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/FireHydrant_001/CreateArm_03/convert5` — `convert`
- inputs: 0 ← `uvtexture5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_03/reverse2` — `reverse`
- inputs: 0 ← `convert5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_001/CreateArm_03/fuse6` — `fuse::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_03/polyfill5` — `polyfill`
- inputs: 0 ← `fuse6`
- parms [defaults: consensus(n=158)]: `group` = p9-8-7-6-5-4-3-2-1-0-17-16-15-14-13-12-11-10-9 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/FireHydrant_001/CreateArm_03/EdgeBev4` — `groupcreate`
- inputs: 0 ← `polyfill5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 25 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/FireHydrant_001/CreateArm_03/polybevel3` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev4`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev4 · `grouptype` = "guess" · `offset` = ƒ`ch("../../../CoreBevelAmount") * 0.5` · `filletshape` = "round" · `divisions` = 3

#### `/FireHydrant_001/CreateArm_03/delete7` — `delete`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_03/delete8` — `delete`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_03/uvunwrap7` — `uvunwrap`
- inputs: 0 ← `delete8`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/FireHydrant_001/CreateArm_03/merge16` — `merge`
- inputs: 0 ← `delete7`; 1 ← `uvunwrap7`

#### `/FireHydrant_001/CreateArm_03/reverse4` — `reverse` [display, render]
- inputs: 0 ← `merge16`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_001/CreateArm_03/circle10` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 2 · `divs` = ƒ`ch("../../../CoreCircleDivs")` · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateArm_03/transform71` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.14747324585914612 · `r` = 0 0 ƒ`ch("../transform72/rz")` · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 2.27

#### `/FireHydrant_001/CreateArm_03/transform72` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.14747324585914612 · `r` = 0 0 16.39109163739781 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 4.12

#### `/FireHydrant_001/CreateArm_03/transform73` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.13990727066993713 · `r` = 0 0 16.39109163739781 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 4.22

#### `/FireHydrant_001/CreateArm_03/transform74` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.12210816144943237 · `r` = 0 0 16.39109163739781 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 4.22

#### `/FireHydrant_001/CreateArm_03/transform75` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.11828255653381348 · `r` = 0 0 16.39109163739781 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 4.099

#### `/FireHydrant_001/CreateArm_03/merge12` — `merge`
- inputs: 0 ← `transform71`; 1 ← `transform72`; 2 ← `transform73`; 3 ← `transform74`; 4 ← `transform75`

#### `/FireHydrant_001/CreateArm_03/color11` — `color`
- inputs: 0 ← `merge12`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateArm_03/skin11` — `skin`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_03/uvtexture6` — `texture`
- inputs: 0 ← `skin11`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/FireHydrant_001/CreateArm_03/convert6` — `convert`
- inputs: 0 ← `uvtexture6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_03/fuse8` — `fuse::2.0`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_03/polyfill9` — `polyfill`
- inputs: 0 ← `fuse8`
- parms [defaults: consensus(n=158)]: `group` = p9-8-7-6-5-4-3-2-1-0-17-16-15-14-13-12-11-10-9 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/FireHydrant_001/CreateArm_03/EdgeBev6` — `groupcreate`
- inputs: 0 ← `polyfill9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 25 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/FireHydrant_001/CreateArm_03/polybevel5` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev6`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev* · `grouptype` = "guess" · `offset` = ƒ`ch("../../../CoreBevelAmount") * 0.5` · `filletshape` = "round" · `divisions` = 3

#### `/FireHydrant_001/CreateArm_03/delete12` — `delete`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_03/delete11` — `delete`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_03/uvunwrap9` — `uvunwrap`
- inputs: 0 ← `delete11`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/FireHydrant_001/CreateArm_03/merge18` — `merge`
- inputs: 0 ← `delete12`; 1 ← `uvunwrap9`

#### `/FireHydrant_001/CreateArm_03/circle11` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 4 · `divs` = ƒ`ch("../../../CoreCircleDivs")` · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_001/CreateArm_03/transform76` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.11828255653381348 · `r` = 0 0 0 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 3.08

#### `/FireHydrant_001/CreateArm_03/transform77` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.11828255653381348 · `r` = 0 0 0 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 4.64

#### `/FireHydrant_001/CreateArm_03/transform78` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.03483442962169647 · `r` = 0 0 0 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 6.43

#### `/FireHydrant_001/CreateArm_03/merge13` — `merge`
- inputs: 0 ← `transform76`; 1 ← `transform77`; 2 ← `transform78`

#### `/FireHydrant_001/CreateArm_03/color12` — `color`
- inputs: 0 ← `merge13`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/FireHydrant_001/CreateArm_03/skin12` — `skin`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_001/CreateArm_03/uvtexture7` — `texture`
- inputs: 0 ← `skin12`
- parms [defaults: consensus(n=204)]: `uvattrib` = uv · `type` = "rowcol" · `axis` = "y" · `coord` = "vertex" · `s` = 1 1 1 · `fixseams` = "on"

#### `/FireHydrant_001/CreateArm_03/convert7` — `convert`
- inputs: 0 ← `uvtexture7`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_001/CreateArm_03/fuse7` — `fuse::2.0`
- inputs: 0 ← `convert7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_001/CreateArm_03/polyfill8` — `polyfill`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/FireHydrant_001/CreateArm_03/EdgeBev5` — `groupcreate`
- inputs: 0 ← `polyfill8`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 25 · `domaxedgeangle` = "on" · `maxedgeangle` = 91

#### `/FireHydrant_001/CreateArm_03/polybevel4` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev5`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev5 · `grouptype` = "guess" · `offset` = ƒ`ch("../../../CoreBevelAmount") * 0.5` · `filletshape` = "round" · `divisions` = 3

#### `/FireHydrant_001/CreateArm_03/delete10` — `delete`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_03/delete9` — `delete`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/FireHydrant_001/CreateArm_03/uvunwrap8` — `uvunwrap`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=702)]: `spacing` = 0

#### `/FireHydrant_001/CreateArm_03/merge17` — `merge`
- inputs: 0 ← `delete10`; 1 ← `uvunwrap8`

#### `/FireHydrant_001/CreateArm_03/merge1` — `merge`
- inputs: 0 ← `merge15`; 1 ← `EdgeBev3`; 2 ← `reverse4`; 3 ← `merge18`; 4 ← `merge17`

#### `/FireHydrant_001/CreateArm_03/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ArmOut_01

#### `/FireHydrant_001/CreateArm_03/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../ArmOut_02

#### `/FireHydrant_001/CreateArm_03/merge3` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/FireHydrant_001/CreateArm_03/groupdelete1` — `groupdelete`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FireHydrant_001/CreateArm_03/normal1` — `normal`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/FireHydrant_001/CreateArm_03/ArmOut_01` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FireHydrant_001/CreateArm_03/ArmOut_02` — `null`
- inputs: 0 ← `merge1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FireHydrant_001/CreateArm_03/output0` — `output`
- inputs: 0 ← `normal1`
- parms: `outputidx` = 0

### Network `/FireHydrant_001/CreateNutsAndBolts` (21 nodes, context Sop)


#### `/FireHydrant_001/CreateNutsAndBolts/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `ForwardAxis` = "1" · `FinalScale` = 0.2 · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/FireHydrant_001/CreateNutsAndBolts/transform8` — `xform`
- inputs: 0 ← `HardwareMaker2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/FireHydrant_001/CreateNutsAndBolts/transform9` — `xform`
- inputs: 0 ← `HardwareMaker2`
- parms [defaults: consensus(n=3618)]: `t` = -0.00264054536819458 0 -0.13996455445885658 · `r` = 0 41.67163810387876 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/FireHydrant_001/CreateNutsAndBolts/transform10` — `xform`
- inputs: 0 ← `HardwareMaker2`
- parms [defaults: consensus(n=3618)]: `t` = -0.1035281494259834 0 -0.23795111104846 · `r` = 0 47.61110838657825 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/FireHydrant_001/CreateNutsAndBolts/transform11` — `xform`
- inputs: 0 ← `HardwareMaker2`
- parms [defaults: consensus(n=3618)]: `t` = -0.24273279309272763 0 -0.23525456711649895 · `r` = 0 91.39415842398323 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/FireHydrant_001/CreateNutsAndBolts/transform12` — `xform`
- inputs: 0 ← `HardwareMaker2`
- parms [defaults: consensus(n=3618)]: `t` = -0.33974021673202515 0 -0.1351887844502926 · `r` = 0 85.44729448856576 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/FireHydrant_001/CreateNutsAndBolts/transform13` — `xform`
- inputs: 0 ← `HardwareMaker2`
- parms [defaults: consensus(n=3618)]: `t` = -0.3377302885055542 0 0.004606794565916061 · `r` = 0 86.76539325806527 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/FireHydrant_001/CreateNutsAndBolts/transform14` — `xform`
- inputs: 0 ← `HardwareMaker2`
- parms [defaults: consensus(n=3618)]: `t` = -0.23833099752664563 0 0.10192193463444707 · `r` = 0 78.26631384035225 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/FireHydrant_001/CreateNutsAndBolts/transform15` — `xform`
- inputs: 0 ← `HardwareMaker2`
- parms [defaults: consensus(n=3618)]: `t` = -0.09805817157030103 0 0.09938863292336458 · `r` = 0 83.30557868321719 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/FireHydrant_001/CreateNutsAndBolts/merge7` — `merge`
- inputs: 0 ← `transform8`; 1 ← `transform9`; 2 ← `transform10`; 3 ← `transform11`; 4 ← `transform12`; 5 ← `transform13`; 6 ← `transform14`; 7 ← `transform15`

#### `/FireHydrant_001/CreateNutsAndBolts/normal2` — `normal`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/FireHydrant_001/CreateNutsAndBolts/transform1` — `xform`
- inputs: 0 ← `HardwareMaker2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 90 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/FireHydrant_001/CreateNutsAndBolts/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateMainStem/BaseCurve_01

#### `/FireHydrant_001/CreateNutsAndBolts/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../../CreateMainStem/BaseCurve_02

#### `/FireHydrant_001/CreateNutsAndBolts/merge1` — `merge`
- inputs: 0 ← `object_merge1`; 1 ← `object_merge2`

#### `/FireHydrant_001/CreateNutsAndBolts/skin1` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/FireHydrant_001/CreateNutsAndBolts/carve1` — `carve`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=386)]: `firstu` = "off" · `domainu1` = 0 · `secondu` = "off" · `domainu2` = 0.75 · `firstv` = "on" · `domainv1` = 0.5 · `secondv` = "off" · `domainv2` = 0.75 · `onlybreakpoints` = "off" "off" · `allubreakpoints` = "off"

#### `/FireHydrant_001/CreateNutsAndBolts/resample1` — `resample`
- inputs: 0 ← `carve1`
- parms [defaults: consensus(n=443)]: `edge` = "off" · `dolength` = "off" · `length` = 0.1 · `dosegs` = "on" · `segs` = 8

#### `/FireHydrant_001/CreateNutsAndBolts/attribwrangle1` — `attribwrangle`
- inputs: 0 ← `resample1`
- parms: `snippet` = "@N = {0.0, 1.0, 0.0};" · `bindings` = 0 · `groupbindings` = 0

#### `/FireHydrant_001/CreateNutsAndBolts/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `attribwrangle1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/FireHydrant_001/CreateNutsAndBolts/output0` — `output` [display, render]
- inputs: 0 ← `copytopoints1`
- parms: `outputidx` = 0

### Network `/FireHydrant_003` (14 nodes, context Sop)


#### `/FireHydrant_003/subnet4` — `subnet`

#### `/FireHydrant_003/subnet5` — `subnet`

#### `/FireHydrant_003/subnet12` — `subnet`

#### `/FireHydrant_003/subnet6` — `subnet`

#### `/FireHydrant_003/subnet11` — `subnet`

#### `/FireHydrant_003/subnet8` — `subnet`

#### `/FireHydrant_003/subnet10` — `subnet` [display, render, template]

#### `/FireHydrant_003/merge3` — `merge`
- inputs: 0 ← `subnet4`; 1 ← `subnet5`; 2 ← `subnet12`; 3 ← `subnet6`; 4 ← `subnet11`; 5 ← `subnet8`; 6 ← `subnet10`

#### `/FireHydrant_003/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "intrinsic" · `padding` = 4 · `paddingboundary` = "off" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

#### `/FireHydrant_003/groupdelete1` — `groupdelete`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/FireHydrant_003/attribdelete1` — `attribdelete`
- inputs: 0 ← `groupdelete1`
- parms: `ptdel` = Cd · `dtldel` = *

#### `/FireHydrant_003/transform2` — `xform`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/FireHydrant_003/transform1` — `xform`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` ƒ`ch("sy")` · `scale` = 1

#### `/FireHydrant_003/output0` — `output` [bypass]
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/FireHydrant_003/subnet4` (11 nodes, context Sop)


#### `/FireHydrant_003/subnet4/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet4/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -6.950368881225586 8.100035667419434 6.999051570892334 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.129

#### `/FireHydrant_003/subnet4/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -7.1313862800598145 8.100035667419434 6.999051570892334 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0.129

#### `/FireHydrant_003/subnet4/merge2` — `merge`
- inputs: 0 ← `transform1`; 1 ← `transform2`

#### `/FireHydrant_003/subnet4/skin2` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/FireHydrant_003/subnet4/convert2` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet4/polyfill4` — `polyfill`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=158)]: `group` = p3-4-5-6-7-8-9-10-11-0-1-2-3 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_003/subnet4/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyfill4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_003/subnet4/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=259)]: `group` = p6-5-4-3-2-1-0-11-10-9-8-7-6 · `grouptype` = "edges" · `offset` = 0.024 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_003/subnet4/group2` — `groupcreate`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p21-28 p45-69-9-52-28 p45-44 p43-44 p45-46-47-36-37-38-39-40-41-42-43" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_003/subnet4/uvflatten2` — `uvflatten::3.0` [display, render]
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = group2 · `alignments` = 2 · `layoutseamgroup` = group2 · `lalignments` = 2 · `align_group0` = "0v0-1 2v0-1 4v0-1 6v0-1 8v0-1 10v0-1 12v0-1 14v0-1 16v0-1 18v0-1 20v0-1 22v0-1 48v0-1 49v0 49v3 50v0 50v3 51v0-1 52v0 52v3 53v0-1 54v0 54v3 55v0-1 56v0 56v3 57v0-1 58v0 58v3 59v0-1 " · `align_axis0` = "uaxis" · `align_group1` = "0v0 0v3 1v0 1v3 2v1-2 3v1-2 24v1-2 25v1-2 46v0 46v3 47v0 47v3 53v1-2 54v2-3 " · `align_axis1` = "vaxis" · `lalign_group0` = "0v0-1 2v0-1 4v0-1 6v0-1 8v0-1 10v0-1 12v0-1 14v0-1 16v0-1 18v0-1 20v0-1 22v0-1 48v0-1 49v0 49v3 50v0 50v3 51v0-1 52v0 52v3 53v0-1 54v0 54v3 55v0-1 56v0 56v3 57v0-1 58v0 58v3 59v0-1 " · `lalign_axis0` = "uaxis" · `lalign_group1` = "0v0 0v3 1v0 1v3 2v1-2 3v1-2 24v1-2 25v1-2 46v0 46v3 47v0 47v3 53v1-2 54v2-3 " · `lalign_axis1` = "vaxis"

### Network `/FireHydrant_003/subnet5` (8 nodes, context Sop)


#### `/FireHydrant_003/subnet5/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 5 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet5/transform3` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = -7.1222124099731445 8.109889030456543 6.994194984436035 · `r` = 30.737993248247935 0 0 · `s` = 3.2037157941681893 3.2037157941681893 3.2037157941681897 · `scale` = 0.129

#### `/FireHydrant_003/subnet5/transform4` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = -0.4582943916320801 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/FireHydrant_003/subnet5/transform5` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = -0.4582943916320801 0 0 · `r` = 0 0 0 · `s` = 1.0220326622547269 1.0220326622547269 1.0220326622547269 · `scale` = 1.31 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/FireHydrant_003/subnet5/transform6` — `xform`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=3618)]: `t` = -0.6489987373352051 0 0 · `r` = 0 0 0 · `s` = 1.0220326622547269 1.0220326622547269 1.0220326622547269 · `scale` = 1.31 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ`

#### `/FireHydrant_003/subnet5/merge1` — `merge`
- inputs: 0 ← `transform3`; 1 ← `transform4`; 2 ← `transform5`; 3 ← `transform6`

#### `/FireHydrant_003/subnet5/subnet1` — `subnet`
- inputs: 0 ← `merge1`

#### `/FireHydrant_003/subnet5/uvunwrap1` — `uvunwrap` [display, render]
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

### Network `/FireHydrant_003/subnet5/subnet1` (11 nodes, context Sop)


#### `/FireHydrant_003/subnet5/subnet1/skin1` — `skin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_003/subnet5/subnet1/convert1` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet5/subnet1/edit2` — `edit`
- inputs: 0 ← `convert1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 3-4 · `grouptype` = "points" · `t` = 0.018683433532714844 0 0 · `s` = 1 1 1 · `p` = -7.164607048034668 7.771432399749756 6.9282684326171875 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet5/subnet1/polyfill1` — `polyfill`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=158)]: `group` = p0-1-2-3-4-0 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_003/subnet5/subnet1/polyfill2` — `polyfill`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=158)]: `group` = p1-0-4-3-2-1 · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_003/subnet5/subnet1/edit3` — `edit`
- inputs: 0 ← `polyfill2`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = p3-2-1-0-4-3 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -7.1417765617370605 8.125462532043457 7.017325401306152 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet5/subnet1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=259)]: `group` = p3-2-1-0-4-3 · `grouptype` = "edges" · `offset` = 0.04 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_003/subnet5/subnet1/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=259)]: `group` = "p6-24 p7-20 p8-21 p23-5 p9-22 p11-16 p15-10 p16-15 p12-17 p13-18 p14-19 p15-19 p11-12-13-14-10-11 p7-6-5-9-8-7 p24-34-1-37-27 p20-30-2-36-26 p21-31-3-35-25 p22-32-4-39-29 p23-33-0-38-28" · `grouptype` = "edges" · `offset` = 0.027 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "off"

#### `/FireHydrant_003/subnet5/subnet1/polyfill3` — `polyfill`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=158)]: `group` = p104-101-16-100-117-15-116-113-19-112-109-18-108-105-17-104 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_003/subnet5/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_003/subnet5/subnet1/polybevel3` — `polybevel::2.0` [display, render]
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = p101-104-17-105-108-18-109-112-19-113-116-15-117-100-16-101 · `grouptype` = "edges" · `offset` = 0.015 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

### Network `/FireHydrant_003/subnet12` (16 nodes, context Sop)


#### `/FireHydrant_003/subnet12/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet12/transform7` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -7.938698768615723 8.116252899169922 6.9817352294921875 · `r` = 8.718030994989741 0 0 · `s` = 1 1 1 · `scale` = 0.522

#### `/FireHydrant_003/subnet12/transform8` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -8.265134334564209 8.116252899169922 6.9817352294921875 · `r` = 8.718030994989741 0 0 · `s` = 1 1 1 · `scale` = 0.522

#### `/FireHydrant_003/subnet12/merge4` — `merge`
- inputs: 0 ← `transform7`; 1 ← `transform8`

#### `/FireHydrant_003/subnet12/circle4` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet12/transform9` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = -7.938698768615723 8.116252899169922 6.9817352294921875 · `r` = 8.718030994989741 0 0 · `s` = 0.6075967240294325 0.6075967240294324 0.6075967240294324 · `scale` = 0.522

#### `/FireHydrant_003/subnet12/transform10` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = -7.763242244720459 8.116252899169922 6.9817352294921875 · `r` = 8.718030994989741 0 0 · `s` = 0.6075967240294325 0.6075967240294324 0.6075967240294324 · `scale` = 0.522

#### `/FireHydrant_003/subnet12/merge5` — `merge`
- inputs: 0 ← `transform9`; 1 ← `transform10`

#### `/FireHydrant_003/subnet12/skin3` — `skin`
- inputs: 0 ← `merge5`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/FireHydrant_003/subnet12/convert3` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet12/skin4` — `skin`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/FireHydrant_003/subnet12/convert4` — `convert`
- inputs: 0 ← `skin4`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet12/reverse1` — `reverse`
- inputs: 0 ← `convert3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_003/subnet12/polyfill1` — `polyfill`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/FireHydrant_003/subnet12/polyfill2` — `polyfill`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/FireHydrant_003/subnet12/merge6` — `merge` [display, render]
- inputs: 0 ← `polyfill1`; 1 ← `polyfill2`

### Network `/FireHydrant_003/subnet6` (9 nodes, context Sop)


#### `/FireHydrant_003/subnet6/circle5` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet6/transform11` — `xform`
- inputs: 0 ← `circle5`
- parms [defaults: consensus(n=3618)]: `t` = -8.265134334564209 8.116252899169922 6.9817352294921875 · `r` = 8.718030994989741 0 0 · `s` = 1 1 1 · `scale` = 0.222

#### `/FireHydrant_003/subnet6/transform12` — `xform`
- inputs: 0 ← `circle5`
- parms [defaults: consensus(n=3618)]: `t` = -8.265134334564209 8.116252899169922 6.9817352294921875 · `r` = 8.718030994989741 0 0 · `s` = 1 1 1 · `scale` = 0.688

#### `/FireHydrant_003/subnet6/transform13` — `xform`
- inputs: 0 ← `circle5`
- parms [defaults: consensus(n=3618)]: `t` = -8.472313404083252 8.116252899169922 6.9817352294921875 · `r` = 8.718030994989741 0 0 · `s` = 1 1 1 · `scale` = 0.688

#### `/FireHydrant_003/subnet6/transform14` — `xform`
- inputs: 0 ← `circle5`
- parms [defaults: consensus(n=3618)]: `t` = -8.472313404083252 8.116252899169922 6.9817352294921875 · `r` = 8.718030994989741 0 0 · `s` = 1 1 1 · `scale` = 0.592

#### `/FireHydrant_003/subnet6/merge7` — `merge`
- inputs: 0 ← `transform11`; 1 ← `transform12`; 2 ← `transform13`; 3 ← `transform14`

#### `/FireHydrant_003/subnet6/skin5` — `skin`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_003/subnet6/convert6` — `convert`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 5 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet6/polybevel1` — `polybevel::2.0` [display, render]
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=259)]: `group` = "p47-48-49-50-51-52-53-54-55-56-57-58-59-60-61-62-63-64-65-66-67-68-69-70-71-36-37-38-39-40-41-42-43-44-45-46-47 p84-85-86-87-88-89-90-91-92-93-94-95-96-97-98-99-100-101-102-103-104-105-106-107-72-73-74-75-76-77-78-79-80-81-82-83-84" · `grouptype` = "edges" · `offset` = 0.02 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

### Network `/FireHydrant_003/subnet11` (8 nodes, context Sop)


#### `/FireHydrant_003/subnet11/subnet7` — `subnet`

#### `/FireHydrant_003/subnet11/subnet9` — `subnet`

#### `/FireHydrant_003/subnet11/merge1` — `merge`
- inputs: 0 ← `subnet9`; 1 ← `subnet7`

#### `/FireHydrant_003/subnet11/knife1` — `knife`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -10.243010520935059 0.6964326500892639 7.032163619995117 · `dir` = -1 6.123234262925839e-17 0

#### `/FireHydrant_003/subnet11/knife2` — `knife`
- inputs: 0 ← `knife1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -10.497298240661621 0.6902304887771606 7.032163619995117 · `dir` = -1 6.123234262925839e-17 0

#### `/FireHydrant_003/subnet11/knife3` — `knife`
- inputs: 0 ← `knife2`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -10.365169525146484 2.8094372749328613 7.032163619995117 · `dir` = 6.123234262925839e-17 1 0

#### `/FireHydrant_003/subnet11/knife4` — `knife`
- inputs: 0 ← `knife3`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -10.365169525146484 1.8211995363235474 7.032163619995117 · `dir` = 6.123234262925839e-17 1 0

#### `/FireHydrant_003/subnet11/output0` — `output` [display, render]
- inputs: 0 ← `knife4`
- parms: `outputidx` = 0

### Network `/FireHydrant_003/subnet11/subnet7` (24 nodes, context Sop)


#### `/FireHydrant_003/subnet11/subnet7/circle6` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 8 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet11/subnet7/transform14` — `xform`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=3618)]: `t` = -8.472313404083252 8.116252899169922 6.9817352294921875 · `r` = -49.3567 0 0 · `s` = 1 1 1 · `scale` = 0.71

#### `/FireHydrant_003/subnet11/subnet7/transform15` — `xform`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=3618)]: `t` = -9.26442003250122 8.116252899169922 6.9817352294921875 · `r` = ƒ`ch("../transform14/rx")` 0 0 · `s` = 1 1 1 · `scale` = 0.96

#### `/FireHydrant_003/subnet11/subnet7/edit2` — `edit`
- inputs: 0 ← `transform15`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 6 · `grouptype` = "points" · `t` = 0.14963436126708984 0 0 · `s` = 1 1 1 · `p` = -9.264419555664063 7.490959167480469 7.710163116455078 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/merge8` — `merge`
- inputs: 0 ← `transform14`; 1 ← `edit2`

#### `/FireHydrant_003/subnet11/subnet7/subnet3` — `subnet`
- inputs: 0 ← `merge8`

#### `/FireHydrant_003/subnet11/subnet7/polybridge1` — `polybridge`
- inputs: 0 ← `subnet3`
- parms [defaults: consensus(n=157)]: `divisions` = 4 · `spinetype` = "curved" · `srcgroup` = "p115-70 p41-115 p108-41 p28-108" · `srcnscale` = 0.5 · `dstgroup` = p71-129-34-122-29 · `dstnscale` = 0.5

#### `/FireHydrant_003/subnet11/subnet7/edit4` — `edit`
- inputs: 0 ← `polybridge1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = "132 137 142" · `grouptype` = "points" · `t` = 0 -0.08417129516601563 0 · `s` = 1 1 1 · `p` = -10.381094932556152 9.652070045471191 6.991395950317383 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/fuse1` — `fuse::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_003/subnet11/subnet7/fuse3` — `fuse::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=879)]: `querygroup` = "p75-20 p7-86 p15-75 p11-3 p16-17 p28-16 p11-17-18-29-122-34-129-71-60-59 p70-58-59-53-45 p49-93-57-82-62 p70-115-41-108-28 p53-54-55-56-92" · `deldegenpoints` = "on"

#### `/FireHydrant_003/subnet11/subnet7/edit6` — `edit`
- inputs: 0 ← `fuse3`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 87 · `grouptype` = "points" · `t` = 0.013207435607910156 -0.020219802856445313 -0.03992748260498047 · `s` = 1 1 1 · `p` = -8.911359786987305 7.179245471954346 7.0945892333984375 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/fuse5` — `fuse::2.0`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_003/subnet11/subnet7/group1` — `groupcreate`
- inputs: 0 ← `fuse5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p53-59-127-128-129-17 p7-15-14-13-12-11-10-9-8-15 p49-57-82-62 p57-56-55-54-53-52-51-50-57 p17-16-28-102-41-109-70-58-59-60-71-123-34-116-29-18-17" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_003/subnet11/subnet7/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = group1 · `alignments` = 3 · `layoutseamgroup` = group1 · `lalignments` = 3 · `align_group0` = "10v0-1 11v1-2 29v1-2 32v0-1 39v0-1 40v2-3 41v0 41v3 42v0 42v3 43v0 43v3 44v0 44v3 45v2-3 46v2-3 48v1-2 49v1-2 51v1-2 52v0-1 56v0-1 57v2-3 58v2-3 59v0-1 68v0-1 69v2-3 70v2-3 71v0-1 80v0-1 81v2-3 82v2-3 83v0-1 92v0-1 93v2-3 94v2-3 95v0-1 " · `align_axis0` = "uaxis" · `align_group1` = "7v2-3 8v2-3 15v1-2 16v0 16v3 27v1-2 28v1-2 35v2-3 36v0-1 66v0-1 67v2-3 78v0-1 79v2-3 90v0-1 91v2-3 102v0-1 103v2-3 " · `align_axis1` = "uaxis" · `align_group2` = "10v2-3 11v0 11v3 32v2-3 39v2-3 42v1-2 43v1-2 44v1-2 45v0-1 56v2-3 57v0-1 68v2-3 69v0-1 80v2-3 81v0-1 92v2-3 93v0-1 " · `align_axis2` = "uaxis" · `lalign_group0` = "10v0-1 11v1-2 29v1-2 32v0-1 39v0-1 40v2-3 41v0 41v3 42v0 42v3 43v0 43v3 44v0 44v3 45v2-3 46v2-3 48v1-2 49v1-2 51v1-2 52v0-1 56v0-1 57v2-3 58v2-3 59v0-1 68v0-1 69v2-3 70v2-3 71v0-1 80v0-1 81v2-3 82v2-3 83v0-1 92v0-1 93v2-3 94v2-3 95v0-1 " · `lalign_axis0` = "uaxis" · `lalign_group1` = "7v2-3 8v2-3 15v1-2 16v0 16v3 27v1-2 28v1-2 35v2-3 36v0-1 66v0-1 67v2-3 78v0-1 79v2-3 90v0-1 91v2-3 102v0-1 103v2-3 " · `lalign_axis1` = "uaxis" · `lalign_group2` = "10v2-3 11v0 11v3 32v2-3 39v2-3 42v1-2 43v1-2 44v1-2 45v0-1 56v2-3 57v0-1 68v2-3 69v0-1 80v2-3 81v0-1 92v2-3 93v0-1 " · `lalign_axis2` = "uaxis"

#### `/FireHydrant_003/subnet11/subnet7/null1` — `null`
- inputs: 0 ← `uvflatten1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/FireHydrant_003/subnet11/subnet7/fuse6` — `fuse::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_003/subnet11/subnet7/edit7` — `edit`
- inputs: 0 ← `fuse6`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 71 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -11.37725830078125 9.26137924194336 7.857883930206299 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/fuse7` — `fuse::2.0`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=879)]: `tol3d` = 0.01 · `deldegenpoints` = "on"

#### `/FireHydrant_003/subnet11/subnet7/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `fuse7`
- parms [defaults: consensus(n=259)]: `group` = "p28-16-17-18-29-116-34-123-71 p70-109-41-102-28 p71-60-59-58-70" · `grouptype` = "edges" · `offset` = 0.12 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_003/subnet11/subnet7/polybevel6` — `polybevel::2.0`
- inputs: 0 ← `polybevel5`
- parms [defaults: consensus(n=259)]: `group` = "p134-133-167-168-134 p167-16-28-168 p135-134 p168-169-135 p28-102-169 p136-135 p169-170-136 p102-41-170 p137-136 p170-171-137 p41-109-171 p138-137 p171-172-138 p109-70-172 p139-138 p172-173-139 p70-58-173 p140-139 p173-174-140 p58-59-174 p141-140 p174-176-141 p59-175-176-213-179-141 p175-177-213-180-178-179 p177-60-180 p142-181-214-183-142 p181-178 p180-214-184-182-183 p60-184 p143-142 p183-185-143 p182-71-185 p144-143 p185-186-144 p71-123-186 p145-144 p186-187-145 p123-34-187 p146-145 p187-188-146 p34-116-188 p147-146 p188-189-147 p116-29-189 p148-147 p189-190-148 p29-18-190 p149-148 p190-191-149 p18-17-191 p133-149 p191-167 p17-16 p151-150-192-193-151 p192-28 p16-193 p152-151 p193-194-152 p17-194 p153-152 p194-195-153 p18-195 p154-153 p195-196-154 p29-196 p155-154 p196-197-155 p116-197 p156-155 p197-198-156 p34-198 p157-156 p198-199-157 p123-199 p158-157 p199-200-158 p71-200 p159-158 p200-201-159 p182-201-215-203-159 p184-215-204-202-203 p60-204 p160-205-216-206-160 p205-202 p204-216-177 p175-206 p161-160 p206-207-161 p59-207 p162-161 p207-208-162 p58-208 p163-162 p208-209-163 p70-209 p164-163 p209-210-164 p109-210 p165-164 p210-211-165 p41-211 p166-165 p211-212-166 p102-212 p150-166 p212-192" · `grouptype` = "edges" · `offset` = 0 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/FireHydrant_003/subnet11/subnet7/polybevel7` — `polybevel::2.0` [display, render]
- inputs: 0 ← `polybevel6`
- parms [defaults: consensus(n=259)]: `group` = "p55-54 p56-55 p54-53 p57-56 p53-52-51-50-57 p8-9-10-11-12-13-14-15-8" · `grouptype` = "edges" · `offset` = 0.04 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/FireHydrant_003/subnet11/subnet7/knife1` — `knife`
- parms [defaults: consensus(n=1007)]: `knifeop` = "below" · `origin` = 0 0 0 · `dir` = 1 0 0

#### `/FireHydrant_003/subnet11/subnet7/blast1` — `blast`
- parms [defaults: consensus(n=1024)]: `group` = "0-2 7 10-11 13-15 19-21 26-27 30-31 33-35 40-41 44-45 47 51-54 56-79 104-111" · `negate` = "off"

#### `/FireHydrant_003/subnet11/subnet7/mirror1` — `mirror`
- inputs: 0 ← `blast1`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = -8.210649490356445 9.399225234985352 6.908251762390137 · `dir` = 0 0 1 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

### Network `/FireHydrant_003/subnet11/subnet7/subnet3` (12 nodes, context Sop)


#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2` — `subnet`
- inputs: 0 ← `(0)`

#### `/FireHydrant_003/subnet11/subnet7/subnet3/mirror1` — `mirror`
- inputs: 0 ← `subnet2`
- parms: `group` = "" · `operation` = "all" · `dirtype` = "direction" · `t` = 0 0 0 · `r` = 0 0 0 · `origin` = -10.38534164428711 9.320009231567383 8.111212730407715 · `dir` = 1 0 0 · `dist` = 0 · `reversenml` = "reverse" · `keepOriginal` = "on" · `consolidatepts` = "on" · `consolidatetol` = 9.999999747378752e-5 · `consolidateunshared` = "on" · `createoutputgroup` = "off" · `outputgroup` = mirror

#### `/FireHydrant_003/subnet11/subnet7/subnet3/edit3` — `edit`
- inputs: 0 ← `mirror1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "" · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/fuse1` — `fuse::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/knife1` — `knife`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -10.453051567077637 5.959339141845703 0 · `dir` = 0 1 0

#### `/FireHydrant_003/subnet11/subnet7/subnet3/edit4` — `edit`
- inputs: 0 ← `knife1`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 39 · `grouptype` = "points" · `t` = 0 0 -0.005860805511474609 · `s` = 1 1 1 · `p` = -10.376367568969727 8.03652572631836 5.556121826171875 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/knife2` — `knife`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=1007)]: `knifeop` = "both" · `origin` = -10.453051567077637 7.179245471954346 0 · `dir` = 0 1 0

#### `/FireHydrant_003/subnet11/subnet7/subnet3/edit5` — `edit`
- inputs: 0 ← `knife2`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = "38 98" · `grouptype` = "points" · `t` = 0 0 -0.019 · `s` = 1 1 1 · `p` = 0 0 0 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/polysplit1` — `polysplit::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=744)]: `splitloc` = 24e3:0.533293 · `pathtype` = "quadcut"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/polysplit2` — `polysplit::2.0`
- inputs: 0 ← `polysplit1`
- parms [defaults: consensus(n=744)]: `splitloc` = 62e0:0.411482 · `pathtype` = "quadcut"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/polysplit3` — `polysplit::2.0`
- inputs: 0 ← `polysplit2`
- parms [defaults: consensus(n=744)]: `splitloc` = 52e1:0.462957 · `pathtype` = "quadcut"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/polysplit4` — `polysplit::2.0` [display, render]
- inputs: 0 ← `polysplit3`
- parms [defaults: consensus(n=744)]: `splitloc` = 40e2:0.606549 · `pathtype` = "quadcut"

### Network `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2` (18 nodes, context Sop)


#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/skin6` — `skin`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=346)]: `force` = "off" · `orderv` = 4 · `polys` = "on"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/convert5` — `convert`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `convert5`
- parms [defaults: consensus(n=2149)]: `group` = p12-11-10 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0.37886810302734375 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/edit3` — `edit`
- inputs: 0 ← `polyextrude1`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = "16 18" · `grouptype` = "points" · `t` = 0 -0.060194969177246094 0 · `s` = 1 1 1 · `p` = -9.267976760864258 9.400372505187988 6.9301676750183105 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=2149)]: `group` = "p15-14 p8-15" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.5802221298217773 -4.152984142303467 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/edit4` — `edit`
- inputs: 0 ← `polyextrude2`
- extra files (locked/stashed data?): edit4.gdelta
- parms [defaults: consensus(n=786)]: `group` = 21 · `grouptype` = "points" · `t` = -0.005938529968261719 0 0 · `s` = 1 1 1 · `p` = -8.439098358154297 2.9626576900482178 6.356441497802734 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `edit4`
- parms [defaults: consensus(n=2149)]: `group` = p8-21 · `dist` = 0.5817373394966125 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/edit5` — `edit`
- inputs: 0 ← `polyextrude3`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 19 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -8.495054244995117 3.0657918453216553 7.710163116455078 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2149)]: `group` = p19-14 · `dist` = 0.9500750303268433 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/edit6` — `edit`
- inputs: 0 ← `polyextrude4`
- extra files (locked/stashed data?): edit6.gdelta
- parms [defaults: consensus(n=786)]: `group` = 24 · `grouptype` = "points" · `t` = 0.21952438354492188 0 0 · `s` = 1 1 1 · `p` = -9.418866157531738 7.478727340698242 8.094932556152344 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `edit6`
- parms [defaults: consensus(n=2149)]: `group` = p8-9-10-16 · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0.017 -0.006800651550292969 -0.574805736541748 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/edit7` — `edit`
- inputs: 0 ← `polyextrude5`
- extra files (locked/stashed data?): edit7.gdelta
- parms [defaults: consensus(n=786)]: `group` = 29 · `grouptype` = "points" · `t` = 0 -0.06266117095947266 0 · `s` = 1 1 1 · `p` = -9.219489097595215 9.33337688446045 5.953721046447754 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/polyextrude6` — `polyextrude::2.0`
- inputs: 0 ← `edit7`
- parms [defaults: consensus(n=2149)]: `group` = "p12-18 p13-12 p14-13" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = 0 0 0.4358530044555664 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/edit8` — `edit`
- inputs: 0 ← `polyextrude6`
- extra files (locked/stashed data?): edit8.gdelta
- parms [defaults: consensus(n=786)]: `group` = 32 · `grouptype` = "points" · `t` = -0.008994102478027344 0 -0.04542350769042969 · `s` = 1 1 1 · `p` = -9.264419555664063 8.189180374145508 8.052233695983887 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/polyextrude7` — `polyextrude::2.0`
- inputs: 0 ← `edit8`
- parms [defaults: consensus(n=2149)]: `group` = "p25-24 p33-32-31-30" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -10.385248661041258 0 0.2564516067504883 · `scale` = 0 1 1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/edit9` — `edit`
- inputs: 0 ← `polyextrude7`
- extra files (locked/stashed data?): edit9.gdelta
- parms [defaults: consensus(n=786)]: `group` = 37 · `grouptype` = "points" · `t` = 0 0 -0.002288818359375 · `s` = 1 1 1 · `p` = -10.38534164428711 8.844680786132813 8.185420036315918 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/polyextrude8` — `polyextrude::2.0`
- inputs: 0 ← `edit9`
- parms [defaults: consensus(n=2149)]: `group` = "p23-22 p27-26 p28-27 p29-28" · `dist` = 0 · `inset` = 0 · `xformfront` = "on" · `xformspace` = "global" · `translate` = -10.334275245666504 0 -0.4273185729980469 · `scale` = 0 1 1 · `outputfront` = "off" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/FireHydrant_003/subnet11/subnet7/subnet3/subnet2/edit10` — `edit` [display, render]
- inputs: 0 ← `polyextrude8`
- extra files (locked/stashed data?): edit10.gdelta
- parms [defaults: consensus(n=786)]: `group` = 18 · `grouptype` = "points" · `t` = 0 0 0 · `s` = 1 1 1 · `p` = -9.338506698608398 9.340177536010742 7.607028484344482 · `leadislandhint` = "" · `distmetric` = "surface"

### Network `/FireHydrant_003/subnet11/subnet9` (12 nodes, context Sop)


#### `/FireHydrant_003/subnet11/subnet9/circle9` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet11/subnet9/transform22` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -10.349324479699135 0.15548646450042725 7.032163143157959 · `r` = 0 0 0 · `s` = 2.646662846824328 2.646662846824328 2.646662846824328 · `scale` = 1

#### `/FireHydrant_003/subnet11/subnet9/transform23` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -10.349324479699135 0.25535857677459717 7.032163143157959 · `r` = 0 0 0 · `s` = 1.6783491071105412 1.6783491071105412 1.6783491071105412 · `scale` = 1

#### `/FireHydrant_003/subnet11/subnet9/transform24` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = -10.349324479699135 2.8991134762763977 6.998565673828125 · `r` = 0 0 0 · `s` = 1.988745896572211 1.9574326191006453 2.013865012589206 · `scale` = 1

#### `/FireHydrant_003/subnet11/subnet9/merge12` — `merge`
- inputs: 0 ← `transform22`; 1 ← `transform23`; 2 ← `transform24`

#### `/FireHydrant_003/subnet11/subnet9/skin6` — `skin`
- inputs: 0 ← `merge12`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_003/subnet11/subnet9/convert8` — `convert`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet11/subnet9/edit5` — `edit`
- inputs: 0 ← `convert8`
- extra files (locked/stashed data?): edit5.gdelta
- parms [defaults: consensus(n=786)]: `group` = 40 · `grouptype` = "points" · `t` = -0.3732328414916992 -0.06602120399475098 -0.10125732421875 · `s` = 1 1 1 · `p` = -10.003134727478027 2.899113416671753 5.021966457366943 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet11/subnet9/group4` — `groupcreate`
- inputs: 0 ← `edit5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p18-0 p18-36" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_003/subnet11/subnet9/uvflatten4` — `uvflatten::3.0`
- inputs: 0 ← `group4`
- parms [defaults: consensus(n=172)]: `method` = "scp" · `seamgroup` = group4 · `alignments` = 1 · `layoutseamgroup` = group4 · `lalignments` = 0 · `align_group0` = "0v2-3 1v2-3 2v2-3 3v2-3 4v2-3 5v2-3 6v2-3 7v2-3 8v2-3 9v2-3 10v2-3 11v2-3 12v2-3 13v2-3 14v2-3 15v2-3 16v2-3 17v2-3 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 24v0-1 25v0-1 26v0-1 27v0-1 28v0-1 29v0-1 30v0-1 31v0-1 32v0-1 33v0-1 34v0-1 35v0-1 " · `align_axis0` = "uaxis"

#### `/FireHydrant_003/subnet11/subnet9/reverse1` — `reverse` [display, render]
- inputs: 0 ← `uvflatten4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_003/subnet11/subnet9/output0` — `output`
- inputs: 0 ← `reverse1`
- parms: `outputidx` = 0

### Network `/FireHydrant_003/subnet8` (20 nodes, context Sop)


#### `/FireHydrant_003/subnet8/circle7` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet8/transform16` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -10.392312049865723 9.4019136428833 6.879236221313477 · `r` = 0 0 0 · `s` = 0.9066736970000994 0.9066736970000994 0.9066736970000994 · `scale` = 1

#### `/FireHydrant_003/subnet8/transform17` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -10.392312049865723 9.693286895751953 6.879236221313477 · `r` = 0 0 0 · `s` = 0.9066736970000994 0.9066736970000994 0.9066736970000994 · `scale` = 1

#### `/FireHydrant_003/subnet8/transform18` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -10.392312049865723 9.693286895751953 6.879236221313477 · `r` = 0 0 0 · `s` = 0.6384569340943741 0.6384569340943741 0.6384569340943741 · `scale` = 1

#### `/FireHydrant_003/subnet8/transform19` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -10.392312049865723 9.849276542663574 6.879236221313477 · `r` = 0 0 0 · `s` = 0.2164989173129496 0.2164989173129496 0.2164989173129496 · `scale` = 1

#### `/FireHydrant_003/subnet8/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "poly" · `size` = 1 1 1 · `t` = 0 0 0 · `divrate` = 4 4 4

#### `/FireHydrant_003/subnet8/transform20` — `xform`
- inputs: 0 ← `box1`
- parms [defaults: consensus(n=3618)]: `t` = -10.379084587097168 9.849276542663574 6.90893030166626 · `r` = 0 23.88773062611209 0 · `s` = 0.2299869878585324 0.2299869878585324 0.2299869878585324 · `scale` = 3.06

#### `/FireHydrant_003/subnet8/edit3` — `edit`
- inputs: 0 ← `transform20`
- extra files (locked/stashed data?): edit3.gdelta
- parms [defaults: consensus(n=786)]: `group` = 0-3 · `grouptype` = "points" · `t` = 0 0.34769630432128906 0 · `s` = 1 1 1 · `p` = -10.379084587097168 9.497396469116211 6.90893030166626 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/FireHydrant_003/subnet8/transform21` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = -10.392312049865723 9.84928 6.879236221313477 · `r` = 0 0 0 · `s` = 0.6384569340943741 0.6384569340943741 0.6384569340943741 · `scale` = 1

#### `/FireHydrant_003/subnet8/merge10` — `merge`
- inputs: 0 ← `transform16`; 1 ← `transform17`; 2 ← `transform18`; 3 ← `transform21`; 4 ← `transform19`

#### `/FireHydrant_003/subnet8/skin1` — `skin`
- inputs: 0 ← `merge10`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_003/subnet8/convert7` — `convert`
- inputs: 0 ← `skin1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet8/reverse1` — `reverse`
- inputs: 0 ← `convert7`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_003/subnet8/polybevel9` — `polybevel::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=259)]: `group` = "p67-66-65-64-63-62-61-60-59-58-57-56-55-54-71-70-69-68-67 p29-30-31-32-33-34-35-18-19-20-21-22-23-24-25-26-27-28-29" · `grouptype` = "edges" · `offset` = 0.075 · `filletshape` = "round" · `divisions` = 3 · `allowvertexsplits` = "on"

#### `/FireHydrant_003/subnet8/group3` — `groupcreate`
- inputs: 0 ← `polybevel9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p45-69-141-148-76-27-106-178-183-111-9 p69-70-71-54-55-56-57-58-59-60-61-62-63-64-65-66-67-68-69 p27-28-29-30-31-32-33-34-35-18-19-20-21-22-23-24-25-26-27 p110-111-112-113-114-115-116-117-118-119-120-121-122-123-124-125-108-109-110" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/FireHydrant_003/subnet8/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = group3 · `alignments` = 0 · `layoutseamgroup` = group3 · `lalignments` = 0

#### `/FireHydrant_003/subnet8/polybevel8` — `polybevel::2.0`
- inputs: 0 ← `edit3`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = 0.03 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_003/subnet8/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polybevel8`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/FireHydrant_003/subnet8/merge11` — `merge`
- inputs: 0 ← `uvflatten3`; 1 ← `uvunwrap2`

#### `/FireHydrant_003/subnet8/output0` — `output` [display, render]
- inputs: 0 ← `merge11`
- parms: `outputidx` = 0

### Network `/FireHydrant_003/subnet10` (58 nodes, context Sop)


#### `/FireHydrant_003/subnet10/circle10` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 5 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet10/transform25` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 10.701056480407715 · `r` = 0 0 24.369237950558283 · `s` = 0.8170419542040688 0.8170419542040688 0.8170419542040688 · `scale` = 0.55

#### `/FireHydrant_003/subnet10/transform26` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 10.268228530883789 · `r` = 0 0 24.369237950558283 · `s` = 0.8170419542040688 0.8170419542040688 0.8170419542040688 · `scale` = 0.55

#### `/FireHydrant_003/subnet10/transform27` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 10.201879501342773 · `r` = 0 0 24.369237950558283 · `s` = 0.8170419542040688 0.8170419542040688 0.8170419542040688 · `scale` = 0.55

#### `/FireHydrant_003/subnet10/merge13` — `merge`
- inputs: 0 ← `transform25`; 1 ← `transform26`; 2 ← `transform27`

#### `/FireHydrant_003/subnet10/skin7` — `skin`
- inputs: 0 ← `merge13`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_003/subnet10/convert9` — `convert`
- inputs: 0 ← `skin7`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet10/circle11` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet10/transform28` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 10.042503356933594 · `r` = 0 0 24.369237950558283 · `s` = 0.8170419542040688 0.8170419542040688 0.8170419542040688 · `scale` = 0.55

#### `/FireHydrant_003/subnet10/transform29` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 10.042503356933594 · `r` = 0 0 24.369237950558283 · `s` = 0.9557581006895074 0.9557581006895074 0.9557581006895074 · `scale` = 1.25

#### `/FireHydrant_003/subnet10/transform30` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 9.419909477233887 · `r` = 0 0 24.369237950558283 · `s` = 0.9557581006895074 0.9557581006895074 0.9557581006895074 · `scale` = 1.3

#### `/FireHydrant_003/subnet10/transform31` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 9.419909477233887 · `r` = 0 0 24.369237950558283 · `s` = 0.9557581006895074 0.9557581006895074 0.9557581006895074 · `scale` = 1.343

#### `/FireHydrant_003/subnet10/transform32` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 9.27692699432373 · `r` = 0 0 24.369237950558283 · `s` = 0.9557581006895074 0.9557581006895074 0.9557581006895074 · `scale` = 1.343

#### `/FireHydrant_003/subnet10/merge14` — `merge`
- inputs: 0 ← `transform28`; 1 ← `transform29`; 2 ← `transform30`; 3 ← `transform31`; 4 ← `transform32`

#### `/FireHydrant_003/subnet10/skin8` — `skin`
- inputs: 0 ← `merge14`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_003/subnet10/convert10` — `convert`
- inputs: 0 ← `skin8`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 6 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet10/circle12` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet10/transform33` — `xform`
- inputs: 0 ← `circle12`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 9.27692699432373 · `r` = 0 0 -0.7798896843203353 · `s` = 0.9557581006895074 0.9557581006895074 0.9557581006895074 · `scale` = 1.43

#### `/FireHydrant_003/subnet10/transform34` — `xform`
- inputs: 0 ← `circle12`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 9.27692699432373 · `r` = 0 0 -0.7798896843203353 · `s` = 0.9557581006895074 0.9557581006895074 0.9557581006895074 · `scale` = 0.86

#### `/FireHydrant_003/subnet10/transform35` — `xform`
- inputs: 0 ← `circle12`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 8.949049949645996 · `r` = 0 0 -0.7798896843203353 · `s` = 0.9557581006895074 0.9557581006895074 0.9557581006895074 · `scale` = 1.43

#### `/FireHydrant_003/subnet10/merge15` — `merge`
- inputs: 0 ← `transform34`; 1 ← `transform33`; 2 ← `transform35`

#### `/FireHydrant_003/subnet10/skin9` — `skin`
- inputs: 0 ← `merge15`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_003/subnet10/convert11` — `convert`
- inputs: 0 ← `skin9`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet10/polyfill1` — `polyfill`
- inputs: 0 ← `convert9`
- parms [defaults: consensus(n=158)]: `group` = p1-2-3-4-0-1 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/FireHydrant_003/subnet10/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `convert10`
- parms [defaults: consensus(n=259)]: `group` = p56-55-54-53-52-51-50-49-48-47-46-45-44-43-42-83-82-81-80-79-78-77-76-75-74-73-72-71-70-69-68-67-66-65-64-63-62-61-60-59-58-57-56 · `grouptype` = "edges" · `offset` = 0.09 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/FireHydrant_003/subnet10/circle13` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet10/transform36` — `xform`
- inputs: 0 ← `circle13`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 8.949049949645996 · `r` = 0 0 -0.7798896843203353 · `s` = 0.7091064931321022 0.7091064931321022 0.7091064931321022 · `scale` = 1.43

#### `/FireHydrant_003/subnet10/transform37` — `xform`
- inputs: 0 ← `circle13`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 8.949049949645996 · `r` = 0 0 -0.7798896843203353 · `s` = 1.0026665979361158 1.0026665979361158 1.0026665979361158 · `scale` = 1.43

#### `/FireHydrant_003/subnet10/transform38` — `xform`
- inputs: 0 ← `circle13`
- parms [defaults: consensus(n=3618)]: `t` = -10.4575777053833 6.106562614440918 8.72458553314209 · `r` = 0 0 -0.7798896843203353 · `s` = 1.0026665979361158 1.0026665979361158 1.0026665979361158 · `scale` = 1.43

#### `/FireHydrant_003/subnet10/merge1` — `merge`
- inputs: 0 ← `transform36`; 1 ← `transform37`; 2 ← `transform38`

#### `/FireHydrant_003/subnet10/skin10` — `skin`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_003/subnet10/convert12` — `convert`
- inputs: 0 ← `skin10`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 5 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet10/circle14` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet10/transform39` — `xform`
- inputs: 0 ← `circle14`
- parms [defaults: consensus(n=3618)]: `t` = -10.284844398498535 6.08720588684082 3.262178659439087 · `r` = 0 0 -0.7798896843203353 · `s` = 0.08231288622863335 0.08231288622863335 0.08231288622863334 · `scale` = 1.43

#### `/FireHydrant_003/subnet10/transform40` — `xform`
- inputs: 0 ← `circle14`
- parms [defaults: consensus(n=3618)]: `t` = -10.284844398498535 6.08720588684082 3.351882219314575 · `r` = 0 0 -0.7798896843203353 · `s` = 0.08231288622863335 0.08231288622863335 0.08231288622863334 · `scale` = 1.43

#### `/FireHydrant_003/subnet10/transform41` — `xform`
- inputs: 0 ← `circle14`
- parms [defaults: consensus(n=3618)]: `t` = -10.284844398498535 6.08720588684082 3.373389482498169 · `r` = 0 0 -0.7798896843203353 · `s` = 0.11034313074840979 0.11034313074840979 0.11034313074840976 · `scale` = 1.43

#### `/FireHydrant_003/subnet10/transform42` — `xform`
- inputs: 0 ← `circle14`
- parms [defaults: consensus(n=3618)]: `t` = -10.284844398498535 6.08720588684082 3.4307422637939453 · `r` = 0 0 -0.7798896843203353 · `s` = 0.11034313074840979 0.11034313074840979 0.11034313074840976 · `scale` = 1.43

#### `/FireHydrant_003/subnet10/merge2` — `merge`
- inputs: 0 ← `transform39`; 1 ← `transform40`; 2 ← `transform41`; 3 ← `transform42`

#### `/FireHydrant_003/subnet10/skin11` — `skin`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_003/subnet10/convert13` — `convert`
- inputs: 0 ← `skin11`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 3 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet10/reverse1` — `reverse`
- inputs: 0 ← `convert13`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_003/subnet10/circle15` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 5 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet10/transform43` — `xform`
- inputs: 0 ← `circle15`
- parms [defaults: consensus(n=3618)]: `t` = -10.284844398498535 6.104623794555664 3.4307422637939453 · `r` = 0 0 11.936181753248619 · `s` = 0.285948668299804 0.285948668299804 0.285948668299804 · `scale` = 0.47

#### `/FireHydrant_003/subnet10/transform44` — `xform`
- inputs: 0 ← `circle15`
- parms [defaults: consensus(n=3618)]: `t` = -10.305096626281738 6.104623794555664 3.4307422637939453 · `r` = 0 0 11.936181753248619 · `s` = 0.25112671224007793 0.25112671224007793 0.25112671224007793 · `scale` = 1.43

#### `/FireHydrant_003/subnet10/transform45` — `xform`
- inputs: 0 ← `circle15`
- parms [defaults: consensus(n=3618)]: `t` = -10.320460319519043 6.104623794555664 3.478091239929199 · `r` = 0 0 11.936181753248619 · `s` = 0.26950647458386073 0.26950647458386073 0.26950647458386073 · `scale` = 1.474

#### `/FireHydrant_003/subnet10/transform46` — `xform`
- inputs: 0 ← `circle15`
- parms [defaults: consensus(n=3618)]: `t` = -10.328840255737305 6.104623794555664 3.8437070846557617 · `r` = 0 0 11.936181753248619 · `s` = 0.26950647458386073 0.26950647458386073 0.26950647458386073 · `scale` = 1.474

#### `/FireHydrant_003/subnet10/transform47` — `xform`
- inputs: 0 ← `circle15`
- parms [defaults: consensus(n=3618)]: `t` = -10.333728790283203 6.104623794555664 3.8781187534332275 · `r` = 0 0 11.936181753248619 · `s` = 0.26950647458386073 0.26950647458386073 0.26950647458386073 · `scale` = 1.69

#### `/FireHydrant_003/subnet10/transform48` — `xform`
- inputs: 0 ← `circle15`
- parms [defaults: consensus(n=3618)]: `t` = -10.320460319519043 6.104623794555664 3.9477837085723877 · `r` = 0 0 11.936181753248619 · `s` = 0.26950647458386073 0.26950647458386073 0.26950647458386073 · `scale` = 2.06

#### `/FireHydrant_003/subnet10/transform49` — `xform`
- inputs: 0 ← `circle15`
- parms [defaults: consensus(n=3618)]: `t` = -10.322555541992188 6.104623794555664 3.996668577194214 · `r` = 0 0 11.936181753248619 · `s` = 0.26950647458386073 0.26950647458386073 0.26950647458386073 · `scale` = 1.987

#### `/FireHydrant_003/subnet10/transform50` — `xform`
- inputs: 0 ← `circle15`
- parms [defaults: consensus(n=3618)]: `t` = -10.322555541992188 6.104623794555664 4.0665037631988525 · `r` = 0 0 11.936181753248619 · `s` = 0.23073504067013062 0.23073504067013062 0.2307350406701306 · `scale` = 1.987

#### `/FireHydrant_003/subnet10/merge3` — `merge`
- inputs: 0 ← `transform43`; 1 ← `transform44`; 2 ← `transform45`; 3 ← `transform46`; 4 ← `transform47`; 5 ← `transform48`; 6 ← `transform49`; 7 ← `transform50`

#### `/FireHydrant_003/subnet10/skin12` — `skin`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/FireHydrant_003/subnet10/convert14` — `convert`
- inputs: 0 ← `skin12`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 3 · `divv` = 0 · `orderu` = 4

#### `/FireHydrant_003/subnet10/reverse2` — `reverse`
- inputs: 0 ← `convert14`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/FireHydrant_003/subnet10/merge16` — `merge`
- inputs: 0 ← `polyfill1`; 1 ← `polybevel1`; 2 ← `convert11`; 3 ← `convert12`; 4 ← `reverse1`; 5 ← `reverse2`

#### `/FireHydrant_003/subnet10/circle16` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/FireHydrant_003/subnet10/transform51` — `xform`
- inputs: 0 ← `circle16`
- parms [defaults: consensus(n=3618)]: `t` = -10.322555541992188 6.104623794555664 4.0665037631988525 · `r` = 0 0 11.936181753248619 · `s` = 0.13639451201467068 0.13639451201467068 0.13639451201467068 · `scale` = 1.987

#### `/FireHydrant_003/subnet10/output0` — `output` [display, render]
- inputs: 0 ← `merge16`
- parms: `outputidx` = 0

### Network `/Parts` (14 nodes, context Sop)


#### `/Parts/subnet1` — `subnet`

#### `/Parts/subnet2` — `subnet`

#### `/Parts/subnet3` — `subnet`

#### `/Parts/subnet4` — `subnet`

#### `/Parts/subnet5` — `subnet`

#### `/Parts/merge1` — `merge`
- inputs: 0 ← `subnet2`; 1 ← `subnet1`; 2 ← `subnet3`; 3 ← `subnet4`; 4 ← `subnet5`

#### `/Parts/attribdelete1` — `attribdelete`
- inputs: 0 ← `merge1`
- parms: `ptdel` = Cd

#### `/Parts/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `connectivityoverrides` = 1 · `targetassignment` = 1 · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 1 · `resolution` = "res5" · `udimtilemethod` = "grid"

#### `/Parts/fuse1` — `fuse::2.0`
- inputs: 0 ← `uvlayout1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/divide1` — `divide`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `noslivers` = "on" · `avoidsmallangles` = "on" · `brick` = "on" · `size` = 1 ƒ`ch("sizex")` ƒ`ch("sizex")` · `removesh` = "off"

#### `/Parts/attribdelete2` — `attribdelete`
- inputs: 0 ← `divide1`
- parms: `vtxdel` = Cd · `primdel` = name · `dtldel` = "coverage numnonpacked"

#### `/Parts/groupdelete1` — `groupdelete`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/Parts/transform1` — `xform`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = ƒ`ch("sy")` ƒ`1/$SIZEY` ƒ`ch("sy")` · `scale` = 1

#### `/Parts/output0` — `output` [display, render]
- inputs: 0 ← `transform1`
- parms: `outputidx` = 0

### Network `/Parts/subnet1` (40 nodes, context Sop)


#### `/Parts/subnet1/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.145 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet1/transform23` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/subnet1/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0.026269404217600822 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/Parts/subnet1/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.007354356348514557 0.07880050502717495 -0.003339271992444992 · `r` = 0 0 0 · `s` = 1.4910077935453991 1.4910077935453991 1.4910077935453991 · `scale` = 1

#### `/Parts/subnet1/transform3` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.007354356348514557 0.12287886999547482 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.488352313415937 1.488352313415937 1.488352313415937 · `scale` = 1

#### `/Parts/subnet1/transform4` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.007354356348514557 0.14389131031930447 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.468415300310026 1.468415300310026 1.468415300310026 · `scale` = 1

#### `/Parts/subnet1/transform5` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.007354356348514557 0.14818558655679226 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.0198120132451691 1.0198120132451691 1.0198120132451691 · `scale` = 1

#### `/Parts/subnet1/transform6` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.007354356348514557 0.15808423422276974 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.9732239754333717 0.9732239754333717 0.9732239754333717 · `scale` = 1

#### `/Parts/subnet1/transform7` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.41834854148328304 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.9732239754333717 0.9732239754333717 0.9732239754333717 · `scale` = 1

#### `/Parts/subnet1/transform8` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.41834854148328304 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.9732239754333717 0.9732239754333717 0.9732239754333717 · `scale` = 1

#### `/Parts/subnet1/transform9` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.4466517176479101 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.0868695937304549 1.0868695937304549 1.0868695937304549 · `scale` = 1

#### `/Parts/subnet1/transform10` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.49397127889096737 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.0868695937304549 1.0868695937304549 1.0868695937304549 · `scale` = 1

#### `/Parts/subnet1/transform11` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.5101714041084051 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.0761967324087565 1.0761967324087565 1.0761967324087565 · `scale` = 1

#### `/Parts/subnet1/transform12` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.521313002333045 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1.034534695546557 1.034534695546557 1.034534695546557 · `scale` = 1

#### `/Parts/subnet1/transform13` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.5466177370399237 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.9991741523392937 0.9991741523392937 0.9991741523392937 · `scale` = 1

#### `/Parts/subnet1/transform14` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0.0029478762298822403 0.5571927931159735 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.9597387184617567 0.9597387184617567 0.9597387184617567 · `scale` = 1

#### `/Parts/subnet1/transform15` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -0.0010742079466581345 0.9737023022025824 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.6518068412103472 0.6518068412103472 0.6518068412103472 · `scale` = 1.07

#### `/Parts/subnet1/merge1` — `merge`
- inputs: 0 ← `transform23`; 1 ← `transform1`; 2 ← `transform2`; 3 ← `transform3`; 4 ← `transform4`; 5 ← `transform5`; 6 ← `transform6`; 7 ← `transform7`; 8 ← `transform8`; 9 ← `transform9`; 10 ← `transform10`; 11 ← `transform11`; 12 ← `transform12`; 13 ← `transform13`; 14 ← `transform14`; 15 ← `transform15`

#### `/Parts/subnet1/color1` — `color`
- inputs: 0 ← `merge1`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet1/skin1` — `skin`
- inputs: 0 ← `color1`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet1/transform16` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -0.0010742079466581345 0.9737023022025824 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.6518068412103472 0.6518068412103472 0.6518068412103472 · `scale` = 1.07

#### `/Parts/subnet1/transform17` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -0.0010742079466581345 0.9859135057777166 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.6056719986498935 0.6056719986498935 0.6056719986498935 · `scale` = 1.03

#### `/Parts/subnet1/transform19` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -0.0010742079466581345 0.9941924717277288 -0.008014249615371227 · `r` = 0 0 0 · `s` = 0.6056719986498935 0.6056719986498935 0.6056719986498935 · `scale` = 0.68

#### `/Parts/subnet1/transform18` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = -0.0010742079466581345 1.000917186960578 -0.008014249615371227 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0

#### `/Parts/subnet1/merge2` — `merge`
- inputs: 0 ← `transform16`; 1 ← `transform17`; 2 ← `transform19`; 3 ← `transform18`

#### `/Parts/subnet1/color2` — `color`
- inputs: 0 ← `merge2`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet1/skin2` — `skin`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet1/merge3` — `merge`
- inputs: 0 ← `skin1`; 1 ← `skin2`

#### `/Parts/subnet1/reverse1` — `reverse`
- inputs: 0 ← `merge3`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/subnet1/NURBS_OUT` — `null`
- inputs: 0 ← `reverse1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/Parts/subnet1/object_merge1` — `object_merge`
- extra files (locked/stashed data?): object_merge1.data
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../NURBS_OUT

#### `/Parts/subnet1/convert1` — `convert`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 1 · `divv` = 1 · `orderu` = 4

#### `/Parts/subnet1/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=259)]: `group` = "p198-199-200-201-202-203-204-205-206-207-208-209-210-211-212-213-214-215-192-193-194-195-196-197-198 p103-104-105-106-107-108-109-110-111-112-113-114-115-116-117-118-119-96-97-98-99-100-101-102-103" · `grouptype` = "edges" · `offset` = 0.009 · `filletshape` = "round" · `divisions` = 6 · `allowvertexsplits` = "on"

#### `/Parts/subnet1/fuse1` — `fuse::2.0`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/subnet1/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = "p436-437-438-439-440-441-442-443-444-445-446-447-448-449-450-451-452-453-454-455-432-433-434-435-436 p389-390-391-392-393-394-395-396-397-398-399-400-401-402-403-404-405-406-407-384-385-386-387-388-389" · `grouptype` = "edges" · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 7 · `allowvertexsplits` = "on"

#### `/Parts/subnet1/seam1` — `groupcreate`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p636-612-588-564-540-516-492-468-444-420-1065-1178-1179-1177-1276-1278-1277-1098-396-1112-1319-1320-1318-1423-1425-1424-1147-372-348-324-300-276-252-228-775-877-878-204-952-951-812-180-156-132-822-971-972-108-1050-1049-861-84-60-36-12 p639-640-641-642-643-644-645-646-647-624-625-626-627-628-629-630-631-632-633-634-635-636-637-638-639" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/subnet1/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `seam1`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = seam1 · `alignments` = 26 · `layoutseamgroup` = seam1 · `lalignments` = 26 · `align_group0` = "192v2-3 193v2-3 194v2-3 195v2-3 196v2-3 197v2-3 198v2-3 199v2-3 200v2-3 201v2-3 202v2-3 203v2-3 204v2-3 205v2-3 206v2-3 207v2-3 208v2-3 209v2-3 210v2-3 211v2-3 212v2-3 213v2-3 214v2-3 215v2-3 216v0-1 217v0-1 218v0-1 219v0-1 220v0-1 221v0-1 222v0-1 223v0-1 224v0-1 225v0-1 226v0-1 227v0-1 228v0-1 229v0-1 230v0-1 231v0-1 232v0-1 233v0-1 234v0-1 235v0-1 236v0-1 237v0-1 238v0-1 239v0-1 " · `align_axis0` = "vaxis" · `align_group1` = "432v2-3 433v2-3 434v2-3 435v2-3 436v2-3 437v2-3 438v2-3 439v2-3 440v2-3 441v2-3 442v2-3 443v2-3 444v2-3 445v2-3 446v2-3 447v2-3 448v2-3 449v2-3 450v2-3 451v2-3 452v2-3 453v2-3 454v2-3 455v2-3 456v0-1 457v0-1 458v0-1 459v0-1 460v0-1 461v0-1 462v0-1 463v0-1 464v0-1 465v0-1 466v0-1 467v0-1 468v0-1 469v0-1 470v0-1 471v0-1 472v0-1 473v0-1 474v0-1 475v0-1 476v0-1 477v0-1 478v0-1 479v0-1 " · `align_axis1` = "vaxis" · `align_group2` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 " · `align_axis2` = "vaxis" · `align_group3` = "12v0 12v3 36v0 36v3 60v0 60v3 84v0 84v3 108v0 108v3 132v0 132v3 156v0 156v3 180v0 180v3 204v0 204v3 228v0 228v3 252v0 252v3 276v0 276v3 300v0 300v3 324v0 324v3 348v0 348v3 372v0 372v3 396v0 396v3 420v0 420v3 444v0 444v3 468v0 468v3 642v1-2 643v1-2 644v1-2 750v0 750v3 751v0 751v3 752v0 752v3 783v1-2 784v1-2 785v1-2 897v0 897v3 898v0 898v3 899v0 899v3 924v2-3 948v2-3 972v2-3 996v2-3 1032v1-2 1033v1-2 1034v1-2 1128v0 1128v3 1129v0 1129v3 1130v0 1130v3 1173v1-2 1174v1-2 1175v1-2 1275v0 1275v3 1276v0 1276v3 1277v0 1277v3 1304v1-2 1327v1-2 1356v0 1356v3 1380v2-3 1404v2-3 1428v2-3 " · `align_axis3` = "uaxis" · `align_group4` = "456v2-3 457v2-3 458v2-3 459v2-3 460v2-3 461v2-3 462v2-3 463v2-3 464v2-3 465v2-3 466v2-3 467v2-3 468v2-3 469v2-3 470v2-3 471v2-3 472v2-3 473v2-3 474v2-3 475v2-3 476v2-3 477v2-3 478v2-3 479v2-3 " · `align_axis4` = "vaxis" · `align_group5` = "6v1-2 7v0 7v3 30v1-2 31v0 31v3 54v1-2 55v0 55v3 78v1-2 79v0 79v3 102v1-2 103v0 103v3 126v1-2 127v0 127v3 150v1-2 151v0 151v3 174v1-2 175v0 175v3 198v1-2 199v0 199v3 222v1-2 223v0 223v3 246v1-2 247v0 247v3 270v1-2 271v0 271v3 294v1-2 295v0 295v3 318v1-2 319v0 319v3 342v1-2 343v0 343v3 366v1-2 367v0 367v3 390v1-2 391v0 391v3 414v1-2 415v0 415v3 438v1-2 439v0 439v3 462v1-2 463v0 463v3 624v0 624v3 625v0 625v3 626v0 626v3 627v1-2 628v1-2 629v1-2 696v1-2 697v1-2 698v1-2 765v0 765v3 766v0 766v3 767v0 767v3 768v1-2 769v1-2 770v1-2 837v0 837v3 838v0 838v3 839v0 839v3 840v0 840v3 841v0 841v3 842v0 842v3 843v1-2 844v1-2 845v1-2 918v1-2 919v0 919v3 942v0-1 943v2-3 966v0-1 967v0 967v3 990v0-1 991v0 991v3 1014v0 1014v3 1015v0 1015v3 1016v0 1016v3 1017v1-2 1018v1-2 1019v1-2 1143v0 1143v3 1144v0 1144v3 1145v0 1145v3 1146v1-2 1147v1-2 1148v1-2 1155v0 1155v3 1156v0 1156v3 1157v0 1157v3 1158v1-2 1159v1-2 1160v1-2 1290v0 1290v3 1291v0 1291v3 1292v0 1292v3 1293v1-2 1294v1-2 1295v1-2 1298v0 1298v3 1299v1-2 1321v0 1321v3 1322v1-2 1350v1-2 1351v2-3 1374v0-1 1375v2-3 1398v1-2 1399v2-3 1422v0-1 1423v0 1423v3 " · `align_axis5` = "uaxis" · `align_group6` = "11v1-2 35v1-2 59v1-2 83v1-2 107v1-2 131v1-2 155v1-2 179v1-2 203v1-2 227v1-2 251v1-2 275v2 299v1-2 323v1-2 347v1-2 371v1-2 395v1-2 419v1-2 443v1-2 467v1-2 639v0 639v3 640v0 640v3 641v0 641v3 753v1-2 754v1-2 755v1-2 780v0 780v3 781v0 781v3 782v0 782v3 900v1-2 901v1-2 902v1-2 923v0-1 947v0-1 971v1-2 995v1-2 1170v0 1170v3 1171v0 1171v3 1172v0 1172v3 1278v1-2 1279v1-2 1280v1-2 1326v0 1326v3 1355v0-1 1379v1-2 1403v1 " · `align_axis6` = "uaxis" · `align_group7` = "408v2-3 409v2-3 410v2-3 411v2-3 412v2-3 413v2-3 414v2-3 415v2-3 416v2-3 417v2-3 418v2-3 419v2-3 420v2-3 421v2-3 422v2-3 423v2-3 424v2-3 425v2-3 426v2-3 427v2-3 428v2-3 429v2-3 430v2-3 431v2-3 432v0-1 433v0-1 434v0-1 435v0-1 436v0-1 437v0-1 438v0-1 439v0-1 440v0-1 441v0-1 442v0-1 443v0-1 444v0-1 445v0-1 446v0-1 447v0-1 448v0-1 449v0-1 450v0-1 451v0-1 452v0-1 453v0-1 454v0-1 455v0-1 " · `align_axis7` = "vaxis" · `align_group8` = "216v2-3 217v2-3 218v2-3 219v2-3 220v2-3 221v2-3 222v2-3 223v2-3 224v2-3 225v2-3 226v2-3 227v2-3 228v2-3 229v2-3 230v2-3 231v2-3 232v2-3 233v2-3 234v2-3 235v2-3 236v2-3 237v2-3 238v2-3 239v2-3 240v0-1 241v0-1 242v0-1 243v0-1 244v0-1 245v0-1 246v0-1 247v0-1 248v0-1 249v0-1 250v0-1 251v0-1 252v0-1 253v0-1 254v0-1 255v0-1 256v0-1 257v0-1 258v0-1 259v0-1 260v0-1 261v0-1 262v0-1 263v0-1 " · `align_axis8` = "vaxis" · `align_group9` = "48v2-3 49v2-3 50v2-3 51v2-3 52v2-3 53v2-3 54v2-3 55v2-3 56v2-3 57v2-3 58v2-3 59v2-3 60v2-3 61v2-3 62v2-3 63v2-3 64v2-3 65v2-3 66v2-3 67v2-3 68v2-3 69v2-3 70v2-3 71v2-3 912v0-1 913v0-1 914v0-1 915v0-1 916v0-1 917v0-1 918v0-1 919v0-1 920v0-1 921v0-1 922v0 922v3 923v0 923v3 924v0 924v3 925v0 925v3 926v0 926v3 927v0 927v3 928v0 928v3 929v0 929v3 930v0 930v3 931v0 931v3 932v0 932v3 933v0 933v3 934v0-1 935v0-1 " · `align_axis9` = "vaxis" · `align_group10` = "120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 142v0-1 143v0-1 984v1-2 985v2-3 986v1-2 987v2-3 988v1-2 989v2-3 990v1-2 991v2-3 992v1-2 993v2-3 994v1-2 995v2-3 996v1-2 997v2-3 998v1-2 999v2-3 1000v1-2 1001v2-3 1002v1-2 1003v2-3 1004v1-2 1005v2-3 1006v1-2 1007v2-3 " · `align_axis10` = "vaxis" · `align_group11` = "4v1-2 5v0 5v3 28v1-2 29v0 29v3 52v1-2 53v0 53v3 76v1-2 77v0 77v3 100v1-2 101v0 101v3 124v1-2 125v0 125v3 148v1-2 149v0 149v3 172v1-2 173v0 173v3 196v1-2 197v0 197v3 220v1-2 221v0 221v3 244v1-2 245v0 245v3 268v1-2 269v0 269v3 292v1-2 293v0 293v3 316v1-2 317v0 317v3 340v1-2 341v0 341v3 364v1-2 365v0 365v3 388v1-2 389v0 389v3 412v1-2 413v0 413v3 436v1-2 437v0 437v3 460v1-2 461v0 461v3 690v0 690v3 691v0 691v3 692v0 692v3 693v1-2 694v1-2 695v1-2 699v0 699v3 700v0 700v3 701v0 701v3 702v1-2 703v1-2 704v1-2 831v0 831v3 832v0 832v3 833v0 833v3 834v1-2 835v1-2 836v1-2 846v0 846v3 847v0 847v3 848v0 848v3 849v1-2 850v1-2 851v1-2 916v1-2 917v0 917v3 940v1-2 941v0 941v3 964v0-1 965v0 965v3 988v0-1 989v0 989v3 1008v0 1008v3 1009v0 1009v3 1010v0 1010v3 1011v1-2 1012v1-2 1013v1-2 1080v1-2 1081v1-2 1082v1-2 1149v0 1149v3 1150v0 1150v3 1151v0 1151v3 1152v1-2 1153v1-2 1154v1-2 1221v0 1221v3 1222v0 1222v3 1223v0 1223v3 1224v0 1224v3 1225v0 1225v3 1226v0 1226v3 1227v1-2 1228v1-2 1229v1-2 1296v0 1296v3 1297v1-2 1320v1-2 1343v0 1343v3 1348v1-2 1349v2-3 1372v0-1 1373v2-3 1396v0-1 1397v2-3 1420v0-1 1421v0 1421v3 " · `align_axis11` = "uaxis" · `align_group12` = "22v1-2 23v0 23v3 46v1-2 47v0 47v3 70v1-2 71v0 71v3 94v1-2 95v0 95v3 118v1-2 119v0 119v3 142v1-2 143v0 143v3 166v1-2 167v0 167v3 190v1-2 191v0 191v3 214v1-2 215v0 215v3 238v1-2 239v0 239v3 262v1-2 263v0 263v3 286v1-2 287v0 287v3 310v1-2 311v0 311v3 334v1-2 335v0 335v3 358v1-2 359v0 359v3 382v1-2 383v0 383v3 406v1-2 407v0 407v3 430v1-2 431v0 431v3 454v1-2 455v0 455v3 478v1-2 479v0 479v3 672v0 672v3 673v0 673v3 674v0 674v3 675v1-2 676v1-2 677v1-2 717v0 717v3 718v0 718v3 719v0 719v3 720v1-2 721v1-2 722v1-2 813v0 813v3 814v0 814v3 815v0 815v3 816v1-2 817v1-2 818v1-2 864v0 864v3 865v0 865v3 866v0 866v3 867v1-2 868v1-2 869v1-2 934v1-2 935v0 935v3 958v1-2 959v0 959v3 982v0-1 983v0 983v3 1006v0-1 1007v0 1007v3 1062v0 1062v3 1063v0 1063v3 1064v0 1064v3 1065v1-2 1066v1-2 1067v1-2 1095v0 1095v3 1096v0 1096v3 1097v0 1097v3 1098v1-2 1099v1-2 1100v1-2 1203v0 1203v3 1204v0 1204v3 1205v0 1205v3 1206v1-2 1207v1-2 1208v1-2 1242v0 1242v3 1243v0 1243v3 1244v0 1244v3 1245v1-2 1246v1-2 1247v1-2 1314v0 1314v3 1315v1-2 1337v0 1337v3 1338v1-2 1366v1-2 1367v2-3 1390v0-1 1391v2-3 1414v1-2 1415v2-3 1438v0-1 1439v0 1439v3 " · `align_axis12` = "uaxis" · `align_group13` = "7v1-2 8v0 8v3 31v1-2 32v0 32v3 55v1-2 56v0 56v3 79v1-2 80v0 80v3 103v1-2 104v0 104v3 127v1-2 128v0 128v3 151v1-2 152v0 152v3 175v1-2 176v0 176v3 199v1-2 200v0 200v3 223v1-2 224v0 224v3 247v1-2 248v0 248v3 271v1-2 272v0 272v3 295v1-2 296v0 296v3 319v1-2 320v0 320v3 343v1-2 344v0 344v3 367v1-2 368v0 368v3 391v1-2 392v0 392v3 415v1-2 416v0 416v3 439v1-2 440v0 440v3 463v1-2 464v0 464v3 627v0 627v3 628v0 628v3 629v0 629v3 630v1-2 631v1-2 632v1-2 762v0 762v3 763v0 763v3 764v0 764v3 765v1-2 766v1-2 767v1-2 768v0 768v3 769v0 769v3 770v0 770v3 771v1-2 772v1-2 773v1-2 840v1-2 841v1-2 842v1-2 909v0 909v3 910v0 910v3 911v0 911v3 919v1-2 920v0 920v3 943v0-1 944v2-3 967v1-2 968v2-3 991v1-2 992v2-3 1017v0 1017v3 1018v0 1018v3 1019v0 1019v3 1020v1-2 1021v1-2 1022v1-2 1140v0 1140v3 1141v0 1141v3 1142v0 1142v3 1143v1-2 1144v1-2 1145v1-2 1158v0 1158v3 1159v0 1159v3 1160v0 1160v3 1161v1-2 1162v1-2 1163v1-2 1287v0 1287v3 1288v0 1288v3 1289v0 1289v3 1290v1-2 1291v1-2 1292v1-2 1299v0 1299v3 1300v1-2 1322v0 1322v3 1323v1-2 1351v0-1 1352v0 1352v3 1375v0-1 1376v0 1376v3 1399v0-1 1400v0 1400v3 1423v1-2 1424v2-3 " · `align_axis13` = "uaxis" · `align_group14` = "8v1-2 9v0 9v3 32v1-2 33v0 33v3 56v1-2 57v0 57v3 80v1-2 81v0 81v3 104v1-2 105v0 105v3 128v1-2 129v0 129v3 152v1-2 153v0 153v3 176v1-2 177v0 177v3 200v1-2 201v0 201v3 224v1-2 225v0 225v3 248v1-2 249v0 249v3 272v1-2 273v0 273v3 296v1-2 297v0 297v3 320v1-2 321v0 321v3 344v1-2 345v0 345v3 368v1-2 369v0 369v3 392v1-2 393v0 393v3 416v1-2 417v0 417v3 440v1-2 441v0 441v3 464v1-2 465v0 465v3 630v0 630v3 631v0 631v3 632v0 632v3 633v1-2 634v1-2 635v1-2 759v0 759v3 760v0 760v3 761v0 761v3 762v1-2 763v1-2 764v1-2 771v0 771v3 772v0 772v3 773v0 773v3 774v1-2 775v1-2 776v1-2 906v0 906v3 907v0 907v3 908v0 908v3 909v1-2 910v1-2 911v1-2 920v1-2 921v0 921v3 944v0-1 945v2-3 968v0-1 969v0 969v3 992v0-1 993v0 993v3 1020v0 1020v3 1021v0 1021v3 1022v0 1022v3 1023v1-2 1024v1-2 1025v1-2 1137v0 1137v3 1138v0 1138v3 1139v0 1139v3 1140v1-2 1141v1-2 1142v1-2 1161v0 1161v3 1162v0 1162v3 1163v0 1163v3 1164v1-2 1165v1-2 1166v1-2 1284v0 1284v3 1285v0 1285v3 1286v0 1286v3 1287v1-2 1288v1-2 1289v1-2 1300v0 1300v3 1301v1-2 1323v0 1323v3 1324v1-2 1352v1-2 1353v2-3 1376v1-2 1377v2-3 1400v1-2 1401v2-3 1424v0-1 1425v0 1425v3 " · `align_axis14` = "uaxis" · `align_group15` = "9v1-2 10v0 10v3 33v1-2 34v0 34v3 57v1-2 58v0 58v3 81v1-2 82v0 82v3 105v1-2 106v0 106v3 129v1-2 130v0 130v3 153v1-2 154v0 154v3 177v1-2 178v0 178v3 201v1-2 202v0 202v3 225v1-2 226v0 226v3 249v1-2 250v0 250v3 273v1-2 274v0 274v3 297v1-2 298v0 298v3 321v1-2 322v0 322v3 345v1-2 346v0 346v3 369v1-2 370v0 370v3 393v1-2 394v0 394v3 417v1-2 418v0 418v3 441v1-2 442v0 442v3 465v1-2 466v0 466v3 633v0 633v3 634v0 634v3 635v0 635v3 636v1-2 637v1-2 638v1-2 756v0 756v3 757v0 757v3 758v0 758v3 759v1-2 760v1-2 761v1-2 774v0 774v3 775v0 775v3 776v0 776v3 777v1-2 778v1-2 779v1-2 903v0 903v3 904v0 904v3 905v0 905v3 906v1-2 907v1-2 908v1-2 921v1-2 922v2-3 945v0-1 946v2-3 969v1-2 970v2-3 993v1-2 994v2-3 1023v0 1023v3 1024v0 1024v3 1025v0 1025v3 1026v1-2 1027v1-2 1028v1-2 1134v0 1134v3 1135v0 1135v3 1136v0 1136v3 1137v1-2 1138v1-2 1139v1-2 1164v0 1164v3 1165v0 1165v3 1166v0 1166v3 1167v1-2 1168v1-2 1169v1-2 1281v0 1281v3 1282v0 1282v3 1283v0 1283v3 1284v1-2 1285v1-2 1286v1-2 1301v0 1301v3 1302v1-2 1324v0 1324v3 1325v1-2 1353v0-1 1354v0 1354v3 1377v0-1 1378v0 1378v3 1401v0-1 1402v0 1402v3 1425v1-2 1426v2-3 " · `align_axis15` = "uaxis" · `align_group16` = "10v1-2 11v0 11v3 34v1-2 35v0 35v3 58v1-2 59v0 59v3 82v1-2 83v0 83v3 106v1-2 107v0 107v3 130v1-2 131v0 131v3 154v1-2 155v0 155v3 178v1-2 179v0 179v3 202v1-2 203v0 203v3 226v1-2 227v0 227v3 250v1-2 251v0 251v3 274v1-2 275v0 275v3 298v1-2 299v0 299v3 322v1-2 323v0 323v3 346v1-2 347v0 347v3 370v1-2 371v0 371v3 394v1-2 395v0 395v3 418v1-2 419v0 419v3 442v1-2 443v0 443v3 466v1-2 467v0 467v3 636v0 636v3 637v0 637v3 638v0 638v3 639v1-2 640v1-2 641v1-2 753v0 753v3 754v0 754v3 755v0 755v3 756v1-2 757v1-2 758v1-2 777v0 777v3 778v0 778v3 779v0 779v3 780v1-2 781v1-2 782v1-2 900v0 900v3 901v0 901v3 902v0 902v3 903v1-2 904v1-2 905v1-2 922v0-1 923v2-3 946v0-1 947v2-3 970v0-1 971v0 971v3 994v0-1 995v0 995v3 1026v0 1026v3 1027v0 1027v3 1028v0 1028v3 1029v1-2 1030v1-2 1031v1-2 1131v0 1131v3 1132v0 1132v3 1133v0 1133v3 1134v1-2 1135v1-2 1136v1-2 1167v0 1167v3 1168v0 1168v3 1169v0 1169v3 1170v1-2 1171v1-2 1172v1-2 1278v0 1278v3 1279v0 1279v3 1280v0 1280v3 1281v1-2 1282v1-2 1283v1-2 1302v0 1302v3 1303v1-2 1325v0 1325v3 1326v1-2 1354v1-2 1355v2-3 1378v1-2 1379v0 1379v3 1402v1-2 1403v0 1403v3 1426v0-1 1427v0 1427v3 " · `align_axis16` = "uaxis" · `align_group17` = "22v1-2 23v0 23v3 46v1-2 47v0 47v3 70v1-2 71v0 71v3 94v1-2 95v0 95v3 118v1-2 119v0 119v3 142v1-2 143v0 143v3 166v1-2 167v0 167v3 190v1-2 191v0 191v3 214v1-2 215v0 215v3 238v1-2 239v0 239v3 262v1-2 263v0 263v3 286v1-2 287v0 287v3 310v1-2 311v0 311v3 334v1-2 335v0 335v3 358v1-2 359v0 359v3 382v1-2 383v0 383v3 406v1-2 407v0 407v3 430v1-2 431v0 431v3 454v1-2 455v0 455v3 478v1-2 479v0 479v3 672v0 672v3 673v0 673v3 674v0 674v3 675v1-2 676v1-2 677v1-2 717v0 717v3 718v0 718v3 719v0 719v3 720v1-2 721v1-2 722v1-2 813v0 813v3 814v0 814v3 815v0 815v3 816v1-2 817v1-2 818v1-2 864v0 864v3 865v0 865v3 866v0 866v3 867v1-2 868v1-2 869v1-2 934v1-2 935v0 935v3 958v1-2 959v0 959v3 982v0-1 983v0 983v3 1006v0-1 1007v0 1007v3 1062v0 1062v3 1063v0 1063v3 1064v0 1064v3 1065v1-2 1066v1-2 1067v1-2 1095v0 1095v3 1096v0 1096v3 1097v0 1097v3 1098v1-2 1099v1-2 1100v1-2 1203v0 1203v3 1204v0 1204v3 1205v0 1205v3 1206v1-2 1207v1-2 1208v1-2 1242v0 1242v3 1243v0 1243v3 1244v0 1244v3 1245v1-2 1246v1-2 1247v1-2 1314v0 1314v3 1315v1-2 1337v0 1337v3 1338v1-2 1366v1-2 1367v2-3 1390v0-1 1391v2-3 1414v1-2 1415v2-3 1438v0-1 1439v0 1439v3 " · `align_axis17` = "uaxis" · `align_group18` = "21v1-2 22v0 22v3 45v1-2 46v0 46v3 69v1-2 70v0 70v3 93v1-2 94v0 94v3 117v1-2 118v0 118v3 141v1-2 142v0 142v3 165v1-2 166v0 166v3 189v1-2 190v0 190v3 213v1-2 214v0 214v3 237v1-2 238v0 238v3 261v1-2 262v0 262v3 285v1-2 286v0 286v3 309v1-2 310v0 310v3 333v1-2 334v0 334v3 357v1-2 358v0 358v3 381v1-2 382v0 382v3 405v1-2 406v0 406v3 429v1-2 430v0 430v3 453v1-2 454v0 454v3 477v1-2 478v0 478v3 669v0 669v3 670v0 670v3 671v0 671v3 672v1-2 673v1-2 674v1-2 720v0 720v3 721v0 721v3 722v0 722v3 723v1-2 724v1-2 725v1-2 810v0 810v3 811v0 811v3 812v0 812v3 813v1-2 814v1-2 815v1-2 867v0 867v3 868v0 868v3 869v0 869v3 870v1-2 871v1-2 872v1-2 933v0-1 934v0 934v3 957v1-2 958v0 958v3 981v1-2 982v2-3 1005v1-2 1006v2-3 1059v0 1059v3 1060v0 1060v3 1061v0 1061v3 1062v1-2 1063v1-2 1064v1-2 1098v0 1098v3 1099v0 1099v3 1100v0 1100v3 1101v1-2 1102v1-2 1103v1-2 1200v0 1200v3 1201v0 1201v3 1202v0 1202v3 1203v1-2 1204v1-2 1205v1-2 1245v0 1245v3 1246v0 1246v3 1247v0 1247v3 1248v1-2 1249v1-2 1250v1-2 1313v0 1313v3 1314v1-2 1336v0 1336v3 1337v1-2 1365v0-1 1366v0 1366v3 1389v1-2 1390v2-3 1413v1-2 1414v0 1414v3 1437v1-2 1438v2-3 " · `align_axis18` = "uaxis" · `align_group19` = "20v1-2 21v0 21v3 44v1-2 45v0 45v3 68v1-2 69v0 69v3 92v1-2 93v0 93v3 116v1-2 117v0 117v3 140v1-2 141v0 141v3 164v1-2 165v0 165v3 188v1-2 189v0 189v3 212v1-2 213v0 213v3 236v1-2 237v0 237v3 260v1-2 261v0 261v3 284v1-2 285v0 285v3 308v1-2 309v0 309v3 332v1-2 333v0 333v3 356v1-2 357v0 357v3 380v1-2 381v0 381v3 404v1-2 405v0 405v3 428v1-2 429v0 429v3 452v1-2 453v0 453v3 476v1-2 477v0 477v3 666v0 666v3 667v0 667v3 668v0 668v3 669v1-2 670v1-2 671v1-2 723v0 723v3 724v0 724v3 725v0 725v3 726v1-2 727v1-2 728v1-2 807v0 807v3 808v0 808v3 809v0 809v3 810v1-2 811v1-2 812v1-2 870v0 870v3 871v0 871v3 872v0 872v3 873v1-2 874v1-2 875v1-2 932v0-1 933v2-3 956v1-2 957v0 957v3 980v0-1 981v0 981v3 1004v0-1 1005v0 1005v3 1056v0 1056v3 1057v0 1057v3 1058v0 1058v3 1059v1-2 1060v1-2 1061v1-2 1101v0 1101v3 1102v0 1102v3 1103v0 1103v3 1104v1-2 1105v1-2 1106v1-2 1197v0 1197v3 1198v0 1198v3 1199v0 1199v3 1200v1-2 1201v1-2 1202v1-2 1248v0 1248v3 1249v0 1249v3 1250v0 1250v3 1251v1-2 1252v1-2 1253v1-2 1312v0 1312v3 1313v1-2 1335v0 1335v3 1336v1-2 1364v1-2 1365v2-3 1388v0-1 1389v0 1389v3 1412v0-1 1413v0 1413v3 1436v0-1 1437v0 1437v3 " · `align_axis19` = "uaxis" · `align_group20` = "19v1-2 20v0 20v3 43v1-2 44v0 44v3 67v1-2 68v0 68v3 91v1-2 92v0 92v3 115v1-2 116v0 116v3 139v1-2 140v0 140v3 163v1-2 164v0 164v3 187v1-2 188v0 188v3 211v1-2 212v0 212v3 235v1-2 236v0 236v3 259v1-2 260v0 260v3 283v1-2 284v0 284v3 307v1-2 308v0 308v3 331v1-2 332v0 332v3 355v1-2 356v0 356v3 379v1-2 380v0 380v3 403v1-2 404v0 404v3 427v1-2 428v0 428v3 451v1-2 452v0 452v3 475v1-2 476v0 476v3 663v0 663v3 664v0 664v3 665v0 665v3 666v1-2 667v1-2 668v1-2 726v0 726v3 727v0 727v3 728v0 728v3 729v1-2 730v1-2 731v1-2 804v0 804v3 805v0 805v3 806v0 806v3 807v1-2 808v1-2 809v1-2 873v0 873v3 874v0 874v3 875v0 875v3 876v1-2 877v1-2 878v1-2 931v0-1 932v2-3 955v1-2 956v0 956v3 979v1-2 980v2-3 1003v1-2 1004v2-3 1053v0 1053v3 1054v0 1054v3 1055v0 1055v3 1056v1-2 1057v1-2 1058v1-2 1104v0 1104v3 1105v0 1105v3 1106v0 1106v3 1107v1-2 1108v1-2 1109v1-2 1194v0 1194v3 1195v0 1195v3 1196v0 1196v3 1197v1-2 1198v1-2 1199v1-2 1251v0 1251v3 1252v0 1252v3 1253v0 1253v3 1254v1-2 1255v1-2 1256v1-2 1311v0 1311v3 1312v1-2 1334v0 1334v3 1335v1-2 1363v0-1 1364v0 1364v3 1387v1-2 1388v2-3 1411v1-2 1412v2-3 1435v1-2 1436v2-3 " · `align_axis20` = "uaxis" · `align_group21` = "18v1-2 19v0 19v3 42v1-2 43v0 43v3 66v1-2 67v0 67v3 90v1-2 91v0 91v3 114v1-2 115v0 115v3 138v1-2 139v0 139v3 162v1-2 163v0 163v3 186v1-2 187v0 187v3 210v1-2 211v0 211v3 234v1-2 235v0 235v3 258v1-2 259v0 259v3 282v1-2 283v0 283v3 306v1-2 307v0 307v3 330v1-2 331v0 331v3 354v1-2 355v0 355v3 378v1-2 379v0 379v3 402v1-2 403v0 403v3 426v1-2 427v0 427v3 450v1-2 451v0 451v3 474v1-2 475v0 475v3 660v0 660v3 661v0 661v3 662v0 662v3 663v1-2 664v1-2 665v1-2 729v0 729v3 730v0 730v3 731v0 731v3 732v1-2 733v1-2 734v1-2 801v0 801v3 802v0 802v3 803v0 803v3 804v1-2 805v1-2 806v1-2 876v0 876v3 877v0 877v3 878v0 878v3 879v1-2 880v1-2 881v1-2 930v0-1 931v2-3 954v1-2 955v0 955v3 978v0-1 979v0 979v3 1002v0-1 1003v0 1003v3 1050v0 1050v3 1051v0 1051v3 1052v0 1052v3 1053v1-2 1054v1-2 1055v1-2 1107v0 1107v3 1108v0 1108v3 1109v0 1109v3 1110v1-2 1111v1-2 1112v1-2 1191v0 1191v3 1192v0 1192v3 1193v0 1193v3 1194v1-2 1195v1-2 1196v1-2 1254v0 1254v3 1255v0 1255v3 1256v0 1256v3 1257v1-2 1258v1-2 1259v1-2 1310v0 1310v3 1311v1-2 1333v0 1333v3 1334v1-2 1362v1-2 1363v2-3 1386v0-1 1387v0 1387v3 1410v0-1 1411v0 1411v3 1434v0-1 1435v0 1435v3 " · `align_axis21` = "uaxis" · `align_group22` = "17v1-2 18v0 18v3 41v1-2 42v0 42v3 65v1-2 66v0 66v3 89v1-2 90v0 90v3 113v1-2 114v0 114v3 137v1-2 138v0 138v3 161v1-2 162v0 162v3 185v1-2 186v0 186v3 209v1-2 210v0 210v3 233v1-2 234v0 234v3 257v1-2 258v0 258v3 281v1-2 282v0 282v3 305v1-2 306v0 306v3 329v1-2 330v0 330v3 353v1-2 354v0 354v3 377v1-2 378v0 378v3 401v1-2 402v0 402v3 425v1-2 426v0 426v3 449v1-2 450v0 450v3 473v1-2 474v0 474v3 657v0 657v3 658v0 658v3 659v0 659v3 660v1-2 661v1-2 662v1-2 732v0 732v3 733v0 733v3 734v0 734v3 735v1-2 736v1-2 737v1-2 798v0 798v3 799v0 799v3 800v0 800v3 801v1-2 802v1-2 803v1-2 879v0 879v3 880v0 880v3 881v0 881v3 882v1-2 883v1-2 884v1-2 929v0-1 930v2-3 953v0-1 954v0 954v3 977v1-2 978v2-3 1001v1-2 1002v2-3 1047v0 1047v3 1048v0 1048v3 1049v0 1049v3 1050v1-2 1051v1-2 1052v1-2 1110v0 1110v3 1111v0 1111v3 1112v0 1112v3 1113v1-2 1114v1-2 1115v1-2 1188v0 1188v3 1189v0 1189v3 1190v0 1190v3 1191v1-2 1192v1-2 1193v1-2 1257v0 1257v3 1258v0 1258v3 1259v0 1259v3 1260v1-2 1261v1-2 1262v1-2 1309v0 1309v3 1310v1-2 1332v0 1332v3 1333v1-2 1361v0-1 1362v0 1362v3 1385v1-2 1386v2-3 1409v0-1 1410v2-3 1433v1-2 1434v2-3 " · `align_axis22` = "uaxis" · `align_group23` = "16v1-2 17v0 17v3 40v1-2 41v0 41v3 64v1-2 65v0 65v3 88v1-2 89v0 89v3 112v1-2 113v0 113v3 136v1-2 137v0 137v3 160v1-2 161v0 161v3 184v1-2 185v0 185v3 208v1-2 209v0 209v3 232v1-2 233v0 233v3 256v1-2 257v0 257v3 280v1-2 281v0 281v3 304v1-2 305v0 305v3 328v1-2 329v0 329v3 352v1-2 353v0 353v3 376v1-2 377v0 377v3 400v1-2 401v0 401v3 424v1-2 425v0 425v3 448v1-2 449v0 449v3 472v1-2 473v0 473v3 654v0 654v3 655v0 655v3 656v0 656v3 657v1-2 658v1-2 659v1-2 735v0 735v3 736v0 736v3 737v0 737v3 738v1-2 739v1-2 740v1-2 795v0 795v3 796v0 796v3 797v0 797v3 798v1-2 799v1-2 800v1-2 882v0 882v3 883v0 883v3 884v0 884v3 885v1-2 886v1-2 887v1-2 928v0-1 929v2-3 952v0-1 953v2-3 976v0-1 977v0 977v3 1000v0-1 1001v0 1001v3 1044v0 1044v3 1045v0 1045v3 1046v0 1046v3 1047v1-2 1048v1-2 1049v1-2 1113v0 1113v3 1114v0 1114v3 1115v0 1115v3 1116v1-2 1117v1-2 1118v1-2 1185v0 1185v3 1186v0 1186v3 1187v0 1187v3 1188v1-2 1189v1-2 1190v1-2 1260v0 1260v3 1261v0 1261v3 1262v0 1262v3 1263v1-2 1264v1-2 1265v1-2 1308v0 1308v3 1309v1-2 1331v0 1331v3 1332v1-2 1360v1-2 1361v2-3 1384v1-2 1385v0 1385v3 1408v1-2 1409v2-3 1432v0-1 1433v0 1433v3 " · `align_axis23` = "uaxis" · `align_group24` = "14v1-2 15v0 15v3 38v1-2 39v0 39v3 62v1-2 63v0 63v3 86v1-2 87v0 87v3 110v1-2 111v0 111v3 134v1-2 135v0 135v3 158v1-2 159v0 159v3 182v1-2 183v0 183v3 206v1-2 207v0 207v3 230v1-2 231v0 231v3 254v1-2 255v0 255v3 278v1-2 279v0 279v3 302v1-2 303v0 303v3 326v1-2 327v0 327v3 350v1-2 351v0 351v3 374v1-2 375v0 375v3 398v1-2 399v0 399v3 422v1-2 423v0 423v3 446v1-2 447v0 447v3 470v1-2 471v0 471v3 648v0 648v3 649v0 649v3 650v0 650v3 651v1-2 652v1-2 653v1-2 741v0 741v3 742v0 742v3 743v0 743v3 744v1-2 745v1-2 746v1-2 789v0 789v3 790v0 790v3 791v0 791v3 792v1-2 793v1-2 794v1-2 888v0 888v3 889v0 889v3 890v0 890v3 891v1-2 892v1-2 893v1-2 926v0-1 927v2-3 950v0-1 951v2-3 974v0-1 975v0 975v3 998v0-1 999v0 999v3 1038v0 1038v3 1039v0 1039v3 1040v0 1040v3 1041v1-2 1042v1-2 1043v1-2 1119v0 1119v3 1120v0 1120v3 1121v0 1121v3 1122v1-2 1123v1-2 1124v1-2 1179v0 1179v3 1180v0 1180v3 1181v0 1181v3 1182v1-2 1183v1-2 1184v1-2 1266v0 1266v3 1267v0 1267v3 1268v0 1268v3 1269v1-2 1270v1-2 1271v1-2 1306v0 1306v3 1307v1-2 1329v0 1329v3 1330v1-2 1358v1-2 1359v2-3 1382v0-1 1383v0 1383v3 1406v0-1 1407v2-3 1430v0-1 1431v0 1431v3 " · `align_axis24` = "uaxis" · `align_group25` = "0v1-2 1v0 1v3 24v1-2 25v0 25v3 48v1-2 49v0 49v3 72v1-2 73v0 73v3 96v1-2 97v0 97v3 120v1-2 121v0 121v3 144v1-2 145v0 145v3 168v1-2 169v0 169v3 192v1-2 193v0 193v3 216v1-2 217v0 217v3 240v1-2 241v0 241v3 264v1-2 265v0 265v3 288v1-2 289v0 289v3 312v1-2 313v0 313v3 336v1-2 337v0 337v3 360v1-2 361v0 361v3 384v1-2 385v0 385v3 408v1-2 409v0 409v3 432v1-2 433v0 433v3 456v1-2 457v0 457v3 678v0 678v3 679v0 679v3 680v0 680v3 681v1-2 682v1-2 683v1-2 711v0 711v3 712v0 712v3 713v0 713v3 714v1-2 715v1-2 716v1-2 819v0 819v3 820v0 820v3 821v0 821v3 822v1-2 823v1-2 824v1-2 858v0 858v3 859v0 859v3 860v0 860v3 861v1-2 862v1-2 863v1-2 912v1-2 913v0 913v3 936v1-2 937v0 937v3 960v0-1 961v0 961v3 984v0-1 985v0 985v3 1068v0 1068v3 1069v0 1069v3 1070v0 1070v3 1071v1-2 1072v1-2 1073v1-2 1089v0 1089v3 1090v0 1090v3 1091v0 1091v3 1092v1-2 1093v1-2 1094v1-2 1209v0 1209v3 1210v0 1210v3 1211v0 1211v3 1212v1-2 1213v1-2 1214v1-2 1236v0 1236v3 1237v0 1237v3 1238v0 1238v3 1239v1-2 1240v1-2 1241v1-2 1316v0 1316v3 1317v1-2 1339v0 1339v3 1340v1-2 1344v1-2 1345v2-3 1368v1-2 1369v0 1369v3 1392v0-1 1393v0 1393v3 1416v0-1 1417v0 1417v3 " · `align_axis25` = "uaxis" · `lalign_group0` = "192v2-3 193v2-3 194v2-3 195v2-3 196v2-3 197v2-3 198v2-3 199v2-3 200v2-3 201v2-3 202v2-3 203v2-3 204v2-3 205v2-3 206v2-3 207v2-3 208v2-3 209v2-3 210v2-3 211v2-3 212v2-3 213v2-3 214v2-3 215v2-3 216v0-1 217v0-1 218v0-1 219v0-1 220v0-1 221v0-1 222v0-1 223v0-1 224v0-1 225v0-1 226v0-1 227v0-1 228v0-1 229v0-1 230v0-1 231v0-1 232v0-1 233v0-1 234v0-1 235v0-1 236v0-1 237v0-1 238v0-1 239v0-1 " · `lalign_axis0` = "vaxis" · `lalign_group1` = "432v2-3 433v2-3 434v2-3 435v2-3 436v2-3 437v2-3 438v2-3 439v2-3 440v2-3 441v2-3 442v2-3 443v2-3 444v2-3 445v2-3 446v2-3 447v2-3 448v2-3 449v2-3 450v2-3 451v2-3 452v2-3 453v2-3 454v2-3 455v2-3 456v0-1 457v0-1 458v0-1 459v0-1 460v0-1 461v0-1 462v0-1 463v0-1 464v0-1 465v0-1 466v0-1 467v0-1 468v0-1 469v0-1 470v0-1 471v0-1 472v0-1 473v0-1 474v0-1 475v0-1 476v0-1 477v0-1 478v0-1 479v0-1 " · `lalign_axis1` = "vaxis" · `lalign_group2` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 21v0-1 22v0-1 23v0-1 " · `lalign_axis2` = "vaxis" · `lalign_group3` = "12v0 12v3 36v0 36v3 60v0 60v3 84v0 84v3 108v0 108v3 132v0 132v3 156v0 156v3 180v0 180v3 204v0 204v3 228v0 228v3 252v0 252v3 276v0 276v3 300v0 300v3 324v0 324v3 348v0 348v3 372v0 372v3 396v0 396v3 420v0 420v3 444v0 444v3 468v0 468v3 642v1-2 643v1-2 644v1-2 750v0 750v3 751v0 751v3 752v0 752v3 783v1-2 784v1-2 785v1-2 897v0 897v3 898v0 898v3 899v0 899v3 924v2-3 948v2-3 972v2-3 996v2-3 1032v1-2 1033v1-2 1034v1-2 1128v0 1128v3 1129v0 1129v3 1130v0 1130v3 1173v1-2 1174v1-2 1175v1-2 1275v0 1275v3 1276v0 1276v3 1277v0 1277v3 1304v1-2 1327v1-2 1356v0 1356v3 1380v2-3 1404v2-3 1428v2-3 " · `lalign_axis3` = "uaxis" · `lalign_group4` = "456v2-3 457v2-3 458v2-3 459v2-3 460v2-3 461v2-3 462v2-3 463v2-3 464v2-3 465v2-3 466v2-3 467v2-3 468v2-3 469v2-3 470v2-3 471v2-3 472v2-3 473v2-3 474v2-3 475v2-3 476v2-3 477v2-3 478v2-3 479v2-3 " · `lalign_axis4` = "vaxis" · `lalign_group5` = "6v1-2 7v0 7v3 30v1-2 31v0 31v3 54v1-2 55v0 55v3 78v1-2 79v0 79v3 102v1-2 103v0 103v3 126v1-2 127v0 127v3 150v1-2 151v0 151v3 174v1-2 175v0 175v3 198v1-2 199v0 199v3 222v1-2 223v0 223v3 246v1-2 247v0 247v3 270v1-2 271v0 271v3 294v1-2 295v0 295v3 318v1-2 319v0 319v3 342v1-2 343v0 343v3 366v1-2 367v0 367v3 390v1-2 391v0 391v3 414v1-2 415v0 415v3 438v1-2 439v0 439v3 462v1-2 463v0 463v3 624v0 624v3 625v0 625v3 626v0 626v3 627v1-2 628v1-2 629v1-2 696v1-2 697v1-2 698v1-2 765v0 765v3 766v0 766v3 767v0 767v3 768v1-2 769v1-2 770v1-2 837v0 837v3 838v0 838v3 839v0 839v3 840v0 840v3 841v0 841v3 842v0 842v3 843v1-2 844v1-2 845v1-2 918v1-2 919v0 919v3 942v0-1 943v2-3 966v0-1 967v0 967v3 990v0-1 991v0 991v3 1014v0 1014v3 1015v0 1015v3 1016v0 1016v3 1017v1-2 1018v1-2 1019v1-2 1143v0 1143v3 1144v0 1144v3 1145v0 1145v3 1146v1-2 1147v1-2 1148v1-2 1155v0 1155v3 1156v0 1156v3 1157v0 1157v3 1158v1-2 1159v1-2 1160v1-2 1290v0 1290v3 1291v0 1291v3 1292v0 1292v3 1293v1-2 1294v1-2 1295v1-2 1298v0 1298v3 1299v1-2 1321v0 1321v3 1322v1-2 1350v1-2 1351v2-3 1374v0-1 1375v2-3 1398v1-2 1399v2-3 1422v0-1 1423v0 1423v3 " · `lalign_axis5` = "uaxis" · `lalign_group6` = "11v1-2 35v1-2 59v1-2 83v1-2 107v1-2 131v1-2 155v1-2 179v1-2 203v1-2 227v1-2 251v1-2 275v2 299v1-2 323v1-2 347v1-2 371v1-2 395v1-2 419v1-2 443v1-2 467v1-2 639v0 639v3 640v0 640v3 641v0 641v3 753v1-2 754v1-2 755v1-2 780v0 780v3 781v0 781v3 782v0 782v3 900v1-2 901v1-2 902v1-2 923v0-1 947v0-1 971v1-2 995v1-2 1170v0 1170v3 1171v0 1171v3 1172v0 1172v3 1278v1-2 1279v1-2 1280v1-2 1326v0 1326v3 1355v0-1 1379v1-2 1403v1 " · `lalign_axis6` = "uaxis" · `lalign_group7` = "408v2-3 409v2-3 410v2-3 411v2-3 412v2-3 413v2-3 414v2-3 415v2-3 416v2-3 417v2-3 418v2-3 419v2-3 420v2-3 421v2-3 422v2-3 423v2-3 424v2-3 425v2-3 426v2-3 427v2-3 428v2-3 429v2-3 430v2-3 431v2-3 432v0-1 433v0-1 434v0-1 435v0-1 436v0-1 437v0-1 438v0-1 439v0-1 440v0-1 441v0-1 442v0-1 443v0-1 444v0-1 445v0-1 446v0-1 447v0-1 448v0-1 449v0-1 450v0-1 451v0-1 452v0-1 453v0-1 454v0-1 455v0-1 " · `lalign_axis7` = "vaxis" · `lalign_group8` = "216v2-3 217v2-3 218v2-3 219v2-3 220v2-3 221v2-3 222v2-3 223v2-3 224v2-3 225v2-3 226v2-3 227v2-3 228v2-3 229v2-3 230v2-3 231v2-3 232v2-3 233v2-3 234v2-3 235v2-3 236v2-3 237v2-3 238v2-3 239v2-3 240v0-1 241v0-1 242v0-1 243v0-1 244v0-1 245v0-1 246v0-1 247v0-1 248v0-1 249v0-1 250v0-1 251v0-1 252v0-1 253v0-1 254v0-1 255v0-1 256v0-1 257v0-1 258v0-1 259v0-1 260v0-1 261v0-1 262v0-1 263v0-1 " · `lalign_axis8` = "vaxis" · `lalign_group9` = "48v2-3 49v2-3 50v2-3 51v2-3 52v2-3 53v2-3 54v2-3 55v2-3 56v2-3 57v2-3 58v2-3 59v2-3 60v2-3 61v2-3 62v2-3 63v2-3 64v2-3 65v2-3 66v2-3 67v2-3 68v2-3 69v2-3 70v2-3 71v2-3 912v0-1 913v0-1 914v0-1 915v0-1 916v0-1 917v0-1 918v0-1 919v0-1 920v0-1 921v0-1 922v0 922v3 923v0 923v3 924v0 924v3 925v0 925v3 926v0 926v3 927v0 927v3 928v0 928v3 929v0 929v3 930v0 930v3 931v0 931v3 932v0 932v3 933v0 933v3 934v0-1 935v0-1 " · `lalign_axis9` = "vaxis" · `lalign_group10` = "120v0-1 121v0-1 122v0-1 123v0-1 124v0-1 125v0-1 126v0-1 127v0-1 128v0-1 129v0-1 130v0-1 131v0-1 132v0-1 133v0-1 134v0-1 135v0-1 136v0-1 137v0-1 138v0-1 139v0-1 140v0-1 141v0-1 142v0-1 143v0-1 984v1-2 985v2-3 986v1-2 987v2-3 988v1-2 989v2-3 990v1-2 991v2-3 992v1-2 993v2-3 994v1-2 995v2-3 996v1-2 997v2-3 998v1-2 999v2-3 1000v1-2 1001v2-3 1002v1-2 1003v2-3 1004v1-2 1005v2-3 1006v1-2 1007v2-3 " · `lalign_axis10` = "vaxis" · `lalign_group11` = "4v1-2 5v0 5v3 28v1-2 29v0 29v3 52v1-2 53v0 53v3 76v1-2 77v0 77v3 100v1-2 101v0 101v3 124v1-2 125v0 125v3 148v1-2 149v0 149v3 172v1-2 173v0 173v3 196v1-2 197v0 197v3 220v1-2 221v0 221v3 244v1-2 245v0 245v3 268v1-2 269v0 269v3 292v1-2 293v0 293v3 316v1-2 317v0 317v3 340v1-2 341v0 341v3 364v1-2 365v0 365v3 388v1-2 389v0 389v3 412v1-2 413v0 413v3 436v1-2 437v0 437v3 460v1-2 461v0 461v3 690v0 690v3 691v0 691v3 692v0 692v3 693v1-2 694v1-2 695v1-2 699v0 699v3 700v0 700v3 701v0 701v3 702v1-2 703v1-2 704v1-2 831v0 831v3 832v0 832v3 833v0 833v3 834v1-2 835v1-2 836v1-2 846v0 846v3 847v0 847v3 848v0 848v3 849v1-2 850v1-2 851v1-2 916v1-2 917v0 917v3 940v1-2 941v0 941v3 964v0-1 965v0 965v3 988v0-1 989v0 989v3 1008v0 1008v3 1009v0 1009v3 1010v0 1010v3 1011v1-2 1012v1-2 1013v1-2 1080v1-2 1081v1-2 1082v1-2 1149v0 1149v3 1150v0 1150v3 1151v0 1151v3 1152v1-2 1153v1-2 1154v1-2 1221v0 1221v3 1222v0 1222v3 1223v0 1223v3 1224v0 1224v3 1225v0 1225v3 1226v0 1226v3 1227v1-2 1228v1-2 1229v1-2 1296v0 1296v3 1297v1-2 1320v1-2 1343v0 1343v3 1348v1-2 1349v2-3 1372v0-1 1373v2-3 1396v0-1 1397v2-3 1420v0-1 1421v0 1421v3 " · `lalign_axis11` = "uaxis" · `lalign_group12` = "22v1-2 23v0 23v3 46v1-2 47v0 47v3 70v1-2 71v0 71v3 94v1-2 95v0 95v3 118v1-2 119v0 119v3 142v1-2 143v0 143v3 166v1-2 167v0 167v3 190v1-2 191v0 191v3 214v1-2 215v0 215v3 238v1-2 239v0 239v3 262v1-2 263v0 263v3 286v1-2 287v0 287v3 310v1-2 311v0 311v3 334v1-2 335v0 335v3 358v1-2 359v0 359v3 382v1-2 383v0 383v3 406v1-2 407v0 407v3 430v1-2 431v0 431v3 454v1-2 455v0 455v3 478v1-2 479v0 479v3 672v0 672v3 673v0 673v3 674v0 674v3 675v1-2 676v1-2 677v1-2 717v0 717v3 718v0 718v3 719v0 719v3 720v1-2 721v1-2 722v1-2 813v0 813v3 814v0 814v3 815v0 815v3 816v1-2 817v1-2 818v1-2 864v0 864v3 865v0 865v3 866v0 866v3 867v1-2 868v1-2 869v1-2 934v1-2 935v0 935v3 958v1-2 959v0 959v3 982v0-1 983v0 983v3 1006v0-1 1007v0 1007v3 1062v0 1062v3 1063v0 1063v3 1064v0 1064v3 1065v1-2 1066v1-2 1067v1-2 1095v0 1095v3 1096v0 1096v3 1097v0 1097v3 1098v1-2 1099v1-2 1100v1-2 1203v0 1203v3 1204v0 1204v3 1205v0 1205v3 1206v1-2 1207v1-2 1208v1-2 1242v0 1242v3 1243v0 1243v3 1244v0 1244v3 1245v1-2 1246v1-2 1247v1-2 1314v0 1314v3 1315v1-2 1337v0 1337v3 1338v1-2 1366v1-2 1367v2-3 1390v0-1 1391v2-3 1414v1-2 1415v2-3 1438v0-1 1439v0 1439v3 " · `lalign_axis12` = "uaxis" · `lalign_group13` = "7v1-2 8v0 8v3 31v1-2 32v0 32v3 55v1-2 56v0 56v3 79v1-2 80v0 80v3 103v1-2 104v0 104v3 127v1-2 128v0 128v3 151v1-2 152v0 152v3 175v1-2 176v0 176v3 199v1-2 200v0 200v3 223v1-2 224v0 224v3 247v1-2 248v0 248v3 271v1-2 272v0 272v3 295v1-2 296v0 296v3 319v1-2 320v0 320v3 343v1-2 344v0 344v3 367v1-2 368v0 368v3 391v1-2 392v0 392v3 415v1-2 416v0 416v3 439v1-2 440v0 440v3 463v1-2 464v0 464v3 627v0 627v3 628v0 628v3 629v0 629v3 630v1-2 631v1-2 632v1-2 762v0 762v3 763v0 763v3 764v0 764v3 765v1-2 766v1-2 767v1-2 768v0 768v3 769v0 769v3 770v0 770v3 771v1-2 772v1-2 773v1-2 840v1-2 841v1-2 842v1-2 909v0 909v3 910v0 910v3 911v0 911v3 919v1-2 920v0 920v3 943v0-1 944v2-3 967v1-2 968v2-3 991v1-2 992v2-3 1017v0 1017v3 1018v0 1018v3 1019v0 1019v3 1020v1-2 1021v1-2 1022v1-2 1140v0 1140v3 1141v0 1141v3 1142v0 1142v3 1143v1-2 1144v1-2 1145v1-2 1158v0 1158v3 1159v0 1159v3 1160v0 1160v3 1161v1-2 1162v1-2 1163v1-2 1287v0 1287v3 1288v0 1288v3 1289v0 1289v3 1290v1-2 1291v1-2 1292v1-2 1299v0 1299v3 1300v1-2 1322v0 1322v3 1323v1-2 1351v0-1 1352v0 1352v3 1375v0-1 1376v0 1376v3 1399v0-1 1400v0 1400v3 1423v1-2 1424v2-3 " · `lalign_axis13` = "uaxis" · `lalign_group14` = "8v1-2 9v0 9v3 32v1-2 33v0 33v3 56v1-2 57v0 57v3 80v1-2 81v0 81v3 104v1-2 105v0 105v3 128v1-2 129v0 129v3 152v1-2 153v0 153v3 176v1-2 177v0 177v3 200v1-2 201v0 201v3 224v1-2 225v0 225v3 248v1-2 249v0 249v3 272v1-2 273v0 273v3 296v1-2 297v0 297v3 320v1-2 321v0 321v3 344v1-2 345v0 345v3 368v1-2 369v0 369v3 392v1-2 393v0 393v3 416v1-2 417v0 417v3 440v1-2 441v0 441v3 464v1-2 465v0 465v3 630v0 630v3 631v0 631v3 632v0 632v3 633v1-2 634v1-2 635v1-2 759v0 759v3 760v0 760v3 761v0 761v3 762v1-2 763v1-2 764v1-2 771v0 771v3 772v0 772v3 773v0 773v3 774v1-2 775v1-2 776v1-2 906v0 906v3 907v0 907v3 908v0 908v3 909v1-2 910v1-2 911v1-2 920v1-2 921v0 921v3 944v0-1 945v2-3 968v0-1 969v0 969v3 992v0-1 993v0 993v3 1020v0 1020v3 1021v0 1021v3 1022v0 1022v3 1023v1-2 1024v1-2 1025v1-2 1137v0 1137v3 1138v0 1138v3 1139v0 1139v3 1140v1-2 1141v1-2 1142v1-2 1161v0 1161v3 1162v0 1162v3 1163v0 1163v3 1164v1-2 1165v1-2 1166v1-2 1284v0 1284v3 1285v0 1285v3 1286v0 1286v3 1287v1-2 1288v1-2 1289v1-2 1300v0 1300v3 1301v1-2 1323v0 1323v3 1324v1-2 1352v1-2 1353v2-3 1376v1-2 1377v2-3 1400v1-2 1401v2-3 1424v0-1 1425v0 1425v3 " · `lalign_axis14` = "uaxis" · `lalign_group15` = "9v1-2 10v0 10v3 33v1-2 34v0 34v3 57v1-2 58v0 58v3 81v1-2 82v0 82v3 105v1-2 106v0 106v3 129v1-2 130v0 130v3 153v1-2 154v0 154v3 177v1-2 178v0 178v3 201v1-2 202v0 202v3 225v1-2 226v0 226v3 249v1-2 250v0 250v3 273v1-2 274v0 274v3 297v1-2 298v0 298v3 321v1-2 322v0 322v3 345v1-2 346v0 346v3 369v1-2 370v0 370v3 393v1-2 394v0 394v3 417v1-2 418v0 418v3 441v1-2 442v0 442v3 465v1-2 466v0 466v3 633v0 633v3 634v0 634v3 635v0 635v3 636v1-2 637v1-2 638v1-2 756v0 756v3 757v0 757v3 758v0 758v3 759v1-2 760v1-2 761v1-2 774v0 774v3 775v0 775v3 776v0 776v3 777v1-2 778v1-2 779v1-2 903v0 903v3 904v0 904v3 905v0 905v3 906v1-2 907v1-2 908v1-2 921v1-2 922v2-3 945v0-1 946v2-3 969v1-2 970v2-3 993v1-2 994v2-3 1023v0 1023v3 1024v0 1024v3 1025v0 1025v3 1026v1-2 1027v1-2 1028v1-2 1134v0 1134v3 1135v0 1135v3 1136v0 1136v3 1137v1-2 1138v1-2 1139v1-2 1164v0 1164v3 1165v0 1165v3 1166v0 1166v3 1167v1-2 1168v1-2 1169v1-2 1281v0 1281v3 1282v0 1282v3 1283v0 1283v3 1284v1-2 1285v1-2 1286v1-2 1301v0 1301v3 1302v1-2 1324v0 1324v3 1325v1-2 1353v0-1 1354v0 1354v3 1377v0-1 1378v0 1378v3 1401v0-1 1402v0 1402v3 1425v1-2 1426v2-3 " · `lalign_axis15` = "uaxis" · `lalign_group16` = "10v1-2 11v0 11v3 34v1-2 35v0 35v3 58v1-2 59v0 59v3 82v1-2 83v0 83v3 106v1-2 107v0 107v3 130v1-2 131v0 131v3 154v1-2 155v0 155v3 178v1-2 179v0 179v3 202v1-2 203v0 203v3 226v1-2 227v0 227v3 250v1-2 251v0 251v3 274v1-2 275v0 275v3 298v1-2 299v0 299v3 322v1-2 323v0 323v3 346v1-2 347v0 347v3 370v1-2 371v0 371v3 394v1-2 395v0 395v3 418v1-2 419v0 419v3 442v1-2 443v0 443v3 466v1-2 467v0 467v3 636v0 636v3 637v0 637v3 638v0 638v3 639v1-2 640v1-2 641v1-2 753v0 753v3 754v0 754v3 755v0 755v3 756v1-2 757v1-2 758v1-2 777v0 777v3 778v0 778v3 779v0 779v3 780v1-2 781v1-2 782v1-2 900v0 900v3 901v0 901v3 902v0 902v3 903v1-2 904v1-2 905v1-2 922v0-1 923v2-3 946v0-1 947v2-3 970v0-1 971v0 971v3 994v0-1 995v0 995v3 1026v0 1026v3 1027v0 1027v3 1028v0 1028v3 1029v1-2 1030v1-2 1031v1-2 1131v0 1131v3 1132v0 1132v3 1133v0 1133v3 1134v1-2 1135v1-2 1136v1-2 1167v0 1167v3 1168v0 1168v3 1169v0 1169v3 1170v1-2 1171v1-2 1172v1-2 1278v0 1278v3 1279v0 1279v3 1280v0 1280v3 1281v1-2 1282v1-2 1283v1-2 1302v0 1302v3 1303v1-2 1325v0 1325v3 1326v1-2 1354v1-2 1355v2-3 1378v1-2 1379v0 1379v3 1402v1-2 1403v0 1403v3 1426v0-1 1427v0 1427v3 " · `lalign_axis16` = "uaxis" · `lalign_group17` = "22v1-2 23v0 23v3 46v1-2 47v0 47v3 70v1-2 71v0 71v3 94v1-2 95v0 95v3 118v1-2 119v0 119v3 142v1-2 143v0 143v3 166v1-2 167v0 167v3 190v1-2 191v0 191v3 214v1-2 215v0 215v3 238v1-2 239v0 239v3 262v1-2 263v0 263v3 286v1-2 287v0 287v3 310v1-2 311v0 311v3 334v1-2 335v0 335v3 358v1-2 359v0 359v3 382v1-2 383v0 383v3 406v1-2 407v0 407v3 430v1-2 431v0 431v3 454v1-2 455v0 455v3 478v1-2 479v0 479v3 672v0 672v3 673v0 673v3 674v0 674v3 675v1-2 676v1-2 677v1-2 717v0 717v3 718v0 718v3 719v0 719v3 720v1-2 721v1-2 722v1-2 813v0 813v3 814v0 814v3 815v0 815v3 816v1-2 817v1-2 818v1-2 864v0 864v3 865v0 865v3 866v0 866v3 867v1-2 868v1-2 869v1-2 934v1-2 935v0 935v3 958v1-2 959v0 959v3 982v0-1 983v0 983v3 1006v0-1 1007v0 1007v3 1062v0 1062v3 1063v0 1063v3 1064v0 1064v3 1065v1-2 1066v1-2 1067v1-2 1095v0 1095v3 1096v0 1096v3 1097v0 1097v3 1098v1-2 1099v1-2 1100v1-2 1203v0 1203v3 1204v0 1204v3 1205v0 1205v3 1206v1-2 1207v1-2 1208v1-2 1242v0 1242v3 1243v0 1243v3 1244v0 1244v3 1245v1-2 1246v1-2 1247v1-2 1314v0 1314v3 1315v1-2 1337v0 1337v3 1338v1-2 1366v1-2 1367v2-3 1390v0-1 1391v2-3 1414v1-2 1415v2-3 1438v0-1 1439v0 1439v3 " · `lalign_axis17` = "uaxis" · `lalign_group18` = "21v1-2 22v0 22v3 45v1-2 46v0 46v3 69v1-2 70v0 70v3 93v1-2 94v0 94v3 117v1-2 118v0 118v3 141v1-2 142v0 142v3 165v1-2 166v0 166v3 189v1-2 190v0 190v3 213v1-2 214v0 214v3 237v1-2 238v0 238v3 261v1-2 262v0 262v3 285v1-2 286v0 286v3 309v1-2 310v0 310v3 333v1-2 334v0 334v3 357v1-2 358v0 358v3 381v1-2 382v0 382v3 405v1-2 406v0 406v3 429v1-2 430v0 430v3 453v1-2 454v0 454v3 477v1-2 478v0 478v3 669v0 669v3 670v0 670v3 671v0 671v3 672v1-2 673v1-2 674v1-2 720v0 720v3 721v0 721v3 722v0 722v3 723v1-2 724v1-2 725v1-2 810v0 810v3 811v0 811v3 812v0 812v3 813v1-2 814v1-2 815v1-2 867v0 867v3 868v0 868v3 869v0 869v3 870v1-2 871v1-2 872v1-2 933v0-1 934v0 934v3 957v1-2 958v0 958v3 981v1-2 982v2-3 1005v1-2 1006v2-3 1059v0 1059v3 1060v0 1060v3 1061v0 1061v3 1062v1-2 1063v1-2 1064v1-2 1098v0 1098v3 1099v0 1099v3 1100v0 1100v3 1101v1-2 1102v1-2 1103v1-2 1200v0 1200v3 1201v0 1201v3 1202v0 1202v3 1203v1-2 1204v1-2 1205v1-2 1245v0 1245v3 1246v0 1246v3 1247v0 1247v3 1248v1-2 1249v1-2 1250v1-2 1313v0 1313v3 1314v1-2 1336v0 1336v3 1337v1-2 1365v0-1 1366v0 1366v3 1389v1-2 1390v2-3 1413v1-2 1414v0 1414v3 1437v1-2 1438v2-3 " · `lalign_axis18` = "uaxis" · `lalign_group19` = "20v1-2 21v0 21v3 44v1-2 45v0 45v3 68v1-2 69v0 69v3 92v1-2 93v0 93v3 116v1-2 117v0 117v3 140v1-2 141v0 141v3 164v1-2 165v0 165v3 188v1-2 189v0 189v3 212v1-2 213v0 213v3 236v1-2 237v0 237v3 260v1-2 261v0 261v3 284v1-2 285v0 285v3 308v1-2 309v0 309v3 332v1-2 333v0 333v3 356v1-2 357v0 357v3 380v1-2 381v0 381v3 404v1-2 405v0 405v3 428v1-2 429v0 429v3 452v1-2 453v0 453v3 476v1-2 477v0 477v3 666v0 666v3 667v0 667v3 668v0 668v3 669v1-2 670v1-2 671v1-2 723v0 723v3 724v0 724v3 725v0 725v3 726v1-2 727v1-2 728v1-2 807v0 807v3 808v0 808v3 809v0 809v3 810v1-2 811v1-2 812v1-2 870v0 870v3 871v0 871v3 872v0 872v3 873v1-2 874v1-2 875v1-2 932v0-1 933v2-3 956v1-2 957v0 957v3 980v0-1 981v0 981v3 1004v0-1 1005v0 1005v3 1056v0 1056v3 1057v0 1057v3 1058v0 1058v3 1059v1-2 1060v1-2 1061v1-2 1101v0 1101v3 1102v0 1102v3 1103v0 1103v3 1104v1-2 1105v1-2 1106v1-2 1197v0 1197v3 1198v0 1198v3 1199v0 1199v3 1200v1-2 1201v1-2 1202v1-2 1248v0 1248v3 1249v0 1249v3 1250v0 1250v3 1251v1-2 1252v1-2 1253v1-2 1312v0 1312v3 1313v1-2 1335v0 1335v3 1336v1-2 1364v1-2 1365v2-3 1388v0-1 1389v0 1389v3 1412v0-1 1413v0 1413v3 1436v0-1 1437v0 1437v3 " · `lalign_axis19` = "uaxis" · `lalign_group20` = "19v1-2 20v0 20v3 43v1-2 44v0 44v3 67v1-2 68v0 68v3 91v1-2 92v0 92v3 115v1-2 116v0 116v3 139v1-2 140v0 140v3 163v1-2 164v0 164v3 187v1-2 188v0 188v3 211v1-2 212v0 212v3 235v1-2 236v0 236v3 259v1-2 260v0 260v3 283v1-2 284v0 284v3 307v1-2 308v0 308v3 331v1-2 332v0 332v3 355v1-2 356v0 356v3 379v1-2 380v0 380v3 403v1-2 404v0 404v3 427v1-2 428v0 428v3 451v1-2 452v0 452v3 475v1-2 476v0 476v3 663v0 663v3 664v0 664v3 665v0 665v3 666v1-2 667v1-2 668v1-2 726v0 726v3 727v0 727v3 728v0 728v3 729v1-2 730v1-2 731v1-2 804v0 804v3 805v0 805v3 806v0 806v3 807v1-2 808v1-2 809v1-2 873v0 873v3 874v0 874v3 875v0 875v3 876v1-2 877v1-2 878v1-2 931v0-1 932v2-3 955v1-2 956v0 956v3 979v1-2 980v2-3 1003v1-2 1004v2-3 1053v0 1053v3 1054v0 1054v3 1055v0 1055v3 1056v1-2 1057v1-2 1058v1-2 1104v0 1104v3 1105v0 1105v3 1106v0 1106v3 1107v1-2 1108v1-2 1109v1-2 1194v0 1194v3 1195v0 1195v3 1196v0 1196v3 1197v1-2 1198v1-2 1199v1-2 1251v0 1251v3 1252v0 1252v3 1253v0 1253v3 1254v1-2 1255v1-2 1256v1-2 1311v0 1311v3 1312v1-2 1334v0 1334v3 1335v1-2 1363v0-1 1364v0 1364v3 1387v1-2 1388v2-3 1411v1-2 1412v2-3 1435v1-2 1436v2-3 " · `lalign_axis20` = "uaxis" · `lalign_group21` = "18v1-2 19v0 19v3 42v1-2 43v0 43v3 66v1-2 67v0 67v3 90v1-2 91v0 91v3 114v1-2 115v0 115v3 138v1-2 139v0 139v3 162v1-2 163v0 163v3 186v1-2 187v0 187v3 210v1-2 211v0 211v3 234v1-2 235v0 235v3 258v1-2 259v0 259v3 282v1-2 283v0 283v3 306v1-2 307v0 307v3 330v1-2 331v0 331v3 354v1-2 355v0 355v3 378v1-2 379v0 379v3 402v1-2 403v0 403v3 426v1-2 427v0 427v3 450v1-2 451v0 451v3 474v1-2 475v0 475v3 660v0 660v3 661v0 661v3 662v0 662v3 663v1-2 664v1-2 665v1-2 729v0 729v3 730v0 730v3 731v0 731v3 732v1-2 733v1-2 734v1-2 801v0 801v3 802v0 802v3 803v0 803v3 804v1-2 805v1-2 806v1-2 876v0 876v3 877v0 877v3 878v0 878v3 879v1-2 880v1-2 881v1-2 930v0-1 931v2-3 954v1-2 955v0 955v3 978v0-1 979v0 979v3 1002v0-1 1003v0 1003v3 1050v0 1050v3 1051v0 1051v3 1052v0 1052v3 1053v1-2 1054v1-2 1055v1-2 1107v0 1107v3 1108v0 1108v3 1109v0 1109v3 1110v1-2 1111v1-2 1112v1-2 1191v0 1191v3 1192v0 1192v3 1193v0 1193v3 1194v1-2 1195v1-2 1196v1-2 1254v0 1254v3 1255v0 1255v3 1256v0 1256v3 1257v1-2 1258v1-2 1259v1-2 1310v0 1310v3 1311v1-2 1333v0 1333v3 1334v1-2 1362v1-2 1363v2-3 1386v0-1 1387v0 1387v3 1410v0-1 1411v0 1411v3 1434v0-1 1435v0 1435v3 " · `lalign_axis21` = "uaxis" · `lalign_group22` = "17v1-2 18v0 18v3 41v1-2 42v0 42v3 65v1-2 66v0 66v3 89v1-2 90v0 90v3 113v1-2 114v0 114v3 137v1-2 138v0 138v3 161v1-2 162v0 162v3 185v1-2 186v0 186v3 209v1-2 210v0 210v3 233v1-2 234v0 234v3 257v1-2 258v0 258v3 281v1-2 282v0 282v3 305v1-2 306v0 306v3 329v1-2 330v0 330v3 353v1-2 354v0 354v3 377v1-2 378v0 378v3 401v1-2 402v0 402v3 425v1-2 426v0 426v3 449v1-2 450v0 450v3 473v1-2 474v0 474v3 657v0 657v3 658v0 658v3 659v0 659v3 660v1-2 661v1-2 662v1-2 732v0 732v3 733v0 733v3 734v0 734v3 735v1-2 736v1-2 737v1-2 798v0 798v3 799v0 799v3 800v0 800v3 801v1-2 802v1-2 803v1-2 879v0 879v3 880v0 880v3 881v0 881v3 882v1-2 883v1-2 884v1-2 929v0-1 930v2-3 953v0-1 954v0 954v3 977v1-2 978v2-3 1001v1-2 1002v2-3 1047v0 1047v3 1048v0 1048v3 1049v0 1049v3 1050v1-2 1051v1-2 1052v1-2 1110v0 1110v3 1111v0 1111v3 1112v0 1112v3 1113v1-2 1114v1-2 1115v1-2 1188v0 1188v3 1189v0 1189v3 1190v0 1190v3 1191v1-2 1192v1-2 1193v1-2 1257v0 1257v3 1258v0 1258v3 1259v0 1259v3 1260v1-2 1261v1-2 1262v1-2 1309v0 1309v3 1310v1-2 1332v0 1332v3 1333v1-2 1361v0-1 1362v0 1362v3 1385v1-2 1386v2-3 1409v0-1 1410v2-3 1433v1-2 1434v2-3 " · `lalign_axis22` = "uaxis" · `lalign_group23` = "16v1-2 17v0 17v3 40v1-2 41v0 41v3 64v1-2 65v0 65v3 88v1-2 89v0 89v3 112v1-2 113v0 113v3 136v1-2 137v0 137v3 160v1-2 161v0 161v3 184v1-2 185v0 185v3 208v1-2 209v0 209v3 232v1-2 233v0 233v3 256v1-2 257v0 257v3 280v1-2 281v0 281v3 304v1-2 305v0 305v3 328v1-2 329v0 329v3 352v1-2 353v0 353v3 376v1-2 377v0 377v3 400v1-2 401v0 401v3 424v1-2 425v0 425v3 448v1-2 449v0 449v3 472v1-2 473v0 473v3 654v0 654v3 655v0 655v3 656v0 656v3 657v1-2 658v1-2 659v1-2 735v0 735v3 736v0 736v3 737v0 737v3 738v1-2 739v1-2 740v1-2 795v0 795v3 796v0 796v3 797v0 797v3 798v1-2 799v1-2 800v1-2 882v0 882v3 883v0 883v3 884v0 884v3 885v1-2 886v1-2 887v1-2 928v0-1 929v2-3 952v0-1 953v2-3 976v0-1 977v0 977v3 1000v0-1 1001v0 1001v3 1044v0 1044v3 1045v0 1045v3 1046v0 1046v3 1047v1-2 1048v1-2 1049v1-2 1113v0 1113v3 1114v0 1114v3 1115v0 1115v3 1116v1-2 1117v1-2 1118v1-2 1185v0 1185v3 1186v0 1186v3 1187v0 1187v3 1188v1-2 1189v1-2 1190v1-2 1260v0 1260v3 1261v0 1261v3 1262v0 1262v3 1263v1-2 1264v1-2 1265v1-2 1308v0 1308v3 1309v1-2 1331v0 1331v3 1332v1-2 1360v1-2 1361v2-3 1384v1-2 1385v0 1385v3 1408v1-2 1409v2-3 1432v0-1 1433v0 1433v3 " · `lalign_axis23` = "uaxis" · `lalign_group24` = "14v1-2 15v0 15v3 38v1-2 39v0 39v3 62v1-2 63v0 63v3 86v1-2 87v0 87v3 110v1-2 111v0 111v3 134v1-2 135v0 135v3 158v1-2 159v0 159v3 182v1-2 183v0 183v3 206v1-2 207v0 207v3 230v1-2 231v0 231v3 254v1-2 255v0 255v3 278v1-2 279v0 279v3 302v1-2 303v0 303v3 326v1-2 327v0 327v3 350v1-2 351v0 351v3 374v1-2 375v0 375v3 398v1-2 399v0 399v3 422v1-2 423v0 423v3 446v1-2 447v0 447v3 470v1-2 471v0 471v3 648v0 648v3 649v0 649v3 650v0 650v3 651v1-2 652v1-2 653v1-2 741v0 741v3 742v0 742v3 743v0 743v3 744v1-2 745v1-2 746v1-2 789v0 789v3 790v0 790v3 791v0 791v3 792v1-2 793v1-2 794v1-2 888v0 888v3 889v0 889v3 890v0 890v3 891v1-2 892v1-2 893v1-2 926v0-1 927v2-3 950v0-1 951v2-3 974v0-1 975v0 975v3 998v0-1 999v0 999v3 1038v0 1038v3 1039v0 1039v3 1040v0 1040v3 1041v1-2 1042v1-2 1043v1-2 1119v0 1119v3 1120v0 1120v3 1121v0 1121v3 1122v1-2 1123v1-2 1124v1-2 1179v0 1179v3 1180v0 1180v3 1181v0 1181v3 1182v1-2 1183v1-2 1184v1-2 1266v0 1266v3 1267v0 1267v3 1268v0 1268v3 1269v1-2 1270v1-2 1271v1-2 1306v0 1306v3 1307v1-2 1329v0 1329v3 1330v1-2 1358v1-2 1359v2-3 1382v0-1 1383v0 1383v3 1406v0-1 1407v2-3 1430v0-1 1431v0 1431v3 " · `lalign_axis24` = "uaxis" · `lalign_group25` = "0v1-2 1v0 1v3 24v1-2 25v0 25v3 48v1-2 49v0 49v3 72v1-2 73v0 73v3 96v1-2 97v0 97v3 120v1-2 121v0 121v3 144v1-2 145v0 145v3 168v1-2 169v0 169v3 192v1-2 193v0 193v3 216v1-2 217v0 217v3 240v1-2 241v0 241v3 264v1-2 265v0 265v3 288v1-2 289v0 289v3 312v1-2 313v0 313v3 336v1-2 337v0 337v3 360v1-2 361v0 361v3 384v1-2 385v0 385v3 408v1-2 409v0 409v3 432v1-2 433v0 433v3 456v1-2 457v0 457v3 678v0 678v3 679v0 679v3 680v0 680v3 681v1-2 682v1-2 683v1-2 711v0 711v3 712v0 712v3 713v0 713v3 714v1-2 715v1-2 716v1-2 819v0 819v3 820v0 820v3 821v0 821v3 822v1-2 823v1-2 824v1-2 858v0 858v3 859v0 859v3 860v0 860v3 861v1-2 862v1-2 863v1-2 912v1-2 913v0 913v3 936v1-2 937v0 937v3 960v0-1 961v0 961v3 984v0-1 985v0 985v3 1068v0 1068v3 1069v0 1069v3 1070v0 1070v3 1071v1-2 1072v1-2 1073v1-2 1089v0 1089v3 1090v0 1090v3 1091v0 1091v3 1092v1-2 1093v1-2 1094v1-2 1209v0 1209v3 1210v0 1210v3 1211v0 1211v3 1212v1-2 1213v1-2 1214v1-2 1236v0 1236v3 1237v0 1237v3 1238v0 1238v3 1239v1-2 1240v1-2 1241v1-2 1316v0 1316v3 1317v1-2 1339v0 1339v3 1340v1-2 1344v1-2 1345v2-3 1368v1-2 1369v0 1369v3 1392v0-1 1393v0 1393v3 1416v0-1 1417v0 1417v3 " · `lalign_axis25` = "uaxis"

#### `/Parts/subnet1/attribdelete1` — `attribdelete`
- inputs: 0 ← `uvflatten1`
- parms: `ptdel` = Cd

#### `/Parts/subnet1/normal1` — `normal`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/Parts/subnet1/color3` — `color` [display, render]
- inputs: 0 ← `normal1`
- parms: `color` = 1 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

### Network `/Parts/subnet2` (40 nodes, context Sop)


#### `/Parts/subnet2/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet2/transform18` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.24639791250228882 0 -0.006351560354232788 · `r` = -18.3 0 0 · `s` = 0.02402436413930694 0.024024364139306937 0.024024364139306937 · `scale` = 1.59

#### `/Parts/subnet2/transform19` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.23602987825870514 0 -0.006351560354232788 · `r` = -18.3 0 0 · `s` = 0.02318951797065284 0.023189517970652843 0.023189517970652843 · `scale` = 1.59

#### `/Parts/subnet2/transform20` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.22645938396453857 0 -0.006351560354232788 · `r` = -18.3 0 0 · `s` = 0.0247170904206484 0.0247170904206484 0.0247170904206484 · `scale` = 1.59

#### `/Parts/subnet2/transform21` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.22645938396453857 0 -0.006351560354232788 · `r` = -18.3 0 0 · `s` = 0.06412130373696885 0.06412130373696885 0.06412130373696885 · `scale` = 1.59

#### `/Parts/subnet2/transform22` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.19284872710704803 0 -0.006351560354232788 · `r` = -18.3 0 0 · `s` = 0.0686184954090264 0.0686184954090264 0.0686184954090264 · `scale` = 1.59

#### `/Parts/subnet2/transform24` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.16276860982179642 0 -0.006351560354232788 · `r` = -17.45299625355188 0 0 · `s` = 0.0686184954090264 0.0686184954090264 0.0686184954090264 · `scale` = 1.59

#### `/Parts/subnet2/transform25` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.1581706777215004 0 -0.006351560354232788 · `r` = -17.45299625355188 0 0 · `s` = 0.0686184954090264 0.0686184954090264 0.0686184954090264 · `scale` = 1.39

#### `/Parts/subnet2/transform26` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.1507536694407463 0 -0.006351560354232788 · `r` = -17.45299625355188 0 0 · `s` = 0.070324178495345 0.070324178495345 0.070324178495345 · `scale` = 1.39

#### `/Parts/subnet2/transform27` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.13884328305721283 0 -0.006351560354232788 · `r` = -17.45299625355188 0 0 · `s` = 0.070324178495345 0.070324178495345 0.070324178495345 · `scale` = 1.45

#### `/Parts/subnet2/transform28` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.13884328305721283 0 -0.006351560354232788 · `r` = -17.45299625355188 0 0 · `s` = 0.070324178495345 0.070324178495345 0.070324178495345 · `scale` = 1.64

#### `/Parts/subnet2/transform29` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = -0.01855752244591713 0 -0.006256729364395142 · `r` = -17.45299625355188 0 0 · `s` = 0.070324178495345 0.070324178495345 0.070324178495345 · `scale` = 1.76

#### `/Parts/subnet2/merge3` — `merge`
- inputs: 0 ← `transform18`; 1 ← `transform19`; 2 ← `transform20`; 3 ← `transform21`; 4 ← `transform22`; 5 ← `transform24`; 6 ← `transform25`; 7 ← `transform26`; 8 ← `transform27`; 9 ← `transform28`; 10 ← `transform29`

#### `/Parts/subnet2/color2` — `color`
- inputs: 0 ← `merge3`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet2/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 5 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet2/transform16` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = -0.27488788962364197 0.6862603425979614 -0.006351560354232788 · `r` = -18.3 0 0 · `s` = 0.02402436413930694 0.024024364139306937 0.024024364139306937 · `scale` = 1

#### `/Parts/subnet2/transform17` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = -0.24639791250228882 0.6862603425979614 -0.006351560354232788 · `r` = -18.3 0 0 · `s` = 0.02402436413930694 0.024024364139306937 0.024024364139306937 · `scale` = 1

#### `/Parts/subnet2/merge2` — `merge`
- inputs: 0 ← `transform16`; 1 ← `transform17`

#### `/Parts/subnet2/color3` — `color`
- inputs: 0 ← `merge2`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet2/skin2` — `skin`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet2/skin3` — `skin` [display, render]
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet2/convert1` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Parts/subnet2/polyfill1` — `polyfill`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/Parts/subnet2/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/subnet2/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = "edges" · `offset` = 0.001 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/Parts/subnet2/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/subnet2/convert2` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Parts/subnet2/polyfill3` — `polyfill`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/Parts/subnet2/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/subnet2/EdgeBev1` — `groupcreate`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "off" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180 · `groupedges` = "on" · `dominedgeangle` = "on" · `minedgeangle` = 62.3 · `domaxedgeangle` = "on" · `maxedgeangle` = 99.2

#### `/Parts/subnet2/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=259)]: `group` = EdgeBev1 · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 5 · `allowvertexsplits` = "on"

#### `/Parts/subnet2/merge4` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `polybevel1`

#### `/Parts/subnet2/reverse1` — `reverse`
- inputs: 0 ← `merge4`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/subnet2/normal1` — `normal`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/Parts/subnet2/divide1` — `divide`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `planar` = "off" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Parts/subnet2/output0` — `output`
- inputs: 0 ← `divide1`
- parms: `outputidx` = 0

#### `/Parts/subnet2/merge1` — `merge`
- inputs: 0 ← `transform29`; 1 ← `transform28`; 2 ← `transform27`; 3 ← `transform26`; 4 ← `transform25`

#### `/Parts/subnet2/merge5` — `merge`
- inputs: 0 ← `transform22`; 1 ← `transform21`; 2 ← `transform20`; 3 ← `transform19`; 4 ← `transform18`

#### `/Parts/subnet2/merge6` — `merge`
- inputs: 0 ← `merge1`; 1 ← `merge5`

#### `/Parts/subnet2/skin4` — `skin`
- inputs: 0 ← `merge6`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

### Network `/Parts/subnet3` (66 nodes, context Sop)


#### `/Parts/subnet3/circle3` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 12 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet3/transform31` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0.26067405939102173 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.027327948903891345 0.02732794890389135 0.02732794890389135 · `scale` = 1

#### `/Parts/subnet3/transform32` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0.23891466856002808 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.027327948903891345 0.02732794890389135 0.02732794890389135 · `scale` = 1

#### `/Parts/subnet3/transform33` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0.23332323133945465 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.027327948903891345 0.02732794890389135 0.02732794890389135 · `scale` = 0.74

#### `/Parts/subnet3/transform34` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0.21772129833698273 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.027327948903891345 0.02732794890389135 0.02732794890389135 · `scale` = 0.74

#### `/Parts/subnet3/transform35` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0.21772129833698273 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.027327948903891345 0.02732794890389135 0.02732794890389135 · `scale` = 1.04

#### `/Parts/subnet3/transform36` — `xform`
- inputs: 0 ← `circle3`
- parms [defaults: consensus(n=3618)]: `t` = 0.17740878462791443 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.03597628614992553 0.03597628614992553 0.03597628614992553 · `scale` = 1.04

#### `/Parts/subnet3/merge3` — `merge`
- inputs: 0 ← `transform31`; 1 ← `transform32`; 2 ← `transform33`; 3 ← `transform34`; 4 ← `transform35`; 5 ← `transform36`

#### `/Parts/subnet3/color2` — `color`
- inputs: 0 ← `merge3`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet3/circle2` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 5 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet3/transform16` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0.2995629608631134 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.02402436413930694 0.024024364139306937 0.024024364139306937 · `scale` = 1

#### `/Parts/subnet3/transform30` — `xform`
- inputs: 0 ← `circle2`
- parms [defaults: consensus(n=3618)]: `t` = 0.26067405939102173 0.6902859807014465 -0.009508021175861359 · `r` = -40.802059555256704 0 0 · `s` = 0.027327948903891345 0.02732794890389135 0.02732794890389135 · `scale` = 1

#### `/Parts/subnet3/merge2` — `merge`
- inputs: 0 ← `transform16`; 1 ← `transform30`

#### `/Parts/subnet3/color3` — `color`
- inputs: 0 ← `merge2`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet3/skin2` — `skin`
- inputs: 0 ← `color2`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet3/skin3` — `skin`
- inputs: 0 ← `color3`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet3/convert1` — `convert`
- inputs: 0 ← `skin3`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Parts/subnet3/fuse4` — `fuse::2.0`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/subnet3/convert4` — `convert`
- inputs: 0 ← `merge2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Parts/subnet3/reverse1` — `reverse`
- inputs: 0 ← `convert4`
- parms: `group` = 0 · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/subnet3/merge7` — `merge`
- inputs: 0 ← `fuse4`; 1 ← `reverse1`

#### `/Parts/subnet3/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/subnet3/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = 0.0012 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/Parts/subnet3/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/subnet3/convert2` — `convert`
- inputs: 0 ← `skin2`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 1 · `divv` = 0 · `orderu` = 4

#### `/Parts/subnet3/polyfill2` — `polyfill`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=158)]: `group` = "p13-12-11-10-9-8-7-6-5-4-3-2-1-0-23-22-21-20-19-18-17-16-15-14-13 p133-132-131-130-129-128-127-126-125-124-123-122-121-120-143-142-141-140-139-138-137-136-135-134-133" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "on"

#### `/Parts/subnet3/fuse2` — `fuse::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/subnet3/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=259)]: `group` = "p109-110-111-112-113-114-115-116-117-118-119-96-97-98-99-100-101-102-103-104-105-106-107-108-109 p35-36-37-38-39-40-41-42-43-44-45-46-47-24-25-26-27-28-29-30-31-32-33-34-35 p12-11-10-9-8-7-6-5-4-3-2-1-0-23-22-21-20-19-18-17-16-15-14-13-12" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Parts/subnet3/group2` — `groupcreate`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p141-152-296-117-329-185-93-69-202-346-45-375-231-250-394-21-423-279 p278-279-280-281-282-283-284-285-286-287-264-265-266-267-268-269-270-271-272-273-274-275-276-277-278 p91-92-93-94-95-72-73-74-75-76-77-78-79-80-81-82-83-84-85-86-87-88-89-90-91 p69-68-67-66-65-64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-71-70-69 p187-188-189-190-191-168-169-170-171-172-173-174-175-176-177-178-179-180-181-182-183-184-185-186-187 p149-150-151-152-153-154-155-156-157-158-159-160-161-162-163-164-165-166-167-144-145-146-147-148-149 p134-133-132-131-130-129-128-127-126-125-124-123-122-121-120-143-142-141-140-139-138-137-136-135-134" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/subnet3/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = group2 · `alignments` = 15 · `layoutseamgroup` = group2 · `lalignments` = 15 · `align_group0` = "337v1-2 338v2-3 339v1-2 340v2-3 341v1-2 342v2-3 343v1-2 344v2-3 345v1-2 346v2-3 347v1-2 348v2-3 349v1-2 350v2-3 351v1-2 352v2-3 353v1-2 354v2-3 355v1-2 356v2-3 357v1-2 358v2-3 359v1-2 360v2-3 " · `align_axis0` = "uaxis" · `align_group1` = "265v0-1 267v0-1 269v0-1 271v0-1 273v0-1 275v0-1 277v0-1 279v0-1 281v0-1 283v0-1 285v0-1 287v0-1 289v0-1 291v0-1 293v0-1 295v0-1 297v0-1 299v0-1 301v0-1 303v0-1 305v0-1 307v0-1 309v0-1 311v0-1 " · `align_axis1` = "uaxis" · `align_group2` = "139v0 139v3 140v0 140v3 199v1-2 200v1-2 235v0 235v3 236v0 236v3 295v1-2 296v1-2 333v1-2 357v0-1 " · `align_axis2` = "vaxis" · `align_group3` = "141v1-2 142v1-2 197v0 197v3 198v0 198v3 237v1-2 238v1-2 293v0 293v3 294v0 294v3 334v2-3 358v0 358v3 " · `align_axis3` = "vaxis" · `align_group4` = "372v1 373v3 385v0-1 386v0 386v3 387v0-1 388v0 388v3 389v0-1 390v0 390v3 391v0-1 392v0 392v3 393v0-1 394v0 394v3 395v0-1 396v0 396v3 397v0-1 398v0 398v3 399v0-1 400v0 400v3 401v0-1 402v0 402v3 403v0-1 404v0 404v3 405v0-1 406v0 406v3 407v0-1 408v0 408v3 " · `align_axis4` = "uaxis" · `align_group5` = "385v0-1 386v0 386v3 387v0-1 388v0 388v3 389v0-1 390v0 390v3 391v0-1 392v0 392v3 393v0-1 394v0 394v3 395v0-1 396v0 396v3 397v0-1 398v0 398v3 399v0-1 400v0 400v3 401v0-1 402v0 402v3 403v0-1 404v0 404v3 405v0-1 406v0 406v3 407v0-1 408v0 408v3 " · `align_axis5` = "uaxis" · `align_group6` = "406v2-3 " · `align_axis6` = "vaxis" · `align_group7` = "405v1-2 " · `align_axis7` = "vaxis" · `align_group8` = "25v0-1 27v0-1 29v0-1 31v0-1 33v0-1 35v0-1 37v0-1 39v0-1 41v0-1 43v0-1 45v0-1 47v0-1 49v0-1 51v0-1 53v0-1 55v0-1 57v0-1 59v0-1 61v0-1 63v0-1 65v0-1 67v0-1 69v0-1 71v0-1 " · `align_axis8` = "uaxis" · `align_group9` = "39v0 39v3 40v0 40v3 107v1-2 108v1-2 " · `align_axis9` = "vaxis" · `align_group10` = "41v2 42v1-2 105v0 105v3 106v0 106v3 " · `align_axis10` = "vaxis" · `align_group11` = "73v0-1 75v0-1 77v0-1 79v0-1 81v0-1 83v0-1 85v0-1 87v0-1 89v0-1 91v0-1 93v0-1 95v0-1 97v0-1 99v0-1 101v0-1 103v0-1 105v0-1 107v0-1 109v0-1 111v0-1 113v0-1 115v0-1 117v0-1 119v0-1 " · `align_axis11` = "uaxis" · `align_group12` = "37v0 37v3 38v0 38v3 39v1-2 40v1-2 107v0 107v3 108v0 108v3 109v1-2 110v1-2 " · `align_axis12` = "vaxis" · `align_group13` = "39v0 39v3 40v0 40v3 107v1-2 108v1-2 " · `align_axis13` = "vaxis" · `align_group14` = "35v0 35v3 36v0 36v3 37v1-2 38v1-2 109v0 109v3 110v0 110v3 111v1-2 112v1-2 " · `align_axis14` = "vaxis" · `lalign_group0` = "337v1-2 338v2-3 339v1-2 340v2-3 341v1-2 342v2-3 343v1-2 344v2-3 345v1-2 346v2-3 347v1-2 348v2-3 349v1-2 350v2-3 351v1-2 352v2-3 353v1-2 354v2-3 355v1-2 356v2-3 357v1-2 358v2-3 359v1-2 360v2-3 " · `lalign_axis0` = "uaxis" · `lalign_group1` = "265v0-1 267v0-1 269v0-1 271v0-1 273v0-1 275v0-1 277v0-1 279v0-1 281v0-1 283v0-1 285v0-1 287v0-1 289v0-1 291v0-1 293v0-1 295v0-1 297v0-1 299v0-1 301v0-1 303v0-1 305v0-1 307v0-1 309v0-1 311v0-1 " · `lalign_axis1` = "uaxis" · `lalign_group2` = "139v0 139v3 140v0 140v3 199v1-2 200v1-2 235v0 235v3 236v0 236v3 295v1-2 296v1-2 333v1-2 357v0-1 " · `lalign_axis2` = "vaxis" · `lalign_group3` = "141v1-2 142v1-2 197v0 197v3 198v0 198v3 237v1-2 238v1-2 293v0 293v3 294v0 294v3 334v2-3 358v0 358v3 " · `lalign_axis3` = "vaxis" · `lalign_group4` = "372v1 373v3 385v0-1 386v0 386v3 387v0-1 388v0 388v3 389v0-1 390v0 390v3 391v0-1 392v0 392v3 393v0-1 394v0 394v3 395v0-1 396v0 396v3 397v0-1 398v0 398v3 399v0-1 400v0 400v3 401v0-1 402v0 402v3 403v0-1 404v0 404v3 405v0-1 406v0 406v3 407v0-1 408v0 408v3 " · `lalign_axis4` = "uaxis" · `lalign_group5` = "385v0-1 386v0 386v3 387v0-1 388v0 388v3 389v0-1 390v0 390v3 391v0-1 392v0 392v3 393v0-1 394v0 394v3 395v0-1 396v0 396v3 397v0-1 398v0 398v3 399v0-1 400v0 400v3 401v0-1 402v0 402v3 403v0-1 404v0 404v3 405v0-1 406v0 406v3 407v0-1 408v0 408v3 " · `lalign_axis5` = "uaxis" · `lalign_group6` = "406v2-3 " · `lalign_axis6` = "vaxis" · `lalign_group7` = "405v1-2 " · `lalign_axis7` = "vaxis" · `lalign_group8` = "25v0-1 27v0-1 29v0-1 31v0-1 33v0-1 35v0-1 37v0-1 39v0-1 41v0-1 43v0-1 45v0-1 47v0-1 49v0-1 51v0-1 53v0-1 55v0-1 57v0-1 59v0-1 61v0-1 63v0-1 65v0-1 67v0-1 69v0-1 71v0-1 " · `lalign_axis8` = "uaxis" · `lalign_group9` = "39v0 39v3 40v0 40v3 107v1-2 108v1-2 " · `lalign_axis9` = "vaxis" · `lalign_group10` = "41v2 42v1-2 105v0 105v3 106v0 106v3 " · `lalign_axis10` = "vaxis" · `lalign_group11` = "73v0-1 75v0-1 77v0-1 79v0-1 81v0-1 83v0-1 85v0-1 87v0-1 89v0-1 91v0-1 93v0-1 95v0-1 97v0-1 99v0-1 101v0-1 103v0-1 105v0-1 107v0-1 109v0-1 111v0-1 113v0-1 115v0-1 117v0-1 119v0-1 " · `lalign_axis11` = "uaxis" · `lalign_group12` = "37v0 37v3 38v0 38v3 39v1-2 40v1-2 107v0 107v3 108v0 108v3 109v1-2 110v1-2 " · `lalign_axis12` = "vaxis" · `lalign_group13` = "39v0 39v3 40v0 40v3 107v1-2 108v1-2 " · `lalign_axis13` = "vaxis" · `lalign_group14` = "35v0 35v3 36v0 36v3 37v1-2 38v1-2 109v0 109v3 110v0 110v3 111v1-2 112v1-2 " · `lalign_axis14` = "vaxis"

#### `/Parts/subnet3/delete2` — `delete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/subnet3/group3` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "on" · `groupnormal` = "on" · `dir` = -1 0 0 · `angle` = 0

#### `/Parts/subnet3/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=2149)]: `group` = group3 · `dist` = 0 · `inset` = 0.02 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/subnet3/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = 0.029 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/Parts/subnet3/merge1` — `merge`
- inputs: 0 ← `uvflatten2`; 1 ← `polyextrude2`

#### `/Parts/subnet3/circle4` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet3/transform37` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = 0.17339687049388885 0.6902859807014465 -0.009508021175861359 · `r` = -36.175830706802955 0 0 · `s` = 0.03855126117921132 0.03855126117921132 0.03855126117921132 · `scale` = 0.88

#### `/Parts/subnet3/transform38` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = 0.16755050420761108 0.6902859807014465 -0.009508021175861359 · `r` = -35.022832051108736 0 0 · `s` = 0.03855126117921132 0.03855126117921132 0.03855126117921132 · `scale` = 1.72

#### `/Parts/subnet3/transform39` — `xform`
- inputs: 0 ← `circle4`
- parms [defaults: consensus(n=3618)]: `t` = 0.14862141013145447 0.6895232796669006 -0.009508021175861359 · `r` = -35.022832051108736 0 0 · `s` = 0.03855126117921132 0.03855126117921132 0.03855126117921132 · `scale` = 1.72

#### `/Parts/subnet3/merge5` — `merge`
- inputs: 0 ← `transform37`; 1 ← `transform38`; 2 ← `transform39`

#### `/Parts/subnet3/color4` — `color`
- inputs: 0 ← `merge5`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet3/skin4` — `skin`
- inputs: 0 ← `color4`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet3/subnet1` — `subnet`
- inputs: 0 ← `skin4`

#### `/Parts/subnet3/fuse3` — `fuse::2.0`
- inputs: 0 ← `subnet1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/subnet3/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=259)]: `group` = "" · `grouptype` = 4 · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/Parts/subnet3/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/subnet3/circle5` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "yz" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 3 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet3/transform41` — `xform`
- inputs: 0 ← `circle5`
- parms [defaults: consensus(n=3618)]: `t` = 0.14862141013145447 0.6895232796669006 -0.009508021175861359 · `r` = -35.022832051108736 0 0 · `s` = 0.038333807274956264 0.038333807274956264 0.038333807274956264 · `scale` = 1.72

#### `/Parts/subnet3/transform42` — `xform`
- inputs: 0 ← `circle5`
- parms [defaults: consensus(n=3618)]: `t` = 0.14321015775203705 0.6895232796669006 -0.009508021175861359 · `r` = -35.022832051108736 0 0 · `s` = 0.038333807274956264 0.038333807274956264 0.038333807274956264 · `scale` = 1.72

#### `/Parts/subnet3/transform43` — `xform`
- inputs: 0 ← `circle5`
- parms [defaults: consensus(n=3618)]: `t` = 0.14179565012454987 0.6895232796669006 -0.009508021175861359 · `r` = -35.022832051108736 0 0 · `s` = 0.038333807274956264 0.038333807274956264 0.038333807274956264 · `scale` = 2.24

#### `/Parts/subnet3/transform44` — `xform`
- inputs: 0 ← `circle5`
- parms [defaults: consensus(n=3618)]: `t` = 0.0943157970905304 0.6895232796669006 -0.009508021175861359 · `r` = -35.022832051108736 0 0 · `s` = 0.038333807274956264 0.038333807274956264 0.038333807274956264 · `scale` = 2.56

#### `/Parts/subnet3/merge6` — `merge`
- inputs: 0 ← `transform41`; 1 ← `transform42`; 2 ← `transform43`; 3 ← `transform44`

#### `/Parts/subnet3/color5` — `color`
- inputs: 0 ← `merge6`
- parms: `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet3/skin5` — `skin`
- inputs: 0 ← `color5`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet3/convert3` — `convert`
- inputs: 0 ← `skin5`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/Parts/subnet3/polyfill3` — `polyfill`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=158)]: `group` = p11-12-13-14-15-16-17-18-19-20-0-1-2-3-4-5-6-7-8-9-10-11 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Parts/subnet3/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=259)]: `group` = p52-53-54-55-56-57-58-59-60-61-62-42-43-44-45-46-47-48-49-50-51-52 · `grouptype` = "edges" · `offset` = 0.004 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Parts/subnet3/group1` — `groupcreate`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p7-28-109-151-49-144-102-70 p8-7-6-5-4-3-2-1-0-20-19-18-17-16-15-14-13-12-11-10-9-8" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/subnet3/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = group1 · `alignments` = 4 · `layoutseamgroup` = group1 · `lalignments` = 0 · `align_group0` = "127v1-2 128v1-2 129v2-3 130v1-2 131v2-3 132v2-3 133v1-2 134v2-3 135v2-3 136v1-2 137v2-3 138v2-3 139v1-2 140v1-2 141v2-3 142v1-2 143v1-2 144v2-3 145v1-2 146v2-3 147v2-3 " · `align_axis0` = "uaxis" · `align_group1` = "6v1-2 56v0 56v3 57v0 57v3 72v1-2 73v1-2 112v0-1 133v0-1 " · `align_axis1` = "vaxis" · `align_group2` = "7v0 7v3 58v1-2 59v1-2 70v0 70v3 71v0 71v3 113v2-3 134v0 134v3 " · `align_axis2` = "vaxis" · `align_group3` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0 10v1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 18v0-1 19v0-1 20v0-1 " · `align_axis3` = "uaxis"

#### `/Parts/subnet3/polyfill4` — `polyfill`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "on"

#### `/Parts/subnet3/delete1` — `delete`
- inputs: 0 ← `polyfill4`
- parms [defaults: consensus(n=3347)]: `group` = patch · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/Parts/subnet3/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/subnet3/merge8` — `merge`
- inputs: 0 ← `uvflatten1`; 1 ← `uvunwrap3`

#### `/Parts/subnet3/merge4` — `merge`
- inputs: 0 ← `uvunwrap1`; 1 ← `merge1`; 2 ← `uvunwrap2`; 3 ← `merge8`

#### `/Parts/subnet3/normal1` — `normal`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

#### `/Parts/subnet3/uvlayout1` — `uvlayout::3.0` [display, render]
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "none" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3" · `udimtilemethod` = "grid"

### Network `/Parts/subnet3/subnet1` (6 nodes, context Sop)


#### `/Parts/subnet3/subnet1/convert3` — `convert`
- inputs: 0 ← `(0)`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Parts/subnet3/subnet1/polyfill3` — `polyfill`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=158)]: `group` = p16-15-14-13-12-17-16 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Parts/subnet3/subnet1/fuse3` — `fuse::2.0`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/subnet3/subnet1/fuse4` — `fuse::2.0`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/subnet3/subnet1/blast1` — `blast`
- inputs: 0 ← `fuse4`
- parms [defaults: consensus(n=1024)]: `group` = 0-5 · `negate` = "off"

#### `/Parts/subnet3/subnet1/polyfill4` — `polyfill` [display, render]
- inputs: 0 ← `blast1`
- parms [defaults: consensus(n=158)]: `group` = p2-3-4-5-0-1-2 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

### Network `/Parts/subnet4` (107 nodes, context Sop)


#### `/Parts/subnet4/circle6` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet4/transform42` — `xform`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.2522335946559906 · `r` = 0 0 0 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.72

#### `/Parts/subnet4/transform43` — `xform`
- inputs: 0 ← `circle6`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.22490639984607697 · `r` = 0 0 0 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.72

#### `/Parts/subnet4/merge7` — `merge`
- inputs: 0 ← `transform42`; 1 ← `transform43`

#### `/Parts/subnet4/color6` — `color`
- inputs: 0 ← `merge7`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet4/circle7` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet4/transform44` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.22490639984607697 · `r` = 0 0 0 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.72

#### `/Parts/subnet4/transform45` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.22490639984607697 · `r` = 0 0 0 · `s` = 0.016693619091757157 0.016693619091757157 0.016693619091757157 · `scale` = 1.98

#### `/Parts/subnet4/transform46` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.2123594582080841 · `r` = 0 0 0 · `s` = 0.016693619091757157 0.016693619091757157 0.016693619091757157 · `scale` = 1.98

#### `/Parts/subnet4/transform47` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.20995694398880005 · `r` = 0 0 0 · `s` = 0.016693619091757157 0.016693619091757157 0.016693619091757157 · `scale` = 2.47

#### `/Parts/subnet4/transform48` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.20754380524158478 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 2.47

#### `/Parts/subnet4/transform49` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.21041595935821533 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 2.73

#### `/Parts/subnet4/transform50` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.20597581565380096 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 2.89

#### `/Parts/subnet4/transform51` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.16697987914085388 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 3.319

#### `/Parts/subnet4/transform52` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.13808201998472214 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 3.72

#### `/Parts/subnet4/transform53` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.1338597759604454 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 3.35

#### `/Parts/subnet4/transform54` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.13256049901247025 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 3.35

#### `/Parts/subnet4/transform55` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.13256049901247025 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 3.73

#### `/Parts/subnet4/transform56` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.10272880829870701 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 4.05

#### `/Parts/subnet4/transform57` — `xform`
- inputs: 0 ← `circle7`
- parms [defaults: consensus(n=3618)]: `t` = 0.0005496502853929996 0.87253338098526 -0.03957540541887283 · `r` = 0 0 0 · `s` = 0.02729405617356457 0.02729405617356457 0.02729405617356457 · `scale` = 4.61

#### `/Parts/subnet4/merge8` — `merge`
- inputs: 0 ← `transform44`; 1 ← `transform45`; 2 ← `transform46`; 3 ← `transform47`; 4 ← `transform48`; 5 ← `transform49`; 6 ← `transform50`; 7 ← `transform51`; 8 ← `transform52`; 9 ← `transform53`; 10 ← `transform54`; 11 ← `transform55`; 12 ← `transform56`; 13 ← `transform57`

#### `/Parts/subnet4/color7` — `color`
- inputs: 0 ← `merge8`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet4/skin6` — `skin`
- inputs: 0 ← `color6`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet4/skin7` — `skin`
- inputs: 0 ← `color7`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet4/convert1` — `convert`
- inputs: 0 ← `skin6`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Parts/subnet4/polyfill1` — `polyfill`
- inputs: 0 ← `convert1`
- parms [defaults: consensus(n=158)]: `group` = "p11-10-9-8-7-6-11 p4-5-0-1-2-3-4" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Parts/subnet4/fuse1` — `fuse::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/Parts/subnet4/polybevel1` — `polybevel::2.0`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=259)]: `group` = "p7-1 p8-2 p9-3 p10-4 p0-6 p11-5 p4-3 p5-4 p3-2-1 p0-5 p1-0 p10-11 p9-10 p11-6-7 p8-9 p7-8" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "chamfer" · `divisions` = 1 · `allowvertexsplits` = "on"

#### `/Parts/subnet4/reverse3` — `reverse`
- inputs: 0 ← `polybevel1`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/subnet4/uvunwrap4` — `uvunwrap`
- inputs: 0 ← `reverse3`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/subnet4/convert2` — `convert`
- inputs: 0 ← `skin7`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 0 · `orderu` = 4

#### `/Parts/subnet4/polybevel2` — `polybevel::2.0`
- inputs: 0 ← `convert2`
- parms [defaults: consensus(n=259)]: `group` = p92-93-94-95-96-97-98-99-100-101-102-103-104-105-106-107-90-91-92 · `grouptype` = "edges" · `offset` = 0.0032 · `filletshape` = "round" · `divisions` = 5 · `allowvertexsplits` = "on"

#### `/Parts/subnet4/reverse1` — `reverse`
- inputs: 0 ← `polybevel2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/subnet4/polybevel3` — `polybevel::2.0`
- inputs: 0 ← `reverse1`
- parms [defaults: consensus(n=259)]: `group` = "p181-180-197-196-195-194-193-192-191-190-189-188-187-186-185-184-183-182-181 p127-126-143-142-141-140-139-138-137-136-135-134-133-132-131-130-129-128-127" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Parts/subnet4/group1` — `groupcreate`
- inputs: 0 ← `polybevel3`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p343-342-414-415-343 p414-180-181-415 p344-343 p415-416-344 p181-182-416 p345-344 p416-417-345 p182-183-417 p346-345 p417-418-346 p183-184-418 p347-346 p418-419-347 p184-185-419 p348-347 p419-420-348 p185-186-420 p349-348 p420-421-349 p186-187-421 p350-349 p421-422-350 p187-188-422 p351-350 p422-423-351 p188-189-423 p352-351 p423-424-352 p189-190-424 p353-352 p424-425-353 p190-191-425 p354-353 p425-426-354 p191-192-426 p355-354 p426-427-355 p192-193-427 p356-355 p427-428-356 p193-194-428 p357-356 p428-429-357 p194-195-429 p358-357 p429-430-358 p195-196-430 p359-358 p430-431-359 p196-197-431 p342-359 p431-414 p197-180 p361-360-432-433-361 p432-181 p180-433 p362-361 p433-434-362 p197-434 p363-362 p434-435-363 p196-435 p364-363 p435-436-364 p195-436 p365-364 p436-437-365 p194-437 p366-365 p437-438-366 p193-438 p367-366 p438-439-367 p192-439 p368-367 p439-440-368 p191-440 p369-368 p440-441-369 p190-441 p370-369 p441-442-370 p189-442 p371-370 p442-443-371 p188-443 p372-371 p443-444-372 p187-444 p373-372 p444-445-373 p186-445 p374-373 p445-446-374 p185-446 p375-374 p446-447-375 p184-447 p376-375 p447-448-376 p183-448 p377-376 p448-449-377 p182-449 p360-377 p449-432 p379-378-450-451-379 p450-126-127-451 p380-379 p451-452-380 p127-128-452 p381-380 p452-453-381 p128-129-453 p382-381 p453-454-382 p129-130-454 p383-382 p454-455-383 p130-131-455 p384-383 p455-456-384 p131-132-456 p385-384 p456-457-385 p132-133-457 p386-385 p457-458-386 p133-134-458 p387-386 p458-459-387 p134-135-459 p388-387 p459-460-388 p135-136-460 p389-388 p460-461-389 p136-137-461 p390-389 p461-462-390 p137-138-462 p391-390 p462-463-391 p138-139-463 p392-391 p463-464-392 p139-140-464 p393-392 p464-465-393 p140-141-465 p394-393 p465-466-394 p141-142-466 p395-394 p466-467-395 p142-143-467 p378-395 p467-450 p143-126 p397-396-468-469-397 p468-127 p126-469 p398-397 p469-470-398 p143-470 p399-398 p470-471-399 p142-471 p400-399 p471-472-400 p141-472 p401-400 p472-473-401 p140-473 p402-401 p473-474-402 p139-474 p403-402 p474-475-403 p138-475 p404-403 p475-476-404 p137-476 p405-404 p476-477-405 p136-477 p406-405 p477-478-406 p135-478 p407-406 p478-479-407 p134-479 p408-407 p479-480-408 p133-480 p409-408 p480-481-409 p132-481 p410-409 p481-482-410 p131-482 p411-410 p482-483-411 p130-483 p412-411 p483-484-412 p129-484 p413-412 p484-485-413 p128-485 p396-413 p485-468 p14-32-50-68-86-259-321-320-294-295-246-104-122-392 p401-158-176-356 p365-212-230 p51-50-49-48-47-46-45-44-43-42-41-40-39-38-37-36-53-52-51 p33-32-31-30-29-28-27-26-25-24-23-22-21-20-19-18-35-34-33 p89-88-87-86-85-84-83-82-81-80-79-78-77-76-75-74-73-72-89 p106-107-90-91-92-93-94-95-96-97-98-99-100-101-102-103-104-105-106" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/subnet4/edit2` — `edit`
- inputs: 0 ← `group1`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = p0-1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17-0 · `grouptype` = "edges" · `t` = 0 0 0 · `s` = 0.1 0.1 0.1 · `p` = 0.0005496498197317123 0.8725334405899048 -0.22490638494491577 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Parts/subnet4/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = group1 · `alignments` = 9 · `layoutseamgroup` = group1 · `lalignments` = 8 · `align_group0` = "72v0 72v3 73v0 73v3 74v0 74v3 75v0 75v3 76v0 76v3 77v0 77v3 78v0 78v3 79v0 79v3 80v0 80v3 81v0 81v3 82v0 82v3 83v0 83v3 84v0 84v3 85v0 85v3 86v0 86v3 87v0 87v3 88v0 88v3 89v0 89v3 " · `align_axis0` = "uaxis" · `align_group1` = "86v0-1 410v0 410v3 " · `align_axis1` = "vaxis" · `align_group2` = "108v1-2 109v1-2 110v1-2 111v1-2 112v1-2 113v1-2 114v1-2 115v1-2 116v1-2 117v1-2 118v1-2 119v1-2 120v1-2 121v1-2 122v1-2 123v1-2 124v1-2 125v1-2 " · `align_axis2` = "uaxis" · `align_group3` = "122v0-1 464v0 464v3 " · `align_axis3` = "vaxis" · `align_group4` = "121v2-3 463v2-3 " · `align_axis4` = "vaxis" · `align_group5` = "72v0 72v3 73v0 73v3 74v0 74v3 75v0 75v3 76v0 76v3 77v0 77v3 78v0 78v3 79v0 79v3 80v0 80v3 81v0 81v3 82v0 82v3 83v0 83v3 84v0 84v3 85v0 85v3 86v0 86v3 87v0 87v3 88v0 88v3 89v0 89v3 " · `align_axis5` = "uaxis" · `align_group6` = "85v2-3 409v1-2 " · `align_axis6` = "vaxis" · `align_group7` = "396v1-2 397v0-1 398v0-1 399v1-2 400v0-1 401v0-1 402v1-2 403v0-1 404v0-1 405v1-2 406v1-2 407v0-1 408v1-2 409v0-1 410v0-1 411v1-2 412v1-2 413v0-1 " · `align_axis7` = "uaxis" · `lalign_group0` = "72v0 72v3 73v0 73v3 74v0 74v3 75v0 75v3 76v0 76v3 77v0 77v3 78v0 78v3 79v0 79v3 80v0 80v3 81v0 81v3 82v0 82v3 83v0 83v3 84v0 84v3 85v0 85v3 86v0 86v3 87v0 87v3 88v0 88v3 89v0 89v3 " · `lalign_axis0` = "uaxis" · `lalign_group1` = "86v0-1 410v0 410v3 " · `lalign_axis1` = "vaxis" · `lalign_group2` = "108v1-2 109v1-2 110v1-2 111v1-2 112v1-2 113v1-2 114v1-2 115v1-2 116v1-2 117v1-2 118v1-2 119v1-2 120v1-2 121v1-2 122v1-2 123v1-2 124v1-2 125v1-2 " · `lalign_axis2` = "uaxis" · `lalign_group3` = "122v0-1 464v0 464v3 " · `lalign_axis3` = "vaxis" · `lalign_group4` = "121v2-3 463v2-3 " · `lalign_axis4` = "vaxis" · `lalign_group5` = "72v0 72v3 73v0 73v3 74v0 74v3 75v0 75v3 76v0 76v3 77v0 77v3 78v0 78v3 79v0 79v3 80v0 80v3 81v0 81v3 82v0 82v3 83v0 83v3 84v0 84v3 85v0 85v3 86v0 86v3 87v0 87v3 88v0 88v3 89v0 89v3 " · `lalign_axis5` = "uaxis" · `lalign_group6` = "85v2-3 409v1-2 " · `lalign_axis6` = "vaxis" · `lalign_group7` = "396v1-2 397v0-1 398v0-1 399v1-2 400v0-1 401v0-1 402v1-2 403v0-1 404v0-1 405v1-2 406v1-2 407v0-1 408v1-2 409v0-1 410v0-1 411v1-2 412v1-2 413v0-1 " · `lalign_axis7` = "uaxis" · `align_group8` = "36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 " · `align_axis8` = "vaxis"

#### `/Parts/subnet4/merge2` — `merge`
- inputs: 0 ← `uvunwrap4`; 1 ← `uvflatten1`

#### `/Parts/subnet4/circle8` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet4/transform58` — `xform`
- inputs: 0 ← `circle8`
- parms [defaults: consensus(n=3618)]: `t` = 0.001412330660969019 0.87253338098526 0.2525961101055145 · `r` = 0 0 -14.69906084209582 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.16

#### `/Parts/subnet4/transform59` — `xform`
- inputs: 0 ← `circle8`
- parms [defaults: consensus(n=3618)]: `t` = 0.001412330660969019 0.87253338098526 0.24788102507591248 · `r` = 0 0 -14.69906084209582 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.23

#### `/Parts/subnet4/merge9` — `merge`
- inputs: 0 ← `transform58`; 1 ← `transform59`

#### `/Parts/subnet4/color8` — `color`
- inputs: 0 ← `merge9`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet4/skin8` — `skin`
- inputs: 0 ← `color8`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet4/transform60` — `xform`
- inputs: 0 ← `circle8`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.2461930811405182 · `r` = 0 0 -6.763271291947111 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.62

#### `/Parts/subnet4/transform61` — `xform`
- inputs: 0 ← `circle8`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.20860528945922852 · `r` = 0 0 -6.763271291947111 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.79

#### `/Parts/subnet4/merge10` — `merge`
- inputs: 0 ← `transform60`; 1 ← `transform61`

#### `/Parts/subnet4/color9` — `color`
- inputs: 0 ← `merge10`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet4/skin9` — `skin`
- inputs: 0 ← `color9`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet4/circle9` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet4/transform62` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.20860528945922852 · `r` = 0 0 -6.763271291947111 · `s` = 0.01575630862323783 0.01575630862323783 0.01575630862323783 · `scale` = 1.79

#### `/Parts/subnet4/transform63` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.2059011161327362 · `r` = 0 0 -6.763271291947111 · `s` = 0.017901028918171098 0.017901028918171098 0.017901028918171098 · `scale` = 1.79

#### `/Parts/subnet4/transform64` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.18323521316051483 · `r` = 0 0 -6.763271291947111 · `s` = 0.017901028918171098 0.017901028918171098 0.017901028918171098 · `scale` = 1.79

#### `/Parts/subnet4/transform65` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.1784786581993103 · `r` = 0 0 -6.763271291947111 · `s` = 0.013331522132705189 0.013331522132705189 0.013331522132705187 · `scale` = 1.79

#### `/Parts/subnet4/transform66` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.15346549451351166 · `r` = 0 0 -6.763271291947111 · `s` = 0.013331522132705189 0.013331522132705189 0.013331522132705187 · `scale` = 1.79

#### `/Parts/subnet4/transform67` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.15346549451351166 · `r` = 0 0 -6.763271291947111 · `s` = 0.013331522132705189 0.013331522132705189 0.013331522132705187 · `scale` = 1.93

#### `/Parts/subnet4/transform68` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.15609094500541687 · `r` = 0 0 -6.763271291947111 · `s` = 0.013331522132705189 0.013331522132705189 0.013331522132705187 · `scale` = 1.93

#### `/Parts/subnet4/transform69` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.15609094500541687 · `r` = 0 0 -6.763271291947111 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 1.93

#### `/Parts/subnet4/transform70` — `xform`
- inputs: 0 ← `circle9`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.14747324585914612 · `r` = 0 0 -6.763271291947111 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 2.27

#### `/Parts/subnet4/merge11` — `merge`
- inputs: 0 ← `transform62`; 1 ← `transform63`; 2 ← `transform64`; 3 ← `transform65`; 4 ← `transform66`; 5 ← `transform67`; 6 ← `transform68`; 7 ← `transform69`; 8 ← `transform70`

#### `/Parts/subnet4/color10` — `color`
- inputs: 0 ← `merge11`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet4/skin10` — `skin`
- inputs: 0 ← `color10`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet4/convert3` — `convert`
- inputs: 0 ← `skin8`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Parts/subnet4/polyfill2` — `polyfill`
- inputs: 0 ← `convert3`
- parms [defaults: consensus(n=158)]: `group` = "p0-1-2-3-4-5-0 p7-6-11-10-9-8-7" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Parts/subnet4/polybevel5` — `polybevel::2.0`
- inputs: 0 ← `polyfill2`
- parms [defaults: consensus(n=259)]: `group` = "p7-1 p8-2 p9-3 p10-4 p0-6 p11-5 p3-2 p4-3 p2-1-0 p5-4 p0-5 p10-11 p9-10 p11-6-7 p8-9 p7-8" · `grouptype` = "edges" · `offset` = 0.0005 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "off"

#### `/Parts/subnet4/edit1` — `edit`
- inputs: 0 ← `polybevel5`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "6-11 13-14 17 19-20 22 25-26 29-30 33 35-36 44-50 55-60 67-69 73-75 79-83" · `grouptype` = "points" · `t` = 0 0 -0.0015046745538711548 · `s` = 1 1 1 · `p` = 0.0014123297296464443 0.87253338098526 0.24812763929367065 · `leadislandhint` = "" · `distmetric` = "surface"

#### `/Parts/subnet4/uvunwrap2` — `uvunwrap`
- inputs: 0 ← `edit1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/subnet4/convert4` — `convert`
- inputs: 0 ← `skin9`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Parts/subnet4/polyfill3` — `polyfill`
- inputs: 0 ← `convert4`
- parms [defaults: consensus(n=158)]: `group` = "p2-3-4-5-0-1-2 p9-8-7-6-11-10-9" · `fillmode` = "quads" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Parts/subnet4/polybevel4` — `polybevel::2.0`
- inputs: 0 ← `polyfill3`
- parms [defaults: consensus(n=259)]: `group` = "p7-1 p8-2 p9-3 p10-4 p0-6 p11-5 p4-3 p5-4 p3-2-1 p0-5 p1-0 p10-11 p9-10 p11-6-7 p8-9 p7-8" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/Parts/subnet4/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `polybevel4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/subnet4/convert5` — `convert`
- inputs: 0 ← `skin10`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 1 · `orderu` = 4

#### `/Parts/subnet4/reverse2` — `reverse`
- inputs: 0 ← `convert5`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/subnet4/polybevel6` — `polybevel::2.0`
- inputs: 0 ← `reverse2`
- parms [defaults: consensus(n=259)]: `group` = "p44-43-42-41-40-39-38-37-36-53-52-51-50-49-48-47-46-45-44 p81-80-79-78-77-76-75-74-73-72-89-88-87-86-85-84-83-82-81 p260-259-258-257-256-255-254-253-252-269-268-267-266-265-264-263-262-261-260 p224-223-222-221-220-219-218-217-216-233-232-231-230-229-228-227-226-225-224" · `grouptype` = "edges" · `offset` = 0.002 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Parts/subnet4/polybevel7` — `polybevel::2.0`
- inputs: 0 ← `polybevel6`
- parms [defaults: consensus(n=259)]: `group` = p68-336 · `grouptype` = "edges" · `offset` = 0 · `filletshape` = "chamfer" · `divisions` = 2 · `allowvertexsplits` = "on"

#### `/Parts/subnet4/polyfill5` — `polyfill`
- inputs: 0 ← `polybevel7`
- parms [defaults: consensus(n=158)]: `group` = p9-8-7-6-5-4-3-2-1-0-17-16-15-14-13-12-11-10-9 · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Parts/subnet4/group2` — `groupcreate`
- inputs: 0 ← `polyfill5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p14-32-313-457-50-480-336-68-348-492-86-517-373-104-122-140-158-176-194-212-439-583-230-570-426-248-385-529-266-552-408-284-302 p13-14-15-16-17-0-1-2-3-4-5-6-7-8-9-10-11-12-13" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/subnet4/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `group2`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = group2 · `alignments` = 14 · `layoutseamgroup` = group2 · `lalignments` = 14 · `align_group0` = "4v2-3 5v0-1 22v2-3 23v0-1 40v2-3 41v0-1 58v2-3 59v0-1 76v2-3 77v0-1 94v2-3 95v0-1 112v2-3 113v0-1 130v2-3 131v0-1 174v0 174v3 175v0 175v3 176v1-2 177v1-2 184v0 184v3 185v0 185v3 186v1-2 187v1-2 242v0 242v3 243v0 243v3 244v1-2 245v1-2 256v0 256v3 257v0 257v3 258v1-2 259v1-2 316v0 316v3 317v0 317v3 318v1-2 319v1-2 326v0 326v3 327v0 327v3 328v1-2 329v1-2 362v0 362v3 363v0 363v3 364v1-2 365v1-2 424v0 424v3 425v0 425v3 426v1-2 427v1-2 434v1-2 435v0 435v3 452v2-3 453v0 453v3 468v2-3 469v0 469v3 484v2-3 485v0-1 502v2-3 503v0-1 520v1-2 521v0 521v3 538v1-2 539v0 539v3 556v1-2 557v0 557v3 " · `align_axis0` = "vaxis" · `align_group1` = "15v2-3 16v0-1 33v2-3 34v0-1 51v2-3 52v0-1 69v2-3 70v0-1 87v2-3 88v0-1 105v2-3 106v0-1 123v2-3 124v0-1 141v2-3 142v0-1 160v0 160v3 161v0 161v3 162v1-2 163v1-2 198v0 198v3 199v0 199v3 200v1-2 201v1-2 228v0 228v3 229v0 229v3 230v1-2 231v1-2 270v0 270v3 271v0 271v3 272v1-2 273v1-2 302v0 302v3 303v0 303v3 304v1-2 305v1-2 340v0 340v3 341v0 341v3 342v1-2 343v1-2 376v0 376v3 377v0 377v3 378v1-2 379v1-2 410v0 410v3 411v0 411v3 412v1-2 413v1-2 445v2-3 446v0-1 461v1-2 462v0 462v3 477v1-2 478v0 478v3 495v1-2 496v0 496v3 513v1-2 514v0 514v3 531v2-3 532v0-1 549v2-3 550v0-1 567v2-3 568v0-1 " · `align_axis1` = "vaxis" · `align_group2` = "14v2-3 15v0-1 32v2-3 33v0-1 50v2-3 51v0-1 68v2-3 69v0-1 86v2-3 87v0-1 104v2-3 105v0-1 122v2-3 123v0-1 140v2-3 141v0-1 158v0 158v3 159v0 159v3 160v1-2 161v1-2 200v0 200v3 201v0 201v3 202v1-2 226v0 226v3 227v0 227v3 228v1-2 229v1-2 272v0 272v3 273v0 273v3 274v1-2 275v1-2 300v0 300v3 301v0 301v3 302v1-2 303v1-2 342v0 342v3 343v0 343v3 344v1-2 345v1-2 378v0 378v3 379v0 379v3 380v1-2 381v1-2 408v0 408v3 409v0 409v3 410v1-2 411v1-2 444v1-2 445v0-1 461v0 461v3 477v0 477v3 494v2-3 495v0 495v3 512v1-2 513v0 513v3 530v1-2 531v0-1 548v1-2 549v0-1 566v1-2 567v0-1 570v1-2 573v1-2 575v2-3 " · `align_axis2` = "vaxis" · `align_group3` = "5v2-3 6v0-1 23v2-3 24v0-1 41v2-3 42v0-1 59v2-3 60v0-1 77v2-3 78v0-1 95v2-3 96v0-1 113v2-3 114v0-1 131v2-3 132v0-1 176v0 176v3 177v0 177v3 178v1-2 179v1-2 182v0 182v3 183v0 183v3 184v1-2 185v1-2 244v0 244v3 245v0 245v3 246v1-2 247v1-2 254v0 254v3 255v0 255v3 256v1-2 257v1-2 318v0 318v3 319v0 319v3 320v1-2 321v1-2 324v0 324v3 325v0 325v3 326v1-2 327v1-2 360v0 360v3 361v0 361v3 362v1-2 363v1-2 426v0 426v3 427v0 427v3 428v1-2 429v1-2 435v1-2 436v0-1 453v1-2 454v0 454v3 469v1-2 470v0-1 485v2-3 486v0 486v3 503v2-3 504v0 504v3 521v1-2 522v0-1 539v1-2 540v0-1 557v1-2 558v0-1 " · `align_axis3` = "vaxis" · `align_group4` = "8v2-3 9v0-1 26v2-3 27v0-1 44v2-3 45v0-1 62v2-3 63v0-1 80v2-3 81v0-1 98v2-3 99v0-1 116v2-3 117v0-1 134v2-3 135v0-1 146v0 146v3 147v0 147v3 148v1-2 149v1-2 210v0 210v3 211v0 211v3 212v1-2 213v1-2 214v0 214v3 215v0 215v3 216v1-2 217v1-2 250v1-2 251v1-2 284v0 284v3 285v0 285v3 288v0 288v3 289v0 289v3 290v1-2 291v1-2 354v0 354v3 355v0 355v3 356v1-2 357v1-2 390v0 390v3 391v0 391v3 392v1-2 393v1-2 396v0 396v3 397v0 397v3 398v1-2 399v1-2 438v1-2 439v0-1 456v2-3 457v0 457v3 472v2-3 473v0-1 488v2-3 489v0 489v3 506v1-2 507v0-1 524v1-2 525v0-1 542v1-2 543v0-1 560v1-2 561v0-1 " · `align_axis4` = "vaxis" · `align_group5` = "18v1-2 19v1-2 20v1-2 21v1-2 22v1-2 23v1-2 24v1-2 25v1-2 26v1-2 27v1-2 28v1-2 29v1-2 30v1-2 31v1-2 32v1-2 33v1-2 34v1-2 35v1-2 36v0 36v3 37v0 37v3 38v0 38v3 39v0 39v3 40v0 40v3 41v0 41v3 42v0 42v3 43v0 43v3 44v0 44v3 45v0 45v3 46v0 46v3 47v0 47v3 48v0 48v3 49v0 49v3 50v0 50v3 51v0 51v3 52v0 52v3 53v0 53v3 " · `align_axis5` = "uaxis" · `align_group6` = "14v0-1 32v0-1 50v0-1 68v0-1 86v0-1 104v0-1 122v0-1 140v0-1 158v1-2 159v1-2 202v0 202v3 226v1-2 227v1-2 274v0 274v3 275v0 275v3 300v1-2 301v1-2 344v0 344v3 345v0 345v3 380v0 380v3 381v0 381v3 408v1-2 409v1-2 444v0 444v3 494v0-1 512v0 512v3 530v0 530v3 548v0 548v3 566v0 566v3 570v0 570v3 573v0 573v3 575v0-1 " · `align_axis6` = "vaxis" · `align_group7` = "11v2-3 12v0-1 29v2-3 30v0-1 47v2-3 48v0-1 65v2-3 66v0-1 83v2-3 84v0-1 101v2-3 102v0-1 119v2-3 120v0-1 137v2-3 138v0-1 152v0 152v3 153v0 153v3 154v1-2 155v1-2 204v0 204v3 205v0 205v3 206v1-2 207v1-2 220v0 220v3 221v0 221v3 222v1-2 223v1-2 278v0 278v3 279v0 279v3 280v1-2 281v1-2 294v0 294v3 295v0 295v3 296v1-2 297v1-2 348v0 348v3 349v0 349v3 350v1-2 351v1-2 384v0 384v3 385v0 385v3 386v1-2 387v1-2 402v0 402v3 403v0 403v3 404v1-2 405v1-2 441v1-2 442v0-1 459v2-3 460v0-1 475v1-2 476v0-1 491v2-3 492v0 492v3 509v2-3 510v0-1 527v1-2 528v0-1 545v1-2 546v0-1 563v1-2 564v0-1 " · `align_axis7` = "vaxis" · `align_group8` = "2v2-3 3v0-1 20v2-3 21v0-1 38v2-3 39v0-1 56v2-3 57v0-1 74v2-3 75v0-1 92v2-3 93v0-1 110v2-3 111v0-1 128v2-3 129v0-1 170v0 170v3 171v0 171v3 172v1-2 173v1-2 188v0 188v3 189v0 189v3 190v1-2 191v1-2 238v0 238v3 239v0 239v3 240v1-2 241v1-2 260v0 260v3 261v0 261v3 262v1-2 263v1-2 312v0 312v3 313v0 313v3 314v1-2 315v1-2 330v0 330v3 331v0 331v3 332v1-2 333v1-2 366v0 366v3 367v0 367v3 368v1-2 369v1-2 420v0 420v3 421v0 421v3 422v1-2 423v1-2 432v1-2 433v0-1 450v2-3 451v0 451v3 466v2-3 467v0 467v3 482v2-3 483v0 483v3 500v2-3 501v0-1 518v1-2 519v0-1 536v1-2 537v0-1 554v1-2 555v0-1 " · `align_axis8` = "vaxis" · `align_group9` = "448v0-1 449v0-1 450v1-2 451v0-1 452v1-2 453v0-1 454v0-1 455v1-2 456v1-2 457v0-1 458v0-1 459v1-2 460v1-2 461v0-1 462v0-1 463v1-2 464v0 464v3 465v2-3 466v0 466v3 467v2-3 468v0 468v3 469v2-3 470v0 470v3 471v2-3 472v0 472v3 473v0 473v3 474v0 474v3 475v2-3 476v0 476v3 477v2-3 478v2-3 479v0 479v3 572v0-1 573v0-1 574v2-3 575v0 575v3 " · `align_axis9` = "uaxis" · `align_group10` = "13v2-3 31v2-3 49v2-3 67v2-3 85v2-3 103v2-3 121v2-3 139v2-3 156v0 156v3 157v0 157v3 203v1-2 224v0 224v3 225v0 225v3 276v1-2 277v1-2 298v0 298v3 299v0 299v3 346v1-2 347v1-2 382v1-2 383v1-2 406v0 406v3 407v0 407v3 443v1-2 493v2-3 511v2-3 529v1-2 547v1-2 565v2-3 571v1-2 572v1-2 574v1-2 " · `align_axis10` = "vaxis" · `align_group11` = "36v1-2 37v1-2 38v1-2 39v1-2 40v1-2 41v1-2 42v1-2 43v1-2 44v1-2 45v1-2 46v1-2 47v1-2 48v1-2 49v1-2 50v1-2 51v1-2 52v1-2 53v1-2 54v0 54v3 55v0 55v3 56v0 56v3 57v0 57v3 58v0 58v3 59v0 59v3 60v0 60v3 61v0 61v3 62v0 62v3 63v0 63v3 64v0 64v3 65v0 65v3 66v0 66v3 67v0 67v3 68v0 68v3 69v0 69v3 70v0 70v3 71v0 71v3 " · `align_axis11` = "uaxis" · `align_group12` = "0v0 0v3 1v0 1v3 2v0 2v3 3v0 3v3 4v0 4v3 5v0 5v3 6v0 6v3 7v0 7v3 8v0 8v3 9v0 9v3 10v0 11v3 12v0 12v3 13v0 13v3 14v0 14v3 15v0 15v3 16v0 16v3 17v0 17v3 " · `align_axis12` = "uaxis" · `align_group13` = "126v1-2 127v1-2 128v1-2 129v1-2 130v1-2 131v1-2 132v1-2 133v1-2 134v1-2 135v1-2 136v1-2 137v1-2 138v1-2 139v1-2 140v1-2 141v1-2 142v1-2 143v1-2 " · `align_axis13` = "uaxis" · `lalign_group0` = "4v2-3 5v0-1 22v2-3 23v0-1 40v2-3 41v0-1 58v2-3 59v0-1 76v2-3 77v0-1 94v2-3 95v0-1 112v2-3 113v0-1 130v2-3 131v0-1 174v0 174v3 175v0 175v3 176v1-2 177v1-2 184v0 184v3 185v0 185v3 186v1-2 187v1-2 242v0 242v3 243v0 243v3 244v1-2 245v1-2 256v0 256v3 257v0 257v3 258v1-2 259v1-2 316v0 316v3 317v0 317v3 318v1-2 319v1-2 326v0 326v3 327v0 327v3 328v1-2 329v1-2 362v0 362v3 363v0 363v3 364v1-2 365v1-2 424v0 424v3 425v0 425v3 426v1-2 427v1-2 434v1-2 435v0 435v3 452v2-3 453v0 453v3 468v2-3 469v0 469v3 484v2-3 485v0-1 502v2-3 503v0-1 520v1-2 521v0 521v3 538v1-2 539v0 539v3 556v1-2 557v0 557v3 " · `lalign_axis0` = "vaxis" · `lalign_group1` = "15v2-3 16v0-1 33v2-3 34v0-1 51v2-3 52v0-1 69v2-3 70v0-1 87v2-3 88v0-1 105v2-3 106v0-1 123v2-3 124v0-1 141v2-3 142v0-1 160v0 160v3 161v0 161v3 162v1-2 163v1-2 198v0 198v3 199v0 199v3 200v1-2 201v1-2 228v0 228v3 229v0 229v3 230v1-2 231v1-2 270v0 270v3 271v0 271v3 272v1-2 273v1-2 302v0 302v3 303v0 303v3 304v1-2 305v1-2 340v0 340v3 341v0 341v3 342v1-2 343v1-2 376v0 376v3 377v0 377v3 378v1-2 379v1-2 410v0 410v3 411v0 411v3 412v1-2 413v1-2 445v2-3 446v0-1 461v1-2 462v0 462v3 477v1-2 478v0 478v3 495v1-2 496v0 496v3 513v1-2 514v0 514v3 531v2-3 532v0-1 549v2-3 550v0-1 567v2-3 568v0-1 " · `lalign_axis1` = "vaxis" · `lalign_group2` = "14v2-3 15v0-1 32v2-3 33v0-1 50v2-3 51v0-1 68v2-3 69v0-1 86v2-3 87v0-1 104v2-3 105v0-1 122v2-3 123v0-1 140v2-3 141v0-1 158v0 158v3 159v0 159v3 160v1-2 161v1-2 200v0 200v3 201v0 201v3 202v1-2 226v0 226v3 227v0 227v3 228v1-2 229v1-2 272v0 272v3 273v0 273v3 274v1-2 275v1-2 300v0 300v3 301v0 301v3 302v1-2 303v1-2 342v0 342v3 343v0 343v3 344v1-2 345v1-2 378v0 378v3 379v0 379v3 380v1-2 381v1-2 408v0 408v3 409v0 409v3 410v1-2 411v1-2 444v1-2 445v0-1 461v0 461v3 477v0 477v3 494v2-3 495v0 495v3 512v1-2 513v0 513v3 530v1-2 531v0-1 548v1-2 549v0-1 566v1-2 567v0-1 570v1-2 573v1-2 575v2-3 " · `lalign_axis2` = "vaxis" · `lalign_group3` = "5v2-3 6v0-1 23v2-3 24v0-1 41v2-3 42v0-1 59v2-3 60v0-1 77v2-3 78v0-1 95v2-3 96v0-1 113v2-3 114v0-1 131v2-3 132v0-1 176v0 176v3 177v0 177v3 178v1-2 179v1-2 182v0 182v3 183v0 183v3 184v1-2 185v1-2 244v0 244v3 245v0 245v3 246v1-2 247v1-2 254v0 254v3 255v0 255v3 256v1-2 257v1-2 318v0 318v3 319v0 319v3 320v1-2 321v1-2 324v0 324v3 325v0 325v3 326v1-2 327v1-2 360v0 360v3 361v0 361v3 362v1-2 363v1-2 426v0 426v3 427v0 427v3 428v1-2 429v1-2 435v1-2 436v0-1 453v1-2 454v0 454v3 469v1-2 470v0-1 485v2-3 486v0 486v3 503v2-3 504v0 504v3 521v1-2 522v0-1 539v1-2 540v0-1 557v1-2 558v0-1 " · `lalign_axis3` = "vaxis" · `lalign_group4` = "8v2-3 9v0-1 26v2-3 27v0-1 44v2-3 45v0-1 62v2-3 63v0-1 80v2-3 81v0-1 98v2-3 99v0-1 116v2-3 117v0-1 134v2-3 135v0-1 146v0 146v3 147v0 147v3 148v1-2 149v1-2 210v0 210v3 211v0 211v3 212v1-2 213v1-2 214v0 214v3 215v0 215v3 216v1-2 217v1-2 250v1-2 251v1-2 284v0 284v3 285v0 285v3 288v0 288v3 289v0 289v3 290v1-2 291v1-2 354v0 354v3 355v0 355v3 356v1-2 357v1-2 390v0 390v3 391v0 391v3 392v1-2 393v1-2 396v0 396v3 397v0 397v3 398v1-2 399v1-2 438v1-2 439v0-1 456v2-3 457v0 457v3 472v2-3 473v0-1 488v2-3 489v0 489v3 506v1-2 507v0-1 524v1-2 525v0-1 542v1-2 543v0-1 560v1-2 561v0-1 " · `lalign_axis4` = "vaxis" · `lalign_group5` = "18v1-2 19v1-2 20v1-2 21v1-2 22v1-2 23v1-2 24v1-2 25v1-2 26v1-2 27v1-2 28v1-2 29v1-2 30v1-2 31v1-2 32v1-2 33v1-2 34v1-2 35v1-2 36v0 36v3 37v0 37v3 38v0 38v3 39v0 39v3 40v0 40v3 41v0 41v3 42v0 42v3 43v0 43v3 44v0 44v3 45v0 45v3 46v0 46v3 47v0 47v3 48v0 48v3 49v0 49v3 50v0 50v3 51v0 51v3 52v0 52v3 53v0 53v3 " · `lalign_axis5` = "uaxis" · `lalign_group6` = "14v0-1 32v0-1 50v0-1 68v0-1 86v0-1 104v0-1 122v0-1 140v0-1 158v1-2 159v1-2 202v0 202v3 226v1-2 227v1-2 274v0 274v3 275v0 275v3 300v1-2 301v1-2 344v0 344v3 345v0 345v3 380v0 380v3 381v0 381v3 408v1-2 409v1-2 444v0 444v3 494v0-1 512v0 512v3 530v0 530v3 548v0 548v3 566v0 566v3 570v0 570v3 573v0 573v3 575v0-1 " · `lalign_axis6` = "vaxis" · `lalign_group7` = "11v2-3 12v0-1 29v2-3 30v0-1 47v2-3 48v0-1 65v2-3 66v0-1 83v2-3 84v0-1 101v2-3 102v0-1 119v2-3 120v0-1 137v2-3 138v0-1 152v0 152v3 153v0 153v3 154v1-2 155v1-2 204v0 204v3 205v0 205v3 206v1-2 207v1-2 220v0 220v3 221v0 221v3 222v1-2 223v1-2 278v0 278v3 279v0 279v3 280v1-2 281v1-2 294v0 294v3 295v0 295v3 296v1-2 297v1-2 348v0 348v3 349v0 349v3 350v1-2 351v1-2 384v0 384v3 385v0 385v3 386v1-2 387v1-2 402v0 402v3 403v0 403v3 404v1-2 405v1-2 441v1-2 442v0-1 459v2-3 460v0-1 475v1-2 476v0-1 491v2-3 492v0 492v3 509v2-3 510v0-1 527v1-2 528v0-1 545v1-2 546v0-1 563v1-2 564v0-1 " · `lalign_axis7` = "vaxis" · `lalign_group8` = "2v2-3 3v0-1 20v2-3 21v0-1 38v2-3 39v0-1 56v2-3 57v0-1 74v2-3 75v0-1 92v2-3 93v0-1 110v2-3 111v0-1 128v2-3 129v0-1 170v0 170v3 171v0 171v3 172v1-2 173v1-2 188v0 188v3 189v0 189v3 190v1-2 191v1-2 238v0 238v3 239v0 239v3 240v1-2 241v1-2 260v0 260v3 261v0 261v3 262v1-2 263v1-2 312v0 312v3 313v0 313v3 314v1-2 315v1-2 330v0 330v3 331v0 331v3 332v1-2 333v1-2 366v0 366v3 367v0 367v3 368v1-2 369v1-2 420v0 420v3 421v0 421v3 422v1-2 423v1-2 432v1-2 433v0-1 450v2-3 451v0 451v3 466v2-3 467v0 467v3 482v2-3 483v0 483v3 500v2-3 501v0-1 518v1-2 519v0-1 536v1-2 537v0-1 554v1-2 555v0-1 " · `lalign_axis8` = "vaxis" · `lalign_group9` = "448v0-1 449v0-1 450v1-2 451v0-1 452v1-2 453v0-1 454v0-1 455v1-2 456v1-2 457v0-1 458v0-1 459v1-2 460v1-2 461v0-1 462v0-1 463v1-2 464v0 464v3 465v2-3 466v0 466v3 467v2-3 468v0 468v3 469v2-3 470v0 470v3 471v2-3 472v0 472v3 473v0 473v3 474v0 474v3 475v2-3 476v0 476v3 477v2-3 478v2-3 479v0 479v3 572v0-1 573v0-1 574v2-3 575v0 575v3 " · `lalign_axis9` = "uaxis" · `lalign_group10` = "13v2-3 31v2-3 49v2-3 67v2-3 85v2-3 103v2-3 121v2-3 139v2-3 156v0 156v3 157v0 157v3 203v1-2 224v0 224v3 225v0 225v3 276v1-2 277v1-2 298v0 298v3 299v0 299v3 346v1-2 347v1-2 382v1-2 383v1-2 406v0 406v3 407v0 407v3 443v1-2 493v2-3 511v2-3 529v1-2 547v1-2 565v2-3 571v1-2 572v1-2 574v1-2 " · `lalign_axis10` = "vaxis" · `lalign_group11` = "36v1-2 37v1-2 38v1-2 39v1-2 40v1-2 41v1-2 42v1-2 43v1-2 44v1-2 45v1-2 46v1-2 47v1-2 48v1-2 49v1-2 50v1-2 51v1-2 52v1-2 53v1-2 54v0 54v3 55v0 55v3 56v0 56v3 57v0 57v3 58v0 58v3 59v0 59v3 60v0 60v3 61v0 61v3 62v0 62v3 63v0 63v3 64v0 64v3 65v0 65v3 66v0 66v3 67v0 67v3 68v0 68v3 69v0 69v3 70v0 70v3 71v0 71v3 " · `lalign_axis11` = "uaxis" · `lalign_group12` = "0v0 0v3 1v0 1v3 2v0 2v3 3v0 3v3 4v0 4v3 5v0 5v3 6v0 6v3 7v0 7v3 8v0 8v3 9v0 9v3 10v0 11v3 12v0 12v3 13v0 13v3 14v0 14v3 15v0 15v3 16v0 16v3 17v0 17v3 " · `lalign_axis12` = "uaxis" · `lalign_group13` = "126v1-2 127v1-2 128v1-2 129v1-2 130v1-2 131v1-2 132v1-2 133v1-2 134v1-2 135v1-2 136v1-2 137v1-2 138v1-2 139v1-2 140v1-2 141v1-2 142v1-2 143v1-2 " · `lalign_axis13` = "uaxis"

#### `/Parts/subnet4/reverse4` — `reverse`
- inputs: 0 ← `uvflatten2`
- parms: `group` = "" · `vtxsort` = "reverseu" · `vtxuoff` = 0 · `vtxvoff` = 0

#### `/Parts/subnet4/divide1` — `divide`
- inputs: 0 ← `reverse4`
- parms [defaults: consensus(n=182)]: `convex` = "on" · `numsides` = 4 · `planar` = "off" · `brick` = "off" · `size` = 1 1 1 · `removesh` = "off"

#### `/Parts/subnet4/circle10` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 2 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet4/transform71` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.14747324585914612 · `r` = 0 0 ƒ`ch("../transform72/rz")` · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 2.27

#### `/Parts/subnet4/transform72` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.14747324585914612 · `r` = 0 0 16.39109163739781 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 4.12

#### `/Parts/subnet4/transform73` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.13990727066993713 · `r` = 0 0 16.39109163739781 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 4.22

#### `/Parts/subnet4/transform74` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.12210816144943237 · `r` = 0 0 16.39109163739781 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 4.22

#### `/Parts/subnet4/transform75` — `xform`
- inputs: 0 ← `circle10`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.11828255653381348 · `r` = 0 0 16.39109163739781 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 4.099

#### `/Parts/subnet4/merge12` — `merge`
- inputs: 0 ← `transform71`; 1 ← `transform72`; 2 ← `transform73`; 3 ← `transform74`; 4 ← `transform75`

#### `/Parts/subnet4/color11` — `color`
- inputs: 0 ← `merge12`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet4/skin11` — `skin`
- inputs: 0 ← `color11`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet4/convert6` — `convert`
- inputs: 0 ← `skin11`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 0 · `divv` = 0 · `orderu` = 4

#### `/Parts/subnet4/polybevel8` — `polybevel::2.0`
- inputs: 0 ← `convert6`
- parms [defaults: consensus(n=259)]: `group` = "p7-8-9-10-11-6-7 p20-21-22-23-18-19-20 p26-20-14-8 p25-19-13-7 p6-12-18-24 p29-23-17-11 p28-22-16-10 p27-21-15-9" · `grouptype` = "edges" · `offset` = 0.003 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Parts/subnet4/polyfill4` — `polyfill`
- inputs: 0 ← `polybevel8`
- parms [defaults: consensus(n=158)]: `group` = "p2-3-4-5-0-1-2 p92-113-376-26-375-112-109-368-25-367-108-105-360-24-359-104-101-352-29-351-100-97-344-28-343-96-93-336-27-335-92" · `fillmode` = "none" · `translate` = 0.25 · `patchgrouptoggle` = "off"

#### `/Parts/subnet4/uvunwrap3` — `uvunwrap`
- inputs: 0 ← `polyfill4`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/Parts/subnet4/circle11` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "nurbs" · `orient` = "xy" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 0.82 · `order` = 4 · `divs` = 6 · `arc` = "closed" · `angle` = 0 360

#### `/Parts/subnet4/transform76` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.11828255653381348 · `r` = 0 0 0 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 3.08

#### `/Parts/subnet4/transform77` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.11828255653381348 · `r` = 0 0 0 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 4.64

#### `/Parts/subnet4/transform78` — `xform`
- inputs: 0 ← `circle11`
- parms [defaults: consensus(n=3618)]: `t` = 0.000733331311494112 0.8734987378120422 0.03483442962169647 · `r` = 0 0 0 · `s` = 0.018659759063895113 0.018659759063895113 0.01865975906389511 · `scale` = 6.43

#### `/Parts/subnet4/merge13` — `merge`
- inputs: 0 ← `transform76`; 1 ← `transform77`; 2 ← `transform78`

#### `/Parts/subnet4/color12` — `color`
- inputs: 0 ← `merge13`
- parms: `color` = 0 0 1 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/Parts/subnet4/skin12` — `skin`
- inputs: 0 ← `color12`
- parms [defaults: consensus(n=346)]: `force` = "on" · `orderv` = 2 · `polys` = "on"

#### `/Parts/subnet4/convert7` — `convert`
- inputs: 0 ← `skin12`
- parms [defaults: consensus(n=785)]: `totype` = "poly" · `divu` = 2 · `divv` = 1 · `orderu` = 4

#### `/Parts/subnet4/polybevel9` — `polybevel::2.0`
- inputs: 0 ← `convert7`
- parms [defaults: consensus(n=259)]: `group` = "p43-44-45-46-47-48-49-50-51-52-53-36-37-38-39-40-41-42-43 p80-79-78-77-76-75-74-73-72-89-88-87-86-85-84-83-82-81-80" · `grouptype` = "edges" · `offset` = 0.005 · `filletshape` = "round" · `divisions` = 4 · `allowvertexsplits` = "on"

#### `/Parts/subnet4/group3` — `groupcreate`
- inputs: 0 ← `polybevel9`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".")` · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = p85-67-96-132-49-157-121-31-13 · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/Parts/subnet4/uvflatten3` — `uvflatten::3.0`
- inputs: 0 ← `group3`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = group3 · `alignments` = 7 · `layoutseamgroup` = group3 · `lalignments` = 0 · `align_group0` = "126v2-3 127v1-2 128v1-2 129v2-3 130v1-2 131v1-2 132v2-3 133v1-2 134v1-2 135v2-3 136v2-3 137v1-2 138v2-3 139v1-2 140v1-2 141v2-3 142v1-2 143v1-2 " · `align_axis0` = "uaxis" · `align_group1` = "13v0 13v3 30v1-2 31v1-2 78v0 78v3 79v0 79v3 103v0 103v3 121v2-3 139v2-3 " · `align_axis1` = "vaxis" · `align_group2` = "12v1-2 28v0 28v3 29v0 29v3 80v1-2 81v1-2 102v1-2 120v1-2 138v1-2 " · `align_axis2` = "vaxis" · `align_group3` = "108v2-3 109v2-3 110v1-2 111v2-3 112v1-2 113v1-2 114v2-3 115v1-2 116v1-2 117v2-3 118v2-3 119v1-2 120v2-3 121v1-2 122v1-2 123v2-3 124v2-3 125v1-2 126v0-1 127v0 127v3 128v0 128v3 129v0-1 130v0 130v3 131v0 131v3 132v0-1 133v0 133v3 134v0 134v3 135v0-1 136v0-1 137v0 137v3 138v0-1 139v0 139v3 140v0 140v3 141v0-1 142v0 142v3 143v0 143v3 " · `align_axis3` = "uaxis" · `align_group4` = "0v0-1 1v0-1 2v0-1 3v0-1 4v0-1 5v0-1 6v0-1 7v0-1 8v0-1 9v0-1 10v0-1 11v0-1 12v0-1 13v0-1 14v0-1 15v0-1 16v0-1 17v0-1 " · `align_axis4` = "uaxis" · `align_group5` = "11v1-2 12v0 12v3 26v0 26v3 27v0 27v3 28v1-2 29v1-2 80v0 80v3 81v0 81v3 82v1-2 83v1-2 101v0-1 102v0 102v3 119v0-1 120v0 120v3 137v0-1 138v0 138v3 " · `align_axis5` = "vaxis" · `align_group6` = "10v1-2 11v0 11v3 24v0 24v3 25v0 25v3 26v1-2 27v1-2 82v0 82v3 83v0 83v3 84v1-2 85v1-2 100v0-1 101v2-3 118v1-2 119v2-3 136v1-2 137v2-3 " · `align_axis6` = "vaxis"

#### `/Parts/subnet4/merge1` — `merge`
- inputs: 0 ← `uvunwrap2`; 1 ← `uvunwrap1`; 2 ← `divide1`; 3 ← `uvunwrap3`; 4 ← `uvflatten3`

#### `/Parts/subnet4/merge3` — `merge`
- inputs: 0 ← `merge2`; 1 ← `merge1`

#### `/Parts/subnet4/normal1` — `normal` [display, render]
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

### Network `/Parts/subnet5` (12 nodes, context Sop)


#### `/Parts/subnet5/HardwareMaker2` — `AB::HardwareMaker::2.0`
- nested HDA instance, locked (matches definition)
- parms: `ForwardAxis` = "1" · `FinalScale` = 0.2 · `ToolModeOn` = "on" · `sepparm3` =  · `sepparm` =  · `sepparm2` =  · `sepparm4` =  · `sepparm5` = 

#### `/Parts/subnet5/transform16` — `xform`
- inputs: 0 ← `HardwareMaker2`
- parms [defaults: consensus(n=3618)]: `t` = 0.17630623281002045 0.14288194105029106 0.058920517563819885 · `r` = 0 -14.7108949202937 0 · `s` = 1.3910320758122983 1.391032075812298 1.3910320758122983 · `scale` = 1

#### `/Parts/subnet5/transform8` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Parts/subnet5/transform9` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = -0.00264054536819458 0 -0.13996455445885658 · `r` = 0 41.67163810387876 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Parts/subnet5/transform10` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = -0.1035281494259834 0 -0.23795111104846 · `r` = 0 47.61110838657825 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Parts/subnet5/transform11` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = -0.24273279309272763 0 -0.23525456711649895 · `r` = 0 91.39415842398323 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Parts/subnet5/transform12` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = -0.33974021673202515 0 -0.1351887844502926 · `r` = 0 85.44729448856576 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Parts/subnet5/transform13` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = -0.3377302885055542 0 0.004606794565916061 · `r` = 0 86.76539325806527 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Parts/subnet5/transform14` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = -0.23833099752664563 0 0.10192193463444707 · `r` = 0 78.26631384035225 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Parts/subnet5/transform15` — `xform`
- inputs: 0 ← `transform16`
- parms [defaults: consensus(n=3618)]: `t` = -0.09805817157030103 0 0.09938863292336458 · `r` = 0 83.30557868321719 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/Parts/subnet5/merge7` — `merge`
- inputs: 0 ← `transform8`; 1 ← `transform9`; 2 ← `transform10`; 3 ← `transform11`; 4 ← `transform12`; 5 ← `transform13`; 6 ← `transform14`; 7 ← `transform15`

#### `/Parts/subnet5/normal2` — `normal` [display, render]
- inputs: 0 ← `merge7`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 60 · `origifzero` = "off"

## Code (wrangles, Python, multi-line strings) in full
