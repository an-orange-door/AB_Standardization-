# ModuleAssembler 1.0 — network description

- source: `U:/Git/AssetBashTools/Sops/Modules/AB.ModuleAssembler.1.0.hda`
- extracted: `C:/abtmp/mx/ModuleAssembler_1.0/AB_8_8Sop_1ModuleAssembler_8_81.0`
- operator: `AB::ModuleAssembler::1.0` label "AB Module Assembler"
- inputlabel 1 Sub-Network Input #1
- inputlabel 2 Sub-Network Input #2
- inputlabel 3 Sub-Network Input #3
- inputlabel 4 Sub-Network Input #4
- sections: `DialogScript`, `CreateScript`, `InternalFileOptions`, `Contents.gz`, `TypePropertiesOptions`, `Tools.shelf`, `Help`, `ExtraFileOptions`, `IconSVG`
- node count (incl. root, excl. locked nested HDA contents): 93
- defaults: non-default values are listed per node; `[defaults: consensus(n=..)]` marks native ops whose defaults are INFERRED from library-wide consensus (see extractor docstring).

## Parameter interface (DialogScript)


## Node type census

`delete` 12, `null` 9, `xform` 8, `block_end` 6, `block_begin` 6, `attribdelete` 6, `copytopoints::2.0` 5, `color` 4, `normal` 4, `merge` 4, `polyextrude::2.0` 3, `attribpromote` 3, `partition` 3, `facet` 3, `object_merge` 3, `fuse::2.0` 3, `resample` 2, `sphere` 2, `groupcreate` 2, `switch` 2, `add` 1, `output` 1

## Nested HDA types used

- none

## Networks

### Network `/ (asset root)` (92 nodes, context Sop)


#### `/IN` — `null`
- inputs: 0 ← `(0)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/add1` — `add`
- parms [defaults: consensus(n=450)]: `points` = 4 · `closedall` = "on" · `usept0` = "on" · `pt1` = 120 0 0 · `pt2` = ƒ`ch("pt1x")` 0 145 · `pt3` = 0 0 ƒ`ch("pt2z")`

#### `/object_merge1` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../GF_IN

#### `/transform1` — `xform`
- inputs: 0 ← `object_merge1`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/resample1` — `resample`
- inputs: 0 ← `add1`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`bbox("../IN", D_XSIZE)` · `dosegs` = "off" · `segs` = 10

#### `/color1` — `color`
- inputs: 0 ← `resample1`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/sphere1` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/copytopoints1` — `copytopoints::2.0`
- inputs: 0 ← `sphere1`; 1 ← `add1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/group1` — `groupcreate`
- inputs: 0 ← `color1`; 1 ← `copytopoints1`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/color2` — `color`
- inputs: 0 ← `group1`
- parms: `group` = group1 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/INPUT_1` — `null`
- inputs: 0 ← `(2)`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/resample2` — `resample`
- inputs: 0 ← `INPUT_1`
- parms [defaults: consensus(n=443)]: `edge` = "on" · `dolength` = "on" · `length` = ƒ`bbox("../IN", D_XSIZE)` · `dosegs` = "off" · `segs` = 10

#### `/color3` — `color`
- inputs: 0 ← `resample2`
- parms: `color` = 0 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/sphere2` — `sphere`
- parms: `type` = "polymesh" · `surftype` = "quads" · `rad` = 0.5 0.5 0.5 · `orient` = "y" · `freq` = 2 · `rows` = 13 · `cols` = 24 · `orderu` = 4 · `orderv` = 4 · `imperfect` = "on" · `upole` = "off" · `accurate` = "on" · `triangularpoles` = "on"

#### `/copytopoints5` — `copytopoints::2.0`
- inputs: 0 ← `sphere2`; 1 ← `INPUT_1`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/group2` — `groupcreate`
- inputs: 0 ← `color3`; 1 ← `copytopoints5`
- parms [defaults: consensus(n=2338)]: `groupname` = `opname(".") · `grouptype` = "point" · `groupbase` = "off" · `groupbounding` = "on" · `boundtype` = "usebobject" · `groupnormal` = "off" · `dir` = 0 0 1 · `angle` = 180

#### `/color4` — `color`
- inputs: 0 ← `group2`
- parms: `group` = group2 · `color` = 1 0 0 · `ramp1pos` = 0 · `ramp1c` = 0 0 0 · `ramp1interp` = "linear" · `ramp2pos` = 1 · `ramp2c` = 1 1 1 · `ramp2interp` = "linear"

#### `/switch4` — `switch`
- inputs: 0 ← `color2`; 1 ← `color4`
- parms [defaults: consensus(n=1222)]: `input` = ƒ`npoints("../INPUT_1/") != 0`

#### `/null1` — `null`
- inputs: 0 ← `switch4`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/polyextrude1` — `polyextrude::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`bbox("../GF_IN", D_YSIZE)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/attribpromote1` — `attribpromote`
- inputs: 0 ← `polyextrude1`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "max"

#### `/delete3` — `delete`
- inputs: 0 ← `attribpromote1`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/partition1` — `partition`
- inputs: 0 ← `delete3`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/facet1` — `facet`
- inputs: 0 ← `partition1`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/normal1` — `normal`
- inputs: 0 ← `facet1`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/delete5` — `delete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3347)]: `group` = color_0_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/foreach_begin1` — `block_begin`
- inputs: 0 ← `delete5`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end1

#### `/transform2` — `xform`
- inputs: 0 ← `foreach_begin1`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/fuse1` — `fuse::2.0`
- inputs: 0 ← `transform2`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off" · `recomputenml` = "off"

#### `/foreach_end1` — `block_end`
- inputs: 0 ← `fuse1`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin1 · `templatepath` = ../foreach_begin1

#### `/attribdelete1` — `attribdelete`
- inputs: 0 ← `foreach_end1`
- parms: `primdel` = Cd

#### `/foreach_begin2` — `block_begin`
- inputs: 0 ← `attribdelete1`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end2

#### `/copytopoints2` — `copytopoints::2.0`
- inputs: 0 ← `transform1`; 1 ← `foreach_begin2`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/foreach_end2` — `block_end`
- inputs: 0 ← `copytopoints2`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin2 · `templatepath` = ../foreach_begin2

#### `/delete6` — `delete`
- inputs: 0 ← `normal1`
- parms [defaults: consensus(n=3347)]: `group` = color_0_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/attribdelete4` — `attribdelete`
- inputs: 0 ← `delete6`
- parms: `primdel` = Cd

#### `/merge2` — `merge`
- inputs: 0 ← `foreach_end2`; 1 ← `attribdelete4`

#### `/GF_AssembleOut` — `null`
- inputs: 0 ← `merge2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge2` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../MF_IN

#### `/transform3` — `xform`
- inputs: 0 ← `object_merge2`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/polyextrude2` — `polyextrude::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`bbox("../MF_IN", D_YSIZE)*10` · `inset` = 0 · `divs` = 10 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/attribpromote2` — `attribpromote`
- inputs: 0 ← `polyextrude2`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "max"

#### `/delete4` — `delete`
- inputs: 0 ← `attribpromote2`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/partition2` — `partition`
- inputs: 0 ← `delete4`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/facet2` — `facet`
- inputs: 0 ← `partition2`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/normal2` — `normal`
- inputs: 0 ← `facet2`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/delete9` — `delete`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3347)]: `group` = color_0_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/foreach_begin4` — `block_begin`
- inputs: 0 ← `delete9`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end4

#### `/transform4` — `xform`
- inputs: 0 ← `foreach_begin4`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/fuse2` — `fuse::2.0`
- inputs: 0 ← `transform4`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off" · `recomputenml` = "off"

#### `/foreach_end4` — `block_end`
- inputs: 0 ← `fuse2`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin4 · `templatepath` = ../foreach_begin4

#### `/attribdelete2` — `attribdelete`
- inputs: 0 ← `foreach_end4`
- parms: `primdel` = Cd

#### `/foreach_begin3` — `block_begin`
- inputs: 0 ← `attribdelete2`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end3

#### `/copytopoints3` — `copytopoints::2.0`
- inputs: 0 ← `transform3`; 1 ← `foreach_begin3`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/foreach_end3` — `block_end`
- inputs: 0 ← `copytopoints3`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin3 · `templatepath` = ../foreach_begin3

#### `/delete8` — `delete`
- inputs: 0 ← `normal2`
- parms [defaults: consensus(n=3347)]: `group` = color_0_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/attribdelete5` — `attribdelete`
- inputs: 0 ← `delete8`
- parms: `primdel` = Cd

#### `/merge3` — `merge`
- inputs: 0 ← `foreach_end3`; 1 ← `attribdelete5`

#### `/transform5` — `xform`
- inputs: 0 ← `merge3`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../GF_AssembleOut", D_YSIZE)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/MF_AssembleOut` — `null`
- inputs: 0 ← `transform5`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/object_merge3` — `object_merge`
- parms [defaults: consensus(n=1703)]: `xformtype` = "object" · `objpath1` = ../TF_IN

#### `/transform8` — `xform`
- inputs: 0 ← `object_merge3`
- parms [defaults: consensus(n=3618)]: `t` = ƒ`-$CEX` ƒ`-$CEY` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/polyextrude3` — `polyextrude::2.0`
- inputs: 0 ← `null1`
- parms [defaults: consensus(n=2149)]: `group` = "" · `dist` = ƒ`bbox("../TF_IN", D_YSIZE)` · `inset` = 0 · `xformfront` = "off" · `xformspace` = "local" · `translate` = 0 0 0 · `outputfront` = "on" · `outputfrontgrp` = "on" · `frontgrp` = extrudeFront · `outputback` = "off" · `outputsidegrp` = "off"

#### `/attribpromote3` — `attribpromote`
- inputs: 0 ← `polyextrude3`
- parms [defaults: consensus(n=179)]: `inname` = Cd · `inclass` = "point" · `outclass` = "primitive" · `method` = "max"

#### `/delete12` — `delete`
- inputs: 0 ← `attribpromote3`
- parms [defaults: consensus(n=3347)]: `group` = extrudeFront · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/partition3` — `partition`
- inputs: 0 ← `delete12`
- parms [defaults: consensus(n=51)]: `rule` = color_`rint(@Cd.r*255)`_`rint(@Cd.g*255)`_`rint(@Cd.b*255)`

#### `/facet3` — `facet`
- inputs: 0 ← `partition3`
- parms [defaults: consensus(n=82)]: `unique` = "on" · `inline` = "off"

#### `/normal3` — `normal`
- inputs: 0 ← `facet3`
- parms [defaults: consensus(n=907)]: `type` = "typepoint" · `cuspangle` = 33 · `origifzero` = "on"

#### `/delete10` — `delete`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3347)]: `group` = color_0_0_0 · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/foreach_begin6` — `block_begin`
- inputs: 0 ← `delete10`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end6

#### `/transform7` — `xform`
- inputs: 0 ← `foreach_begin6`
- parms [defaults: consensus(n=3618)]: `t` = 0 0 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 0 · `p` = ƒ`$CEX` ƒ`$CEY` ƒ`$CEZ` · `updateaffectednmls` = "off"

#### `/fuse3` — `fuse::2.0`
- inputs: 0 ← `transform7`
- parms [defaults: consensus(n=879)]: `deldegenpoints` = "off" · `recomputenml` = "off"

#### `/foreach_end6` — `block_end`
- inputs: 0 ← `fuse3`
- parms [defaults: consensus(n=527)]: `class` = "primitive" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin6 · `templatepath` = ../foreach_begin6

#### `/attribdelete3` — `attribdelete`
- inputs: 0 ← `foreach_end6`
- parms: `primdel` = Cd

#### `/foreach_begin5` — `block_begin`
- inputs: 0 ← `attribdelete3`
- parms [defaults: consensus(n=646)]: `method` = "piece" · `blockpath` = ../foreach_end5

#### `/copytopoints4` — `copytopoints::2.0`
- inputs: 0 ← `transform8`; 1 ← `foreach_begin5`
- parms [defaults: consensus(n=335)]: `targetgroup` = "" · `idattrib` = name

#### `/foreach_end5` — `block_end`
- inputs: 0 ← `copytopoints4`
- parms [defaults: consensus(n=527)]: `class` = "point" · `useattrib` = "off" · `attrib` = "" · `blockpath` = ../foreach_begin5 · `templatepath` = ../foreach_begin5

#### `/delete11` — `delete`
- inputs: 0 ← `normal3`
- parms [defaults: consensus(n=3347)]: `group` = color_0_0_0 · `negate` = "dele" · `range` = 0 ƒ`$N`

#### `/attribdelete6` — `attribdelete`
- inputs: 0 ← `delete11`
- parms: `primdel` = Cd

#### `/merge4` — `merge`
- inputs: 0 ← `foreach_end5`; 1 ← `attribdelete6`

#### `/transform6` — `xform`
- inputs: 0 ← `merge4`
- parms [defaults: consensus(n=3618)]: `t` = 0 ƒ`bbox("../MF_AssembleOut", D_YMAX)` 0 · `r` = 0 0 0 · `s` = 1 1 1 · `scale` = 1

#### `/TF_AssembleOut` — `null`
- inputs: 0 ← `transform6`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/merge1` — `merge`
- inputs: 0 ← `GF_AssembleOut`; 1 ← `MF_AssembleOut`; 2 ← `TF_AssembleOut`

#### `/normal4` — `normal`
- inputs: 0 ← `merge1`
- parms [defaults: consensus(n=907)]: `type` = "typevertex" · `cuspangle` = 22 · `origifzero` = "on"

#### `/output0` — `output` [display, render]
- inputs: 0 ← `normal4`
- parms: `outputidx` = 0

#### `/delete1` — `delete`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=3347)]: `group` = GF* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/GF_IN` — `null`
- inputs: 0 ← `delete1`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete2` — `delete`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=3347)]: `group` = MF* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/MF_IN` — `null`
- inputs: 0 ← `delete2`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/delete7` — `delete`
- inputs: 0 ← `IN`
- parms [defaults: consensus(n=3347)]: `group` = TF* · `negate` = "keep" · `range` = 0 ƒ`$N`

#### `/TF_IN` — `null`
- inputs: 0 ← `delete7`
- parms: `copyinput` = "on" · `cacheinput` = "off"

#### `/switch1` — `switch`
- inputs: 0 ← `color2`; 1 ← `color4`
- parms [defaults: consensus(n=1222)]: `input` = 1

## Code (wrangles, Python, multi-line strings) in full
