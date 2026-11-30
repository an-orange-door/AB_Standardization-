# PlanterGenerator 2.0 — network description

- source: `U:/Git/AssetBashTools/Sops/CityProps/AB.PlanterGenerator.2.0.hda`
- extracted: `C:/abtmp/mx/PlanterGenerator_2.0/AB_8_8Sop_1PlanterGenerator_8_82.0`
- operator: `AB::PlanterGenerator::2.0` label "AB Planters"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `TypePropertiesOptions`, `Help`, `Tools.shelf`, `InternalFileOptions`, `Contents.gz`, `ViewerStateName.orig`, `ExtraFileOptions`, `VHDA`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 68
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)

- `uv_layout_on` "UV Layouy" toggle · default `0`
- `lightmaps_on` "Light Maps On" toggle · default `0`
- `vis_uv` "Vis UV" toggle · default `0`
- `use_color` "Use Color" toggle · default `1`
- `tool_mode_on` "Tool Mode" toggle · default `0`

## Node type census

`polyextrude::2.0` 5, `delete` 5, `groupcreate` 5, `xform` 4, `color` 4, `attribdelete` 3, `merge` 3, `output` 2, `switch` 2, `boolean::2.0` 2, `edit` 2, `uvflatten::3.0` 2, `polybevel::3.0` 2, `groupdelete` 2, `attribcreate::2.0` 2, `uvquickshade` 1, `subnet` 1, `attribvop` 1, `geometryvopglobal::2.0` 1, `geometryvopoutput` 1, `vectofloat` 1, `aanoise` 1, `add` 1, `abs` 1, `circle` 1, `polyfill` 1, `box` 1, `divide` 1, `attribtransfer` 1, `attribblur` 1, `uvunwrap` 1, `xformbyattrib` 1, `fuse::2.0` 1, `normal` 1, `uvlayout::3.0` 1, `AB::GroupWalls::2.0` 1, `null` 1

## Nested HDA types used

- `AB::GroupWalls::2.0` ×1

## Networks

### Network `/ (asset root)` (7 nodes, context Sop)


#### `/UP_ConcretePlanter_001` — `subnet`

#### `/UP_ConcretePlanterOut_001` — `null`
- inputs: 0 ← `UP_ConcretePlanter_001`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/uvquickshade1` — `uvquickshade`
- inputs: 0 ← `UP_ConcretePlanterOut_001`
- parms: `g0` = 0

#### `/switch_VIS_UVS` — `switch`
- inputs: 0 ← `UP_ConcretePlanterOut_001`; 1 ← `uvquickshade1`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../vis_uv")`

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `switch_VIS_UVS`
- parms: `vtxdel` = Cd

#### `/switch_COLOR_OFF` — `switch`
- inputs: 0 ← `attribdelete1`; 1 ← `switch_VIS_UVS`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`ch("../use_color")`

#### `/output` — `output` [display, render]
- inputs: 0 ← `switch_COLOR_OFF`
- parms: `outputidx` = 0

### Network `/UP_ConcretePlanter_001` (54 nodes, context Sop)

- dots: __dot1 ← group1 0 1; __dot2 ← circle1 0 1

#### `/UP_ConcretePlanter_001/circle1` — `circle`
- parms [defaults: consensus(n=289)]: `type` = "poly" · `orient` = "zx" · `t` = 0 0 0 · `r` = 0 0 0 · `scale` = 1 · `order` = 4 · `divs` = 44 · `arc` = "closed" · `angle` = 0 360

#### `/UP_ConcretePlanter_001/transform2` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 2 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.3999999999999999

#### `/UP_ConcretePlanter_001/transform1` — `xform`
- inputs: 0 ← `circle1`
- parms [defaults: consensus(n=3618)]: `t` = 2 0 1 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1.3999999999999999

#### `/UP_ConcretePlanter_001/merge1` — `merge`
- inputs: 0 ← `(__dot2)`; 1 ← `transform2`; 2 ← `transform1`

#### `/UP_ConcretePlanter_001/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 6 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "on" · `outputsidegrp` = "off"

#### `/UP_ConcretePlanter_001/boolean1` — `boolean::2.0`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=97)]: `booleanop` = "intersect" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/UP_ConcretePlanter_001/GroupWalls1` — `AB::GroupWalls::2.0`
- nested HDA instance, locked (matches definition)
- inputs: 0 ← `boolean1`

#### `/UP_ConcretePlanter_001/delete1` — `delete`
- inputs: 0 ← `GroupWalls1`
- parms [defaults: consensus(n=3347)]: `group` = y* · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/UP_ConcretePlanter_001/polyfill1` — `polyfill`
- inputs: 0 ← `delete1`
- parms [defaults: consensus(n=158)]: `group` = "" · `fillmode` = "none" · `translate` = 0 · `patchgrouptoggle` = "off"

#### `/UP_ConcretePlanter_001/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `polyfill1`
- parms [defaults: consensus(n=2149)]: `group` = 91 · `dist` = 0 · `inset` = 0.20000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/UP_ConcretePlanter_001/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront · `dist` = -3.2691300000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "off" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/UP_ConcretePlanter_001/box1` — `box`
- parms [defaults: consensus(n=203)]: `type` = "polymesh" · `size` = 8 4.5 8 · `t` = 1 1.75 2 · `divrate` = 2 2 2

#### `/UP_ConcretePlanter_001/edit1` — `edit`
- inputs: 0 ← `box1`
- extra files (locked/stashed data?): edit1.gdelta
- parms [defaults: consensus(n=786)]: `group` = "0 5" · `grouptype` = "points" · `t` = 0 -3.4444208145141602 0 · `s` = 1 1 1 · `p` = 5 -0.5 2 · `leadislandhint` = 5 · `distmetric` = "surface"

#### `/UP_ConcretePlanter_001/boolean2` — `boolean::2.0`
- inputs: 0 ← `polyextrude3`; 1 ← `edit1`
- parms [defaults: consensus(n=97)]: `booleanop` = "subtract" · `correctnormals` = "on" · `useaaseamedges` = "off" · `useabseamedges` = "off"

#### `/UP_ConcretePlanter_001/delete3` — `delete`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/UP_ConcretePlanter_001/transform3` — `xform`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `addattrib` = "on"

#### `/UP_ConcretePlanter_001/divide1` — `divide`
- inputs: 0 ← `transform3`
- parms [defaults: consensus(n=182)]: `convex` = "off" · `numsides` = 3 · `brick` = "on" · `size` = 0.20000000000000001 0.20000000000000001 0.20000000000000001 · `removesh` = "off"

#### `/UP_ConcretePlanter_001/color1` — `color`
- inputs: 0 ← `divide1`
- parms: `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/UP_ConcretePlanter_001/color2` — `color`
- inputs: 0 ← `transform3`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/UP_ConcretePlanter_001/attribtransfer1` — `attribtransfer`
- inputs: 0 ← `color1`; 1 ← `color2`
- parms [defaults: consensus(n=7)]: `srcgroups` = "" · `srcgrouptype` = "primitive" · `dstgroups` = "" · `dstgrouptype` = "primitive" · `cardswitcher` = 1 1 · `detailattribs` = "off" · `detailattriblist` = "" · `primitiveattribs` = "off" · `primattriblist` = "" · `pointattribs` = "on" · `pointattriblist` = Cd · `vertexattribs` = "off" · `vertexattriblist` = "" · `copyvariable` = "on" · `matchpattrib` = "off" · `kernel` = elendt · `kernelradius` = 0.57999999999999996 · `maxsamplecount` = 1 · `threshold` = "on" · `thresholddist` = 0.29999999999999999 · `blendwidth` = 0 · `uniformbias` = 0.5

#### `/UP_ConcretePlanter_001/attribblur1` — `attribblur`
- inputs: 0 ← `attribtransfer1`
- parms: `attributes` = " Cd" · `method` = "uniform" · `influencetype` = "connectivity"

#### `/UP_ConcretePlanter_001/uvunwrap1` — `uvunwrap`
- inputs: 0 ← `attribblur1`
- parms [defaults: consensus(n=702)]: `spacing` = 2

#### `/UP_ConcretePlanter_001/attribvop1` — `attribvop`
- inputs: 0 ← `uvunwrap1`
- parms [defaults: consensus(n=121)]: `bindgroup` = "" · `bindgrouptype` = "guess" · `bindclass` = "point" · `vex_numcount` = 10 · `vex_threadjobsize` = 1024 · `vexsrc` = "myself" · `shoppath` = "" · `script` = null · `clear` = 0 · `vexsnippet` = "" · `vex_strict` = "off" · `vex_exportlist` = * · `vop_compiler` = "vcc -q $VOP_INCLUDEPATH -o $VOP_OBJECTFILE -e $VOP_ERRORFILE $VOP_SOURCEFILE" · `vop_forcecompile` = 0 · `vex_cwdpath` = "" · `vex_outputmask` = * · `vex_multithread` = "on" · `vex_precision` = auto · `autobind` = "on" · `groupautobind` = "on" · `vex_updatenmls` = "off" · `vex_matchattrib` = id · `vex_inplace` = "off" · `vex_selectiongroup` = ""
- spare parms: `bindgroup`, `bindgrouptype`, `bindclass`, `vex_numcount`, `vex_threadjobsize`, `vexsrc`, `shoppath`, `script`, `clear`, `vexsnippet`, `vex_strict`, `vex_exportlist`, `vop_compiler`, `vop_forcecompile`, `vex_cwdpath`, `vex_outputmask`, `vex_multithread`, `vex_precision`, `autobind`, `bindings`, `bindname#`, `bindparm#`, `groupautobind`, `groupbindings`, `bindgroupname#`, `bindgroupparm#`, `vex_updatenmls`, `vex_matchattrib`, `vex_inplace`, `vex_selectiongroup`, `ptnum`, `vtxnum`, `primnum`, `id`, `numpt`, `numvtx`, `numprim`, `Time`, `TimeInc`, `Frame`, `life`, `age`, `OpInput2`, `OpInput3`, `OpInput4`, `OpInput1`, `uv`, `P`, `v`, `force`, `Cd`, `N`

#### `/UP_ConcretePlanter_001/delete2` — `delete`
- inputs: 0 ← `boolean2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/UP_ConcretePlanter_001/Seam1` — `groupcreate`
- inputs: 0 ← `delete2`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p303-302-301-300-299-298-297-296-295-294-293-292-291-290-289-288-287-286-285-284-283-282-281-280-279-278-277-276-275-273-274-363-362-361-360-359-358-357-356-355-354-353-352-351-350-349-348-347-346-345-344-343-342-341-340-339-338-337-336-335-334-333-332-331-330-329-328-327-326-325-324-323-322-321-320-319-318-317-316-315-314-313-312-311-310-309-308-307-306-305-304-303 p167-166-165-164-163-162-161-160-159-158-157-156-155-154-153-151-152-181-180-179-178-177-176-175-174-173-172-171-170-169-168-120-118-117-116-115-114-113-112-111-110-109-108-107-106-105-104-103-102-101-100-99-98-97-96-95-94-93-91-92-119-149-148-147-146-145-144-143-142-141-140-139-138-137-136-135-134-133-132-131-130-129-128-127-126-125-124-123-121-122-150-167 p45-149 p206-275 p79-80-81-82-83-84-85-86-87-88-89-90-0-1-2-3-4-5-6-7-8-9-10-11-12-13-14-15-16-17-18-19-20-21-22-23-24-25-26-27-28-29-30-31-32-33-34-35-36-37-38-39-40-41-42-43-44-45-46-47-48-49-50-51-52-53-54-55-56-57-58-59-60-61-62-63-64-65-66-67-68-69-70-71-72-73-74-75-76-77-78-79 p75-120 p268-337 p236-305 p150-16" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/UP_ConcretePlanter_001/uvflatten1` — `uvflatten::3.0`
- inputs: 0 ← `Seam1`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `seamgroup` = Seam* · `alignments` = 0 · `layoutseamgroup` = Seam* · `lalignments` = 0

#### `/UP_ConcretePlanter_001/attribdelete1` — `attribdelete`
- inputs: 0 ← `attribvop1`
- parms: `ptdel` = Cd

#### `/UP_ConcretePlanter_001/transformbyattrib1` — `xformbyattrib`
- inputs: 0 ← `attribdelete1`

#### `/UP_ConcretePlanter_001/group1` — `groupcreate`
- inputs: 0 ← `uvflatten1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "primitive" · `groupbase` = "off" · `groupnormal` = "on" · `dir` = 0 -1 0 · `angle` = 0

#### `/UP_ConcretePlanter_001/delete4` — `delete`
- inputs: 0 ← `group1`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/UP_ConcretePlanter_001/polyextrude4` — `polyextrude::2.0`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = 0 · `inset` = 0.20000000000000001 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/UP_ConcretePlanter_001/polyextrude5` — `polyextrude::2.0`
- inputs: 0 ← `polyextrude4`
- parms [defaults: consensus(n=2149)]: `group` = extrudeFront1 · `dist` = 0.20200000000000001 · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront1 · `outputback` = "off" · `outputsidegrp` = "off"

#### `/UP_ConcretePlanter_001/delete5` — `delete`
- inputs: 0 ← `(__dot1)`
- parms [defaults: consensus(n=3347)]: `group` = group1 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/UP_ConcretePlanter_001/EdgeBev1` — `groupcreate`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p151-152-181-180-179-178-177-176-175-174-173-172-171-170-169-168-120-118-117-116-115-114-113-112-111-110-109-108-107-106-105-104-103-102-101-100-99-98-97-96-95-94-93-91-92-119-149-148-147-146-145-144-143-142-141-140-139-138-137-136-135-134-133-132-131-130-129-128-127-126-125-124-123-121-122-150-167-166-165-164-163-162-161-160-159-158-157-156-155-154-153-151 p321-320-319-318-317-316-315-314-313-312-311-310-309-308-307-306-305-304-303-302-301-300-299-298-297-296-295-294-293-292-291-290-289-288-287-286-285-284-283-282-281-280-279-278-277-276-275-273-274-363-362-361-360-359-358-357-356-355-354-353-352-351-350-349-348-347-346-345-344-343-342-341-340-339-338-337-336-335-334-333-332-331-330-329-328-327-326-325-324-323-322-321" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/UP_ConcretePlanter_001/polybevel1` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev1`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev1 · `grouptype` = 4 · `offset` = 0.029999999999999999 · `filletshape` = "round" · `divisions` = 4

#### `/UP_ConcretePlanter_001/Seam2` — `groupcreate`
- inputs: 0 ← `polyextrude5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p106-107-108-109-110-111-112-113-114-115-116-117-118-119-120-121-122-123-124-125-126-127-128-129-130-131-132-133-134-135-136-137-138-139-140-141-142-143-144-145-146-147-148-149-150-151-152-153-154-155-156-157-158-159-160-161-162-163-164-165-166-167-168-169-170-171-172-173-174-175-176-177-178-179-180-181-91-92-93-94-95-96-97-98-99-100-101-102-103-104-105-106 p107-16 p137-46 p137-228-229-230-231-232-233-234-235-236-237-238-239-240-241-242-243-244-245-246-247-248-249-250-251-252-253-254-255-256-257-258-259-260-261-262-263-264-265-266-267-268-269-270-271-272-182-183-184-185-186-187-188-189-190-191-192-193-194-195-196-197-198-199-200-201-202-203-204-205-206-207-208-209-210-211-212-213-214-215-216-217-218-219-220-221-222-223-224-225-226-227-228 p166-257 p75-166" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/UP_ConcretePlanter_001/uvflatten2` — `uvflatten::3.0`
- inputs: 0 ← `Seam2`
- parms [defaults: consensus(n=172)]: `method` = "abf" · `existinguvs` = 1 · `seamgroup` = Seam* · `alignments` = 0 · `layoutseamgroup` = Seam* · `lalignments` = 0

#### `/UP_ConcretePlanter_001/merge3` — `merge`
- inputs: 0 ← `uvflatten2`; 1 ← `polybevel1`

#### `/UP_ConcretePlanter_001/fuse1` — `fuse::2.0`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "on"

#### `/UP_ConcretePlanter_001/EdgeBev2` — `groupcreate`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "edge" · `groupbase` = "on" · `basegroup` = "p4-3-2-1-0-90-89-88-87-86-85-84-83-82-81-80-79-78-77-76-75-74-73-72-71-70-69-68-67-66-65-64-63-62-61-60-59-58-57-56-55-54-53-52-51-50-49-48-47-46-45-44-43-42-41-40-39-38-37-36-35-34-33-32-31-30-29-28-27-26-25-24-23-22-21-20-19-18-17-16-15-14-13-12-11-10-9-8-7-6-5-4 p186-185-184-183-182-272-271-270-269-268-267-266-265-264-263-262-261-260-259-258-257-256-255-254-253-252-251-250-249-248-247-246-245-244-243-242-241-240-239-238-237-236-235-234-233-232-231-230-229-228-227-226-225-224-223-222-221-220-219-218-217-216-215-214-213-212-211-210-209-208-207-206-205-204-203-202-201-200-199-198-197-196-195-194-193-192-191-190-189-188-187-186" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/UP_ConcretePlanter_001/polybevel2` — `polybevel::3.0`
- inputs: 0 ← `EdgeBev2`
- parms [defaults: consensus(n=385)]: `group` = EdgeBev2 · `grouptype` = 4 · `offset` = 0.029999999999999999 · `filletshape` = "round" · `divisions` = 4

#### `/UP_ConcretePlanter_001/groupdelete1` — `groupdelete`
- inputs: 0 ← `polybevel2`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/UP_ConcretePlanter_001/attribcreate1` — `attribcreate::2.0`
- inputs: 0 ← `groupdelete1`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = path · `type1` = "index" · `string1` = /UP_ConcretePlanter_001/Concrete

#### `/UP_ConcretePlanter_001/color3` — `color`
- inputs: 0 ← `attribcreate1`
- parms: `group` = @name=PlanterConcrete · `class` = 3 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/UP_ConcretePlanter_001/groupdelete2` — `groupdelete`
- inputs: 0 ← `transformbyattrib1`
- parms [defaults: consensus(n=1061)]: `group1` = *

#### `/UP_ConcretePlanter_001/edit2` — `edit`
- inputs: 0 ← `groupdelete2`
- extra files (locked/stashed data?): edit2.gdelta
- parms [defaults: consensus(n=786)]: `group` = 115 · `grouptype` = "points" · `t` = 0 0 -0.043067246675491333 · `s` = 1 1 1 · `p` = 1.0068721771240234 -3.2425765991210938 0.34360587596893311 · `leadislandhint` = 115 · `distmetric` = "surface"

#### `/UP_ConcretePlanter_001/attribcreate2` — `attribcreate::2.0`
- inputs: 0 ← `edit2`
- parms [defaults: consensus(n=1005)]: `group` = "" · `name1` = path · `type1` = "index" · `string1` = /UP_ConcretePlanter_001/Dirt

#### `/UP_ConcretePlanter_001/color4` — `color`
- inputs: 0 ← `attribcreate2`
- parms: `group` = @name=PlanterDirt · `class` = 3 · `color` = 0 1 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/UP_ConcretePlanter_001/merge4` — `merge`
- inputs: 0 ← `color3`; 1 ← `color4`

#### `/UP_ConcretePlanter_001/normal1` — `normal`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/UP_ConcretePlanter_001/uvlayout1` — `uvlayout::3.0`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=405)]: `uvattrib` = uv · `correctareas` = "on" · `axisalignislands` = "extrinsic" · `padding` = 2 · `paddingboundary` = "on" · `packingadvanced` = 0 · `resolution` = "res3"

#### `/UP_ConcretePlanter_001/attribdelete3` — `attribdelete`
- inputs: 0 ← `uvlayout1`
- parms: `vtxdel` = Cd · `dtldel` = "coverage numnonpacked"

#### `/UP_ConcretePlanter_001/transform6` — `xform`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$YMIN` ƒ`-$CEZ` · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1 · `p` = ƒ`$CEX` ƒ`$YMIN` ƒ`$CEZ`

#### `/UP_ConcretePlanter_001/output0` — `output` [display, render]
- inputs: 0 ← `transform6`
- parms: `outputidx` = 0

### Network `/UP_ConcretePlanter_001/attribvop1` (6 nodes, context Vop)


#### `/UP_ConcretePlanter_001/attribvop1/geometryvopglobal1` — `geometryvopglobal::2.0` [display, render]

#### `/UP_ConcretePlanter_001/attribvop1/vectofloat1` — `vectofloat`
- inputs: 0 ← `geometryvopglobal1` (out 6)

#### `/UP_ConcretePlanter_001/attribvop1/aanoise1` — `aanoise`
- inputs: 0 ← `geometryvopglobal1`; 3 ← `vectofloat1`
- parms [defaults: consensus(n=111)]: `signature` = vv · `freq` = 1 1 1 · `amp` = 1 · `rough` = 0

#### `/UP_ConcretePlanter_001/attribvop1/abs1` — `abs`
- inputs: 0 ← `aanoise1`
- parms [defaults: consensus(n=7)]: `signature` = v · `val` = 1 · `val_i` = 1 · `val_u` = 1 1 · `val_v` = 1 1 1 · `val_p` = 1 1 1 · `val_n` = 1 1 1 · `val_c` = 1 1 1 · `val_v4` = 1 1 1 1 · `val_uf` = 1 · `val_uv` = 1 1 1 · `val_up` = 1 1 1 · `val_un` = 1 1 1 · `val_uc` = 1 1 1

#### `/UP_ConcretePlanter_001/attribvop1/add1` — `add`
- inputs: 0 ← `geometryvopglobal1`; 1 ← `abs1`

#### `/UP_ConcretePlanter_001/attribvop1/geometryvopoutput1` — `geometryvopoutput`
- inputs: 0 ← `add1`

## Code (wrangles, Python, multi-line strings) in full
